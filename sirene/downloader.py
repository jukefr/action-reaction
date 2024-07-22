import requests
import zipfile
import os

# ==============================================================================
# Helper Functions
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
# Create dataset directory if it does not exist
# ==============================================================================
DATASETS_DIRECTORY = "./datasets"
print(f"Creating {DATASETS_DIRECTORY} if it does not exist...")
os.makedirs(DATASETS_DIRECTORY, exist_ok=True)

# ==============================================================================
# CATEGORIES JURIDIQUES DOWNLOAD
# ==============================================================================
CATEGORIES_JURIDIQUES_FILE_NAME = "categories_juridiques.xls"
CATEGORIES_JURIDIQUES_URL = (
    "https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls"
)
download_file(
    CATEGORIES_JURIDIQUES_URL, DATASETS_DIRECTORY, CATEGORIES_JURIDIQUES_FILE_NAME
)

# ==============================================================================
# SIRENE UNITE LEGALE DOWNLOAD
# ==============================================================================
SIRENE_UNITE_LEGALE_ZIP_FILE_NAME = "sirene_unite_legale.zip"
SIRENE_UNITE_LEGALE_ZIP_URL = (
    "https://www.data.gouv.fr/fr/datasets/r/825f4199-cadd-486c-ac46-a65a8ea1a047"
)
SIRENE_UNITE_LEGALE_ZIP_EXTRACT_FILE_NAME = "StockUniteLegale_utf8.csv"
SIRENE_UNITE_LEGALE_FILE_NAME = "sirene_unite_legale.csv"
download_file_and_extract(
    SIRENE_UNITE_LEGALE_ZIP_URL, DATASETS_DIRECTORY, SIRENE_UNITE_LEGALE_ZIP_FILE_NAME
)
delete_file(os.path.join(DATASETS_DIRECTORY, SIRENE_UNITE_LEGALE_ZIP_FILE_NAME))
rename_file(
    os.path.join(DATASETS_DIRECTORY, SIRENE_UNITE_LEGALE_ZIP_EXTRACT_FILE_NAME),
    os.path.join(DATASETS_DIRECTORY, SIRENE_UNITE_LEGALE_FILE_NAME),
)
