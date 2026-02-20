# This script removes a single space in the 'model' column after the word 'Rover' in CarDB_fixed.csv.
import csv
import os

input_path = 'data/CarDB_fixed.csv'
temp_path = 'data/CarDB_fixed_temp.csv'

with open(input_path, newline='', encoding='utf-8') as infile, \
     open(temp_path, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    header = next(reader)
    model_idx = header.index('model')
    writer.writerow(header)
    for row in reader:
        if len(row) > model_idx:
            model_val = row[model_idx]
            # Remove a single space after 'Rover'
            model_val = model_val.replace('Rover ', 'Rover')
            row[model_idx] = model_val
        writer.writerow(row)

os.replace(temp_path, input_path)
print("Removed single space after 'Rover' in 'model' column.")
