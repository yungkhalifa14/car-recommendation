import csv

input_file = '/Users/maksrogala/learningdjango/CarDB.csv'
output_file = '/Users/maksrogala/learningdjango/CarDb_fixed.csv'

def fix_hyphen_in_column_17(value):
    if '-' in value:
        parts = value.split('-')
        if len(parts[1]) == 5:
            parts[0] = parts[0][:-1] + '-' + parts[0][-1]
            return ''.join(parts)
    return value

with open(input_file, mode='r', newline='') as infile, open(output_file, mode='w', newline='') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    for row in reader:
        if len(row) > 16:
            row[16] = fix_hyphen_in_column_17(row[16])
        if row.count('5.0') < 10:
            writer.writerow(row)