"""Read displacement at each site from an OPERA DISP-S1 NetCDF file."""
import h5py
import numpy as np
from pyproj import Transformer

from common import SITES


def site_values(path, layer="displacement"):
    """Median of the 5 x 5 pixels around each site, in mm (None if no usable pixel)."""
    with h5py.File(path, "r") as f:
        wkt = str(f["spatial_ref"].attrs.get("crs_wkt", ""))
        zone = 11 if "zone 11" in wkt else 10
        to_utm = Transformer.from_crs(4326, 32600 + zone, always_xy=True)
        x, y, data = f["x"][:], f["y"][:], f[layer]
        values = {}
        for site, (lon, lat) in SITES.items():
            east, north = to_utm.transform(lon, lat)
            ix = int(np.argmin(np.abs(x - east)))
            iy = int(np.argmin(np.abs(y - north)))
            window = data[iy - 2:iy + 3, ix - 2:ix + 3]
            values[site] = None if np.isnan(window).all() else float(np.nanmedian(window) * 1000)
    return values
