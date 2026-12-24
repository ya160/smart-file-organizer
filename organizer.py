from pathlib import Path
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav", ".ogg"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".json"],
}

def organize_folder(folder_path: str):
    target_dir = Path(folder_path)
    if not target_dir.exists():
        print("Folder not found!")
        return

    moved_count = 0
    for item in target_dir.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for category, extensions in FILE_TYPES.items():
                if ext in extensions:
                    dest_folder = target_dir / category
                    dest_folder.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_folder / item.name))
                    print(f"Moved: {item.name} -> {category}/")
                    moved_count += 1
                    break

    print(f"Done! Organized {moved_count} files.")

if __name__ == "__main__":
    path = input("Enter the full path of the folder to organize: ")
    organize_folder(path)
