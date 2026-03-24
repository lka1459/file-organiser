#Import Python Libraries
import os
import shutil
from pathlib import Path
from typing import List, Dict, Any

#Defines the new organisation directories
newpath: str = 'OrganisedFiles'
subfolders: List[str] = ["Images", "Video", "Audio", "Text"]

#Checks and creates the new directorires (if necessary)
if not os.path.exists(newpath):
    for name in subfolders:
        os.makedirs(f"OrganisedFiles/{name}")
    print("Directory has been completed")
else:
    print(f"Directory already exists: {newpath}")

userFile = Path(input("Enter the file path of a file: ")) #Ask for the file

#File scanner function
def fileScanner(e: Path) -> None:
    textFile: List[str] = [".txt", ".asc", ".doc", ".docx", ".pdf", ".md"]
    audioFile: List[str] = [".mp3", ".aac", ".wma"]
    videoFile: List[str] = [".mp4", ".mov", ".avi", ".qt"]
    imageFile: List[str] = [".png", ".jpg", ".gif", ".bmp"]

#Defines all file information (for loop)
    file_information: List[Dict[str, Any]] = [{
        'fileType': "Text",
        'fileTypeList': textFile,
        'folderPath': r"OrganisedFiles\Text",
    },
    {
        'fileType': "Audio",
        'fileTypeList': audioFile,
        'folderPath': r'OrganisedFiles\Audio',
    },
    {
        'fileType': "Video",
        'fileTypeList': videoFile,
        'folderPath': r'OrganisedFiles\Video',
    },
    {
        'fileType': "Image",
        'fileTypeList': imageFile,
        'folderPath': r'OrganisedFiles\Images',
    }]

#Checks if the file extension can be found, moves it into the right directory
    for file in file_information:
        if e.suffix in file['fileTypeList']:
            print(f'The file "{e}" was identified as a {file["fileType"]} file.')
            try:
                os.listdir(file['folderPath'])
            except:
                print(f'Failed to move "{e}" to the {file["fileType"]} folder.')
            else:
                dest = shutil.move(e, file['folderPath'])
                print(f'Successfully moved "{e}" to the {file["fileType"]} folder.')       
    
fileScanner(userFile)