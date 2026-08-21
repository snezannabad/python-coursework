# CSV to JSON Converter

Reads tabular data from a CSV file and writes it as a formatted JSON array.

## Approach
`csv.DictReader` reads each CSV row into a dictionary keyed by column header. The collected rows are serialized to JSON with `json.dump`, using 4-space indentation for readability and `ensure_ascii=False` to keep non-Latin characters (e.g. Cyrillic) readable in the output rather than escaped.

## How to run
Place an `input.csv` file in the same folder, then run:

## Result
Produces `output.json` — the same data as the input CSV, restructured as a list of JSON objects, one per row.
