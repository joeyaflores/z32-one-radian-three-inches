# Zodiac Z32 Plaintext Candidate: One Radian, Three Inches

**ESTIMATED ONE RADIAN AND THREE INCHES**

![The Z32 cipher with the plaintext candidate written under each symbol](images/z32-plaintext.png)

*The Z32 cipher from Zodiac's June 26, 1970 letter ([public-domain scan](https://commons.wikimedia.org/wiki/File:June_26_1970_Zodiac_letter.jpg), Wikimedia Commons), with the candidate's letters under each symbol. Matching colors mark the three repeated symbols.*

This reading of the Zodiac Killer's 32-symbol cipher (Z32, June 26, 1970) fits all three of the cipher's repeated symbols exactly. Read as a map instruction from Mt. Diablo, it points to the scene of Zodiac's first known murders: it lands **0.43 mi from the Lake Herman Road turnout**, which sits at **1.016 radians and 3.05 map inches** from the summit.

It's a strong candidate, not a confirmed solution. Every number is reproduced by a script in [`scripts/`](scripts/). Method details are in [`docs/METHODS.md`](docs/METHODS.md). The work builds directly on earlier research (see [Credits](#credits)).

## What lines up

| Evidence | Finding |
|---|---|
| Cipher fit | All three Z32 repeats satisfied (positions 1 & 26, 2 & 32, 6 & 14) |
| Geography | Lake Herman Rd turnout at 1.016 rad, 3.05 in. The reading lands 0.43 mi away |
| Chance | Plotted from Mt. Diablo, the "radians and inches" phrases that fit the cipher land within 0.45 mi of a random spot 0.45% of the time. Across four attack sites, that's a 1.8% chance of a hit |
| 1969 crosshair | One X points within 0.8° of the first attack (Lake Herman Rd, Dec 1968) and 1.8° of the second (Blue Rock Springs, Jul 1969). Another points within 2.7° of the fourth (Presidio Heights, Oct 1969). Nothing is fitted |
| Orientation-free gap | Gap between two X's 62.5° vs real Lake Herman Rd–Presidio Heights gap 60.6° |
| Input checks | Magnetic declination 16.88° E (IGRF, 1970). Map tilt ~5.2° and scale bar ~10% long, matching published figures |

## Following the instruction

![Zodiac's note on the mailed map: a dial around Mt. Diablo marked 0, 3, 6, 9, with "0 is to be set to Mag. N."](images/mag-north-note.png)

*Zodiac's own note on the map he mailed with Z32 (June 26, 1970): "0 is to be set to Mag. N." Cropped from the [public-domain scan](https://commons.wikimedia.org/wiki/File:June_26_1970_Zodiac_letter.jpg) on Wikimedia Commons.*

Z32 came with a Phillips 66 road map with Mt. Diablo marked. A month later Zodiac wrote that the Mt. Diablo code "concerns radians & # inches along the radians." The plaintext gives exactly that instruction:

- start at the **Mt. Diablo summit**,
- turn **1 radian (57.3°) counterclockwise from magnetic north**,
- go **3 map inches** (stated scale 1 in = 6.4 mi).

![The "1 radian, 3 inches" reading plotted from Mt. Diablo on the Phillips 66 inset, with magnetic north and the 1-radian angle marked](images/lake-herman-map.png)

*"1 radian, 3 inches" plotted from the Mt. Diablo summit on the Phillips 66 inset. The dashed line is magnetic north in 1970, drawn from the 16.88° E declination and the map's fitted tilt (~5°, range ~2–9°). The arc from it to the reading line is 1 radian. Derived from a map scan hosted at zodiackillerfacts.com.*

## The cipher fit

The image at the top shows the full fit. The repeated symbols are:

| Symbol | Positions | Letters |
|---|---|---|
| `C` | 1, 26 | E, E |
| △ (triangle) | 2, 32 | S, S |
| `O` | 6, 14 | A, A |

On its own, a fit is a low bar: about 1 in 3,700 random English-like strings satisfy these three constraints. The fit shows the wording is possible. The geography and the crosshair make a much stronger case.

**How the wording was found.** First it was the geography. Sayan Mandal had tested 19,878 place-name wordings of "one radian, three inches," and none fit.

This search kept ONE RADIAN AND THREE INCHES and tried all 5,288 nine-letter words among wordfreq's 50,000 most common English words, before and after it.

Fits: 11 words, listed with their rank among the 50,000:

| Rank | Word |
|---:|---|
| 2,388 | estimated |
| 4,300 | estimates |
| 16,226 | escalated |
| 28,195 | escalator |
| 32,381 | esophagus |
| 37,913 | escalates |
| 38,390 | esmeralda |
| 38,829 | estimator |
| 44,188 | esperanza |
| 45,910 | escapades |
| 45,912 | esperanto |

The cipher forces any word in front to start with "ES". Of the eleven that fit, **estimated** is the one that reads as natural English.

## Geography

From the Mt. Diablo summit, counterclockwise from magnetic north, at 6.4 mi per map inch. Magnetic declination, the angle between true north and where a compass points, was 16.88° E here in 1970:

| Site | Distance (mi) | Radians | Map inches |
|---|---:|---:|---:|
| **Lake Herman Rd turnout** | 19.50 | **1.016** | **3.05** |
| Blue Rock Springs | 23.44 | 1.062 | 3.66 |
| Presidio Heights | 30.36 | 2.073 | 4.74 |
| Lake Berryessa | 51.64 | 0.639 | 8.07 |

## The 1969 crosshair

Zodiac's November 9, 1969 letter ([public-domain scan](https://commons.wikimedia.org/wiki/File:Normal_5abcdef_-_San_Francisco_Chronicle_letter_November_9_1969_Page_6.jpg)) ends with a crosshair carrying five X marks. Taking its drawn vertical as magnetic north, with **no rotation, scale or offset fitted**:

| X | Angle | Points to | Difference |
|---|---:|---|---:|
| **B** | 59.0° | **Lake Herman Rd (58.2°) / Blue Rock Springs (60.8°)** | 0.8° / 1.8° |
| **D** | 121.5° | **Presidio Heights (118.8°)** | 2.7° |
| A | 26.0° | Lake Berryessa (36.6°) | 10.6° |
| C, E | 92.9°, 179.1° | Arms of the cross, no site | — |

X_A sits 10.6° from Lake Berryessa, the third attack (Sep 1969). All four attacks came before the crosshair letter.

**An orientation-free check:** the angle between X_B and X_D is 62.5°. The real angle between Lake Herman Rd and Presidio Heights, seen from the summit, is 60.6°. The drawing predates the map by seven months.

![The 1969 crosshair centered on Mt. Diablo on the Phillips 66 inset, with the direction of each X](images/overlay-1969-crosshair.png)

*The Nov 9, 1969 crosshair centered on Mt. Diablo, vertical on magnetic north. Illustration only. Angles are measured on the letter scan. Derived from a map scan hosted at zodiackillerfacts.com.*

## Chance

This test took every phrase like "[9-letter word] two radians and five inches" that fits Z32, with up to 6 radians and 12 inches. Each one was plotted from Mt. Diablo, turning both ways, at two map scales. A random spot 5–45 mi from the summit lands within 0.45 mi of one of those points 0.45% of the time. With Zodiac's four attack sites, at least one would be hit **1.8%** of the time. That is how often a match like this turns up by luck. The [winchxyz study](https://github.com/winchxyz/zodiac-z13-z32) allowed many more wordings and ways of measuring, found **12–33%**, and judged the match a likely coincidence. The 0.45 mi radius was set just above the 0.43 mi miss at Lake Herman Rd, so it was chosen after seeing the result, as was the hypothesis itself. The two figures bracket the chance rate rather than give a formal p-value.

## Open questions

- **Measuring on the mailed sheet.** The printed map is about 5° off true and slightly off scale. Measured with a ruler and protractor on the sheet itself, the reading lands about 2.5 miles west of the turnout (Mandal, and winchxyz gets 0.92 radians and 2.7 inches). Worked from real-world distances, or with the tilt corrected, it lands on the road. A high-resolution scan of the original would show which applies.
- **Direction.** The reading turns counterclockwise, the standard direction for radians. Zodiac's 0-3-6-9 dial reads clockwise, so his intended convention is still an open question.
- **Other fitting readings.** ESTIMATE FOUR RADIANS AND FIVE INCHES (Richard Grinell and Andrew Gray), IN THREE AND THREE EIGHTHS RADIANS TEN (DMW) and ESTIMATE FOUR RADIAN AND THREE INCHES (Baber) also fit Z32's repeats. This reading stands apart through where it points and the 1969 crosshair.

## How to help confirm it

- Measure the reading on a high-resolution scan, or the original, of the map Zodiac mailed.
- Run a broader luck test, with the rules set in advance, and see whether this reading still stands out.
- Look for any other Zodiac document or cipher that decodes with the same key.

**Z13:** this key doesn't carry over to Z13 (no English emerges, and the results sit at chance level), which most likely means Z13 used a separate key. See [METHODS](docs/METHODS.md#z13-key-carry-over).

## Credits

This project builds directly on earlier research.

- The one-radian angle from Mt. Diablo to Lake Herman Rd was noted by **Gareth Penn**, **zodiackillerfacts.com**, **Steve Hodel**, **Richard Grinell** and **DMW**.
- **Sayan Mandal**, [*The Mt. Diablo Code*](https://github.com/StanLapsus/the-mt-diablo-code), measured the turnout at ~1.00–1.01 rad and 3.02 in and tested 19,878 place-name wordings.
- **Richard Grinell** (2021) noted that one X covers both Vallejo attacks.
- **Shaqmeister** measured the map tilt (~4.6°) and scale-bar error (~9%).
- The **[winchxyz study](https://github.com/winchxyz/zodiac-z13-z32)** supplied the counter-analysis.
- **David Oranchak, Sam Blake and Jarl Van Eycke** solved Z340. Transcriptions follow Oranchak's ASCII convention.

## Commentary

What this adds, as far as I can tell:

- ESTIMATED ONE RADIAN AND THREE INCHES as a plaintext candidate for Z32
- the 1969 crosshair measured against magnetic north without adjusting it, showing how closely its X marks line up with the attack sites, including the angle between two marks
- a luck test for this kind of "radians and inches" reading
- checks of the 1970 magnetic declination and the map's tilt and scale

For what it's worth, I don't believe a bomb was ever buried where this plaintext points, at the site of his first recorded murder. I think it was an arrogant goose chase, tying where the bomb would be set off to where his spree set off.

If any of this was published before, open an issue and I'll credit it.

## Reproduce

Requires [uv](https://docs.astral.sh/uv/).

```sh
./run_all.sh              # runs every script, writes results/*.txt
./run_all.sh geometry     # run one script
uv run python scripts/lake_herman_figure.py   # redraws images/lake-herman-map.png
uv run python scripts/cipher_figure.py        # redraws images/z32-plaintext.png
uv run python scripts/dial_figure.py          # crops images/mag-north-note.png
```

Versions are pinned in `requirements.txt`. Word-list results depend on the wordfreq version.

## Cite and license

See [`CITATION.cff`](CITATION.cff).

Code: [MIT](LICENSE). Text and figures made by the author: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two letter scans are public domain (US, no notice). The two map figures are derived from a scan hosted at zodiackillerfacts.com.

Anthropic's Claude Code assisted with scripts, simulations and figures. Good ol' Google Search (and its default AI Overviews, if we're being technical) had an impact in this as well. I'd also be remiss not to credit *Zodiac* (2007) for sparking my interest in all this. As noted before, this built on years of research from notable people and they deserve the utmost credit. May this serve as one building block to solving Z13.

