import os
import shutil

source = "downloads"  # change path

file_types = {
    "Images": [".png", ".jpg", ".jpeg"],
    "Docs": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"]
}

for file in os.listdir(source):
    path = os.path.join(source, file)

    if os.path.isfile(path):
        ext = os.path.splitext(file)[1].lower()

        for folder, extensions in file_types.items():
            if ext in extensions:
                dest_folder = os.path.join(source, folder)
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(path, os.path.join(dest_folder, file))