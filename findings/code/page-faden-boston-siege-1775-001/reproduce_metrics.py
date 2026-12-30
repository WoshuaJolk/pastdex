"""Refit the screened map ties and check the archived window measurements.

Requires Python 3 and NumPy. Coordinates are zero-based master-image pixels
from the top left. Box ends are exclusive. The script starts after matching,
ink extraction and distance measurement. The calibration survives as totals.
"""

import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent


def read_table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(ok, field):
    if not ok:
        raise ValueError(f"Inconsistent {field}")


def fit_checks(points, settings, scale):
    src = np.array([[p["faden_x"], p["faden_y"]] for p in points], float)
    dst = np.array([[p["page_x"], p["page_y"]] for p in points], float)
    sector = np.array([p["sector"] for p in points])
    n = len(points)
    groups = [np.flatnonzero(sector == key) for key in sorted(set(sector))]
    rng = np.random.default_rng(settings["split_seed"])
    test = np.zeros(n, bool)
    for group in groups:
        count = max(1, round(settings["holdout_fraction"] * len(group)))
        test[rng.permutation(group)[:count]] = True
    check(
        [p["split"] for p in points] == np.where(test, "holdout", "train").tolist(),
        "split",
    )
    check((n, len(groups), test.sum()) == (94, 7, 27), "sample")
    print(
        n,
        "screened ties in",
        len(groups),
        "sectors,",
        (~test).sum(),
        "train,",
        test.sum(),
        "held out",
    )
    x = src / settings["tps_normalization"]
    basis = np.column_stack([np.ones(n), x])
    r2 = np.sum((x[:, None] - x[None, :]) ** 2, axis=2)
    kernel = 0.5 * r2 * np.log(np.where(r2 > 1e-18, r2, 1))

    def rms(folds, smoothing):
        errors = []
        for out in folds:
            train = np.ones(n, bool)
            train[out] = False
            p = basis[train]
            if smoothing is None:
                pred = basis[out] @ np.linalg.lstsq(p, dst[train], rcond=None)[0]
            else:
                k = kernel[train][:, train] + smoothing * np.eye(len(p))
                system = np.block([[k, p], [p.T, np.zeros((3, 3))]])
                weights = np.linalg.solve(
                    system, np.vstack([dst[train], np.zeros((3, 2))])
                )
                pred = np.column_stack([kernel[out][:, train], basis[out]]) @ weights
            errors.extend(np.sum((pred - dst[out]) ** 2, axis=1))
        return np.sqrt(np.mean(errors)) * scale

    folds = (np.arange(n)[:, None], groups, [np.flatnonzero(test)])
    results = {
        lam: [rms(part, lam) for part in folds]
        for lam in [None, *settings["lambdas"].values()]
    }
    best = min(
        settings["lambdas"].values(), key=lambda lam: round(results[lam][0] / scale, 3)
    )
    print("Model, RMS mm leaving out a point, sector, split")
    for lam, values in results.items():
        print("Affine" if lam is None else f"TPS {lam}", *(f"{v:.4f}" for v in values))
    check(best == 0.01, "smoothing selected by leave-one-out RMS")
    np.testing.assert_allclose(
        results[best], np.array([213.2, 274.9, 224.0]) / 1000, atol=0.000051
    )
    np.testing.assert_allclose(
        results[None], np.array([278.3, 353.9, 268.8]) / 1000, atol=0.000051
    )
    return dst


def audit_overlap(centers, boxes, settings):
    def hits(role, radius):
        for (key, kind), (x0, y0, x1, y1) in boxes.items():
            if kind == role:
                for i, (x, y) in enumerate(centers):
                    if (
                        x0 - radius <= x < x1 + radius
                        and y0 - radius <= y < y1 + radius
                    ):
                        yield i, key[:3]

    military = list(hits("mil", 0))
    civic = {i for i, _ in hits("civic", 0)}
    radius = settings["patch_radius"]
    patches = list(hits("mil", radius))
    windows = sorted({key for _, key in patches})
    n = len({i for i, _ in patches})
    print(
        "Centers inside military windows",
        [(centers[i].tolist(), key) for i, key in military],
    )
    print(
        len(civic),
        "centers in civic windows,",
        n,
        "intersecting patches of width",
        2 * radius + 1,
        windows,
    )
    check((len(military), len(civic), n, len(windows)) == (1, 14, 5, 6), "overlap")
    check(military[0][1] == "M03" and "M16" in windows, "window IDs")
    print("North Battery exclusion", settings["north_battery_exclusion_xyxy"])


def main():
    reg = json.loads((ROOT / "registration_summary.json").read_text())
    ties = read_table("landmarks.csv")
    settings = reg["registration"]
    centers = fit_checks(ties, settings, reg["geometry"]["mm_per_px_mean"])
    audit = read_table("feature_audit.csv")
    keys = [r["feature_id"] for r in audit]
    check([k[:3] for k in keys] == [f"M{i:02}" for i in range(1, 23)], "window IDs")
    counts = Counter(row["visual_verdict"] for row in audit)
    print("Visual categories", dict(counts))
    stable = [
        r["visual_verdict"]
        in {
            "matched_unchanged",
            "style_artifact_rejected",
            "label_revised_geometry_matched",
        }
        for r in audit
    ]
    check(
        sum(stable) == 19 and sorted(counts.values()) == [1, 1, 1, 2, 6, 11],
        "review counts",
    )
    print(sum(stable), "of", len(keys), "without clear military geometry changes")
    boxes, scores = {}, {}
    for row in read_table("window_scores.csv"):
        key, role, model = (row[k] for k in ("feature_id", "role", "model"))
        box = tuple(int(row[k]) for k in ("x0", "y0", "x1", "y1"))
        check(boxes.setdefault((key, role), box) == box, "window bounds")
        idx = (key, role, model)
        check(idx not in scores, "duplicate score")
        p90 = max(float(row[k]) / 1000 for k in ("p2f_p90_um", "f2p_p90_um"))
        check(p90 == float(row["max_asym_p90_um"]) / 1000, "directional maximum")
        scores[idx] = (p90, float(row["sym_median_um"]) / 1000)
    check(len(scores) == 88, "number of scores")
    audit_overlap(centers, boxes, settings)
    for model in ("tps", "aff"):
        mil, civic = (
            np.array([scores[key, role, model] for key in keys])
            for role in ("mil", "civic")
        )
        diff = mil - civic
        print(
            model,
            "median paired excess mm (max directional p90, pooled median)",
            np.median(diff, axis=0),
        )
        print(
            "Windmill Point and Common shore p90 excess mm", diff[[15, 8], 0].round(4)
        )
        expected = [0.19165, 0, 0.9789] if model == "tps" else [0.19975, 0, 0.9082]
        np.testing.assert_allclose(
            [*np.median(diff, axis=0), diff[15, 0]], expected, atol=1e-8
        )
        if model == "tps":
            print(
                "19 windows, min and max (p90, pooled median)",
                mil[stable].min(0),
                mil[stable].max(0),
            )
            large = np.sum(np.abs(diff[stable, 0]) > 0.2)
            print(large, "with absolute p90 excess above 0.2 mm")
            check(large == 8 and round(diff[8, 0], 2) == 1.75, "counterexamples")
    c = reg["calibration"]
    check(
        c["threshold_mm"] == 0.4 and c["injected_shift_mm"] == 0.75,
        "calibration design",
    )
    check(
        c["null_p95_mm"] == 0.1099 and c["injected_p05_mm"] == 0.2336,
        "stored percentiles",
    )
    print("Archived calibration, median of window means, cutoff mm", c["threshold_mm"])
    print(
        "Injected shift mm",
        c["injected_shift_mm"],
        "null p95, injection p05",
        c["null_p95_mm"],
        c["injected_p05_mm"],
    )
    for group, count, rate in [
        ("null", "null_false_positives", "null_fpr"),
        ("injected", "injected_recovered", "injected_recovery_rate"),
    ]:
        n = c["n_" + group]
        check(c[count] / n == c[rate] and (c[count], n) == (0, 200), group)
        print(group, f"{c[count]}/{n} ({c[count] / n:.0%})")


if __name__ == "__main__":
    main()
