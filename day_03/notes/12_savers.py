import csv
import json


class JSONSaver:
    def save(self, data):
        with open("output.json", "w") as file:
            json.dump(data, file, indent=4)


class TextSaver:
    def save(self, data):
        with open("output.txt", "w") as file:
            for key, value in data.items():
                file.write(f"{key}: {value}\n")


class CSVSaver:
    def save(self, data):
        with open("output.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(data.keys())
            writer.writerow(data.values())


event = {"type": "Error", "message": "server crashed"}
savers = [JSONSaver(), TextSaver(), CSVSaver()]

for saver in savers:
    saver.save(event)
