

import os
import shutil
import tkinter as tk
from tkinter import filedialog

def move_jpg_files(source_folder, destination_folder):
    # Create destination folder if it doesn't already exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"Created destination folder: {destination_folder}")

    moved_count = 0

    # Loop through everything in the source folder
    for filename in os.listdir(source_folder):
        source_path = os.path.join(source_folder, filename)

        # Only process files (skip subfolders) that end with .jpg or .jpeg
        if os.path.isfile(source_path) and filename.lower().endswith((".jpg", ".jpeg")):
            destination_path = os.path.join(destination_folder, filename)
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename}")
            moved_count += 1

    print(f"\nDone. {moved_count} .jpg file(s) moved to '{destination_folder}'.")


if __name__ == "__main__":
    # Hide the empty root tkinter window (we only want the dialog popups)
    root = tk.Tk()
    root.withdraw()

    # Popup 1: ask the user to choose the SOURCE folder
    print("Please select the SOURCE folder (where your .jpg files are)...")
    source_folder = filedialog.askdirectory(title="Select SOURCE folder (contains .jpg files)")

    if not source_folder:
        print("No source folder selected. Exiting.")
        exit()

    # Popup 2: ask the user to choose the DESTINATION folder
    print("Please select the DESTINATION folder (where .jpg files will be moved)...")
    destination_folder = filedialog.askdirectory(title="Select DESTINATION folder")

    if not destination_folder:
        print("No destination folder selected. Exiting.")
        exit()

    print(f"\nSource: {source_folder}")
    print(f"Destination: {destination_folder}\n")

    move_jpg_files(source_folder, destination_folder)