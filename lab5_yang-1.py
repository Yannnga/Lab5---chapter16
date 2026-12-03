import csv
from matplotlib import pyplot as plt
from datetime import datetime

filename = 'OHUR.csv'

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row)
    
    for index, column_header in enumerate(header_row):
        print(index, column_header)

    dates = []
    unemployment_rates = []
    
    for row in reader:
        dates.append(row[0])
        unemployment_rates.append(row[1])

    print(dates)
    print(unemployment_rates)
