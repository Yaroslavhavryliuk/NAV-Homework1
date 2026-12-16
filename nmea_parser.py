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
    long = float(line.split(',')[4])
    long_dir = line.split(',')[5]
    return [lat, lat_dir, long, long_dir]

def get_quality(line):
    qual = int(line.split(',')[6])
    return qual

def get_sat_num(line):
    sat_num = int(line.split(',')[7])
    return sat_num

def get_HDOP(line):
    HDOP = line.split(',')[8]
    return HDOP