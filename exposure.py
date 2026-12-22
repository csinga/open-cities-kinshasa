"""Flood and erosion in Kinshasa."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


def analyze(data):
    masks = {(r,c):v for r,c,v in cells(data,"flood","gully")}
    if any(x not in (0,1) for v in masks.values() for x in v):
        raise ValueError("Hazards must be binary")
    classes = Counter()
    records = {}
    for key,(kind,coords) in data["assets"].items():
        points = set(map(tuple,coords))
        if not points or not points <= masks.keys():
            raise ValueError("Empty or out-of-bounds footprint")
        f = {p for p in points if masks[p][0]}
        g = {p for p in points if masks[p][1]}
        category = "both" if f and g else "flood" if f else "gully" if g else "neither"
        classes[category] += 1
        records[key] = dict(kind=kind, hazards=category, overlap_cells=len(f&g),
                            affected_fraction=round(len(f|g)/len(points),4))
    return dict(unique_exposed=len(records)-classes["neither"], counts=dict(classes), assets=records)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
