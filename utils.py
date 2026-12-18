from math import radians, cos
from datetime import datetime

def transform_coords(lat, lon):
    lat0 = 50.0
    lon0 = 30.0
    north = (lat - lat0) * 111320
    east = (lon - lon0) * 111320 * cos(radians(lat0))
    return north, east

def time_from_start(start_time, time):
    fmt = "%H:%M:%S"
    s_t = datetime.strptime(start_time, fmt)
    t = datetime.strptime(time, fmt)
    diff_sec = int((t - s_t).total_seconds())
    return diff_sec
