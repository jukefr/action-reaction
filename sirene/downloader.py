import requests
import zipfile
import os
import config


# ==============================================================================
# HELPERS
# ==============================================================================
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


# ==============================================================================
# CREATE DATASETS DIR
# ==============================================================================
print(f"Creating {config.DATASETS_DIRECTORY} if it does not exist...")
os.makedirs(config.DATASETS_DIRECTORY, exist_ok=True)

# ==============================================================================
# CATEGORIES JURIDIQUES DOWNLOAD
# ==============================================================================
download_file(
    config.CATEGORIES_JURIDIQUES_URL,
    config.DATASETS_DIRECTORY,
    config.CATEGORIES_JURIDIQUES_FILE_NAME,
)

# ==============================================================================
# NOMENCLATURES D'ACTIVITES
# ==============================================================================
download_file(
    config.NOMENCLATURE_ACTIVITES_NAP_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAP_FILE_NAME,
)

download_file(
    config.NOMENCLATURE_ACTIVITES_NAF1993_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF1993_FILE_NAME,
)

download_file(
    config.NOMENCLATURE_ACTIVITES_NAF1_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF1_FILE_NAME,
)

download_file(
    config.NOMENCLATURE_ACTIVITES_NAF2_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF2_FILE_NAME,
)

# ==============================================================================
# SIRENE UNITE LEGALE DOWNLOAD
# ==============================================================================
download_file_and_extract(
    config.SIRENE_UNITE_LEGALE_ZIP_URL,
    config.DATASETS_DIRECTORY,
    config.SIRENE_UNITE_LEGALE_ZIP_FILE_NAME,
)
delete_file(
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_ZIP_FILE_NAME)
)
rename_file(
    os.path.join(
        config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_ZIP_EXTRACT_FILE_NAME
    ),
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME),
)
