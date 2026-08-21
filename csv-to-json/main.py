"""Convert a CSV file into a formatted JSON file."""
import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def convert_csv_to_json() -> None:
    """Read all rows from the input CSV and write them as a JSON array."""
    data = []
    with open(INPUT_FILENAME, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)

    with open(OUTPUT_FILENAME, 'w') as jsonfile:
        json.dump(data, jsonfile, indent=4, ensure_ascii=False)


if __name__ == '__main__':
    convert_csv_to_json()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
