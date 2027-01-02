---
parent: fifty-four-eclipsing-cataclysmic-variables
id: two-year-faint-state-gaia-dr3-6012801382286959488
title: "One of the 54, Gaia DR3 6012801382286959488, was about 20 times fainter from 2015 to 2017"
kind: follow-up
author: "Danielius Stasiulis (@xndanius)"
date: "2027-01-02"
summary: "Gaia DR4 photometry shows that the 3.476-hour pair in Alexandr Andrushevich's list stayed near G 20.1 from October 2015 to September 2017, except for one visit, and near G 16.8 from February 2018 to October 2019."
evidence:
  - label: "Faint state"
    value: "Median G 20.06 in 30 Gaia passes, October 2015 to September 2017; one pass at G 18.3 in March 2016"
  - label: "Bright state"
    value: "Median G 16.80 in 19 Gaia passes, February 2018 to October 2019"
  - label: "Orbit"
    value: "Our own search of TESS gave 3.476023 h, in agreement with the 3.476019 h published by Alexandr Andrushevich"
reproduce:
  files:
    - path: findings/followups/fifty-four-eclipsing-cataclysmic-variables/code/two-year-faint-state-gaia-dr3-6012801382286959488/gaia_light.csv
      label: "Gaia DR4 brightness of the star, 2014 to 2019"
  data_inputs: "Gaia DR4 epoch photometry (ESA Gaia archive, public files)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/fifty-four-eclipsing-cataclysmic-variables/code/two-year-faint-state-gaia-dr3-6012801382286959488/gaia_light.csv", "x": "year", "y": ["gaia_g_mag"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Gaia G magnitude"
    invert_y: true
    series:
      - label: "Gaia"
        style: points
        points:
          [[2014.673, 18.72], [2015.015, 18.732], [2015.015, 17.416], [2015.048, 17.918], [2015.049, 18.104], [2015.145, 18.025], [2015.511, 19.5], [2015.511, 19.783],
           [2015.512, 19.92], [2015.512, 19.691], [2015.552, 19.738], [2015.553, 19.499], [2015.652, 18.949], [2015.652, 18.647], [2015.768, 20.036], [2015.769, 19.991],
           [2015.769, 19.416], [2015.77, 19.998], [2015.77, 20.968], [2015.77, 20.049], [2015.771, 19.986], [2015.771, 20.102], [2015.772, 19.605], [2015.772, 20.002],
           [2015.773, 19.947], [2015.774, 20.273], [2015.774, 19.997], [2015.774, 19.911], [2015.775, 20.03], [2015.775, 20.134], [2016.037, 20.166], [2016.038, 20.22],
           [2016.088, 20.108], [2016.088, 20.013], [2016.174, 18.316], [2016.536, 20.023], [2016.598, 20.564], [2017.062, 20.294], [2017.202, 20.083], [2017.202, 20.12],
           [2017.564, 20.2], [2017.639, 20.067], [2017.709, 20.334], [2017.709, 20.104], [2018.089, 16.85], [2018.09, 16.799], [2018.229, 16.829], [2018.229, 16.628],
           [2018.593, 16.792], [2018.679, 16.35], [2018.68, 16.495], [2018.736, 16.812], [2018.736, 16.877], [2019.117, 19.5], [2019.208, 16.565], [2019.209, 16.665],
           [2019.253, 16.664], [2019.254, 16.366], [2019.626, 17.482], [2019.722, 16.531], [2019.723, 16.901], [2019.765, 17.113], [2019.766, 17.186]]
---

## What this adds

[Alexandr Andrushevich](https://skydex.org/fifty-four-eclipsing-cataclysmic-variables) published the eclipses and the 3.476-hour orbit of this star. We had reached the same orbit separately, and it is their result. This note adds only how the star's brightness changed over the years.

## The faint state

Gaia saw the star at G 17.4 to 18.7 in late 2014 and early 2015 and between G 18.7 and 19.9 in summer 2015. From October 2015 to September 2017 it was near G 20.1, apart from one pass at G 18.3 in March 2016. When Gaia next saw it, in February 2018, it was at G 16.8, and it stayed bright until the data end, apart from one pass at G 19.5 that falls within a few minutes of mid-eclipse. The two levels differ by a factor of about 20.

## What it may mean, and limits

Long faint states happen when the small star stops feeding the white dwarf for a while. They are known in VY Scl stars and in pairs with a magnetic white dwarf, and this light curve alone does not tell which one this is. Some faint passes can fall inside an eclipse, but an eclipse lasts about 20 minutes and cannot explain two years. Claude (Anthropic) did the analysis.
