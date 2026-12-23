
import zipfile
import sys
import os


# Compress a single file
def zip_file(file_path):

    zip_name = file_path + ".zip"

    try:
        with zipfile.ZipFile(
            zip_name, "w", compression=zipfile.ZIP_DEFLATED
        ) as compress_file:

            compress_file.write(
                file_path,
                arcname=os.path.basename(file_path)
            )

        print(f"Successfully created: {zip_name}")

    except (OSError, zipfile.BadZipFile) as error:
        print(f"Error compressing file: {error}")


# Retrieve all file paths from a directory
def retrieve_file_paths(dir_name):

    file_paths = []

    for root, directories, files in os.walk(dir_name):

        for filename in files:

            file_path = os.path.join(root, filename)
            file_paths.append(file_path)

    return file_paths


# Compress an entire directory
def zip_dir(dir_path, file_paths):

    zip_name = os.path.abspath(dir_path.rstrip(os.sep)) + ".zip"

    try:
        with zipfile.ZipFile(
            zip_name, "w", compression=zipfile.ZIP_DEFLATED
        ) as compress_dir:

            for file in file_paths:

                # Preserve directory structure inside ZIP
                arcname = os.path.relpath(file, dir_path)

                compress_dir.write(file, arcname)

        print(f"\nSuccessfully created: {zip_name}")

    except (OSError, zipfile.BadZipFile) as error:
        print(f"Error compressing directory: {error}")


# Main program
if __name__ == "__main__":

    # Check command-line argument
    if len(sys.argv) != 2:
        print("Usage: python zipper.py <file_or_directory_path>")
        sys.exit(1)

    path = sys.argv[1]

    # Check if path is a directory
    if os.path.isdir(path):

        files_path = retrieve_file_paths(path)

        print("The following files will be zipped:")

        for file_name in files_path:
            print(file_name)

        zip_dir(path, files_path)

    # Check if path is a file
    elif os.path.isfile(path):

        print(f"The following file will be zipped: {path}")

        zip_file(path)

    # Invalid path
    else:

        print(
            "Invalid path! Please provide a valid file or directory."
        )
