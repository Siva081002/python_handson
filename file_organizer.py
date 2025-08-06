import os
import shutil

# Step 1: Check if 'reports' folder exists
reports_dir = "reports"
if not os.path.exists(reports_dir):
    os.mkdir(reports_dir)
    print(f"Directory '{reports_dir}' created.")
else:
    print(f"Directory '{reports_dir}' already exists.")

# Step 2: Loop through files and find .txt files
for file in os.listdir():
    if file.endswith(".txt") and os.path.isfile(file):
        print("Found .txt file:", file)

        # Step 3: Move the file to 'reports' directory
        shutil.move(file, os.path.join(reports_dir, file))
        print(f"Moved '{file}' to '{reports_dir}'")