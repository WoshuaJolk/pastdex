"""Re-measure the Lampsacus pair and compare neighboring specimens.

Use Python 3.12 with NumPy 2.5.5, SciPy 1.18.1 and Pillow 13.0.0.
Reads ten public image files into memory, or supply a local --cache directory
with the original JPEGs named as in SOURCES. No inputs are changed.
The fixed tests exercise these comparisons only. They do not repeat candidate selection.
"""

import argparse
import hashlib
import io
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import PIL
import scipy
from PIL import Image
from scipy import ndimage as nd

# Source photograph digests. Stop for review if the museum replaces a file.
SOURCES = {
    "29991_obv.jpg": "7b26644461558248fce1dffe297c17243b90dc54f27024c45c86e98597dd3347",
    "Berlin_obv.jpg": "3fd6bbd1ae6e3b6f171d12c1e9462085b80402dcf6e97352bf4781a0c00c2705",
    "29992_obv.jpg": "9e851faf6dd8b2d4559e665c50cbd4d295813d75c5309d4ebfb62d6b32a6b89a",
    "29990_obv.jpg": "247461dfdbdce405ccf8cb9e8eacc5b3a7caa5a171d1855e52efd1659333321c",
    "29993_obv.jpg": "0f7ea41541363a3c1edb3fc6235eef8553e08191bcad5e74fbdf104a8f003a6a",
    "29991_rev.jpg": "2cc87f49e4b4037acbf919584297053f3d9c2ae4d8ac0a4d3a7c95eec294b9cf",
    "Berlin_rev.jpg": "7bb5b77bbf85b186ab82157e50635f3d8a28c19353ef569ad84a7cd39e05bb15",
    "29992_rev.jpg": "c0868ead216cfd130c6e8322de53857f58b77e514aac3eadfa05bbb842d8e789",
    "29990_rev.jpg": "dc0ee975018abb6f23580b8f4a88813305f627b129fef0f46f5ddd7e6a03c095",
    "29993_rev.jpg": "8eca13c4e830a049bdb9c1a7c4142b60c9ef60c851dcd33aadbcb2a7ae8912cf",
}


def read_photo(name, side, cache):
    key = f"{name}_{side}.jpg"
    if cache:
        raw = (cache / key).read_bytes()
    else:
        if name == "Berlin":
            face = "vs" if side == "obv" else "rs"
            url = f"https://ikmk.smb.museum/image/18251523/{face}_org.jpg"
        else:
            url = (
                "https://images.numismatics.org/collectionimages%2F19001949%2F1944"
                f"%2F1944.100.{name}.{side}.noscale.jpg/full/384,/0/default.jpg"
            )
        for attempt in range(3):
            time.sleep((1.1, 3, 8)[attempt])
            try:
                with urllib.request.urlopen(url, timeout=25) as response:
                    raw = response.read()
                break
            except urllib.error.HTTPError as e:
                if attempt == 2 or e.code not in (500, 502, 503, 504):
                    raise
            except (urllib.error.URLError, TimeoutError):
                if attempt == 2:
                    raise
    if hashlib.sha256(raw).hexdigest() != SOURCES[key]:
        raise ValueError(f"Review changed input {key}")
    print("SHA256", SOURCES[key], key)
    return raw


C = 127.5
Y, X = np.indices((256, 256)) - C
radius = np.hypot(Y, X)
disk = radius <= 96
ring = disk & (radius >= 10)
octant = ((np.degrees(np.arctan2(Y, X)) + 360) % 360 // 45).astype(int)
window = np.clip((98 - radius) / 10, 0, 1)


def prep(raw):
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    im.thumbnail((384, 384), Image.Resampling.LANCZOS)
    stream = io.BytesIO()
    im.save(stream, "JPEG", quality=92)
    im = Image.open(io.BytesIO(stream.getvalue())).convert("RGB")
    rgb = np.asarray(im, dtype=np.float32) / 255
    k = max(6, min(im.size) // 16)
    edge = np.r_[:k, -k:0]
    bg = np.median(rgb[edge][:, edge], axis=(0, 1))
    color_distance = np.linalg.norm(rgb - bg, axis=2)
    ref = color_distance[:k, :k]
    mad = np.median(abs(ref - np.median(ref)))
    threshold = np.clip(np.median(ref) + 8 * (mad + 0.0001), 0.07, 0.28)
    labels, count = nd.label(
        nd.binary_opening(
            nd.binary_fill_holes(color_distance > threshold), iterations=2
        )
    )
    if not count:
        raise ValueError("No flan in image")
    flan = labels == 1 + np.argmax(np.bincount(labels.ravel())[1:])
    if flan.sum() < 0.08 * flan.size:
        raise ValueError("Unusable mask")
    rad = np.clip(
        float(np.sqrt(flan.sum() / np.pi)), 0.22 * min(im.size), 0.49 * min(im.size)
    )
    v = (np.arange(256, dtype=np.float32) - C) * (float(rad) / 112)
    cy, cx = map(float, nd.center_of_mass(flan))
    grid = np.meshgrid(v + cy, v + cx, indexing="ij")
    mask = nd.map_coordinates(flan.astype("f"), grid, order=1) > 0.5
    lum = np.sum(rgb * (np.float32([2126, 7152, 722]) / 10000), axis=2)
    fine = nd.map_coordinates(lum, grid, order=1, mode="nearest")
    w = mask.astype("f")
    gauss = nd.gaussian_filter
    low_denom, var_denom = [gauss(w, sig) + 1e-4 for sig in (18, 14)]
    smooth = gauss(fine, 0.9)
    grad = np.hypot(nd.sobel(smooth, 0), nd.sobel(smooth, 1)) * w

    def normalize(raw, base, eps):
        high = (raw - gauss(base * w, 18) / low_denom) * w
        return high / (np.sqrt(gauss(high**2, 14) / var_denom) + eps)

    relief = normalize(smooth, fine, 0.035)
    gradients = normalize(grad, grad, 0.02)
    r = np.linspace(11.2, 96.32, 48, dtype="f")[:, None]
    t = np.linspace(0, 2 * np.pi, 128, endpoint=False, dtype="f")[None, :]
    polar = [C + r * np.sin(t), C + r * np.cos(t)]
    vectors = [
        nd.map_coordinates(plane, polar, order=1) for plane in (relief, gradients)
    ]
    feats = np.vstack([(a - a.mean()) * np.sqrt(r / r.mean()) for a in vectors])
    norm = np.linalg.norm(feats)
    if not np.isfinite(norm) or norm == 0:
        raise ValueError("Empty or invalid polar descriptor")
    return relief, mask, feats / norm


def corr(a, b, region, eps=0.0):
    # Pearson coefficient, independent double-precision arithmetic.
    x, y = a[region].astype(float), b[region].astype(float)
    if x.size < 100 or not (x.std() > 0 and y.std() > 0):
        raise ValueError("Insufficient overlap or constant image")
    xc, yc = x - x.mean(), y - y.mean()
    return float((xc * yc).mean() / ((x.std() + eps) * (y.std() + eps)))


def register(A, B, start):
    a, ma, *_ = A
    b, mb, *_ = B
    fa = np.fft.fft2(window * a)
    trials = []
    for angle in start + np.arange(-5, 6):
        rot = nd.rotate(b, angle, reshape=False, order=1, mode="nearest")
        cross = fa * np.fft.fft2(window * rot).conj()
        surface = np.fft.fftshift(np.fft.ifft2(cross / (abs(cross) + 1e-6)).real)
        local = surface[114:143, 114:143]
        dy, dx = np.array(np.unravel_index(local.argmax(), local.shape)) - 14
        moved = nd.shift(rot, (dy, dx), order=1, mode="nearest")
        trials.append((corr(a, moved, disk), float(angle), int(dy), int(dx)))
    _, theta0, y0, x0 = max(trials, key=lambda v: v[0])

    def evaluate(theta, scale, dy, dx):
        t = np.deg2rad(theta)
        co, si = np.cos(t), np.sin(t)
        mat = np.float32(np.array([[co, si], [-si, co]]) / scale)
        off = np.float32([C, C]) - mat @ np.float32([C + dy, C + dx])
        aligned = nd.affine_transform(b, mat, off, order=1, mode="nearest")
        return corr(a, aligned, disk), (float(theta), scale, dy, dx), aligned, mat, off

    best = max(
        (
            evaluate(theta0 + da, s, y0, x0)
            for s in (0.96, 0.98, 1.0, 1.02, 1.04)
            for da in (-1, -0.5, 0, 0.5, 1)
        ),
        key=lambda v: v[0],
    )
    theta, scale, *_ = best[1]
    for dy in [-1.5, -0.75, 0, 0.75, 1.5]:
        for dx in [-1.5, -0.75, 0, 0.75, 1.5]:
            alt = evaluate(theta, scale, y0 + dy, x0 + dx)
            if alt[0] > best[0]:
                best = alt
    _, params, aligned, mat, off = best
    keep = ring & ma & (nd.affine_transform(mb.astype("f"), mat, off, order=1) > 0.5)
    octs = [corr(a, aligned, keep & (octant == i)) for i in range(8)]
    return {
        "theta_scale_dy_dx": params,
        "pixels": int(keep.sum()),
        "ncc": round(corr(a, aligned, keep, 1e-6), 9),
        "octants": [round(v, 4) for v in octs],
        "passing": sum(v >= 0.35 for v in octs),
    }


def compare(A, B, companion):
    # Direct dot products over cyclic shifts avoid using the study's FFT score.
    dots = [(A[2] * np.roll(B[2], i, axis=1)).sum(dtype=float) for i in range(128)]
    if not np.isfinite(dots).all() or np.max(np.abs(dots)) > 1.000001:
        raise ValueError("Invalid normalized polar correlation")
    seed = int(np.argmax(dots)) * 360 / 128
    if companion:
        seed = round(seed, 2)
    return dict(
        polar=round(float(max(dots)), 8),
        seed=seed,
        **max((register(A, B, t) for t in dict.fromkeys((seed, -seed))), key=lambda v: v["ncc"]),
    )


# Audit values from independent image replay. These test the fitted output only.
# Order is first image, moving image, then (NCC, octants at or above 0.35)
# for obverse and reverse. Only the first row is the proposed association.
PAIRS = (
    ("29991", "Berlin", (0.800046076, 8), (0.222441240, 0)),
    ("29991", "29992", (0.387555912, 4), (0.069792519, 0)),
    ("Berlin", "29992", (0.716716638, 8), (0.160285662, 1)),
    ("29991", "29990", (0.420147660, 5), (0.072350391, 0)),
    ("29991", "29993", (0.314876179, 2), (0.161800262, 1)),
)
# Expected sector scores in ten-thousandths, clockwise from the right.
SECTOR_UNITS = {
    "obv": [7357, 7909, 7977, 8818, 8818, 7526, 7785, 7901],
    "rev": [1230, 2283, 3268, 2399, 2689, 2638, 2284, 1070],
}


def check(result, expected, label):
    if abs(result["ncc"] - expected[0]) > 5e-7 or result["passing"] != expected[1]:
        raise ValueError(f"{label} failed: expected {expected}, measured {result}")


def check_shift():
    # Catch stale pixels when the first fit is already optimal.
    a = np.random.default_rng(42).standard_normal((256, 256)).astype("f")
    mask = np.ones_like(a, dtype=bool)
    shifted = np.roll(a, (3, 5), axis=(0, 1))
    result = register((a, mask), (shifted, mask), 0.0)
    if (result["theta_scale_dy_dx"] != (0, 1, -3, -5)
            or result["ncc"] < 0.99999 or result["passing"] != 8):
        raise ValueError(f"Shift recovery failed: {result}")
    print("Injected translation recovered", result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Read original JPEGs here without network access")
    args = parser.parse_args()
    print("NumPy", np.__version__, "SciPy", scipy.__version__, "Pillow", PIL.__version__)
    check_shift()
    for side in ("obv", "rev"):
        coins = {
            i: prep(read_photo(i, side, args.cache))
            for i in ("29991", "Berlin", "29992", "29990", "29993")
        }
        # The original screen stored the reverse starting angle to 0.01 degrees.
        for a, b, obv, rev in PAIRS:
            result = compare(coins[a], coins[b], side == "rev")
            print(side, a, b, result)
            check(result, obv if side == "obv" else rev, f"{side} {a} {b}")
            if b == "Berlin" and (
                result["pixels"] != 28652
                or [round(v * 10000) for v in result["octants"]] != SECTOR_UNITS[side]
            ):
                raise ValueError(f"Lead mask or sector mismatch on {side}")
        if side == "obv":
            for b, expected in (("Berlin", (0.799485029, 8)), ("29992", (0.806161624, 8))):
                result = register(coins["29991"], coins[b], 0.0)
                print("Exploratory upright start", side, "29991", b, result)
                check(result, expected, f"Upright start {b}")
    print("PASS: ten source images, five two-face comparisons and two sensitivity checks")


if __name__ == "__main__":
    main()
