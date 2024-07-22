import os
import requests
import zipfile
import pandas

def download_file(url, output_folder, file_name):
    file_path = os.path.join(output_folder, file_name)
    print(f"Downloading {file_path}...")
    with requests.get(url, stream=True) as response:
        response.raise_for_status()  # Raise error on bad status
        with open(file_path, "wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
    print(f"Downloaded {file_path}.")
    return file_path


def download_file_and_extract(url, output_folder, file_name):
    file_path = download_file(url, output_folder, file_name)
    print(f"Extracting {file_path}...")
    with zipfile.ZipFile(file_path, "r") as zip_ref:
        zip_ref.extractall(output_folder)
    print(f"Extracted {file_path}.")


def delete_file(file_path):
    try:
        os.remove(file_path)
        print(f"Deleted {file_path}.")
    except OSError as _:
        print(f"Failed to delete {file_path}.")


def rename_file(old_path, new_path):
    try:
        os.rename(old_path, new_path)
        print(f"Renamed {old_path} to {new_path}.")
    except OSError as _:
        print(f"Error while renaming {old_path}.")


def parse_xls(file_path, sheet_name=0, skip_rows=0, dtype=None):
    try:
        print(f"Parsing {file_path}...")
        data_frame = pandas.read_excel(
            file_path,
            sheet_name=sheet_name,
            skiprows=skip_rows,
            dtype=dtype,
            engine="xlrd",
        )
        print(f"Parsed {file_path}.")
        return data_frame
    except Exception as _:
        print(f"Error parsing {file_path}")
        return None


def parse_csv(file_path, dtype=None):
    try:
        print(f"Parsing {file_path}...")
        data_frame = pandas.read_csv(file_path, dtype=dtype)
        print(f"Parsed {file_path}.")
        return data_frame
    except Exception as _:
        print(f"Error parsing {file_path}")
        return None
