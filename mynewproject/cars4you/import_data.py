import pandas as pd
from django.contrib.auth.models import User
from .models import Car

# Read CSV file into a DataFrame
csv_file_path = 'cartable.csv'
df = pd.read_csv(csv_file_path)


# Iterate through the DataFrame and create model instances
for index, row in df.iterrows():
    car = Car(
        
    )