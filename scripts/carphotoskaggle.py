import os
import shutil
import kagglehub

# Download latest version
download_path = kagglehub.dataset_download("prondeau/the-car-connection-picture-dataset")

# Specify the target directory
TARGET_DIR = "/Users/maksrogala/learningdjango/static/car_photos"
os.makedirs(TARGET_DIR, exist_ok=True)

# Move all files from download_path to TARGET_DIR
for item in os.listdir(download_path):
    s = os.path.join(download_path, item)
    d = os.path.join(TARGET_DIR, item)
    if os.path.isdir(s):
        shutil.move(s, d)
    else:
        shutil.move(s, d)

print("Dataset files moved to:", TARGET_DIR)