from datetime import datetime


def checksum(line):
    if line[0] == '$':
        data = line[1:]
    else:
        return False
    if '*' in data:
        csum = data.split('*')[1].rstrip('\n')
        data = data.split('*')[0]
    else:
        return False

    checksum = 0
    for char in data:
        checksum ^= ord(char)
    checksum = f'{checksum:02X}'

    return (checksum == csum)

def get_time(line):
    data = line.split(',')[1]
    time = datetime.strptime(data, "%H%M%S.%f").time()

    return time

def get_coordinates(line):
    lat = float(line.split(',')[2])
    lat_dir = line.split(',')[3]
    lon = float(line.split(',')[4])
    lon_dir = line.split(',')[5]
    lat_int = int(lat // 100)
    lat_fract = lat % 100
    lat_fract = lat_fract / 60
    lattitude = lat_int + lat_fract
    if lat_dir == 'S':
        lattitude *= -1
    lon_int = int(lon // 100)
    lon_fract = lon % 100
    lon_fract = lon_fract / 60
    lonitude = lon_int + lon_fract
    if lon_dir == 'W':
        lonitude *= -1
    return [lattitude, lonitude]


def get_quality(line):
    qual = int(line.split(',')[6])
    return qual

def get_sat_num(line):
    sat_num = int(line.split(',')[7])
    return sat_num

def get_HDOP(line):
    HDOP = line.split(',')[8]
    return HDOP