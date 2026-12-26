# Data and methods

This page explains where each number comes from, for anyone who wants to check the work or repeat it.

## Sites

Each site has a short code that also appears in the data files. The last row holds two example points from the ASF documentation, which were kept for reference.

| Code | Latitude, longitude | Why |
| --- | --- | --- |
| CRCN | 36.113986, -119.568034 | Corcoran, fast sinking |
| LEMA | 36.292024, -119.782386 | Lemoore, fast sinking |
| P056 | 36.027437, -119.062870 | Valley edge |
| MIDA | 35.921912, -120.458829 | Coast Range, stable control |
| park_ne, park_sw | 36.2820, -120.8410 and 36.2450, -120.8720 | Either side of the fault at Parkfield |
| parkfield, cvex | 36.2635, -120.8569 and 37.0768, -120.5237 | Example points from the ASF documentation, kept for reference |

## Data files

All of the values used in the tests are saved in the `data` folder, and the table describes what each file holds.

| File | Contents |
| --- | --- |
| `portal_series.csv` | Filtered layer history at each point. Metres along the line of sight, from each series' first reference date |
| `gps_daily_up.csv` | Daily GPS height, 2016 onward, in meters |
| `gps_daily_enu_2020_2021.csv` | Daily GPS east, north and up, July 2020 to October 2021 |
| `single_pairs.csv` | Full product values for the two 2020 comparisons |
| `stack_asc_wy2021.csv` | Full product values for the one-year test, in mm. `ref` and `sec` are the two dates compared |

The GPS values come from the Nevada Geodetic Laboratory's [IGS20 daily series](https://geodesy.unr.edu), and the median was used for each day. The filtered layer came from the public time-series service that sits behind the ASF displacement portal.

## Filtered layer (script 01)

To get a yearly rate, a straight line was fitted to the GPS record from July 24, 2016 to March 28, 2026, and the same was done for each satellite series. The change during water year 2021 was measured separately, as the difference between 30-day medians around October 1, 2020 and September 30, 2021.

The satellite passes over heading north (called ascending) and heading south (called descending), so it sees the ground from opposite sides. Vertical motion was estimated by adding the two values and dividing by 2 cos 39 degrees. This first comparison was deliberately rough, and the later tests compared everything along the satellite's actual line of sight.

For Parkfield, the expected values assumed that the fault runs in a direction of about N43W and creeps at 21 to 28 mm a year.

## Single pairs (scripts 03 and 05)

A single pair compares the ground on two dates. The two files below were used.

| Pass | Frame | File used |
| --- | --- | --- |
| Ascending | F36542 | `OPERA_L3_DISP-S1_IW_F36542_VV_20200709T015833Z_20201007T015919Z_v1.0_20250413T110840Z` |
| Descending | F38502 | `OPERA_L3_DISP-S1_IW_F38502_VV_20200715T140005Z_20200913T140008Z_v1.0_20250621T042836Z` |

A positive value means the ground moved toward the satellite. Written as (east, north, up), the viewing direction is about (-0.65, -0.10, 0.75) on the ascending pass and (0.65, 0.03, 0.76) on the descending pass.

The satellite and GPS values did not agree closely, so several possible causes were checked. GPS showed only a few mm of sideways movement, which is too small to explain the gap. Each file also measures from its own zero point, located at 36.6186, -120.7698 for the ascending file and 36.3595, -118.2189 for the descending one, and GPS stations near those points moved only about 2 mm. The correction for the ionosphere (a layer of the upper atmosphere that bends radar signals) was 1 to 3 mm.

Quality flags were good at every site that had a value, although P056 had no usable pixel on the ascending pass. The errors had the same sign across sites in one viewing direction and the opposite sign in the other. This pattern points to an error spread across the whole image, which could come from the atmosphere or the orbit.

## One-year test (scripts 02 and 06)

This test uses ascending frame F36542 from October 7, 2020 to October 8, 2021. The year is split into four parts of about 90 days, and all of the pairs within a part share a start date. For each part, a least-squares line through zero is fitted to the motion against the number of days, and the line is read at the end of the part. Adding the four results gives the total for the year.

The data file covers 34 satellite files. Two of them fall outside the four parts, which leaves 32 pairs. One row appears twice, and the script only counts it once. The value for each site is the median of the 5 by 5 pixels around it.

## GPS check (script 03)

The report gives GPS totals of -190.4 mm at Corcoran, -149.7 mm at Lemoore and +15.4 mm at the Coast Range site. Those figures used a separate viewing direction for each site, and the script that produced them was not saved. Script 03 uses one direction for all of the sites, and it gives -189.9, -146.5 and +16.8 mm. The GPS line on the Corcoran chart comes from script 03.
