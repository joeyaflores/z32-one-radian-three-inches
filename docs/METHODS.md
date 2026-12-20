# Methods

This is the detail behind each result in the [README](../README.md). Every figure here comes from a script in [`scripts/`](../scripts/), and the script's full output is saved in [`results/`](../results/).

## Cipher fit

Script: `check_fit.py`.

I used the Z32 transcription in Oranchak's ASCII convention: `C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9`. Three symbols repeat. `C` is at positions 1 and 26, `9` at 2 and 32, and `O` at 6 and 14. Any plaintext has to put the same letter at both positions of each pair, and the candidate does.

Zodiac's ciphers are homophonic, which means one letter can be written with several different symbols (its homophones). The candidate uses 29 symbols for 12 letters.

To see how much the fit alone says, I worked out how often a random English-like string would pass. With English letter frequencies, two positions share a letter about 6.5% of the time. So roughly 1 in 3,700 random strings satisfy all three pairs.

## Wording search

Script: `filler_search.py`.

I fixed the 23-letter core `ONERADIANANDTHREEINCHES` and tried every 9-letter word in wordfreq's top 50,000 in front of it and after it.

No word fits after the core, because positions 6 and 14 would then be D and H.

In front of the core, the repeats force the pattern `ES???A???`. Position 26 is the second E of THREE, position 32 is the final S of INCHES, and position 14 is the first A of RADIAN.

Eleven words fit: estimated, estimates, escalated, escalator, esophagus, escalates, esmeralda, estimator, esperanza, escapades, esperanto. The first six are within the top ~38,000 words.

## Geography

Script: `geometry.py`.

I measured from the Mt. Diablo summit (37.8816, −121.9142) along geodesics on the WGS-84 ellipsoid, using Vincenty's formula. Angles are counterclockwise from magnetic north. Map inches use the inset's stated scale of 6.4 mi per inch.

| Site | Distance (mi) | CCW from mag. N | Radians | Map inches |
|---|---:|---:|---:|---:|
| Lake Herman Rd turnout | 19.50 | 58.2° | 1.016 | 3.05 |
| Blue Rock Springs | 23.44 | 60.8° | 1.062 | 3.66 |
| Lake Berryessa | 51.64 | 36.6° | 0.639 | 8.07 |
| Presidio Heights (Washington & Cherry) | 30.36 | 118.8° | 2.073 | 4.74 |
| Ingleside police station (approx.) | 31.06 | 127.1° | 2.218 | 4.85 |

## Declination

Script: `declination.py`.

A compass points to magnetic north, which here sits about 17° east of true north. The angle between the two is the magnetic declination. I took it from the International Geomagnetic Reference Field (IGRF-14, through the ppigrf package) at the summit. It was 16.92° E on 1968-12-20, 16.90° E on 1969-11-09 and 16.88° E on 1970-06-26. The choice of date moves the angles by less than 0.1°, so I used 16.88° E throughout.

## Map tilt and scale

I fitted 16 town-label positions on the inset scan against their real coordinates, by least squares. The fit puts true north ~5.2° clockwise of map-up (95% bootstrap range ~2–9°) and the scale bar ~10% long. Shaqmeister's published figures are 4.6° and ~9%.

Town labels sit beside their towns, so the fit is noisy (rms ~27 px). Fitting road junctions or town dots would tighten it. This check comes from my working measurements, and there's no script for it here yet.

## The crosshair

Script: `crosshair.py`.

The crosshair is on page 6 of the November 9, 1969 letter. I used the [Wikimedia Commons scan](https://commons.wikimedia.org/wiki/File:Normal_5abcdef_-_San_Francisco_Chronicle_letter_November_9_1969_Page_6.jpg) (269 × 400 px), which is included as `images/zodiac-letter-1969-11-09-page6.jpg`. I read the pixel positions by eye on a 6× enlargement, to about ±1 px.

| Point | x | y |
|---|---:|---:|
| Center | 115.5 | 325.5 |
| X A | 102.2 | 295.7 |
| X B | 89.3 | 308.5 |
| X C | 82.7 | 326.0 |
| X D | 83.2 | 343.8 |
| X E | 113.7 | 361.7 |
| Axis top | 118.0 | 263.0 |
| Axis bottom | 113.5 | 393.0 |

I measured each angle counterclockwise from the drawn vertical axis, about the center. The axis leans 1.98° clockwise, and I corrected for that. I then took the axis as magnetic north. I fitted no rotation, scale or offset.

| X | Angle | ±1 px range | Nearest site | Difference |
|---|---:|---|---|---:|
| A | 26.0° | 23.8–28.4° | Lake Berryessa 36.6° | −10.6° |
| B | 59.0° | 56.4–61.5° | Lake Herman Rd 58.2° / Blue Rock Springs 60.8° | +0.8° / −1.8° |
| C | 92.9° | 91.1–94.7° | west arm of the cross | |
| D | 121.5° | 119.4–123.6° | Presidio Heights 118.8° | +2.7° |
| E | 179.1° | 177.4–180.8° | south arm of the cross | |

The gap from X B to X D is 62.5°. The real gap between Lake Herman Rd and Presidio Heights, seen from the summit, is 60.6°. That comparison holds however the crosshair is turned. It does assume Mt. Diablo is the center.

## Chance test

Script: `chance_test.py`.

I built every phrase of the form `[9-letter word] [n] RADIAN(S) [AND/PLUS/–] [m] INCH(ES)` with n from 1 to 6 and m from 1 to 12, taking filler words from wordfreq's top 30,000. 78 phrases fit Z32, giving 13 distinct (n, m) pairs.

I plotted each pair from the summit, both clockwise and counterclockwise from magnetic north, at 6.4 and at 6.4/1.09 mi per inch. That gives 52 points.

Then I ran a Monte Carlo test, which means repeating a random experiment many times and counting outcomes. With seed 5, I drew 40,000 random targets uniform in area between 5 and 45 mi from the summit. 0.45% of them lie within 0.45 mi of some reading. The chance that at least one of the four attack sites does is 1.8%. Lake Herman Rd is hit, at 0.43 mi. The other three sites are not.

The 0.45 mi radius was set just above the 0.43 mi miss at Lake Herman Rd, so I chose it after seeing the result. To show how much that matters, the script also reports the four-site rate at other radii: 0.6% at 0.25 mi, 1.8% at 0.45 mi, 2.3% at 0.5 mi and 7.6% at 1 mi. At 0.25 mi, Lake Herman Rd itself would not count as a hit.

I kept this set small on purpose: one phrase pattern, whole numbers, and the filler word only in front. The winchxyz study allowed many more wordings and ways of measuring, and got 12–33%.

## Z13 key carry-over

Script: `z13_carryover.py`.

Z13 (`AENz0K0M0[NAM`, April 1970) shares five symbols with Z32. If one key served both, this reading gives A→D, E→I, z→C, M→O and [→E, so Z13 would read `DI?C???O?E?DO`. I tested that three ways.

First, I searched for phrases of one to three common words (top 10,000, then top 30,000) that fit the frame and Z13's own repeats. None fit.

Second, I applied only part of the key. For each of the 26 subsets of the shared symbols with two or more members, I counted fitting phrases and compared the count with 300 random keys. The random keys draw letters in proportion to Zodiac's Z408 homophone counts, with seed 42. One subset reached p ≤ 0.05, about what chance gives (1.3 expected), and the median p was 1.00.

Third, I scored English-likeness with trigrams, the three-letter sequences of a text weighted by how often they occur in English. For each key I tried all 17,576 fills of Z13's unassigned symbols and kept the best score. The candidate key ranks 143 of 500 against random keys (seed 42) and 42 of 120 against reorderings of the same five letters.

The key doesn't carry over. Z13 most likely uses a separate key, and this neither supports nor undermines the Z32 reading.
