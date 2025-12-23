import os
import shutil

SOURCE_FOLDER = r"C:\Users\hp\Documents\fileOrganizerDemo"

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}

def get_folder_name(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension in extensions:
            return folder
    return "Others"

def create_folder(folder_name):
    folder_path = os.path.join(SOURCE_FOLDER, folder_name)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)
    return folder_path

def organize_files():
    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file)

        if os.path.isfile(file_path):
            _, extension = os.path.splitext(file)
            folder_name = get_folder_name(extension.lower())
            dest_folder = create_folder(folder_name)
            shutil.move(file_path, dest_folder)

if __name__ == "__main__":
    organize_files()
    print("Files organized successfully.")