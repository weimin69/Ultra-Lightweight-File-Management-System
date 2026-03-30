import os

def find_files(folder, keyword):
    for root, dirs, files in os.walk(folder):
        for file in files:
            if keyword in file:
                print(os.path.join(root, file))