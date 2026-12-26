"""Adds up one year of unfiltered satellite pairs at each site (test 4).

The year is split into four segments of about 90 days. All pairs in a segment share a
start date. For each segment, fit a straight line through zero, read off the motion at
the segment end, then add the four results.

Run: python scripts/02_stack_totals.py
"""
from datetime import date

import numpy as np

from common import read_csv

SEGMENTS = [("2020-10-07", "2021-01-05"), ("2021-01-05", "2021-04-05"),
            ("2021-04-05", "2021-07-10"), ("2021-07-10", "2021-10-08")]
SITES = ["CRCN", "LEMA", "MIDA"]  # P056 has no usable pixel in this direction


def segment_totals(site):
    rows = {(r["ref"], r["sec"]): r for r in read_csv("stack_asc_wy2021.csv")}  # drops one repeated row
    totals = []
    for start, end in SEGMENTS:
        pairs = [r for (ref, _), r in rows.items() if ref == start]
        first = date.fromisoformat(start)
        t = np.array([(date.fromisoformat(r["sec"]) - first).days for r in pairs], float)
        v = np.array([float(r[site]) for r in pairs])
        slope = (t @ v) / (t @ t)
        totals.append(float(slope * (date.fromisoformat(end) - first).days))
    return totals


if __name__ == "__main__":
    for site in SITES:
        totals = segment_totals(site)
        print(f"{site}: segments {[round(x, 1) for x in totals]} mm, year total {sum(totals):.1f} mm")
