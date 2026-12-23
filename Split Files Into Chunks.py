
import sys
import os
import shutil
import pandas as pd


class Split_Files:
    """
    Class for splitting CSV and TXT files into smaller chunks.
    """

    def __init__(self, filename, split_number):
        self.file_name = filename
        self.directory = "file_split"

        # Validate split number
        self.split = int(split_number)

        if self.split <= 0:
            raise ValueError("Split number must be greater than zero.")

        # Check whether input file exists
        if not os.path.isfile(self.file_name):
            raise FileNotFoundError(
                f"File not found: {self.file_name}"
            )

        # Get file extension
        self.file_extension = os.path.splitext(
            self.file_name
        )[1].lower()

        if self.file_extension not in [".txt", ".csv"]:
            raise ValueError("Only CSV and TXT files are supported.")

        # Create output directory
        if os.path.exists(self.directory):
            shutil.rmtree(self.directory)

        os.makedirs(self.directory)

        self.file_number = 1

    def split_data(self):
        """
        Split the input CSV or TXT file into smaller files.
        Each output file contains at most the specified number of rows.
        """

        if self.file_extension == ".csv":
            self.split_csv()
        else:
            self.split_txt()

        print("File splitting completed successfully!")

    def split_csv(self):
        """Split CSV file using Pandas chunksize."""

        for chunk in pd.read_csv(
            self.file_name,
            header=None,
            chunksize=self.split
        ):

            output_file = os.path.join(
                self.directory,
                f"split_file{self.file_number}.csv"
            )

            chunk.to_csv(
                output_file,
                header=False,
                index=False
            )

            print(f"Created: {output_file}")

            self.file_number += 1

    def split_txt(self):
        """Split TXT file while preserving its lines."""

        with open(self.file_name, "r", encoding="utf-8") as input_file:

            while True:

                lines = []

                # Read the specified number of lines
                for _ in range(self.split):
                    line = input_file.readline()

                    if not line:
                        break

                    lines.append(line)

                # Stop when no more lines are available
                if not lines:
                    break

                output_file = os.path.join(
                    self.directory,
                    f"split_file{self.file_number}.txt"
                )

                with open(
                    output_file,
                    "w",
                    encoding="utf-8"
                ) as output:
                    output.writelines(lines)

                print(f"Created: {output_file}")

                self.file_number += 1


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python split_files.py <filename> <split_number>")
        sys.exit(1)

    try:
        filename = sys.argv[1]
        split_number = sys.argv[2]

        sp = Split_Files(filename, split_number)
        sp.split_data()

    except (ValueError, FileNotFoundError, PermissionError) as error:
        print(f"Error: {error}")
        sys.exit(1)
