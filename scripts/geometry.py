"""Measure each site from the Mt. Diablo summit the way the reading does.

Distances and bearings are geodesics on the WGS-84 ellipsoid. Bearings are
turned into angles counterclockwise from magnetic north using the 16.88° E
declination from declination.py, and distances into map inches at the inset's
stated 6.4 miles per inch.
"""
import math

from common import (DECLINATION_DEG, MAP_SCALE_MI_PER_IN, SITES, SUMMIT,
                    ccw_from_magnetic_north_deg, site_distance_bearing, to_plane)

print(f"Origin: Mt. Diablo summit {SUMMIT}")
print(f"Declination: {DECLINATION_DEG} deg E. Scale: 1 in = {MAP_SCALE_MI_PER_IN} mi")
print("Geodesics on the WGS-84 ellipsoid (Vincenty inverse)")
print()
header = (f"{'site':40s} {'dist mi':>8s} {'true brg':>9s} {'mag brg':>8s} "
          f"{'CCW deg':>8s} {'CCW rad':>8s} {'map in':>7s}")
print(header)
print("-" * len(header))
for name in SITES:
    dist_mi, true_brg = site_distance_bearing(name)
    mag_brg = (true_brg - DECLINATION_DEG) % 360
    ccw_deg = ccw_from_magnetic_north_deg(true_brg)
    print(f"{name:40s} {dist_mi:8.2f} {true_brg:9.2f} {mag_brg:8.2f} {ccw_deg:8.2f} "
          f"{math.radians(ccw_deg):8.3f} {dist_mi / MAP_SCALE_MI_PER_IN:7.2f}")
print()

turnout_mi, turnout_brg = site_distance_bearing("Lake Herman Rd turnout")
turnout_ccw_deg = ccw_from_magnetic_north_deg(turnout_brg)
print(f"Lake Herman Rd turnout: {math.radians(turnout_ccw_deg):.3f} rad counterclockwise from "
      f"magnetic north, {turnout_mi / MAP_SCALE_MI_PER_IN:.3f} in  (the reading says 1 rad, 3 in)")

# Where "1 rad counterclockwise, 3 map inches" lands, using real-world distances.
reading_true_brg = ((-math.degrees(1.0)) % 360 + DECLINATION_DEG) % 360
reading_x, reading_y = to_plane(3 * MAP_SCALE_MI_PER_IN, reading_true_brg)
turnout_x, turnout_y = to_plane(turnout_mi, turnout_brg)
reading_miss_mi = math.hypot(reading_x - turnout_x, reading_y - turnout_y)
print(f"The point 1 rad counterclockwise and 3 in x 6.4 mi out is {reading_miss_mi:.2f} mi from the "
      "turnout. This uses real-world distances, not a measurement on the mailed map.")
print()
print(f"The turnout is {math.radians(turnout_ccw_deg):.3f} radians and "
      f"{turnout_mi / MAP_SCALE_MI_PER_IN:.2f} map inches from the summit, and the reading lands "
      f"{reading_miss_mi:.2f} mi from it.")
