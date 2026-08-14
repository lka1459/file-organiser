#Import Python Libraries
import os
import shutil
from pathlib import Path
from typing import List, Dict, Any

#Defines the new organisation directories
newpath: str = 'OrganisedFiles'
subfolders: List[str] = ["Images", "Video", "Audio", "Text", "Programs"]

folder_path = Path(input("Enter the file path of a file: ")) #Ask for the file

def script_assertion():
    """
    Catches basic errors and creates initial folder structure.
    """
    # Does the specified folder exist?
    if os.path.exists(folder_path):
        print(f"{folder_path} has been found.")
    else:
        raise FileNotFoundError(f"{folder_path} could not be found.")

#Checks and creates the new directorires (if necessary)
    if not os.path.exists(f"{folder_path}/OrganisedFiles"):
        for name in subfolders:
            os.makedirs(f"{folder_path}/OrganisedFiles/{name}")
        print("Directory has been completed")
    else:
        print(f"Directory already exists: {newpath}")

#File scanner function
def fileOrganiser() -> None:
    """
    Checks the file format and sorts each file accordingly.
    """
    textFile: List[str] = [".txt", ".asc", ".doc", ".docx", ".pdf", ".md"]
    audioFile: List[str] = [".mp3", ".aac", ".wma"]
    videoFile: List[str] = [".mp4", ".mov", ".avi", ".qt"]
    imageFile: List[str] = [".png", ".jpg", ".gif", ".bmp"]
    programFile: List[str] = [".py", ".ps1", ".ts", ".js", ".java"]

#Defines all file information (for loop)
    file_information: List[Dict[str, Any]] = [{
        'fileType': "Text",
        'fileTypeList': textFile,
        'folderPath': f"{folder_path}/OrganisedFiles/Text",
    },
    {
        'fileType': "Audio",
        'fileTypeList': audioFile,
        'folderPath': f'{folder_path}/OrganisedFiles/Audio',
    },
    {
        'fileType': "Video",
        'fileTypeList': videoFile,
        'folderPath': f'{folder_path}OrganisedFiles/Video',
    },
    {
        'fileType': "Image",
        'fileTypeList': imageFile,
        'folderPath': f'{folder_path}/OrganisedFiles/Images',
    }, {
        'fileType': "Program",
        'fileTypeList': programFile,
        'folderPath': f'{folder_path}/OrganisedFiles/Programs',
    }
    ]

#Checks if the file extension can be found, moves it into the right directory
    for folder in file_information:
        for file in folder_path.iterdir():
            if file.suffix in folder['fileTypeList']:
                print(f'The file "{file}" was identified as a {folder["fileType"]} file.')
                try:
                    shutil.move(file, folder['folderPath'])
                except:
                    print(f'Failed to move "{file}" to the {folder["fileType"]} folder. \n')
                else:
                    print(f'Successfully moved "{file}" to the {folder["fileType"]} folder. \n')       

def main():
    script_assertion()
    fileOrganiser()

main()