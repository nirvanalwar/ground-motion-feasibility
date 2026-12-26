# Can a free NASA dataset track sinking land in California?

These tests were run on November 8, 2026.

## The question

Radar satellites pass over the same places again and again, and comparing those passes shows how far the ground has moved toward or away from the satellite. The technique is called InSAR. NASA publishes its California results as a free dataset called OPERA DISP-S1. Anyone can view a filtered version online without an account, while the full version needs a free NASA login and some large downloads.

The goal was to see whether this free data is good enough for real use. Both versions were therefore compared with GPS stations on the ground, which served as the reference.

## 1. The filtered version missed the sinking

Corcoran, in the San Joaquin Valley, sank quickly during the study period. Its GPS station dropped about 1.5 meters between 2016 and 2026, including 28 cm between October 2020 and September 2021. For that same year, the state reported up to 1.1 feet (34 cm) of sinking [in the San Joaquin Valley](https://water.ca.gov/News/News-Releases/2022/Feb-22/New-Data-Shows-Subsidence-Continued-in-Water-Year-2021-Pace-Slower-than-Previous-Droughts).

The filtered version showed only about 3.5 mm a year over ten years at the same spot. That is consistent with how it is made, because it [removes patterns wider than about 30 km](https://docs.asf.alaska.edu/datasets/disp_faq/) and the sinking area here is large. The filter was not tested on its own, so there may be other causes as well.

![Filtered layer compared with GPS](../figures/filtered_layer.png)

*One year only (water year 2021).*

## 2. Fault movement near Parkfield showed up

At Parkfield, the two sides of the San Andreas fault slide slowly past each other. The test compared one point on each side, about 4 km apart. Measured southwest against northeast, the difference was +15.6 mm a year from one viewing direction and -8.1 mm a year from the other.

A change of sign like this is what sideways movement should produce. A rough estimate from published creep rates predicted +5 to +10 mm and -8.5 to -16.4 mm a year, which puts one result above its range and the other just below it. No independent measurement exists for these two exact points.

## 3. Single comparisons were noisy

The full version did contain the large sinking pattern that the filtered version removes. However, a single comparison between two dates 60 to 90 days apart still differed from GPS by 12 to 48 mm. The atmosphere and small errors in the satellite's orbit are the likely causes, but this test could not separate one from the other.

## 4. A full year showed the pattern, with errors

The year total adds up 32 comparisons, grouped into four parts of about 90 days each.

![Satellite and GPS motion at Corcoran](../figures/corcoran_year.png)

![One-year totals at three sites](../figures/year_totals.png)

| | Corcoran | Lemoore | Coast Range control |
| --- | ---: | ---: | ---: |
| Satellite | -154.6 mm | -94.7 mm | -26.8 mm |
| GPS, same dates | -190.4 mm | -149.7 mm | +15.4 mm |
| Difference | 35.8 mm | 55.0 mm | -42.2 mm |

At the two sinking sites, the satellite missed roughly a fifth to a third of the movement that GPS recorded. The control site hardly moved according to GPS, yet the satellite was still off by about 40 mm there. The weakest stretch was January to April 2021, when the two sinking sites were off by about 44 and 55 mm.

## What this means

The free data showed where a large area was sinking. In this test it was too rough to give a dependable rate for any single location, and it did not show whether adding more dates would reduce the error.

## Limits

- The main test covered one region, one year and one viewing direction.
- Each 90-day part was measured against its own reference point, and those points are not the same.
- A straight line was fitted to each part, which does not follow the seasonal rise and fall of the ground.
- The script that produced the GPS values in the table was not saved, and the version included here agrees to within about 3.3 mm.
- The satellite totals can be recalculated from the saved values, but they have not been rebuilt from NASA's original files in a fresh run.

## References

- [OPERA DISP-S1 questions and answers](https://docs.asf.alaska.edu/datasets/disp_faq/), Alaska Satellite Facility.
- [OPERA DISP-S1 product description](https://www.earthdata.nasa.gov/data/catalog/asf-opera-l3-disp-s1-v1-1), NASA Earthdata.
- California Department of Water Resources (2022). Subsidence in water year 2021, linked above.
- Titus, S. J., and others (2006). Thirty-five-year creep rates for the creeping segment of the San Andreas fault. *Bulletin of the Seismological Society of America*. [doi:10.1785/0120050811](https://doi.org/10.1785/0120050811)
- Blewitt, G., Hammond, W. C., and Kreemer, C. (2018). Harnessing the GPS data explosion for interdisciplinary science. *Eos*, 99.
