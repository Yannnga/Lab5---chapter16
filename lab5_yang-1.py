import csv
from matplotlib import pyplot as plt
from datetime import datetime

filename = 'OHUR.csv'

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    
    for index, column_header in enumerate(header_row):
        if column_header == 'DATE':
            date_index = index
        elif column_header == 'OHUR':
            unemployment_index = index
        

    dates, unemployment_rates = [], []

    for row in reader:
        try:
            current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
            unemployment_rate = float(row[unemployment_index])
        except ValueError:
            continue
        else:
            dates.append(current_date)
            unemployment_rates.append(unemployment_rate)

fig = plt.figure(dpi=128, figsize=(8, 5))

plt.plot(dates, unemployment_rates, c='blue')
plt.title("Ohio Unemployment (Month): 1976 - 2022", fontsize=20)
plt.xlabel("Date", fontsize=16)
fig.autofmt_xdate()
plt.ylabel("Unemp Rate", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=12)

plt.savefig('ohio_unemployment.png')
plt.show()
