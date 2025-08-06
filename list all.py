import os

for filename in os.listdir():
    if filename.endswith(".txt") and os.path.isfile(filename):
        print(filename)