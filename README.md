# CodeAlpha Task 3 – JPG File Organizer

## Project Description
This Python script automatically organizes JPG images by moving them from a source folder into a destination folder.

## Features
- Detects JPG files in the source folder.
- Automatically creates the destination folder if it does not exist.
- Moves JPG images into the destination folder.
- Skips files that already exist in the destination folder.
- Displays the total number of files moved.

## Technologies Used
- Python
- os module
- shutil module

## Project Structure
```text
CodeAlpha_TaskAutomation/
│
├── file_organizer.py
├── README.md
├── source_images/
└── organized_images/
```

## How to Run
1. Place JPG images inside the `source_images` folder.
2. Open the terminal in the project folder.
3. Run:

```bash
py file_organizer.py
```

4. The organized images will be moved into the `organized_images` folder.

## Sample Output
```text
Moved: images (1).jpg
Moved: images (2).jpg
Moved: images.jpg

File organization completed!
Total JPG files moved: 3
```

## Author
Karunyasri Donkina

## Internship
CodeAlpha Python Programming Internship