from math import radians, cos

def transform_coords(lat, lon):
    lat0 = 50.0
    lon0 = 30.0
    north = (lat - lat0) * 111320
    east = (lon - lon0) * 111320 * cos(radians(lat0))
    return north, east
