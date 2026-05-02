import os
import shutil

folder_path = "Messy_Desk"
files = os.listdir(folder_path)

for file in files:
    start_path = folder_path +"/" + file

    if file.endswith(".jpg"):
        os.makedirs(folder_path + "/Images", exist_ok=True)
        shutil.move(start_path, folder_path + "/Images")
        print("Image Folder Ready!")
    elif file.endswith(".pdf"):
        os.makedirs(folder_path + "/Documents", exist_ok=True)
        shutil.move(start_path, folder_path + "/Documents")
        print("Document Folder Ready!")
    elif file.endswith(".txt"):
        os.makedirs(folder_path + "/Notes", exist_ok=True)
        shutil.move(start_path, folder_path + "/Notes")
        print("Notes Folder Ready!")