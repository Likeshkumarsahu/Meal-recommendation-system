#!/usr/bin/env python3
"""Generate a small, deployable subset of the recipe dataset.

Usage:
    python scripts/trim_dataset.py --rows 5000

Reads Meals.csv and writes the first N rows to Meals_small.csv so the
repository stays under GitHub's 100 MB per-file limit.
"""
import argparse
import os
import time

import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=5000,
                        help="Number of rows to keep (default: 5000)")
    parser.add_argument("--input", default=os.path.join(BASE_DIR, "Meals.csv"),
                        help="Source CSV (default: Meals.csv)")
    parser.add_argument("--output", default=os.path.join(BASE_DIR, "Meals_small.csv"),
                        help="Output CSV (default: Meals_small.csv)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        raise FileNotFoundError(
            f"Source file not found: {args.input}\n"
            "Add Meals.csv next to app.py, or pass --input."
        )

    start = time.time()
    print(f"Reading {args.rows} rows from {args.input} ...")
    df = pd.read_csv(args.input, nrows=args.rows)
    df.to_csv(args.output, index=False)
    size_mb = os.path.getsize(args.output) / (1024 * 1024)
    print(f"Wrote {len(df)} rows to {args.output} ({size_mb:.1f} MB) in "
          f"{time.time() - start:.1f}s")


if __name__ == "__main__":
    main()
