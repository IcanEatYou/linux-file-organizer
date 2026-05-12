from pathlib import Path
import shutil

# Folder to organize
SOURCE_FOLDER = Path.home() / "Downloads"

# File type categories
FILE_TYPES = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "videos": [".mp4", ".mkv", ".mov"],
    "documents": [".pdf", ".docx", ".txt", ".pptx"],
    "music": [".mp3", ".wav"],
    "archives": [".zip", ".tar", ".gz"],
}

def organize_files():
    if not SOURCE_FOLDER.exists():
        print(f"Folder not found: {SOURCE_FOLDER}")
        return

    for file in SOURCE_FOLDER.iterdir():

        # Skip directories
        if file.is_dir():
            continue

        moved = False

        for category, extensions in FILE_TYPES.items():

            if file.suffix.lower() in extensions:

                target_folder = SOURCE_FOLDER / category
                target_folder.mkdir(exist_ok=True)

                destination = target_folder / file.name

                shutil.move(str(file), str(destination))

                print(f"Moved: {file.name} -> {category}/")

                moved = True
                break

        # Uncategorized files
        if not moved:
            other_folder = SOURCE_FOLDER / "others"
            other_folder.mkdir(exist_ok=True)

            destination = other_folder / file.name

            shutil.move(str(file), str(destination))

            print(f"Moved: {file.name} -> others/")

if __name__ == "__main__":
    organize_files()
