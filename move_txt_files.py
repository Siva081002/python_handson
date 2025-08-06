import os
import shutil

reports_dir = "reports"

# Step 1: Create reports folder if it doesn't exist
if not os.path.exists(reports_dir):
    os.mkdir(reports_dir)
    print("'reports' folder created.")
else:
    print("'reports' folder already exists.")

# Step 2: Loop through current directory and find all '.txt' files
for file in os.listdir():
    if file.endswith(".txt") and os.path.isfile(file):
        print(f"Found .txt file: {file}")
        
        # Step 3: Move to reports/
        shutil.move(file, os.path.join(reports_dir, file))
        print(f"Moved '{file}' to '{reports_dir}/'")