import csv
import os

# Params: Filename
# Returns: List(str) headers, List(str) rows
# Purpose: Parse CSV file
def read_csv(filename):
    if(not os.path.isfile(filename)):
       return None

    with open(filename, mode='r') as file:
        data = csv.reader(file)
        # First row of the file only, which is the headers (gets removed from data)
        headers = next(data)
        # Remaining rows containing the records split into a list of strings
        rows = list(data)
        return headers, rows

# Params: Rows array
# Returns: Single integer, count of rows
# Purpose: Count rows
def record_count(rows):
    return len(rows)