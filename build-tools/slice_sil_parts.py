#!/usr/bin/env python3
"""Slice era×force silhouette sheets into individual transparent parts.

Reads assets/silhouettes/_sheets/{era}-{force}.jpg and
assets/silhouettes/parts/manifest.json (sheets[id] = left-to-right part ids).
Writes assets/silhouettes/parts/{part_id}.png (black on transparent).

Uses column-gap banding (more reliable than connected-components alone when
figures nearly touch).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SHEETS = ROOT / "assets" / "silhouettes" / "_sheets"
PARTS = ROOT / "assets" / "silhouettes" / "parts"
MANIFEST = PARTS / "manifest.json"
PAD = 8
INK_MAX = 100


def load_mask(path: Path) -> np.ndarray:
    im = Image.open(path).convert("RGBA")
    arr = np.asarray(im)
    lum = (0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]).astype(
        np.float32
    )
    return lum < INK_MAX


def column_bands(
    mask: np.ndarray, expected: int, min_gap: int = 12, min_w: int = 40
) -> list[tuple[int, int]]:
    """Return left-to-right (x0, x1) ink bands, preferring `expected` count."""
    col = mask.sum(axis=0)
    t = max(3.0, float(col.max()) * 0.015)
    runs: list[list[int]] = []
    in_run = False
    start = 0
    for x in range(len(col)):
        if col[x] > t:
            if not in_run:
                in_run = True
                start = x
        else:
            if in_run:
                runs.append([start, x - 1])
                in_run = False
    if in_run:
        runs.append([start, len(col) - 1])

    def merge(gap: int) -> list[tuple[int, int]]:
        merged: list[list[int]] = []
        for a, b in runs:
            if not merged:
                merged.append([a, b])
                continue
            if a - merged[-1][1] - 1 < gap:
                merged[-1][1] = b
            else:
                merged.append([a, b])
        return [(a, b) for a, b in merged if b - a + 1 >= min_w]

    # Try increasing gaps until we hit expected, else take best.
    best = merge(min_gap)
    for gap in range(min_gap, 80):
        bands = merge(gap)
        if len(bands) == expected:
            return bands
        if abs(len(bands) - expected) < abs(len(best) - expected):
            best = bands
        if len(bands) < expected:
            break
    # If still too many, keep largest `expected` by ink area.
    if len(best) > expected:
        scored = []
        for a, b in best:
            scored.append(((a, b), int(mask[:, a : b + 1].sum())))
        scored.sort(key=lambda t: -t[1])
        best = sorted([t[0] for t in scored[:expected]], key=lambda t: t[0])
    return best


def crop_band(mask: np.ndarray, x0: int, x1: int) -> Image.Image:
    sub = mask[:, x0 : x1 + 1]
    ys = np.where(sub.any(axis=1))[0]
    if len(ys) == 0:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    y0, y1 = int(ys.min()), int(ys.max())
    H, W = mask.shape
    xa, ya = max(0, x0 - PAD), max(0, y0 - PAD)
    xb, yb = min(W, x1 + PAD + 1), min(H, y1 + PAD + 1)
    m = mask[ya:yb, xa:xb]
    rgba = np.zeros((yb - ya, xb - xa, 4), dtype=np.uint8)
    rgba[m, 3] = 255
    return Image.fromarray(rgba, "RGBA")


def slice_sheet(sheet_id: str, part_ids: list[str], force: bool = False) -> list[str]:
    path = SHEETS / f"{sheet_id}.jpg"
    if not path.exists():
        path = SHEETS / f"{sheet_id}.png"
    if not path.exists():
        print(f"SKIP missing sheet {sheet_id}", file=sys.stderr)
        return []
    mask = load_mask(path)
    bands = column_bands(mask, expected=len(part_ids))
    written = []
    n = min(len(bands), len(part_ids))
    if len(bands) != len(part_ids):
        print(
            f"WARN {sheet_id}: {len(bands)} bands vs {len(part_ids)} ids — pairing first {n}",
            file=sys.stderr,
        )
    for (x0, x1), pid in zip(bands[:n], part_ids[:n]):
        out = PARTS / f"{pid}.png"
        if out.exists() and not force:
            written.append(pid)
            continue
        img = crop_band(mask, x0, x1)
        img.save(out, optimize=True)
        written.append(pid)
        print(f"  {pid} {img.size}")
    return written


def main() -> int:
    force = "--force" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    man = json.loads(MANIFEST.read_text())
    sheets = man["sheets"]
    # Actual left-to-right order on each generated sheet (QC'd visually).
    ltr_override = {
        "ww2-ground": [
            "ww2-ground-rifleman",
            "ww2-ground-riflewoman",
            "ww2-ground-medic-female",
            "ww2-ground-nco",
            "ww2-ground-jeep",
        ],
        "ww2-naval": [
            "ww2-naval-sailor",
            "ww2-naval-sailor-female",
            "ww2-naval-officer",
            "ww2-naval-ship",
        ],
        "ww2-air": [
            "ww2-air-pilot",
            "ww2-air-pilot-female",
            "ww2-air-crew",
            "ww2-air-fighter",
        ],
        "kv-ground": [
            "kv-ground-rifleman",
            "kv-ground-riflewoman",
            "kv-ground-medic-female",
            "kv-ground-nco",
            "kv-ground-apc",
        ],
        "kv-naval": [
            "kv-naval-sailor",
            "kv-naval-sailor-female",
            "kv-naval-officer",
            "kv-naval-ship",
        ],
        "kv-air": [
            "kv-air-pilot",
            "kv-air-pilot-female",
            "kv-air-crew",
            "kv-air-helo",
        ],
        # Humvee is on the right of the gulf-ground sheet.
        "gulf-ground": [
            "gulf-ground-rifleman",
            "gulf-ground-riflewoman",
            "gulf-ground-medic-female",
            "gulf-ground-nco",
            "gulf-ground-humvee",
        ],
        "gulf-naval": [
            "gulf-naval-sailor",
            "gulf-naval-sailor-female",
            "gulf-naval-officer",
            "gulf-naval-ship",
        ],
        "gulf-air": [
            "gulf-air-pilot",
            "gulf-air-pilot-female",
            "gulf-air-crew",
            "gulf-air-fighter",
        ],
    }
    for sid, order in ltr_override.items():
        sheets[sid] = order
    man["sheets"] = sheets
    MANIFEST.write_text(json.dumps(man, indent=2) + "\n")

    total = []
    for sid, ids in sheets.items():
        if only and sid not in only and not any(sid.startswith(o) for o in only):
            continue
        print(f"== {sid}")
        total.extend(slice_sheet(sid, ids, force=force))
    print(f"wrote/kept {len(total)} parts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
