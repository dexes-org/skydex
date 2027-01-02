# Testing a possible identification of 2002 GJ166 with 2025 MG442

Run all commands from this directory in a working copy. The subject is one possible orbit for two known designations. Neither an official identification nor an estimate of physical size is offered. The public 1 January 2027 MPC Distant file still lists separate 29-day arcs. Four April–May 2002 positions and twelve June–July 2025 positions are the catalog inputs.

## Offline check

```sh
python3 verify.py
python3 blink.py
```

The first command needs only Python 3.11 or later. It checks the frozen inputs, parses all 16 MPC records, checks the Rubin time conversion, recomputes the nightly eastward rates, control ranks, residual RMS and numbers of bounded resonant angles from the tables. The second uses NumPy, pandas, SciPy, Matplotlib, Astropy and Pillow to draw blink.webp. These checks start with derived numbers. For a pixel reduction and orbit refit, see below.

In each panel the sky coordinates are fixed. The movie alternates the earliest and latest usable exposure within that night. April 24, 25 and 26 span 18.16, 18.12 and 13.91 minutes. June 16 spans 80.64 minutes. The fields are 9″ wide for the three 2014 nights and 16″ wide for June 2023. North is up and east is left. Gold ticks follow measured centroids. The display uses a 0.17″ Gaussian smoothing scale and a shared sky-noise stretch. No source is added, and there is no reference subtraction in the display. The eight field tables are 144 by 144 grids of the smoothed detector data. The tabulated measurements use separate fits.

## Data and earlier work

- [Minor Planet Center](https://data.minorplanetcenter.net/api/get-obs). The public optical records in duo/observations.txt were retrieved 2 January 2027 by requesting each designation separately with output_format OBS80. Observatory codes 807, 568 and X05 denote Cerro Tololo, Maunakea and Rubin. Each input UTC MJD, direction, observer vector and TDB epoch is in duo/GJ/obs.csv. Observatory coordinates and the adopted gravitational parameters are supplied. The known designations remain credited to the original observers.
- [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/). The 2014 VR exposures are from Lori Allen's DECam NEO Survey, 2013B-0536, field Q35F3, detector 22. The 2023 r-band pair is from David Schlegel's DECam Legacy Survey, 2014B-0404. Both used the Dark Energy Camera on the Víctor M. Blanco 4 m telescope at Cerro Tololo, NSF NOIRLab. The exact instcal file paths, release dates, individual detector extensions, pointing predictions and observing programs are in duo/full28.csv. duo/chips/receipts.txt gives each downloaded extension URL, size, UTC and SHA-256. The archive filename time is not the exposure midpoint. We use MJD-OBS plus half EXPTIME and require agreement with the archived center time within 0.05 s.
- [ESA Gaia Archive](https://gea.esac.esa.int/archive/), Gaia DR3, ESA and the Gaia Data Processing and Analysis Consortium. See [Gaia DR3](https://doi.org/10.1051/0004-6361/202243940). The ESA TAP requests, including the field cones, are in duo/gaia_queries.txt. The reference lists include proper motions and parallaxes. Their second and third lines are metadata. gaia_query.py can regenerate missing field tables.
- [ALeRCE](https://alerce.online/) public Rubin alert, measurement and object 170503521425686651. The broker row is in duo/rubin.csv. To look it up use the public [TAP service](https://tap.alerce.online/tap/sync) with the ADQL below. The public detection was found in an earlier ephemeris-cone search. MJD 61198.23862181232 TAI is converted to UTC using a 37 s offset. This is a single provisional association.
- The [Huang Rubin DP2 catalog](https://skydex.org/huang-rubin-dp2-distant-body-candidates) includes 2025 MG442. [Colegrove](https://skydex.org/one-orbit-for-two-names-beyond-neptune) examines other two-name linkages. [Cerati's DECam precoveries](https://arxiv.org/abs/2611.38833) include a different target, 2026 EE146, in a shared April 24 exposure. Neither the presence of a known designation nor an overlapping exposure by itself establishes the proposed link. Our fit uses only public data. Priority is uncertain.

```sql
SELECT a.oid, a.ndiasources, b.measurement_id, b.ra, b.dec, b.band, b.mjd
FROM alerce_tap.lsst_dia_object AS a
JOIN alerce_tap.detection AS b ON a.oid=b.oid
WHERE b.sid=1 AND a.oid=170503521425686651
```

## Selection and falsification

We screened possible pairings of short MPC arcs and subsequently looked for other epochs. The two MPC sets alone gave a trial orbit. Two June 2023 detections on a single night and a June 2026 alert constrained where to look in 2014. They entered the 19-position search solution. The field was selected with knowledge of the footprint. The 2014 pixels were unseen when the search positions were fixed. The April plan, its two input tables and their local hashes are included in duo. This is a record of our analysis order, not an externally registered experiment.

All 20 predicted footprint hits were requested. Three files were unavailable after retries, the first and fourth exposures on April 23 and the fifth on April 26. An initial reduction ran on 13 files as downloads arrived. Use score17.csv for the final results. The image centers were registered to Gaia DR3 after propagating proper motion and parallax. A fifth of reference stars were withheld for the calibration test. Their median radial residuals by frame were 0.011″ to 0.024″. A multi-image matched filter fits a moving empirical point spread function after projecting out a constant sky separately for each Fourier mode. The injection is a check of the response, not an estimate of detection completeness.

April 23 is badly blended. Its point-source fit on the original pixels and its difference-image centroid disagree by over 4″ at the median. Those three exposures enter the four-night diagnostics and background templates only. For April 24–26 the same check gives 0.047″ median and 0.358″ maximum disagreement on 14 frames. exposure.csv and night.csv give individual and joint fits. The nominal per-frame peaks are 6.2–11.6 noise units. The orbit uses one position per clean night at the mean time. These positions are fitted offsets applied to the mean predicted direction, so they depend on the assumed intra-night track. Independent fits to individual frames are included. The observed east rates are −3.97, −4.10 and −4.29 arcsec per hour, with the orbit predicting −3.91, −3.92 and −3.95. The northward rates are noisier. The intranight.csv test uses only one night's images at a time and favors forward motion over reversal on all three clean nights. Reference subtraction, a second centroid algorithm and a motion reversal all reuse the same pixels.

One of 1,536 translated tracks exceeded the fixed-position sum on all four nights and one on the three clean nights. Allowing the same displacement search inside the 3.5-sigma ellipse gave five and ten stronger tracks, respectively. The latter ranks miss our preset criterion of at most one stronger control per thousand. Some high sums come almost entirely from one bright residual. After inspection we also ranked the minimum of the three nightly scores at each common offset. No control reached the candidate's minimum. This exploratory statistic does not supersede the original test. The offsets share pixels. Neither ranks nor formal filter scores are discovery probabilities. For reproducibility, controls.csv lists the fixed scores, best sums, minimum scores and per-night values at the sum peak. ranked.csv gives the three-night results sorted by peak.

The auxiliary 2015 dates were previously inspected. The June 12 g/r/z reduction used ten frames and two background images. Seven of 1,536 translated positions exceeded its fixed score of 11.03. With no external template three exceeded its score of 6.96. One additional r template failed reference registration. The May 25 sequences were too shallow to discriminate. None of those measurements enters the orbit.

## Orbit and dynamics

The numerical refit needs a C++17 compiler and the public [JPL DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in this directory. The SHA-256 is c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Python dependencies are listed in requirements.txt.

```sh
g++ -O3 -std=c++17 -fPIC -shared engine.cpp -o engine.so
python3 fit.py
python3 viewer.py
python3 resonance.py short28
```

fit.py uses a published initial guess, the measured directions and a DE440s Sun and planets model. A massless particle is evolved with a two-day RK4 step, iterated light time and topocentric observer positions. The fitted state is barycentric equatorial, au and au/day, at MJD 60900 TDB. The least squares metric includes per-exposure noise and a shared nightly error, see solve.errmodel. The baseline April nightly positions get 0.10″ independent and 0.06″ nightly terms plus a 0.04″ term shared across the run. These weights are assumptions. The all_exposures case uses the 14 centroids with correlated errors. Other rows change the weights, include the blend or drop observations. For the 22-position fit the angular RMS is 0.174″ and the largest residual is 0.510″. The simple arc through the last candidate spans 24.16 Julian years. The heliocentric viewer has a = 39.43 au. The quoted barycentric elements use the total system mass.

The 2014+MPC row excludes the 2023 pair and 2026 alert from the fit. Its prediction errors of 0.193″ and 0.239″ compare with 4.847″ and 2.626″ from the MPC sets alone. This is a consistency check because the later measurements helped locate the April source. Dropping 2002 gives a 1.72″ miss on those positions with a formal major-axis prediction uncertainty of about 3.21″. Using only 2014 and 2025 instead yields a 52″ miss with a 211″ uncertainty. This is one reason to seek independent recovery. The two-frame June 2023 measurement shifts by less than 0.002″ when refitted from the MPC plus 2014 prediction.

The dynamical inputs in duo/dynamics are barycentric equatorial states at MJD 61200 TDB. The REBOUND 4.5 WHFast integrations use the four giant planets and a central mass including the inner planets. The principal argument is 3λ − 2λ_N − ϖ. The test requires a finite trajectory and a cumulative unwrapped range below 360°. This is a conditional numerical classification. The revised sample consists of 13 fits and 10 covariance draws split between the standard and loose fits. Run resonance.py with post28 for those 23 solutions. The earlier ensemble uses 13 weight and deletion choices and 32 covariance draws, plus controls including Pluto and an artificial 1 au outward shift. Use front28 or back28 for about 10 Myr at +0.4 or −0.25 years per step. The long28 run spans 100 Myr at 0.4 years per step for only three pre-April solutions. Stated ages reflect rounded integration intervals. Every job starts from tabulated states and writes to a new work/integration subdirectory. The long jobs take time. Minimum distances are sampled values only.

## Full image replay

```sh
python3 retrieve.py
python3 imcal.py
python3 april.py
python3 details.py
python3 native.py
python3 repeat.py
python3 check2023.py
python3 fit.py --reduced
python3 blink.py --extract
python3 may.py
python3 june.py
```

retrieve.py requests only the 40 single-detector products in the receipts, about 200 MB. It skips verified files, spaces requests and stops on errors or changed bytes. Respect archive outages and rate limits. The expected failed r-template registration on 22 May 2014 is recorded as a warning and is unrelated to the April science images. Outputs go to work except for regenerated display fields. The reference run uses a single BLAS thread. Compare work/results with duo/apr28. The intermediate grids and re-downloadable calibrated FITS files are intentionally excluded.

## Alternative identifications

The dated [MPC Distant file](https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt) contained 10,687 orbits. known.py checks the 1 January file hash, then propagates 10,309 nominal solutions with aphelion at least 12 au. No alternative was within 1,380″ in April 2014 to the quoted precision. See known.csv. Short-arc uncertainties can be much larger. The isolated-tracklet replay needs the 27 December [MPC isolated tracklet file](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) as sweep/itf.gz, SHA-256 59a594625b7d99d0c06bea74bc04c1d1d63b536bef3cec1fa90402edf03e1692. Both catalog URLs change. No promise of identical results with later snapshots is made.

```sh
python3 known.py
g++ -O3 -std=c++17 line.cpp -lz -o line
python3 isolated.py
```

Of 8,777,404 parseable positions in range in that file, 617 passed a very broad screen. The closest was about 68″ from the geocentric track. rawitf.csv contains these candidates. The calculation interpolates on integer days and neglects topocentric parallax in the coarse screen. It is neither exhaustive linkage nor proof that an observation was never reported.
