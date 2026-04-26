import os
import shutil

path = input("Enter Path: ")

files = os.listdir(path)

for file in files:
    filename, extension = os.path.splitext(file)
    print("Found file: " + filename + " with extension: " + extension)

    if extension == ".pdf":
        target_folder = os.path.join(path, "PDF_Documents")

        if not os.path.exists(target_folder):
            os.makedirs(target_folder)

            shutil.move(os.path.join(path, file), os.path.join(target_folder, file))