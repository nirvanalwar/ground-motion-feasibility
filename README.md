# Can a free NASA dataset track sinking land in California?

This repository holds the data and code from an AI-assisted test of free satellite radar data from NASA. The goal was to find out whether that data can keep track of land that is sinking. It does pick up the sinking, although it is not yet precise enough for anyone to rely on it at a single spot.

![Satellite and GPS motion at Corcoran over one year](figures/corcoran_year.png)

*This chart follows Corcoran, one of the fastest-sinking sites, from October 2020 to October 2021. Both lines move downward over the year, and the satellite finishes about 35 mm short of the GPS station.*

The [report](docs/report.md) covers each test in order, and the [data and methods page](docs/methods.md) covers the details behind them.

## Where the data comes from

The satellite measurements come from a NASA dataset called OPERA DISP-S1, which records how far the ground has moved toward or away from the satellite. A filtered version can be browsed online by anyone, while the full version requires a free NASA login. To check the satellite numbers, they were compared with GPS stations processed by the Nevada Geodetic Laboratory.

Most of the test sites are in California's Central Valley, where heavy groundwater pumping causes the land to sink. A site in the Coast Range that barely moves was used as a control, and two points on opposite sides of the San Andreas fault were compared at Parkfield. The filtered version was checked from July 2016 to March 2026, and the main test of the full version ran from October 2020 to October 2021.

## What the test found

The table shows how far each site moved during that one year, as seen from the satellite. A negative number means the ground moved away from the satellite, usually because it sank.

| Site | Satellite | GPS | Difference |
| --- | ---: | ---: | ---: |
| Corcoran (fast sinking) | -154.6 mm | -190.4 mm | 35.8 mm |
| Lemoore (fast sinking) | -94.7 mm | -149.7 mm | 55.0 mm |
| Coast Range (stable control) | -26.8 mm | +15.4 mm | -42.2 mm |

The filtered version missed most of the sinking, showing about 3.5 mm a year over ten years at Corcoran while the GPS station showed about 161 mm. The full version did pick up the sinking, but a single comparison over two to three months could still be off by 12 to 48 mm.

At Parkfield the two sides of the fault moved in opposite directions, which is what slow movement along a fault should look like, although the exact rate was not confirmed.

## How much to trust it

This is a small test that covers a few sites, one year for the main result and one viewing direction. Even the stable control site was off by about 40 mm after a full year, which means the number for any single location should be treated with caution. The work has not been peer reviewed.

## Running the code

The main numbers can be checked using only the files in this repository, without an account or a download.

```bash
pip install -r requirements.txt
python scripts/01_filtered_layer.py   # filtered layer and Parkfield
python scripts/02_stack_totals.py     # one-year satellite totals
python scripts/03_gps_check.py        # GPS as seen by the satellite
python scripts/04_make_figures.py     # figures
```

Scripts `05` and `06` start from the original satellite files. Those files are large and need a free [NASA Earthdata](https://urs.earthdata.nasa.gov) login.

## What is in the folders

| Folder | Contents |
| --- | --- |
| `data/` | The satellite and GPS values used in the tests, described on the [data and methods page](docs/methods.md#data-files) |
| `scripts/` | The analysis code, numbered in the order it runs |
| `figures/` | The charts drawn by `scripts/04_make_figures.py` |
| `docs/` | The report and the data and methods page |

## Data credits

- NASA/JPL OPERA DISP-S1 surface displacement product, distributed by the [Alaska Satellite Facility](https://docs.asf.alaska.edu/datasets/disp_faq/).
- GPS time series from the [Nevada Geodetic Laboratory](https://geodesy.unr.edu). Blewitt, G., Hammond, W. C., and Kreemer, C. (2018). Harnessing the GPS data explosion for interdisciplinary science. *Eos*, 99.

## License

The code and write-up are released under the [MIT License](LICENSE). The satellite and GPS data come from the sources listed above and keep their own terms.
