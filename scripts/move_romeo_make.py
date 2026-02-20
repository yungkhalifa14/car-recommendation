# This script moves the word 'Romeo' from the 'model' column to the 'make' column in CarDB_fixed.csv,
# and adds a single space before 'Romeo' in the 'make' column.
import csv
import os

input_path = 'data/CarDB_fixed.csv'
temp_path = 'data/CarDB_fixed_temp.csv'

with open(input_path, newline='', encoding='utf-8') as infile, \
     open(temp_path, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    header = next(reader)
    # Find the indices for 'make' and 'model'
    make_idx = header.index('make')
    model_idx = header.index('model')
    writer.writerow(header)
    for row in reader:
        if len(row) > max(make_idx, model_idx):
            if 'Romeo' in row[model_idx]:
                row[model_idx] = row[model_idx].replace('Romeo', '').strip()
                if 'Romeo' not in row[make_idx]:
                    row[make_idx] = row[make_idx] + ' Romeo'
                else:
                    # Ensure only one 'Romeo' and with a space
                    row[make_idx] = row[make_idx].replace('Romeo', '').strip() + ' Romeo'
        writer.writerow(row)

os.replace(temp_path, input_path)
print("Moved 'Romeo' from 'model' to 'make' column.")
