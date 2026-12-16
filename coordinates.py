def transform_coord(coordlist):
    lat = coordlist[0]
    lat_dir = coordlist[1]
    long = coordlist[2]
    long_dir = coordlist[3]
    lat_int = int(lat // 100)
    lat_fract = lat % 100
    lat_fract = lat_fract / 60
    lattitude = lat_int + lat_fract
    if lat_dir == 'S':
        lattitude *= -1
    long_int = int(long // 100)
    long_fract = long % 100
    long_fract = long_fract / 60
    longitude = long_int + long_fract
    if long_dir == 'W':
        longitude *= -1
    return [lattitude, longitude]