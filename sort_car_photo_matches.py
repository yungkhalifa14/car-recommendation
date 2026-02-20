import csv

input_path = "data/car_photo_matches.csv"
output_path = "data/car_photo_matches_sorted.csv"

with open(input_path, newline='', encoding='utf-8') as infile:
    reader = list(csv.reader(infile))
    header, rows = reader[0], reader[1:]
    rows.sort(key=lambda x: x[0].lower())

with open(output_path, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(header)
    writer.writerows(rows)

print(f"Sorted and saved to {output_path}")
