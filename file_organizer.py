
# CodeAlpha Internship - Task 3
# JPG File Organizer

import os
import shutil

# Define source and destination folders
source_folder = "source_images"
destination_folder = "organized_images"

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Check whether source folder exists
if not os.path.exists(source_folder):
    print("Source folder does not exist!")
else:
    # Get all JPG files from the source folder
    jpg_files = [
        file for file in os.listdir(source_folder)
        if file.lower().endswith(".jpg")
        and os.path.isfile(os.path.join(source_folder, file))
    ]

    if not jpg_files:
        print("No JPG files found in the source folder.")

    else:
        moved_count = 0

        # Move JPG files to destination folder
        for file in jpg_files:
            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            # Avoid overwriting files with the same name
            if os.path.exists(destination_path):
                print(f"Skipped: {file} already exists in destination.")
                continue

            shutil.move(source_path, destination_path)
            print(f"Moved: {file}")
            moved_count += 1

        print("\nFile organization completed!")
        print(f"Total JPG files moved: {moved_count}")
