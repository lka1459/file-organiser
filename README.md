# File Organiser 📂

A simple Python script that organises files into folders based on their file type.

## Features
- Detects file type based on extension
- Automatically moves files into:
  - Images
  - Video
  - Audio
  - Text
- Creates folders if they don’t exist

## How It Works
1. User inputs a file path
2. Program checks the file extension
3. File is moved into the appropriate folder

## How to Run
1. Make sure Python is installed
2. Run:
   python main.py

3. Enter the file path when prompted

## Example
Input:
Enter the file path: example.txt

Output:
The file "example.txt" was identified as a Text file.
Successfully moved "example.txt" to the Text folder.

## Technologies Used
- Python
- os
- shutil
- pathlib