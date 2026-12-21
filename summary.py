"""Summarize elapsed_ns CSV files using the Python standard library."""
import csv
import math
import statistics
import sys

for path in sys.argv[1:]:
    with open(path, newline="") as source:
        values = [int(row["elapsed_ns"]) for row in csv.DictReader(source)]
    p99 = sorted(values)[math.ceil(len(values) * 0.99) - 1]
    print(f"{path}: n={len(values)}, median={statistics.median(values)/1e6:.3f} ms, "
          f"p99={p99/1e6:.3f} ms, max={max(values)/1e6:.3f} ms "
          f"(sample {values.index(max(values))+1})")
