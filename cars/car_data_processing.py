import pandas as pd
import os

def get_car_details_dict():
    """
    Reads car_details.csv and returns a dict with (make, model) as key and details as value.
    """
    csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data/car_details.csv'))
    df = pd.read_csv(csv_path)
    details_dict = {}
    for _, row in df.iterrows():
        key = (str(row['make']).strip(), str(row['model']).strip())
        details_dict[key] = row.to_dict()
    return details_dict

if __name__ == "__main__":
    d = get_car_details_dict()
    print(list(d.items())[:3])
