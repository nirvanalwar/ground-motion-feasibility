"""Redraw the three figures from the files in data/.

Run: python scripts/04_make_figures.py
"""
import importlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from common import ROOT, gps_up, portal_series

filtered = importlib.import_module("01_filtered_layer")
stack = importlib.import_module("02_stack_totals")
gps_check = importlib.import_module("03_gps_check")
GPS, SAT = "#333333", "#d9772b"


def save(name, title):
    plt.title(title, fontsize=11)
    plt.ylabel("mm (negative = down or away)")
    plt.axhline(0, color="black", linewidth=0.6)
    plt.legend(frameon=False)
    plt.tight_layout()
    plt.savefig(ROOT / "figures" / name, dpi=160)
    plt.close()


def bars(labels, gps, sat, name, title):
    x = np.arange(len(labels))
    plt.figure(figsize=(7, 4))
    plt.bar(x - 0.2, gps, 0.4, label="GPS", color=GPS)
    plt.bar(x + 0.2, sat, 0.4, label="Satellite", color=SAT)
    plt.xticks(x, labels)
    save(name, title)


sites = ["CRCN", "LEMA", "P056", "MIDA"]
gps_wy, sat_wy = [], []
for s in sites:
    gps_wy.append(filtered.change_mm(gps_up(s), filtered.WY_START, filtered.WY_END))
    sat_wy.append(filtered.vertical(*[
        filtered.change_mm(portal_series(s.lower(), d), filtered.WY_START, filtered.WY_END)
        for d in ["asc", "desc"]]))
bars(["Corcoran", "Lemoore", "Valley edge", "Control"], gps_wy, sat_wy,
     "filtered_layer.png", "Filtered layer, water year 2021 (vertical)")

recorded_gps = {"CRCN": -190.4, "LEMA": -149.7, "MIDA": 15.4}
bars(["Corcoran", "Lemoore", "Control"], list(recorded_gps.values()),
     [sum(stack.segment_totals(s)) for s in recorded_gps],
     "year_totals.png", "Unfiltered product, one-year totals (line of sight)")

days = gps_check.load()["CRCN"]
plt.figure(figsize=(7, 4))
x = range(len(gps_check.BOUNDARIES))
plt.plot(x, [gps_check.motion_mm(days, gps_check.BOUNDARIES[0], b, "ascending") for b in gps_check.BOUNDARIES],
         "o-", label="GPS (approximate check)", color=GPS)
plt.plot(x, np.concatenate([[0], np.cumsum(stack.segment_totals("CRCN"))]), "o-", label="Satellite", color=SAT)
plt.xticks(x, ["Oct 2020", "Jan 2021", "Apr 2021", "Jul 2021", "Oct 2021"])
save("corcoran_year.png", "Corcoran through water year 2021 (line of sight)")
