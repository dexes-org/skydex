# Notes to the eight candidates

## Files
- `candidates.csv`: orbit, size (95 % range), second-eclipse depth in TESS, pair-test margins, main weak point and open list checks of each star.
- `TIC_*.csv`: every point used within 5 hours of a predicted mid-transit. Sets: T46 = TESS sector 46, g/r/i = ZTF DR23, g_new/r_new = ZTF exposures after DR23, Gaia = Gaia DR4 G. Starspot waves are removed from the ZTF and TESS points.
- `recompute.py`: transit depths, odd against even transits, pair test and the chart. `fast.py` and `bls.py`: the period search.

## Search
2,231,196 stars, about three quarters of the planned list. Limits: G 13.5 to 17.5, red dwarf colours. 10,288 alarms, 1,557 of them with a matching TESS signal; most of those are pairs of stars. Of 1,370 giant planets planted in real light curves, 571 (42 %) came back; weighted by the chance that an orbit is tilted towards us this is 4 to 5 % of all such planets.
Undecided alarms (no usable TESS result) are not in this list: about 1,000.

## Pair test
Two stars eclipsing at twice the period, with equal or unequal dips, must fit worse than a planet by 6 or more in chi-square. As a control we hid pairs of equal stars in each star's own TESS light, 24 per star. For seven of the eight stars 6 of 168 passed the limit (not counted for TIC 435879532). None came close to the real signal except for TIC 462701173 (13.8 against 15.1) and TIC 212895524 (10.4 against 13.1).
The sizes come from a fuller fit than the best-fit values printed by `recompute.py`. The size of TIC 332688495 allows for the light of an unseen companion, and that of TIC 298905989 for its resolved companion.

## TIC 411234288, mass limit
One DESI DR1 speed (19.1 km/s, 1 km/s allowed for offsets, orbital phase 0.30) against the Gaia DR4 mean speed (19.5 +- 4.0 km/s). Gaia lists that mean only in its table of all sources, because its quality filter does not cover stars this cool. For a circular orbit this gives under 33 Jupiter masses (95 %), 61 at 3 sigma. An older LAMOST speed is 1.7 sigma lower than expected. In the chart the TESS points lie slightly below the model: TESS shows a dip of 6.6 +- 0.2 %, Gaia 5.7 +- 0.4 % and ZTF 5.2 +- 0.5 %, and the light of two brighter neighbours in the TESS pixels is not known exactly.

## TIC 435879532, size
1.29 (1.15 to 1.44) for a single star with little dust. The star lies behind the Taurus clouds; with all of that dust in front of it 1.31 (68 % range 1.22 to 1.42), with a hidden star adding 30 to 50 % of the light 1.44 (1.26 to 1.67, 68 %).

LAMOST spectra of October 2015 classify the star as K7 or M0, which fits a slightly larger star reddened by dust.

## Rules changed after seeing data
The pair test was added during the first quarter and extended to unequal dips after the second; the extension only removed objects. Distances were switched to Gaia DR4 when sizes were judged. The transit duration limit and the radii of stars without 2MASS K were corrected early in the search.
