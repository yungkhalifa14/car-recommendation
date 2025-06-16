import csv
import os
import re
import urllib.parse

# Path to your CSV file (update if needed)
CSV_PATH = os.path.join(os.path.dirname(__file__), '../data/CarDB_fixed.csv')
# Output: list of (make, model, normalized_filename, google_images_url)
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'car_image_links.txt')

# Normalization function (matches your JS logic)
def normalize(s):
    s = s.lower()
    s = (s.replace('ą', 'a').replace('ć', 'c').replace('ę', 'e').replace('ł', 'l')
           .replace('ń', 'n').replace('ó', 'o').replace('ś', 's').replace('ź', 'z').replace('ż', 'z'))
    s = re.sub(r'[^a-z0-9]+', '_', s)
    s = re.sub(r'^_+|_+$', '', s)
    return s

def main():
    seen = set()
    rows = []
    with open(CSV_PATH, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            make = row['make'].strip()
            model = row['model'].strip()
            key = (make, model)
            if key in seen:
                continue
            seen.add(key)
            norm_make = normalize(make)
            norm_model = normalize(model)
            filename = f'{norm_make}_{norm_model}_1.jpg'
            search_phrase = f'{make} {model}'
            google_url = f'https://www.google.com/search?tbm=isch&q={urllib.parse.quote(search_phrase)}'
            rows.append((make, model, filename, google_url))
    # Write output
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as out:
        for make, model, filename, url in rows:
            out.write(f'{make}\t{model}\t{filename}\t{url}\n')
    print(f'Wrote {len(rows)} car image search links to {OUTPUT_PATH}')

if __name__ == '__main__':
    main()
