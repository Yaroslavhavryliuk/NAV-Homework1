import csv
import nmea_parser
import utils
import visualization


def write_to_csv(csv_name, csv_header, csv_data):
    with open(csv_name, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_header)
        writer.writeheader()
        writer.writerows(csv_data)

def parse_file(infile, outfile):
    file = open(infile, "r")
    csv_header = ["line", "result", "reason", "time", "lattitude", "longitude", "quality", "sattelite number", "HDOP"]
    csv_data = []
    line_num = 0
    for line in file:
        line_num += 1
        correct_sum = nmea_parser.checksum(line)
        time = nmea_parser.get_time(line)
        coords = nmea_parser.get_coordinates(line)
        lat = coords[0]
        lon = coords[1]
        quality = nmea_parser.get_quality(line)
        sat_num = nmea_parser.get_sat_num(line)
        hdop = nmea_parser.get_HDOP(line)
        result = "Correct"
        reason = ""
        if not correct_sum:
            result = 'Fail'
            reason = "Incorrect checksum"
        if not quality:
            result = 'Fail'
            reason = "Quality is 0"
        csv_data.append({"line": line_num, "result": result, "reason": reason, "time": time, "lattitude": lat,
                         "longitude": lon, "quality": quality, "sattelite number": sat_num, "HDOP": hdop})

    write_to_csv(outfile, csv_header, csv_data)
    file.close()

def parse_csv(csv_name):
    plot_data = {}
    plot_data["time"] = []
    plot_data["north"] = []
    plot_data["east"] = []
    with open(csv_name, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        start_time = 0
        for row in reader:
            result = row["result"]
            if result == "Fail":
                continue
            time = row["time"]
            if not start_time:
                start_time = time
            seconds = utils.time_from_start(start_time, time)
            lat = float(row["lattitude"])
            lon = float(row["longitude"])
            north, east = utils.transform_coords(lat, lon)
            plot_data["time"].append(seconds)
            plot_data["north"].append(north)
            plot_data["east"].append(east)
    return plot_data

def print_result(plot_analyze):
    print("Suspicious points:")
    print(plot_analyze["suspicious_points"])
    print("Suspicious intervals:")
    print(plot_analyze["suspicious_intervals"])
    print("Gaps:")
    print(plot_analyze["gaps"])



def main():
    parse_file("gnss_log.txt", "gnss_result.csv")
    plot_data = parse_csv("gnss_result.csv")
    plot_analyze = visualization.build_plot(plot_data)
    print_result(plot_analyze)
    return 0


if __name__ == "__main__":
    main()