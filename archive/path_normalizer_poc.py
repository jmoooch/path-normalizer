# program that converts fiilenames to lowercase for a given file path
import os
import sys

def lowercase_filenames(folder_path):
    for root, dirs, files in os.walk(folder_path, topdown = False):
        # convert folder names to lowercase
        for directory in dirs:
            old_path = os.path.join(root, directory)
            new_path = os.path.join(root, directory.lower())
            os.rename(old_path, new_path)

        # convert file names to lowercase
        for file_name in files:
            old_path = os.path.join(root, file_name)
            new_path = os.path.join(root, file_name.lower())
            os.rename(old_path, new_path)

    # convert the root folder name to lowercase
    root_path, root_folder = os.path.split(folder_path)
    new_root_path = os.path.join(root_path, root_folder.lower())
    os.rename(folder_path, new_root_path)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <folder_path>")
        sys.exit(1)

    folder_path = sys.argv[1]
    lowercase_filenames(folder_path)
    print("File and folder names, including the root folder, converted to lowercase.")