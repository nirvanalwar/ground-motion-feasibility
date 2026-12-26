"""Paths and data loaders shared by the scripts."""
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Site coordinates as (longitude, latitude)
SITES = {
    "CRCN": (-119.568034, 36.113986),  # Corcoran, fast sinking
    "LEMA": (-119.782386, 36.292024),  # Lemoore, fast sinking
    "P056": (-119.062870, 36.027437),  # valley edge
    "MIDA": (-120.458829, 35.921912),  # Coast Range, stable control
}


def read_csv(name):
    with open(DATA / name, newline="") as fh:
        return list(csv.DictReader(fh))


def portal_series(point, direction):
    """Filtered satellite history for one point, as a dictionary of date to meters."""
    return {date.fromisoformat(r["date"]): float(r["displacement_m"])
            for r in read_csv("portal_series.csv")
            if r["point"] == point and r["direction"] == direction}


def gps_up(station):
    """Daily GPS height for one station, as a dictionary of date to meters."""
    return {date.fromisoformat(r["date"]): float(r["up_m"])
            for r in read_csv("gps_daily_up.csv") if r["station"] == station}
