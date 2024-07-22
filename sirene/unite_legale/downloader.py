import os
from common import config
from common import util

# ==============================================================================
# CREATE DATASETS DIR
# ==============================================================================
print(f"Creating {config.DATASETS_DIRECTORY} if it does not exist...")
os.makedirs(config.DATASETS_DIRECTORY, exist_ok=True)

# ==============================================================================
# CATEGORIES JURIDIQUES DOWNLOAD
# ==============================================================================
util.download_file(
    config.CATEGORIES_JURIDIQUES_URL,
    config.DATASETS_DIRECTORY,
    config.CATEGORIES_JURIDIQUES_FILE_NAME,
)

# ==============================================================================
# NOMENCLATURES D'ACTIVITES
# ==============================================================================
util.download_file(
    config.NOMENCLATURE_ACTIVITES_NAP_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAP_FILE_NAME,
)

util.download_file(
    config.NOMENCLATURE_ACTIVITES_NAF1993_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF1993_FILE_NAME,
)

util.download_file(
    config.NOMENCLATURE_ACTIVITES_NAF1_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF1_FILE_NAME,
)

util.download_file(
    config.NOMENCLATURE_ACTIVITES_NAF2_URL,
    config.DATASETS_DIRECTORY,
    config.NOMENCLATURE_ACTIVITES_NAF2_FILE_NAME,
)

# ==============================================================================
# SIRENE UNITE LEGALE DOWNLOAD
# ==============================================================================
util.download_file_and_extract(
    config.SIRENE_UNITE_LEGALE_ZIP_URL,
    config.DATASETS_DIRECTORY,
    config.SIRENE_UNITE_LEGALE_ZIP_FILE_NAME,
)
util.delete_file(
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_ZIP_FILE_NAME)
)
util.rename_file(
    os.path.join(
        config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_ZIP_EXTRACT_FILE_NAME
    ),
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME),
)
