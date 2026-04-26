import os
import shutil

path = input("Enter Path: ")
files = os.listdir(path)

def move_file(file_name, folder_name):
    target_folder = os.path.join(path, folder_name)

    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    shutil.move(os.path.join(path, file_name), os.path.join(target_folder, file_name))
    print(f"--> Moved {file_name} to {folder_name}")

for file in files:
    if os.path.isdir(os.path.join(path, file)):
        continue

    filename, extension = os.path.splitext(file)
    extension = extension.lower() 

    if extension == ".pdf":
        move_file(file, "PDF_Documents")
    
    elif extension in [".png", ".jpg", ".jpeg", ".gif"]:
        move_file(file, "Images")
        
    elif extension in [".mp4", ".mov", ".avi"]:
        move_file(file, "Videos")

    elif extension in [".zip", ".rar", ".7z"]:
        move_file(file, "Archives")