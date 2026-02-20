# This script modifies the last two columns in CarDB_fixed.csv so that their values are thousand-separated by a single space.
import csv
import os

def format_thousands(val):
    try:
        # Remove any existing spaces, commas, or formatting
        val = val.replace(' ', '').replace(',', '')
        # Try to convert to int or float
        if '.' in val:
            num = float(val)
            # Format with space as thousand separator, keep decimals
            return '{:,.2f}'.format(num).replace(',', ' ').replace('.00', '')
        else:
            num = int(val)
            return '{:,}'.format(num).replace(',', ' ')
    except Exception:
        return val  # Return as is if not a number

input_path = 'data/CarDB_fixed.csv'
temp_path = 'data/CarDB_fixed_temp.csv'

with open(input_path, newline='', encoding='utf-8') as infile, \
     open(temp_path, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    header = next(reader)
    writer.writerow(header)
    for row in reader:
        if len(row) >= 2:
            row[-2] = format_thousands(row[-2])
            row[-1] = format_thousands(row[-1])
        writer.writerow(row)

# Replace the original file with the modified one
os.replace(temp_path, input_path)
print('CSV columns formatted successfully.')
