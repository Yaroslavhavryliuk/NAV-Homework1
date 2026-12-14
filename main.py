import nmea_parser

def main():
    file = open("gnss_log.txt", "r")
    for line in file:
        correct_sum = nmea_parser.checksum(line)
        datatime = nmea_parser.get_time(line)
        coords = nmea_parser.get_coordinates(line)
        sat_num = nmea_parser.get_sat_num(line)
        print(sat_num)
    file.close()


if __name__ == "__main__":
    main()