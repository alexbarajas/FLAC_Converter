import os
import subprocess
import time
from pathlib import Path


def find_flac_files(root_folder):
    """Find all FLAC files recursively in all subfolders."""
    root_path = Path(root_folder)

    return list(root_path.rglob('*.flac'))


def open_flac_with_xld(flac_file):
    """Open FLAC file with XLD in background."""
    try:
        subprocess.run(['open', '-g', '-a', 'XLD', str(flac_file)], check=True)
        print(f"Opened {flac_file.name} with XLD (background)")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error opening {flac_file.name}: {e}")
        return False


def quit_xld():
    """Quit XLD application."""
    try:
        subprocess.run(["killall", "XLD"], check=True)
        print("XLD quit successfully")
    except subprocess.CalledProcessError:
        print("Could not quit XLD (may not be running)")


def process_folder(root_folder):
    """Process all FLAC files in subfolders."""
    if not os.path.exists(root_folder):
        print(f"Error: Folder {root_folder} does not exist.")
        return

    flac_files = find_flac_files(root_folder)

    if not flac_files:
        print("No FLAC files found in subfolders.")
        return

    print(f"Found {len(flac_files)} FLAC files")

    for flac_file in flac_files:
        open_flac_with_xld(flac_file)

    # Wait 5 seconds per file for conversions to complete
    wait_time = len(flac_files) * 3
    print(f"Waiting {wait_time} seconds for conversions to complete...")
    time.sleep(wait_time)

    quit_xld()


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        ROOT_FOLDER = sys.argv[1]
    else:
        ROOT_FOLDER = "root_folder"  # Default path

    process_folder(ROOT_FOLDER)