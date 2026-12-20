"""Estimate how often a "radians and inches" reading would hit an attack site by chance.

The phrases tested have the form "[9-letter word] [n] RADIAN(S) [AND/PLUS/-] [m] INCH(ES)"
with n from 1 to 6 and m from 1 to 12, filler words from wordfreq's top 30,000.
Each (n, m) pair that fits Z32 is plotted from the summit clockwise and
counterclockwise, at the stated scale and at a scale 9% shorter. A Monte Carlo
run (repeated random sampling, seed 5) then measures how often random targets
5 to 45 mi out land within 0.45 mi of some reading.
"""
import math
from collections import defaultdict

import numpy as np
from wordfreq import top_n_list

from common import (ATTACK_SITES, DECLINATION_DEG, MAP_SCALE_MI_PER_IN, fits,
                    site_distance_bearing, to_plane)

NUMBER_WORDS = ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE",
                "TEN", "ELEVEN", "TWELVE"]
RADIAN_FORMS = ["RADIAN", "RADIANS"]
CONNECTORS = ["AND", "PLUS", ""]
INCH_FORMS = ["INCH", "INCHES"]
HIT_MI = 0.45
# The scale bar on the inset is about 9% long (Shaqmeister), so try both scales.
SCALES = {"6.4 mi/in": MAP_SCALE_MI_PER_IN, "6.4/1.09 mi/in": MAP_SCALE_MI_PER_IN / 1.09}

fillers = sorted({w.upper() for w in top_n_list("en", 30000)
                  if len(w) == 9 and w.isalpha() and w.isascii()})
print(f"9-letter filler words (top 30,000): {len(fillers)}")

fitting_phrases = defaultdict(list)
n_tails = 0
for n in range(1, 7):
    for radian_form in RADIAN_FORMS:
        for connector in CONNECTORS:
            for m in range(1, 13):
                for inch_form in INCH_FORMS:
                    tail = NUMBER_WORDS[n - 1] + radian_form + connector + NUMBER_WORDS[m - 1] + inch_form
                    if len(tail) != 23:
                        continue
                    n_tails += 1
                    for word in fillers:
                        if fits(word + tail):
                            fitting_phrases[(n, m)].append(
                                f"{word} {NUMBER_WORDS[n-1]} {radian_form} {connector} "
                                f"{NUMBER_WORDS[m-1]} {inch_form}".replace("  ", " "))
print(f"23-letter phrase endings tested: {n_tails}")
n_phrases = sum(len(v) for v in fitting_phrases.values())
print(f"Phrases that fit Z32: {n_phrases}. Distinct (n rad, m in) pairs: {len(fitting_phrases)}")
for (n, m), phrases in sorted(fitting_phrases.items()):
    print(f"  n={n} m={m:2d}: {len(phrases):3d} phrase(s), e.g. {phrases[0]}")
print()

# Points on an azimuthal-equidistant plane about the summit, in miles.
readings = []
for (n, m) in fitting_phrases:
    for sense, sign in (("CCW", -1), ("CW", +1)):
        mag_brg = (sign * math.degrees(n)) % 360
        true_brg = (mag_brg + DECLINATION_DEG) % 360
        for scale_name, scale in SCALES.items():
            x, y = to_plane(m * scale, true_brg)
            readings.append(((n, m, sense, scale_name), x, y))
reading_xy = np.array([[x, y] for _, x, y in readings])
print(f"Readings plotted: {len(reading_xy)} (pairs x 2 directions x 2 scales)")

site_miss_mi = {}
print("Attack sites and their nearest reading:")
for name in ATTACK_SITES:
    dist_mi, true_brg = site_distance_bearing(name)
    site_x, site_y = to_plane(dist_mi, true_brg)
    miss_mi = np.hypot(reading_xy[:, 0] - site_x, reading_xy[:, 1] - site_y)
    i = int(miss_mi.argmin())
    outcome = "hit" if miss_mi[i] <= HIT_MI else "miss"
    site_miss_mi[name] = miss_mi[i]
    print(f"  {name:40s} nearest {readings[i][0]} at {miss_mi[i]:.2f} mi  {outcome}")
print()

rng = np.random.default_rng(5)
N = 40000
# Square root of a uniform draw makes targets uniform in area, not in radius.
target_r = np.sqrt(rng.uniform(5 ** 2, 45 ** 2, N))
target_theta = rng.uniform(0, 2 * np.pi, N)
target_xy = np.stack([target_r * np.sin(target_theta), target_r * np.cos(target_theta)], axis=1)
nearest_reading_mi = np.min(np.hypot(target_xy[:, None, 0] - reading_xy[None, :, 0],
                                     target_xy[:, None, 1] - reading_xy[None, :, 1]), axis=1)
target_hit = nearest_reading_mi <= HIT_MI
hit_rate = target_hit.mean()
hit_rate_se = math.sqrt(hit_rate * (1 - hit_rate) / N)
any_of_four_rate = 1 - (1 - hit_rate) ** 4
grouped_rate = target_hit[: N - N % 4].reshape(-1, 4).any(axis=1).mean()
print(f"Monte Carlo: seed 5, {N:,} random targets, uniform in area 5-45 mi from the summit")
print(f"  Share of targets within {HIT_MI} mi of some reading: {hit_rate:.4f} "
      f"({100*hit_rate:.2f}% +/- {100*hit_rate_se:.2f}%)")
print(f"  P(at least one of 4 sites hit) = 1-(1-p)^4 = {any_of_four_rate:.4f} ({100*any_of_four_rate:.1f}%)")
print(f"  Same, counted over {len(target_hit)//4:,} random groups of 4 targets: {100*grouped_rate:.1f}%")
print()
# The 0.45 mi radius sits just above the observed 0.43 mi miss, so show how the rate moves with it.
print("Same test at other hit radii (radius / share of targets / at least one of 4 sites):")
for radius_mi in (0.25, 0.45, 0.5, 1.0):
    rate = (nearest_reading_mi <= radius_mi).mean()
    print(f"  {radius_mi:4.2f} mi  {100*rate:5.2f}%  {100*(1 - (1 - rate) ** 4):5.1f}%")
print()
print("These phrases follow one pattern, at two scales and in two directions.")
print("The winchxyz study (github.com/winchxyz/zodiac-z13-z32) allowed many more wordings and ways of measuring, and found 12-33%.")
print()
print(f"{100*hit_rate:.2f}% of random targets get a hit, and {100*any_of_four_rate:.1f}% of the time one of "
      f"four sites would. Lake Herman Rd is hit at {site_miss_mi['Lake Herman Rd turnout']:.2f} mi.")
