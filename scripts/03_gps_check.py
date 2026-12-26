"""GPS motion as the satellite would see it (projected onto its line of sight).

Used for the single-pair comparison (test 3) and as a check on the year totals (test 4).
This uses a single viewing angle for all sites and lands within about 3.3 mm of the
year totals in the report (CRCN -190.4, LEMA -149.7, MIDA +15.4 mm).

Run: python scripts/03_gps_check.py
"""
from datetime import date, timedelta

import numpy as np

from common import read_csv

# Line of sight as (east, north, up)
LOOK = {"ascending": np.array([-0.65, -0.10, 0.75]), "descending": np.array([0.65, 0.03, 0.76])}
BOUNDARIES = ["2020-10-07", "2021-01-05", "2021-04-05", "2021-07-10", "2021-10-08"]


def load():
    positions = {}
    for r in read_csv("gps_daily_enu_2020_2021.csv"):
        positions.setdefault(r["station"], {})[date.fromisoformat(r["date"])] = np.array(
            [float(r["east_m"]), float(r["north_m"]), float(r["up_m"])])
    return positions


def position(days, when):
    """Median position within 3 days of a date."""
    day = date.fromisoformat(when)
    return np.median([days[day + timedelta(k)] for k in range(-3, 4) if day + timedelta(k) in days], axis=0)


def motion_mm(days, start, end, direction):
    return float((position(days, end) - position(days, start)) @ LOOK[direction]) * 1000


def main():
    gps = load()
    print("Single pairs (satellite minus GPS)")
    for r in read_csv("single_pairs.csv"):
        ground = motion_mm(gps[r["station"]], r["start"], r["end"], r["direction"])
        sat = float(r["satellite_mm"])
        print(f"  {r['direction']:11}{r['station']}: GPS {ground:6.1f}  satellite {sat:6.1f}  gap {sat - ground:6.1f}")

    print("\nMotion since 2020-10-07 at each segment boundary (ascending)")
    for site in ["CRCN", "LEMA", "MIDA"]:
        print(f"  {site}: {[round(motion_mm(gps[site], BOUNDARIES[0], b, 'ascending'), 1) for b in BOUNDARIES]}")


if __name__ == "__main__":
    main()
