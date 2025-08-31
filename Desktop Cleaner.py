import os

# Check common OneDrive locations
onedrive_desktop = os.path.join(os.path.expanduser("~"), "OneDrive", "Documents")
print(f"OneDrive path: {onedrive_desktop}")
print(f"OneDrive exists: {os.path.exists(onedrive_desktop)}")

if os.path.exists(onedrive_desktop):
    files = os.listdir(onedrive_desktop)
    print(f"Found {len(files)} files in OneDrive")

# create desktop folders PNG, CSV, PDF, DOCX
folders = ["PNG", "CSV", "PDF", "DOCX"]
for folder in folders:
    folder_path = os.path.join(onedrive_desktop, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Created folder: {folder_path}")
    else:
        print(f"Folder already exists: {folder_path}")

# Move files to corresponding folders
for file in files:
    file_path = os.path.join(onedrive_desktop, file)
    if os.path.isfile(file_path):
        ext = file.split('.')[-1].upper()
        if ext in folders:
            dest_folder = os.path.join(onedrive_desktop, ext)
            dest_path = os.path.join(dest_folder, file)
            os.rename(file_path, dest_path)
            print(f"Moved {file} to {dest_folder}")
        else:
            print(f"File {file} does not match any folder criteria")
    else:
        print(f"Skipping {file}, not a file")