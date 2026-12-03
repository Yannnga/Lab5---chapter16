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
        current_date = datetime.strptime(row[0], '%Y-%m-%d')
        unemployment_rate = float(row[1])
        
        dates.append(current_date)
        unemployment_rates.append(unemployment_rate)

    print(dates)
    print(unemployment_rates)

fig = plt.figure(dpi=128, figsize=(8, 5))

plt.plot(dates, unemployment_rates, c='blue')
plt.title("Ohio Unemployment (Month): 1976 - 2022", fontsize=20)
plt.xlabel("Date", fontsize=16)
plt.ylabel("Unemp Rate", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=12)
plt.show()
