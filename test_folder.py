import os

folder_name = "test_folder"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"'{folder_name}' created.")
else:
    print(f"'{folder_name}' already exists.")