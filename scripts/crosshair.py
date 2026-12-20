"""Measure the five X marks on the crosshair in Zodiac's November 9, 1969 letter.

Pixel coordinates come from page 6 of the Wikimedia Commons scan (269 x 400 px,
origin top-left, read to about 1 px). Each angle is taken counterclockwise from
the drawn vertical axis, corrected for that axis's lean, and compared with the
direction of each attack site from the summit. Nothing is fitted.
"""
import math

from common import ATTACK_SITES, ccw_from_magnetic_north_deg, site_distance_bearing

CENTER = (115.5, 325.5)
X_MARKS = {"A": (102.2, 295.7), "B": (89.3, 308.5), "C": (82.7, 326.0),
           "D": (83.2, 343.8), "E": (113.7, 361.7)}
AXIS_TOP, AXIS_BOTTOM = (118.0, 263.0), (113.5, 393.0)


def ccw_from_up(dx_px, dy_px):
    """Angle counterclockwise from image-up for a pixel offset. Image y grows downward."""
    vx, vy = dx_px, -dy_px
    return math.degrees(math.atan2(-vx, vy))


axis_angle_deg = ccw_from_up(AXIS_TOP[0] - AXIS_BOTTOM[0], AXIS_TOP[1] - AXIS_BOTTOM[1])
print(f"The drawn vertical axis leans {-axis_angle_deg:.2f} deg clockwise of image-up.")
print()

x_mark_angles = {}
print(f"{'X':2s} {'raw CCW from image-up':>22s} {'CCW from drawn axis':>20s}")
for label, (x, y) in X_MARKS.items():
    raw_deg = ccw_from_up(x - CENTER[0], y - CENTER[1])
    angle_deg = (raw_deg - axis_angle_deg) % 360
    x_mark_angles[label] = angle_deg
    # Range of the angle if the mark is misread by up to 1 px in each direction.
    jittered = [(ccw_from_up(x + dx - CENTER[0], y + dy - CENTER[1]) - axis_angle_deg) % 360
                for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
    print(f"{label:2s} {raw_deg:22.1f} {angle_deg:20.1f}   (+/-1 px: {min(jittered):.1f}-{max(jittered):.1f})")
print()

site_ccw_deg = {}
print("Site directions, counterclockwise from magnetic north (16.88 deg E):")
for name in ATTACK_SITES:
    dist_mi, true_brg = site_distance_bearing(name)
    site_ccw_deg[name] = ccw_from_magnetic_north_deg(true_brg)
    print(f"  {name:40s} {site_ccw_deg[name]:6.1f} deg  ({dist_mi:.1f} mi)")
print()

nearest_mark = {}
print("Nearest X for each site, with the drawn axis taken as magnetic north:")
for name, site_deg in site_ccw_deg.items():
    label = min(x_mark_angles, key=lambda q: abs((x_mark_angles[q] - site_deg + 180) % 360 - 180))
    diff_deg = (x_mark_angles[label] - site_deg + 180) % 360 - 180
    nearest_mark[name] = (label, diff_deg)
    print(f"  {name:40s} X {label} at {x_mark_angles[label]:6.1f}  (diff {diff_deg:+.1f} deg)")
print()

gap_marks_deg = x_mark_angles["D"] - x_mark_angles["B"]
gap_sites_deg = site_ccw_deg["Presidio Heights (Washington & Cherry)"] - site_ccw_deg["Lake Herman Rd turnout"]
print("Gap between two marks, which does not depend on how the crosshair is turned:")
print(f"  X B to X D on the drawing                : {gap_marks_deg:.1f} deg")
print(f"  Lake Herman Rd to Presidio Heights       : {gap_sites_deg:.1f} deg")
print(f"  Difference                               : {gap_marks_deg - gap_sites_deg:+.1f} deg")
print("Blue Rock Springs lies ~3 deg from Lake Herman Rd, so X B covers both Vallejo attacks.")
print()
turnout_diff = nearest_mark["Lake Herman Rd turnout"][1]
presidio_diff = nearest_mark["Presidio Heights (Washington & Cherry)"][1]
print(f"X B is {abs(turnout_diff):.1f} deg from Lake Herman Rd and X D is {abs(presidio_diff):.1f} deg "
      f"from Presidio Heights, with nothing fitted. The gap between them matches the real gap "
      f"within {abs(gap_marks_deg - gap_sites_deg):.1f} deg.")
