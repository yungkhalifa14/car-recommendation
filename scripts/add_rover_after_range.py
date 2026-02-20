# This script adds the word 'Rover' in the 'model' column after the word 'Range' in CarDB_fixed.csv.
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
            if 'Range' in model_val and 'Range Rover' not in model_val:
                # Insert 'Rover' after 'Range' (with a space)
                model_val = model_val.replace('Range', 'Range Rover', 1)
                row[model_idx] = model_val
        writer.writerow(row)

os.replace(temp_path, input_path)
print("Added 'Rover' after 'Range' in 'model' column.")
