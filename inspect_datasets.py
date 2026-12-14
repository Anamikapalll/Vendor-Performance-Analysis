
import csv
import os
import glob

data_folder = "data"

for file_path in glob.glob(os.path.join(data_folder, "*.csv")):
    print("\n" + "=" * 60)
    print("Dataset:", os.path.basename(file_path))

    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        columns = next(reader, [])

    print("Columns:", columns)
