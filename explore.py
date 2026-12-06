#!/usr/bin/env python3
"""Zero dependency Python stdlib explorer for SpecStream open datasets."""
import argparse
import csv
from collections import Counter
from pathlib import Path

def main() -> None:
    parser = argparse.ArgumentParser(description="Explore SpecStream 2026 open dataset CSV")
    parser.add_argument("--csv", default="data.csv", help="Path to CSV file")
    parser.add_argument("--search", default="", help="Case insensitive substring filter")
    parser.add_argument("--group-by", default="", help="Column name to summarize top counts")
    parser.add_argument("--limit", type=int, default=10, help="Max rows to print")
    args = parser.parse_args()

    path = Path(args.csv)
    with path.open(encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        cols = reader.fieldnames or []
        rows = list(reader)

    if args.search:
        q = args.search.lower()
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    print(f"Loaded {len(rows):,} matching rows across {len(cols)} columns: {', '.join(cols)}")
    if args.group_by and args.group_by in cols:
        counts = Counter((r.get(args.group_by) or "Unknown") for r in rows)
        print(f"\nTop values for {args.group_by}:")
        for k, v in counts.most_common(args.limit):
            print(f"  {v:>6,}  {k}")
    else:
        for r in rows[:args.limit]:
            preview = " | ".join(f"{c}={r.get(c, '')[:40]}" for c in cols[:4])
            print(" ", preview)

if __name__ == "__main__":
    main()
