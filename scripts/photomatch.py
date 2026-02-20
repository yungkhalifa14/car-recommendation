import os
import csv
from fuzzywuzzy import fuzz

# Paths
CAR_PHOTOS_DIR = "/Users/maksrogala/learningdjango/static/car_photos"
CSV_PATH = "/Users/maksrogala/learningdjango/data/CarDB_fixed.csv"
MATCHES_PATH = "/Users/maksrogala/learningdjango/car_photo_matches.csv"

# Read (make, model) pairs from CSV
make_model_pairs = []
with open(CSV_PATH, newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)
    for row in reader:
        if len(row) >= 2:
            make = row[0].strip().lower().replace(' ', '')
            model = row[1].strip().lower().replace(' ', '')
            if make and model:
                make_model_pairs.append((make, model))

# Prepare to write matches
matches = []

# Fuzzy match threshold (0-100, higher is stricter)
THRESHOLD = 80

# Check each photo file
for filename in os.listdir(CAR_PHOTOS_DIR):
    file_path = os.path.join(CAR_PHOTOS_DIR, filename)
    if os.path.isfile(file_path):
        fname = filename.lower().replace(' ', '')
        best_score = 0
        best_match = None
        for make, model in make_model_pairs:
            target = make + model
            score = fuzz.partial_ratio(target, fname)
            if score > best_score:
                best_score = score
                best_match = (make, model)
        if best_score >= THRESHOLD and best_match:
            matches.append([filename, best_match[0], best_match[1], best_score])

# Write matches to file
with open(MATCHES_PATH, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['filename', 'make', 'model', 'score'])
    writer.writerows(matches)

