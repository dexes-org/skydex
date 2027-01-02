---
id: three-ultracompact-binaries-harvard-outbursts
name: "Old outbursts of three very close binary stars on Harvard plates: V1679 Her (1935 and probably 1985), SDSS J1525+3600 (1940) and TCP J0722+6220 (1947)"
short_description: "Three faint pairs of stars that orbit in about an hour or less flared in 1935, 1940 and 1947, and probably in 1985"
claim: "Harvard plates show three known very close binary stars, each normally of about magnitude 20, in outburst long ago: in 1935, 1940 and 1947, and probably in 1985. These are decades before the earliest outbursts we found reported. V1679 Her was bright from 24 May to 8 June 1935, fading from about 12.9 to 14.4 on ten plates. It was probably bright again on 16-22 March 1985, at about 13.6 to 14.3, on three plates that show it weakly. SDSS J152509.57+360054.5 was bright on 10-11 May 1940, on seven plates, at about 13.3 on five of them. TCP J07222683+6220548 was at about 13.4 to 13.5 on 21-23 October 1947, on two plates. We found no earlier report of these four outbursts in the sources listed."
claim_type: precovery
kind: variable-star
batch_count: 3
uat:
  - AM Canum Venaticorum stars
  - Cataclysmic variable stars
  - Photographic photometry
moving: false
discoverer: "Nathan Miller (@studio-n8), with an AI agent (Claude)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/a-v1679-1935-05-16.webp
      label: "V1679 Her, 1935-05-16, not seen, plate rh06581"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/b-v1679-1935-05-27.webp
      label: "V1679 Her, 1935-05-27, magnitude 13.2, plate rh06600"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/c-v1679-1935-06-26.webp
      label: "V1679 Her, 1935-06-26, not seen, plate rh06635"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/j-v1679-1985-03-16.webp
      label: "V1679 Her, 1985-03-16, magnitude 13.9 (weak, probable), plate dnb04624"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/d-j1525-1940-04-15.webp
      label: "SDSS J1525+3600, 1940-04-15, not seen, plate rh09672"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/e-j1525-1940-05-11.webp
      label: "SDSS J1525+3600, 1940-05-11, magnitude 13.3, plate rh09702"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/f-j1525-1940-06-21.webp
      label: "SDSS J1525+3600, 1940-06-21, not seen, plate ir03940"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/g-j0722-1947-10-15.webp
      label: "TCP J0722+6220, 1947-10-15, not seen, plate ac40461"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/h-j0722-1947-10-21.webp
      label: "TCP J0722+6220, 1947-10-21, magnitude 13.5, plate ac40478"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/k-j0722-1947-10-23.webp
      label: "TCP J0722+6220, 1947-10-23, magnitude 13.4, plate ac40486"
    - src: findings/assets/three-ultracompact-binaries-harvard-outbursts/i-j0722-1947-11-14.webp
      label: "TCP J0722+6220, 1947-11-14, not seen, plate rh14404"
  fov_arcsec: 420
  survey: auto
coords:
  ra_deg: 265.139384
  dec_deg: 41.798923
  epoch_mjd: null
identifiers:
  - "V1679 Her"
  - "CSS130418:174033+414756"
  - "Gaia DR3 1345790275209471488"
  - "SDSS J152509.57+360054.5"
  - "Gaia DR3 1375131155313563136"
  - "TCP J07222683+6220548"
  - "Gaia DR3 1087501559186713472"
summary_rows:
  - label: "V1679 Her, 1935"
    value: "12.9 on 24 May, fading to 14.4 on 8 June"
    dim: "ten plates; not seen on 16 May (depth 14.3), 22 May (14.1) or 24 June (15.0)"
  - label: "V1679 Her, 1985 (probable)"
    value: "13.9 and 13.6 on 16 March, 14.3 on 22 March"
    dim: "three plates, all weak and near their limits; a mark just under our limit on 25 March; not seen on 21 February (depth 14.0) or 17 April (14.3)"
  - label: "SDSS J1525+3600, 1940"
    value: "about 13.3 on 10 and 11 May"
    dim: "seven plates, two of which give 13.9; not seen on 15 April (depth 14.7), 14 May (14.3) or 21 June (14.9)"
  - label: "TCP J0722+6220, 1947"
    value: "13.5 on 21 October, 13.4 on 23 October"
    dim: "two plates; not seen on 15 October (depth 14.6) or 14 November (16.0)"
  - label: "places (RA, Dec)"
    value: "265.13938 +41.79892; 231.28989 +36.01512; 110.61266 +62.34911"
    dim: "Gaia DR3, in the order V1679 Her, SDSS J1525+3600, TCP J0722+6220"
  - label: "Gaia brightness"
    value: "G = 19.6, 19.8 and 20.0"
    dim: "Gaia DR3, same order"
reproduce:
  command: "python3 findings/code/three-ultracompact-binaries-harvard-outbursts/measure.py"
  files:
    - path: findings/code/three-ultracompact-binaries-harvard-outbursts/plates.csv
      label: "87 plates: every usable one within 9 days of the first bright plate of each outburst, those reaching magnitude 13.9 within 60 days, and four judged by eye"
    - path: findings/code/three-ultracompact-binaries-harvard-outbursts/measure.py
      label: "Fetches each of those plate images from the public DASCH service and measures the star again. It does not repeat the search"
    - path: findings/code/three-ultracompact-binaries-harvard-outbursts/stars.csv
      label: "Blue magnitudes of the surrounding APASS stars, used as the scale"
    - path: findings/code/three-ultracompact-binaries-harvard-outbursts/search.csv
      label: "The reading at each star's place on all 2,442 usable plates"
    - path: findings/code/three-ultracompact-binaries-harvard-outbursts/controls.csv
      label: "The 120 empty test places, with every reading that passed there"
  data_inputs: "DASCH Data Release 7 plate images (Harvard plates); APASS DR9 (VizieR II/336); Gaia DR3; SkyBoT (IMCCE) asteroid positions"
credit:
  observed_by: "Harvard College Observatory (plates), digitized by DASCH"
  measured_by: "An AI agent (Claude), from the DASCH plate images"
  found_by: "Nathan Miller, with an AI agent (Claude). All three stars were already known. The Catalina Real-time Transient Survey discovered V1679 Her, and Imada et al. (2018) studied its 2013 outburst. Chochol et al. (2015) measured its orbit. Kupfer et al. (2013) measured the orbit of SDSS J1525+3600. The New Milky Way survey found TCP J0722+6220 in outburst in January 2025, and Tarasenkov et al. (2025) studied it."
data:
  survey: DASCH
  release: "DASCH DR7; APASS DR9; Gaia DR3"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC, the AAVSO Photometric All-Sky Survey (APASS), the AAVSO Variable Star Index and IMCCE's SkyBoT service."
known_check:
  date: "2027-01-02"
  sources:
    - "AAVSO Variable Star Index, the pages of the three stars with their remarks and revision history, read on 2 January 2027"
    - "Imada et al. 2018 (arXiv 1805.09615) and Nesci et al. 2013 (IBVS 6059), V1679 Her"
    - "Kupfer et al. 2013 (arXiv 1303.5610) and Ramsay et al. 2018, SDSS J1525+3600"
    - "Tarasenkov et al. 2025 (arXiv 2505.20842), TCP J0722+6220"
    - "Green et al. 2025 (arXiv 2505.10535), A Catalogue of Ultracompact Mass-Transferring White Dwarf Binaries"
    - "Skydex, by name and position"
    - "four public GitHub lists of finds on Harvard plates (ShrishPremkrishna/harvard-plate-eruptions, kazumah1/historical-findings, Foundation-0/plate-novae and klucilla/old-light)"
    - "web search"
  result: "Three known stars. Outbursts found in these sources: May 2007, April 2013 and August 2014 for V1679 Her (Imada et al.), 2015 for SDSS J1525+3600 (the index) and January 2025 for TCP J0722+6220 (Tarasenkov et al.). The index gives a maximum of 13.4 for SDSS J1525+3600, from ASAS-SN data, so that figure does not come from the outburst of 1940. We found no report of the four outbursts on this page in them. The check was not complete: the VSNET mailing list and AAVSO's database of observations were not searched, and papers behind logins were not read."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/three-ultracompact-binaries-harvard-outbursts/plates.csv", "x": "days_from_first_bright_plate", "y": ["chart_magnitude"], "by": "chart_group"}
    mode: "scatter"
    x_label: "Days from the first bright plate of each outburst"
    y_label: "Photographic magnitude (APASS B scale, approximate)"
    invert_y: true
    series:
      - label: "Not seen, all four outbursts: approximate depth of the plate"
        style: points
        points:
          [[-46.95, 14.3], [-45.95, 14.3], [-30.04, 14.3], [-28.03, 14.3], [-24.94, 14.3], [-22.05, 14.6], [-19.04, 14.4], [-15, 15],
           [-12.97, 14.9], [-11.07, 14.4], [-8.01, 12.7], [-7.95, 12.6], [-7.93, 14.3], [-1.93, 14.1], [30.96, 15], [32.91, 15.5],
           [33, 15.3], [33.95, 14.6], [35.92, 14.9], [35.98, 14.9], [35.99, 14.1], [39.94, 15.3], [39.98, 15], [50.89, 14],
           [-25.93, 14.3], [-25.9, 14.1], [-22.9, 14], [9.05, 14.4], [31.97, 14.3], [39.93, 14.1], [59.98, 14.3], [-58.8, 15.7],
           [-57.88, 13.9], [-57.82, 17.4], [-57.82, 15.2], [-52.82, 13.9], [-50.87, 13.9], [-32.91, 14], [-32.87, 14.3], [-28.89, 13.9],
           [-25.9, 14], [-24.91, 14.7], [4.03, 14.3], [4.07, 14], [28.03, 13.9], [41.99, 14.9], [-7.95, 13.3], [-5.95, 14.6],
           [-4.95, 12.6], [1.04, 12.6], [23.95, 16], [28.97, 14.2], [29.06, 14.6], [29.99, 14.5], [32, 13.9], [48.98, 14.6],
           [52.94, 14], [56.94, 14.6]]
      - label: "V1679 Her, 1935"
        style: points
        points:
          [[0, 12.9], [1.07, 13.09], [1.98, 13.16], [2.97, 13.23], [5.98, 13.52], [6.99, 13.6], [8.9, 13.76], [9.95, 13.72],
           [13.86, 14.25], [14.98, 14.35]]
      - label: "V1679 Her, 1985 (probable)"
        style: points
        points:
          [[0, 13.86], [0.06, 13.63], [6.04, 14.3]]
      - label: "SDSS J1525+3600, 1940"
        style: points
        points:
          [[0, 13.32], [0.04, 13.3], [0.92, 13.4], [0.92, 13.94], [0.96, 13.31], [0.97, 13.93], [1, 13.25]]
      - label: "TCP J0722+6220, 1947"
        style: points
        points:
          [[0, 13.53], [2.02, 13.4]]
---

## Plain-language summary
Some rare pairs of stars sit so close together that they circle each other in about an hour or less. Gas flows from one star to the other, and once in a long while it flares up. Old photographs in Harvard's plate collection show three of them flaring long ago: V1679 Her in 1935 and probably again in 1985, SDSS J1525+3600 in 1940, and TCP J0722+6220 in 1947. Each became roughly a hundred times brighter than usual, or more. Knowing how seldom they flare helps astronomers work out how such pairs live and change.

## Introduction
SDSS J152509.57+360054.5 is an AM CVn star: a white dwarf that takes helium from a small companion. It has an orbit of 44.3 minutes (Kupfer et al. 2013). ASAS-SN saw it in outburst in 2015 (ASASSN-15of, AAVSO Variable Star Index). TCP J07222683+6220548 is reported as another, with superhumps of about 47 minutes, and no outburst before January 2025 was found in archives (Tarasenkov et al. 2025). The catalogue of Green et al. (2025) calls its type unclear. V1679 Her, with an orbit of about 65 minutes (Chochol et al. 2015), is a related kind of pair: the same catalogue lists it with those that are rich in helium but still show hydrogen. It had an outburst in April 2013 (Imada et al. 2018). Nesci et al. (2013) mention only one before that, in 2007, and wrote that a search of old plates would be useful.

DASCH, which digitized the Harvard plates, gave us no automatic readings at these places, probably because the stars are so faint between outbursts. We measured the plate images directly.

## Methods
We fetched every plate image of the three places that DASCH DR7 would give: 3,223 for V1679 Her, 2,215 for SDSS J1525+3600 and 3,975 for TCP J0722+6220. A plate was usable when at least five comparison stars could be measured and agreed with each other. To test that, we worked out each one's magnitude from the others, and allowed a median difference of at most half a magnitude. That left 780, 472 and 1,190 plates, from 1890 to 1989. We compared the darkness at each star's place with that of isolated APASS stars around it. The magnitudes are photographic estimates tied to APASS's blue (B) magnitudes.

One rule applied to every plate. The star counts as seen if it stands five times above the noise, its darkest point lies within about 4.5 arcseconds of its place, east-west and north-south, after the image has been shifted to fit the comparison stars, and it is darker than the faintest step of that plate's scale of comparison stars. We did not fit the shape of the image, or allow for the star's own motion. A night runs from noon to noon, Universal Time. We call an outburst clear when plates of two different nights within three days pass, and probable when that is not met but at least three plates pass within a week.

We put 40 empty test places around each star through the same rule on the same plates. They were picked at random, more than 40 arcseconds from the star and clear of catalogue stars, before they were measured. They gave 14 false readings in all, or about 0.12 at one place in the whole century. No test place had two within two weeks. This shows how the rule does on empty sky. It does not give the chance that any one outburst here is false.

The rule was not fixed in advance. We found the outbursts with a looser version of this program, and then wrote the rule and the words "clear" and "probable" knowing the results. That looser program, and the code that picked the test places, are not included here. By 2 January 2027 we had searched about 300 faint known variable stars this way. This page reports three of them. Others also showed possible outbursts and are not reported here. The looser version also flagged TCP J0722+6220 on 4 April 1929, on a damaged plate (rh01097) whose comparison stars disagree by 0.8 magnitudes. The half-magnitude limit rejects that plate.

## Results
| Star | Outburst | Plates that pass | Photographic magnitude (approximate, APASS B scale) |
|---|---|---|---|
| V1679 Her | 24 May to 8 June 1935 | 10 | 12.9, fading to 14.4 |
| V1679 Her | 16 to 22 March 1985 (probable) | 3 | 13.9 and 13.6, then 14.3 |
| SDSS J1525+3600 | 10 to 11 May 1940 | 7 | about 13.3 to 13.4 on five plates, 13.9 on two |
| TCP J0722+6220 | 21 to 23 October 1947 | 2 | 13.5 and 13.4 |

Other plates have marks at or near the places, but do not pass the rule. The place of V1679 Her is dark on 23 May 1935, and weakly so on 25 March 1985. SDSS J1525+3600 shows on two plates of 6 May and one of 8 May 1940, which our program could not measure. If those are the star, it was bright for almost five days or longer. The seven plates that pass cover one day. Two more plates of 11 May (rl03066 and ac35699) are dark near its place but fail our position test. A poor plate of 22 October 1947 has a mark near the place of TCP J0722+6220 that fails our position test. Another plate of that day is too shallow to test the star.

Apart from these, one single plate passes: 5 February 1935, for TCP J0722+6220, at about magnitude 16.8. The mark is smaller than the stars on that plate and may be a flaw. We do not count it.

## Discussion
The 1935 outburst of V1679 Her is the best covered. On 22 May the mark at its place was just under our limit, and on 24 May it was bright, so the start is not pinned down. We count the ten plates as one outburst, although there are gaps of three and four days between some of them. The star faded by about a tenth of a magnitude a day for two weeks. No comparison star lies between magnitudes 12.7 and 13.6 there, so the first five readings are less exact than they look.

We call the one of March 1985 only probable. Two of its three plates were taken 93 minutes apart on one night, and the third six days later. The star stands only six to seven times above the noise on each, where our limit is five. The usable plate before was on 21 February, so it may have been brighter before 16 March. On 25 March the place is dark, but just under our limit.

In May 1940, two pairs of plates taken ten minutes apart differ by 0.5 and 0.6 magnitudes. The two fainter readings have only six or seven comparison stars. Both fainter readings come from RL plates and both brighter ones from RH plates, so a difference between the two series is possible. No comparison star lies between magnitudes 12.7 and 13.8 there, so the readings near 13.3 are less exact than they look.

Each star is seen in outburst only once or twice in a century of plates. That is not a rate: coverage is uneven, there are long gaps, and many plates would miss a fainter outburst.

We checked one date of each outburst for asteroids: 27 May 1935, 16 March 1985, 11 May 1940 and 21 October 1947. SkyBoT lists no known one within 12 arcminutes of the star. This does not rule out an unknown one.

Plate depths are a rough guide: near the depth given, about four in five comparison stars are still seen. The typical distance of the comparison stars from the scale is 0.04 to 0.29 magnitudes on the plates that show a star. The estimates do not include errors from the star's colour or from the type of plate. The readings in search.csv come from lightly compressed copies of the images, and those in plates.csv from the originals. Five of the 83 plates in both differ slightly in a number, and none in whether the star is seen. The usual magnitudes are in Gaia's wide band, so the rise in brightness is approximate too.
