import pandas
import os
import config


# ==============================================================================
# HELPERS
# ==============================================================================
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


# ==============================================================================
# PARSING
# ==============================================================================
categories_juridiques_data_frame = parse_xls(
    os.path.join(config.DATASETS_DIRECTORY, config.CATEGORIES_JURIDIQUES_FILE_NAME),
    sheet_name=2,  # LEVEL 3 SHEET
    skip_rows=3,  # THE FIRST 3 ROWS ARE GARBAGE
    dtype=config.CATEGORIES_JURIDIQUES_DTYPES,
)
sirene_unite_legale_data_frame = parse_csv(
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME),
    dtype=config.SIRENE_UNITE_LEGALE_DTYPES,
)
if (
    sirene_unite_legale_data_frame is not None
    and categories_juridiques_data_frame is not None
):
    print(categories_juridiques_data_frame.head())
    columns_to_show = ["siren", "categorieJuridiqueUniteLegale"]
    print(sirene_unite_legale_data_frame[columns_to_show].head())


    # =========================================================================
    # MERGING CATEGORIES JURIDIQUES
    # =========================================================================
    # MERGE
    sirene_unite_legale_data_frame_with_categories_juridiques = (
        sirene_unite_legale_data_frame.merge(
            categories_juridiques_data_frame,
            how="left",
            left_on="categorieJuridiqueUniteLegale",
            right_on="Code",
        )
    )
    # REPLACE THE COLUMN
    sirene_unite_legale_data_frame_with_categories_juridiques[
        "categorieJuridiqueUniteLegale"
    ] = sirene_unite_legale_data_frame_with_categories_juridiques["Libellé"]
    # DROP REST
    sirene_unite_legale_data_frame_with_categories_juridiques = (
        sirene_unite_legale_data_frame_with_categories_juridiques.drop(
            columns=["Code", "Libellé"]
        )
    )
    # SHOW
    print(
        sirene_unite_legale_data_frame_with_categories_juridiques[
            columns_to_show
        ].head()
    )
