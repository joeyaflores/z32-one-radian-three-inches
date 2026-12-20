"""Compute the magnetic declination at the Mt. Diablo summit on three dates.

Declination is the angle between true north and magnetic north. The values come
from the International Geomagnetic Reference Field (IGRF) through the ppigrf
package. The dates are the Lake Herman Rd attack, the crosshair letter and the
letter that carried Z32 and the map.
"""
import math
from datetime import datetime

import ppigrf

from common import SUMMIT

LAT, LON = SUMMIT
H_KM = 1.173  # summit height above the ellipsoid. Changing it barely moves the result.
DATES = {
    "1968-12-20 (Lake Herman Rd attack)": datetime(1968, 12, 20),
    "1969-11-09 (crosshair letter)": datetime(1969, 11, 9),
    "1970-06-26 (Mt. Diablo map / Z32 letter)": datetime(1970, 6, 26),
}

print(f"IGRF model file: {ppigrf.igrf.__defaults__[0].split('/')[-1]}")
print(f"Location: lat {LAT}, lon {LON}, h {H_KM} km")
declinations_deg = []
for label, date in DATES.items():
    b_east, b_north, _b_up = ppigrf.igrf(LON, LAT, H_KM, date)
    declination_deg = math.degrees(math.atan2(float(b_east.ravel()[0]), float(b_north.ravel()[0])))
    declinations_deg.append(declination_deg)
    print(f"  {label:42s} declination {declination_deg:6.2f} deg {'E' if declination_deg >= 0 else 'W'}")
print()
print(f"Declination at the summit is {min(declinations_deg):.2f} to {max(declinations_deg):.2f} deg E "
      "on all three dates. The other scripts use 16.88 deg E.")
