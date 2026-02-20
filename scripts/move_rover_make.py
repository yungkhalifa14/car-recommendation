# This script moves the word 'Rover' from the 'model' column to the 'make' column in CarDB_fixed.csv,
# and adds a single space before 'Rover' in the 'make' column.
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
            if 'Rover' in row[model_idx]:
                row[model_idx] = row[model_idx].replace('Rover', '').strip()
                if 'Rover' not in row[make_idx]:
                    row[make_idx] = row[make_idx] + ' Rover'
                else:
                    # Ensure only one 'Rover' and with a space
                    row[make_idx] = row[make_idx].replace('Rover', '').strip() + ' Rover'
        writer.writerow(row)

os.replace(temp_path, input_path)
print("Moved 'Rover' from 'model' to 'make' column.")
