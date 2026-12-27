
import shutil
import logging
from pathlib import Path
import argparse

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Others": []
}


def organise_files(folder, dry_run=False):
    folder = Path(folder)

    if not folder.exists() or not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    log_file = folder / "organiser.log"

    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format="%(asctime)s - %(message)s",
        force=True
    )

    for file in folder.iterdir():
        if not file.is_file() or file.name == "organiser.log":
            continue

        category = "Others"

        for name, extensions in CATEGORIES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination_folder = folder / category
        destination = destination_folder / file.name

        if destination.exists():
            print(f"Skipped: {file.name} (already exists)")
            logging.warning("Skipped: %s", file.name)
            continue

        if dry_run:
            print(f"Would move: {file.name} -> {category}/")
        else:
            try:
                destination_folder.mkdir(exist_ok=True)
                shutil.move(str(file), str(destination))
                print(f"Moved: {file.name} -> {category}/")
                logging.info("Moved: %s -> %s", file.name, category)
            except OSError as error:
                print(f"Error moving {file.name}: {error}")
                logging.error("Error moving %s: %s", file.name, error)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organise files by file type"
    )
    parser.add_argument("folder", help="Folder to organise")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    args = parser.parse_args()
    organise_files(args.folder, args.dry_run)
