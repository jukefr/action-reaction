import pandas
import os
import config


# ==============================================================================
# HELPERS
# ==============================================================================
def parse_xls(file_path, sheet_name=0, skip_rows=0, dtype=None):
    try:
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


def parse_csv(file_path):
    try:
        data_frame = pandas.read_csv(file_path)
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
    sheet_name=2,
    skip_rows=3,
    dtype={"Code": "string", "Libellé": "string"}
)
if categories_juridiques_data_frame is not None:
    print(categories_juridiques_data_frame.head())

# sirene_unite_legale_data_frame = parse_csv(
#     os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME)
# )
