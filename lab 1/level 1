import csv
from io import StringIO

def parse_csv(data: str) -> list[dict]:
    reader = csv.DictReader(StringIO(data))
    return list(reader)
