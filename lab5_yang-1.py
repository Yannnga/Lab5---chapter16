import csv
from matplotlib import pyplot as plt
from datetime import datetime

filename = 'OHUR.csv'

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row)