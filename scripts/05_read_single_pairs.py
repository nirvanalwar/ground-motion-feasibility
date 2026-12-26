"""Reads site values from two downloaded satellite files (test 3).

Download the two files listed in docs/methods.md from ASF (free NASA Earthdata login),
then set GRANULE_ASC and GRANULE_DESC to their paths.

Run: python scripts/05_read_single_pairs.py
"""
import os

from granules import site_values

for label, variable in [("ascending", "GRANULE_ASC"), ("descending", "GRANULE_DESC")]:
    path = os.environ[variable]
    for layer in ["displacement", "short_wavelength_displacement"]:
        print(label, layer, site_values(path, layer))
