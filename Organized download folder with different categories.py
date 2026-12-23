
import os
import shutil

# Source directory
source_dir = r"E:\downloads"

# Destination directory
destination_dir = r"E:\download-sorting"

# File extensions and categories
extensions = {
    "images": [".jpg", ".png", ".jpeg", ".gif", ".webp", ".svg"],
    "videos": [".mp4", ".mkv", ".avi", ".mov"],
    "musics": [".mp3", ".wav", ".aac", ".flac"],
    "zip": [".zip", ".tgz", ".rar", ".tar", ".gz", ".7z"],
    "documents": [
        ".pdf", ".docx", ".csv", ".xlsx",
        ".pptx", ".doc", ".ppt", ".xls", ".txt"
    ],
    "setup": [".msi", ".exe"],
    "programs": [
        ".py", ".c", ".cpp", ".php", ".java",
        ".js", ".html", ".css"
    ],
    "design": [".xd", ".psd", ".ai", ".fig"]
}


# Find the category based on file extension
def sorting(file):
    file_extension = os.path.splitext(file)[1].lower()

    for category, ext_list in extensions.items():
        if file_extension in ext_list:
            return category

    return "others"


# Main sorting function
def organize_files():

    # Check source directory
    if not os.path.isdir(source_dir):
        print("Source directory does not exist!")
        return

    # Create destination directory
    os.makedirs(destination_dir, exist_ok=True)

    # Iterate through source directory
    for file in os.listdir(source_dir):

        source_path = os.path.join(source_dir, file)

        # Skip directories
        if not os.path.isfile(source_path):
            continue

        # Get destination category
        category = sorting(file)

        # Create category folder
        category_folder = os.path.join(destination_dir, category)
        os.makedirs(category_folder, exist_ok=True)

        # Create destination file path
        destination_path = os.path.join(category_folder, file)

        # Avoid overwriting existing files
        if os.path.exists(destination_path):
            print(f"Already exists, skipping: {file}")
            continue

        try:
            shutil.move(source_path, destination_path)
            print(f"Moved: {file} --> {category}")

        except OSError as error:
            print(f"Error moving {file}: {error}")

    print("\nFile sorting completed!")


# Run program
if __name__ == "__main__":
    organize_files()
