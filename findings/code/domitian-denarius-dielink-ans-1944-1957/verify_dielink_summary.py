"""Measure the attached plates, summarize the search and optionally replay source JPEGs.

Requires Python 3, NumPy, Pillow and SciPy. For --plate-dir or --screen-dir save
the corresponding URLs from comparison.json as <id>_<side>.jpg in separate
directories. These replays apply the recorded transforms without refitting.
"""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parents[1] / "assets" / ROOT.name
Y, X = np.ogrid[-127.5:128, -127.5:128]
R = np.hypot(X, Y)
SECTOR = (np.degrees(np.arctan2(Y, X)) % 360) // 45


def check(ok, field):
    if not ok:
        raise ValueError(f"Inconsistent {field}")


def correlate(a, b, mask):
    x, y = a[mask], b[mask]
    x, y = x - x.mean(), y - y.mean()
    return float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-8))


def scores(a, b, mask):
    disk = (R >= 10) & (R <= 96) & mask
    return [correlate(a, b, disk)] + [
        correlate(a, b, disk & (SECTOR == k)) for k in range(8)
    ]


def displayed(path):
    with Image.open(path) as im:
        check(im.size == (800, 800), "plate size")
        y = (
            np.asarray(
                im.convert("L").resize((256, 256), Image.Resampling.LANCZOS), np.float32
            )
            / 255
        )
    return ndi.gaussian_filter(y, 0.9) - ndi.gaussian_filter(y, 18)


def canonical(path, plate):
    """Estimate the flan centroid and equivalent-area radius against the corners."""
    with Image.open(path) as im:
        rgb = np.asarray(im.convert("RGB"), np.float32) / 255
    h, w = rgb.shape[:2]
    m = max(12 if plate else 6, min(h, w) // 16)
    corners = np.concatenate(
        [
            rgb[i, j].reshape(-1, 3)
            for i in (slice(m), slice(-m, None))
            for j in (slice(m), slice(-m, None))
        ]
    )
    d = np.linalg.norm(rgb - np.median(corners, axis=0), axis=2)
    patch = d[:m, :m]
    med = np.median(patch)
    cut = np.clip(med + 8 * (np.median(abs(patch - med)) + 1e-4), 0.08, 0.28)
    labels, count = ndi.label(
        ndi.binary_opening(ndi.binary_fill_holes(d > cut), iterations=3 if plate else 2)
    )
    check(count, "foreground")
    mask = labels == 1 + np.bincount(labels.ravel())[1:].argmax()
    check(mask.sum() >= 0.08 * h * w, "flan area")
    cy, cx = (axis.mean() for axis in np.nonzero(mask))
    radius = np.clip(
        math.sqrt(mask.sum() / math.pi),
        min(h, w) * (0.25 if plate else 0.22),
        min(h, w) * 0.49,
    )
    n, target = (800, 360) if plate else (256, 112)
    axis = (np.arange(n, dtype=np.float32) - (n - 1) / 2) * float(radius / target)
    coords = np.meshgrid(axis + float(cy), axis + float(cx), indexing="ij")
    lum = 0.2126 * rgb[:, :, 0] + 0.7152 * rgb[:, :, 1] + 0.0722 * rgb[:, :, 2]
    y = ndi.map_coordinates(lum, coords, order=1, mode="nearest")
    face = ndi.map_coordinates(mask.astype(np.float32), coords, order=1) > 0.5
    blur = ndi.gaussian_filter
    if plate:
        weight = face.astype(np.float32)
        background = blur(y * weight, 68) / (blur(weight, 68) + 1e-4)
        high = (blur(y, 0.7) - background) * weight
        std = np.sqrt(blur(high**2, 44) / (blur(weight, 44) + 1e-4)) + 0.04
        return ndi.zoom(np.clip(high / std, -3.2, 3.2), 256 / 800, order=1), None
    high = blur(y, 0.9) - blur(y, 18)
    return high / (np.sqrt(blur(high**2, 14)) + 0.035), face


def replay(folder, objects, side, row, plate=None):
    inputs = []
    for obj in objects:
        file = folder / (obj["id"] + "_" + side + ".jpg")
        key = "plate_jpeg_sha256" if plate else "screen_jpeg_sha256"
        check(
            hashlib.sha256(file.read_bytes()).hexdigest() == obj["images"][side][key],
            "JPEG identity",
        )
        inputs.append(canonical(file, bool(plate)))
    (a, ma), (b, mb) = inputs
    angle, scale, dx, dy = (
        plate["transform"]
        if plate
        else [row[k] for k in ("angle_deg", "scale", "dx_px", "dy_px")]
    )
    t = math.radians(angle)
    rot = (
        np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]], np.float32)
        / scale
    )
    shift = 127.5 - rot @ np.array([127.5 + dy, 127.5 + dx], np.float32)
    warped = ndi.affine_transform(b, rot, shift, order=1, mode="nearest")
    if plate:
        ncc = correlate(a, warped, R <= 95)
        print(side, "source plate disk", round(ncc, 4))
        np.testing.assert_allclose(ncc, plate["disk_ncc"], atol=0.000051)
    else:
        mask = ma & (
            ndi.affine_transform(mb.astype(np.float32), rot, shift, order=1) > 0.5
        )
        values = scores(a, warped, mask)
        print(side, "source screen", np.round(values, 5))
        np.testing.assert_allclose(
            values, [row["ncc_hf"], *sector_values(row)], atol=0.000055
        )


def sector_values(row):
    return [
        row["octant_scores"][f"{start}_to_{start + 45}"] for start in range(0, 360, 45)
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screen-dir", type=Path)
    parser.add_argument("--plate-dir", type=Path)
    args = parser.parse_args()
    data = json.loads((ROOT / "comparison.json").read_text())
    objects = data["objects"]
    ids = [o["id"] for o in objects]
    for o in objects:
        print(
            o["id"],
            o["mint"],
            o["date_str"],
            "CE",
            o["weight_g"],
            "g",
            o["diameter_mm"],
            "mm",
            o["die_axis"],
            "h",
        )
    print(
        "Weight gap, g",
        round(abs(float(objects[0]["weight_g"]) - float(objects[1]["weight_g"])), 2),
    )
    n = sum(data["prefix_screen"].values())
    pairs = math.comb(n, 2)
    print(
        data["prefix_screen"],
        n,
        "records,",
        pairs,
        "pairs per side,",
        2 * pairs,
        "pair-sides,",
        data["angular_shifts"],
        "shifts",
    )
    check((n, 2 * pairs, data["angular_shifts"]) == (1588, 2520156, 128), "search size")
    for side in ("obv", "rev"):
        (row,) = (
            r
            for r in data["screen"]
            if r["side"] == side and [r["id_a"], r["id_b"]] == ids
        )
        octants = sector_values(row)
        plate = data["plates"][side]
        print(
            side,
            "stored screen NCC",
            row["ncc_hf"],
            "octants",
            octants,
            "minimum",
            min(octants),
            "passing",
            sum(x >= 0.35 for x in octants),
            "stored plate disk",
            plate["disk_ncc"],
        )
        check(len(octants) == 8 and min(octants) > 0.35, "octants")
        np.testing.assert_allclose(
            [row["ncc_hf"], min(octants), plate["disk_ncc"]],
            np.array([82027, 69860, 74180] if side == "obv" else [63758, 47540, 56160])
            / 100000,
        )
        a, b = [displayed(ASSETS / name) for name in plate["files"]]
        result = scores(a, b, True)
        print(side, "display WebP annulus and octants", np.round(result, 4))
        expected = (
            np.array(
                [7985, 8502, 8013, 7604, 7806, 8543, 7262, 8050, 8417]
                if side == "obv"
                else [5875, 6694, 4963, 5849, 4065, 6451, 5747, 5945, 5762]
            )
            / 10000
        )
        np.testing.assert_allclose(result, expected, atol=0.002)
        if args.screen_dir:
            replay(args.screen_dir, objects, side, row)
        if args.plate_dir:
            replay(args.plate_dir, objects, side, row, plate)
    with (ROOT / "obverse_comparisons.csv").open() as stream:
        comparisons = list(csv.DictReader(stream))
    check(
        len(comparisons) == 100 and all(r["side"] == "obv" for r in comparisons),
        "comparison rows",
    )
    for group, count, expected in [
        (
            "adjacent",
            60,
            {"median": 0.334585, "p90": 0.473354, "maximum": 0.68823, "passing": 2},
        ),
        (
            "cross_era",
            40,
            {"median": 0.175195, "p90": 0.218207, "maximum": 0.24972, "passing": 0},
        ),
    ]:
        rows = [r for r in comparisons if r["group"] == group]
        check(len(rows) == count, "group size")
        stats = [
            *np.percentile([float(r["ncc_hf"]) for r in rows], [50, 90, 100]),
            sum(int(r["octants_gt_035"]) == 8 for r in rows),
        ]
        print(group, count, "median, p90, max, all eight", np.round(stats, 6))
        np.testing.assert_allclose(stats, list(expected.values()), atol=1e-7)
    recovery = data["synthetic_obverses"]
    for k in (1, 5):
        trials = recovery["trials"]
        hits = recovery[f"recall_at_{k}"] * trials
        check(hits == 9 and trials == 25, "archived recovery")
        print(
            f"Stored synthetic recall at {k}, {hits:.0f}/{trials} ({hits / trials:.0%}), {trials - hits:.0f} misses"
        )


if __name__ == "__main__":
    main()
