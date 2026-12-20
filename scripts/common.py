"""Shared inputs and geodesy for the Z32 scripts.

The cipher transcriptions follow Oranchak's ASCII convention. Site coordinates
are WGS-84 decimal degrees. Distances and bearings use Vincenty's inverse
formula, so no GIS library is needed.
"""
import math

Z32 = "C9J|#Ok[AMf8?ORTG" + "X6FDVj%HCELzPW9"
Z13 = "AENz0K0M0[NAM"
CANDIDATE = "ESTIMATEDONERADIANANDTHREEINCHES"

SUMMIT = (37.8816, -121.9142)  # Mt. Diablo summit
SITES = {
    "Lake Herman Rd turnout": (38.0937, -122.1505),
    "Blue Rock Springs": (38.1259, -122.2128),
    "Lake Berryessa": (38.5859, -122.2361),
    "Presidio Heights (Washington & Cherry)": (37.7894, -122.4570),
    "Ingleside police station (approx)": (37.7247, -122.4462),
}
ATTACK_SITES = [
    "Lake Herman Rd turnout",
    "Blue Rock Springs",
    "Lake Berryessa",
    "Presidio Heights (Washington & Cherry)",
]

DECLINATION_DEG = 16.88   # east, IGRF at the summit on 1970-06-26 (declination.py)
MAP_SCALE_MI_PER_IN = 6.4  # stated scale of the Phillips 66 inset
MI = 1609.344              # meters per statute mile

# Homophones per letter in Zodiac's Z408 key. Letters not listed had one symbol.
Z408_HOMOPHONES = {c: 1 for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
Z408_HOMOPHONES.update({"E": 7, "A": 6, "S": 6, "T": 6, "I": 5, "O": 5, "N": 4,
                        "F": 3, "L": 3, "R": 3, "D": 2, "H": 2, "W": 2})


def repeat_groups(cipher):
    """Map each symbol that occurs more than once to its 0-based positions."""
    positions_by_symbol = {}
    for i, symbol in enumerate(cipher):
        positions_by_symbol.setdefault(symbol, []).append(i)
    return {s: p for s, p in positions_by_symbol.items() if len(p) > 1}


Z32_REPEATS = repeat_groups(Z32)


def fits(plaintext, cipher=Z32):
    """True if every repeated symbol in the cipher gets the same letter."""
    if len(plaintext) != len(cipher):
        return False
    for positions in repeat_groups(cipher).values():
        if len({plaintext[i] for i in positions}) != 1:
            return False
    return True


# WGS-84 ellipsoid: semi-major axis, flattening, semi-minor axis.
_A = 6378137.0
_F = 1 / 298.257223563
_B = _A * (1 - _F)


def vincenty_inverse(p1, p2):
    """Geodesic distance (m) and initial true bearing (deg) from p1 to p2.

    Variable names follow Vincenty (1975)."""
    lat1, lon1 = map(math.radians, p1)
    lat2, lon2 = map(math.radians, p2)
    L = lon2 - lon1
    U1 = math.atan((1 - _F) * math.tan(lat1))
    U2 = math.atan((1 - _F) * math.tan(lat2))
    sinU1, cosU1, sinU2, cosU2 = math.sin(U1), math.cos(U1), math.sin(U2), math.cos(U2)
    lam = L
    for _ in range(200):
        sinlam, coslam = math.sin(lam), math.cos(lam)
        sin_sigma = math.hypot(cosU2 * sinlam, cosU1 * sinU2 - sinU1 * cosU2 * coslam)
        cos_sigma = sinU1 * sinU2 + cosU1 * cosU2 * coslam
        sigma = math.atan2(sin_sigma, cos_sigma)
        sin_alpha = cosU1 * cosU2 * sinlam / sin_sigma
        cos2_alpha = 1 - sin_alpha ** 2
        cos2sm = cos_sigma - 2 * sinU1 * sinU2 / cos2_alpha if cos2_alpha else 0.0
        C = _F / 16 * cos2_alpha * (4 + _F * (4 - 3 * cos2_alpha))
        lam_prev = lam
        lam = L + (1 - C) * _F * sin_alpha * (
            sigma + C * sin_sigma * (cos2sm + C * cos_sigma * (-1 + 2 * cos2sm ** 2)))
        if abs(lam - lam_prev) < 1e-12:
            break
    u2 = cos2_alpha * (_A ** 2 - _B ** 2) / _B ** 2
    A = 1 + u2 / 16384 * (4096 + u2 * (-768 + u2 * (320 - 175 * u2)))
    B = u2 / 1024 * (256 + u2 * (-128 + u2 * (74 - 47 * u2)))
    d_sigma = B * sin_sigma * (cos2sm + B / 4 * (
        cos_sigma * (-1 + 2 * cos2sm ** 2)
        - B / 6 * cos2sm * (-3 + 4 * sin_sigma ** 2) * (-3 + 4 * cos2sm ** 2)))
    dist = _B * A * (sigma - d_sigma)
    az = math.atan2(cosU2 * math.sin(lam), cosU1 * sinU2 - sinU1 * cosU2 * math.cos(lam))
    return dist, math.degrees(az) % 360


def ccw_from_magnetic_north_deg(true_bearing_deg, declination_deg=DECLINATION_DEG):
    """Angle counterclockwise from magnetic north, in [0, 360)."""
    magnetic_bearing = (true_bearing_deg - declination_deg) % 360
    return (-magnetic_bearing) % 360


def site_distance_bearing(name):
    """Distance in miles and true bearing in degrees from the summit to a site."""
    dist_m, bearing_deg = vincenty_inverse(SUMMIT, SITES[name])
    return dist_m / MI, bearing_deg


def to_plane(dist_mi, true_bearing_deg):
    """East and north offsets in miles on an azimuthal-equidistant plane
    centered on the summit. Within 45 mi the distortion is far below 0.45 mi."""
    t = math.radians(true_bearing_deg)
    return dist_mi * math.sin(t), dist_mi * math.cos(t)
