"""Full rerun of test 4, which downloads each satellite file, reads the site values and deletes the file.

About 15 GB of downloads. Needs a free NASA Earthdata token saved in a text file.
Set EDL_TOKEN_FILE to its path. Results go to data/stack_rerun.csv, which can be
compared with data/stack_asc_wy2021.csv. Never commit the token.

Run: EDL_TOKEN_FILE=path/to/token python scripts/06_download_stack.py
"""
import csv
import os
import subprocess
import tempfile

import h5py

from common import DATA, read_csv
from granules import site_values

OUTPUT = DATA / "stack_rerun.csv"
FIELDS = ["granule", "ref", "sec", "ref_lat", "ref_lon", "CRCN", "LEMA", "MIDA", "P056"]


def redirect_target(url, token):
    headers = subprocess.run(["curl", "-s", "-D", "-", "-o", os.devnull, "-H", f"Authorization: Bearer {token}", url],
                             capture_output=True, text=True, check=True).stdout
    return next(line.split()[1] for line in headers.splitlines() if line.lower().startswith("location:"))


def fetch(granule, token, destination):
    url = f"https://datapool.asf.alaska.edu/DISP/OPERA-S1/{granule}.nc"
    signed = redirect_target(redirect_target(url, token), token)
    subprocess.run(["curl", "-s", "-f", "-o", destination, signed], check=True)


def main():
    with open(os.environ["EDL_TOKEN_FILE"]) as fh:
        token = fh.read().strip()
    granules = list(dict.fromkeys(r["granule"] for r in read_csv("stack_asc_wy2021.csv")))
    done = {r["granule"] for r in read_csv("stack_rerun.csv")} if OUTPUT.exists() else set()
    new_file = not OUTPUT.exists()
    with open(OUTPUT, "a", newline="") as out, tempfile.TemporaryDirectory() as tmp:
        writer = csv.DictWriter(out, FIELDS, lineterminator="\n")
        if new_file:
            writer.writeheader()
        path = os.path.join(tmp, "granule.nc")
        for number, granule in enumerate(g for g in granules if g not in done):
            fetch(granule, token, path)
            with h5py.File(path, "r") as f:
                ref = f["identification/reference_datetime"][()].decode()[:10]
                sec = f["identification/secondary_datetime"][()].decode()[:10]
                point = f["corrections/reference_point"].attrs
                row = {"granule": granule, "ref": ref, "sec": sec,
                       "ref_lat": float(point["latitudes"][0]), "ref_lon": float(point["longitudes"][0])}
            row.update(site_values(path))
            writer.writerow(row)
            out.flush()
            os.remove(path)
            print(number + 1, "done", sec, flush=True)


if __name__ == "__main__":
    main()
