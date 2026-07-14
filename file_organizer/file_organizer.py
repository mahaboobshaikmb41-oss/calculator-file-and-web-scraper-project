# File Organizer

import os
import shutil

# Step 1: Define the folder to organize
folder_path = input("Enter folder path to organize (e.g., C:\\python_projects): ")

# Check if folder exists
if not os.path.exists(folder_path):
    print("Error: Folder not found!")
    exit()

# Step 2: Get all files in the folder
files = os.listdir(folder_path)

# Step 3: Loop through each file
for file in files:
    file_path = os.path.join(folder_path, file)
    
    # Skip if it's a folder (only process files)
    if os.path.isdir(file_path):
        continue
    
    # Get file extension (e.g., "pdf" from "document.pdf")
    file_extension = file.split(".")[-1].upper()
    
    # Create a folder for this extension if it doesn't exist
    extension_folder = os.path.join(folder_path, file_extension)
    if not os.path.exists(extension_folder):
        os.makedirs(extension_folder)
        print(f"Created folder: {file_extension}")
    
    # Move file to its extension folder
    destination = os.path.join(extension_folder, file)
    shutil.move(file_path, destination)
    print(f"Moved: {file} → {file_extension}/")

print("✅ Organization complete!")