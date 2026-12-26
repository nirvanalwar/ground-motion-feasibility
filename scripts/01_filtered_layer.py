"""Compares the filtered satellite layer with GPS and looks at fault creep at Parkfield (tests 1 and 2).

Run: python scripts/01_filtered_layer.py
"""
import math
from datetime import date, timedelta

import numpy as np

from common import gps_up, portal_series

START, END = date(2016, 7, 24), date(2026, 3, 28)
WY_START, WY_END = date(2020, 10, 1), date(2021, 9, 30)  # water year 2021
COS_INCIDENCE = math.cos(math.radians(39))


def rate_mm_per_year(series, start=date.min, end=date.max):
    days = sorted(d for d in series if start <= d <= end)
    years = [(d - days[0]).days / 365.25 for d in days]
    return np.polyfit(years, [series[d] for d in days], 1)[0] * 1000


def change_mm(series, start, end, half_window=15):
    def middle(day):
        window = range(-half_window, half_window + 1)
        return np.median([series[day + timedelta(k)] for k in window if day + timedelta(k) in series])
    return (middle(end) - middle(start)) * 1000


def vertical(ascending, descending):
    """Rough vertical motion from the two viewing directions."""
    return (ascending + descending) / (2 * COS_INCIDENCE)


def main():
    print("Vertical motion: GPS vs filtered satellite layer")
    print(f"{'site':6}{'GPS mm/yr':>11}{'sat mm/yr':>11}{'GPS WY2021':>12}{'sat WY2021':>12}")
    for site in ["CRCN", "LEMA", "P056", "MIDA"]:
        gps = gps_up(site)
        asc = portal_series(site.lower(), "asc")
        desc = portal_series(site.lower(), "desc")
        sat_rate = vertical(rate_mm_per_year(asc), rate_mm_per_year(desc))
        sat_wy = vertical(change_mm(asc, WY_START, WY_END), change_mm(desc, WY_START, WY_END))
        print(f"{site:6}{rate_mm_per_year(gps, START, END):11.1f}{sat_rate:11.1f}"
              f"{change_mm(gps, WY_START, WY_END):12.1f}{sat_wy:12.1f}")

    print("\nParkfield: rate of one side of the fault relative to the other (southwest minus northeast)")
    for direction in ["asc", "desc"]:
        northeast = portal_series("park_ne", direction)
        southwest = portal_series("park_sw", direction)
        difference = {d: southwest[d] - northeast[d] for d in northeast if d in southwest}
        print(f"  {direction:5}{rate_mm_per_year(difference):7.1f} mm/yr")


if __name__ == "__main__":
    main()
