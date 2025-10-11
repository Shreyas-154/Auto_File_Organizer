import os
import shutil


def organize_files(directory_path):
    """
    Organizes files in a directory into subfolders based on their type.

    :param directory_path: The path to the directory to be organized.
    """

    # --- 1. DEFINE FILE TYPE CATEGORIES ---
    # A dictionary where keys are the folder names (categories) and
    # values are tuples of the file extensions that belong to that category.
    # You can easily add more extensions or categories here.
    FILE_TYPE_MAP = {
        "Images": ('.jpeg', '.jpg', '.tiff', '.gif', '.bmp', '.png', '.bpg', 'svg', '.heif', '.psd'),
        "Videos": ('.avi', '.flv', '.wmv', '.mov', '.mp4', '.webm', '.vob', '.mng', '.qt', '.mpg', '.mpeg', '.3gp'),
        "Documents": ('.oxps', '.epub', '.pages', '.docx', '.doc', '.fdf', '.ods', '.odt', '.pwi', '.xsn', '.xps',
                      '.dotx', '.docm', '.dox', '.rvg', '.rtf', '.rtfd', '.wpd', '.xls', '.xlsx', '.ppt', 'pptx',
                      '.pdf', '.csv', '.txt'),
        "Archives": ('.a', '.ar', '.cpio', '.iso', '.tar', '.gz', '.rz', '.7z', '.dmg', '.rar', '.xar', '.zip'),
        "Audio": ('.aac', '.aa', '.aac', '.dvf', '.m4a', '.m4b', '.m4p', '.mp3', '.msv', 'ogg', 'oga', '.raw', '.vox',
                  '.wav', '.wma'),
        "Code": ('.py', '.html', '.css', '.js', '.c', '.cpp', '.java', '.php', '.swift', '.ipynb', '.json', '.xml'),
        "Software": ('.exe', '.msi', '.dmg', '.pkg', '.deb')
        # Any file that doesn't fit a category will go into 'Other'
    }

    # --- 2. ITERATE THROUGH FILES ---
    print(f"Scanning directory: {directory_path}\n")

    # A set to keep track of folders we have already checked/created to avoid redundant checks
    created_folders = set()

    # Loop through each item in the specified directory
    for filename in os.listdir(directory_path):
        # Construct the full path of the file
        file_path = os.path.join(directory_path, filename)

        # Skip if it is a directory
        if os.path.isdir(file_path):
            continue

        # Get the file extension and make it lowercase
        file_extension = os.path.splitext(filename)[1].lower()

        # --- 3. DETERMINE THE DESTINATION FOLDER ---
        # Default category is 'Other'
        destination_folder_name = "Other"

        # Find the correct category for the current file extension
        for category, extensions in FILE_TYPE_MAP.items():
            if file_extension in extensions:
                destination_folder_name = category
                break  # Found the category, no need to check further

        # --- 4. CREATE FOLDER IF IT DOESN'T EXIST ---
        destination_folder_path = os.path.join(directory_path, destination_folder_name)

        # Check if we need to create the folder. Using a set is more efficient than
        # checking os.path.exists() in every single loop iteration.
        if destination_folder_name not in created_folders:
            if not os.path.exists(destination_folder_path):
                print(f"Creating folder: {destination_folder_name}")
                os.makedirs(destination_folder_path)
            created_folders.add(destination_folder_name)

        # --- 5. MOVE THE FILE ---
        try:
            print(f"Moving '{filename}' to '{destination_folder_name}' folder...")
            shutil.move(file_path, destination_folder_path)
        except Exception as e:
            print(f"Error moving file {filename}: {e}")

    print("\n----------------------------------")
    print("      Organization complete!      ")
    print("----------------------------------")


if __name__ == "__main__":
    # Ask the user to provide the directory path
    path = input("Enter the path of the directory you want to organize: ").strip()

    # Check if the provided path is a valid directory
    if os.path.isdir(path):
        organize_files(path)
    else:
        print("Invalid path. Please enter a valid directory path.")
