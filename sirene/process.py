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

nomenclature_activites_nap_data_frame = parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAP_FILE_NAME
    ),
    dtype=config.NOMENCLATURE_ACTIVITES_NAP_DTYPES,
)

nomenclature_activites_naf1993_data_frame = parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF1993_FILE_NAME
    ),
    skip_rows=1,  # FIRST ROW IS GARBAGE
    dtype=config.NOMENCLATURE_ACTIVITES_NAF1993_DTYPES,
)

nomenclature_activites_naf1_data_frame = parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF1_FILE_NAME
    ),
    skip_rows=1,  # FIRST ROW IS GARBAGE
    dtype=config.NOMENCLATURE_ACTIVITES_NAF1_DTYPES,
)

nomenclature_activites_naf2_data_frame = parse_xls(
    os.path.join(
        config.DATASETS_DIRECTORY, config.NOMENCLATURE_ACTIVITES_NAF2_FILE_NAME
    ),
    dtype=config.NOMENCLATURE_ACTIVITES_NAF2_DTYPES,
)

sirene_unite_legale_data_frame = parse_csv(
    os.path.join(config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FILE_NAME),
    dtype=config.SIRENE_UNITE_LEGALE_DTYPES,
)
if (
    sirene_unite_legale_data_frame is not None
    and categories_juridiques_data_frame is not None
    and nomenclature_activites_nap_data_frame is not None
    and nomenclature_activites_naf1993_data_frame is not None
    and nomenclature_activites_naf1_data_frame is not None
    and nomenclature_activites_naf2_data_frame is not None
):
    # =========================================================================
    # MERGING CATEGORIES JURIDIQUES
    # =========================================================================
    print("Merging CATEGORIES JURIDIQUES...")
    sirene_columns_to_show = ["siren", "categorieJuridiqueUniteLegale"]
    # print(categories_juridiques_data_frame.head(10))
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))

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
    # print(
    #     sirene_unite_legale_data_frame_with_categories_juridiques[
    #         sirene_columns_to_show
    #     ].head(10)
    # )

    # =========================================================================
    # MERGING ACTIVITES NOMENCLATURES NAP
    # =========================================================================
    print("Merging ACTIVITES NOMENCLATURES NAP...")
    sirene_columns_to_show = [
        "siren",
        "activitePrincipaleUniteLegale",
        "nomenclatureActivitePrincipaleUniteLegale",
    ]
    nomenclature_nap_columns_to_show = ["NAP600", "LIB_NAP600"]
    # print(
    #     nomenclature_activites_nap_data_frame[nomenclature_nap_columns_to_show].head(10)
    # )
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))
    # CREATE DICT
    mapping = dict(
        zip(
            nomenclature_activites_nap_data_frame["NAP600"],
            nomenclature_activites_nap_data_frame["LIB_NAP600"],
        )
    )
    # FILTER
    filter = (
        sirene_unite_legale_data_frame["nomenclatureActivitePrincipaleUniteLegale"]
        == "NAP"
    )
    # MAP AND UPDATE
    sirene_unite_legale_data_frame.loc[filter, "activitePrincipaleUniteLegale"] = (
        sirene_unite_legale_data_frame.loc[
            filter, "activitePrincipaleUniteLegale"
        ].map(mapping)
    )
    # SHOW
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))

    # =========================================================================
    # MERGING ACTIVITES NOMENCLATURES NAF1993
    # =========================================================================
    print("Merging ACTIVITES NOMENCLATURES NAF1993...")
    nomenclature_naf1993_columns_to_show = ["Code", "Libellé"]
    # print(
    #     nomenclature_activites_naf1993_data_frame[
    #         nomenclature_naf1993_columns_to_show
    #     ].head(10)
    # )
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))
    # CREATE DICT
    mapping = dict(
        zip(
            nomenclature_activites_naf1993_data_frame["Code"],
            nomenclature_activites_naf1993_data_frame["Libellé"],
        )
    )
    # FILTER
    filter = (
        sirene_unite_legale_data_frame["nomenclatureActivitePrincipaleUniteLegale"]
        == "NAF1993"
    )
    # MAP AND UPDATE
    sirene_unite_legale_data_frame.loc[filter, "activitePrincipaleUniteLegale"] = (
        sirene_unite_legale_data_frame.loc[
            filter, "activitePrincipaleUniteLegale"
        ].map(mapping)
    )
    # SHOW
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))

    # =========================================================================
    # MERGING ACTIVITES NOMENCLATURES NAF1
    # =========================================================================
    print("Merging ACTIVITES NOMENCLATURES NAF1...")
    nomenclature_naf1_columns_to_show = ["Code", "Libellé"]
    # print(
    #     nomenclature_activites_naf1_data_frame[nomenclature_naf1_columns_to_show].head(
    #         10
    #     )
    # )
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))
    # CREATE DICT
    mapping = dict(
        zip(
            nomenclature_activites_naf1_data_frame["Code"],
            nomenclature_activites_naf1_data_frame["Libellé"],
        )
    )
    # FILTER
    filter = (
        sirene_unite_legale_data_frame["nomenclatureActivitePrincipaleUniteLegale"]
        == "NAFRev1"
    )
    # MAP AND UPDATE
    sirene_unite_legale_data_frame.loc[filter, "activitePrincipaleUniteLegale"] = (
        sirene_unite_legale_data_frame.loc[
            filter, "activitePrincipaleUniteLegale"
        ].map(mapping)
    )
    # SHOW
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(50))

    # =========================================================================
    # MERGING ACTIVITES NOMENCLATURES NAF2
    # =========================================================================
    print("Merging ACTIVITES NOMENCLATURES NAF2...")
    nomenclature_naf2_columns_to_show = [
        "Code",
        " Intitulés de la  NAF rév. 2, version finale ",
    ]
    # print(
    #     nomenclature_activites_naf2_data_frame[nomenclature_naf2_columns_to_show].head(
    #         10
    #     )
    # )
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(10))
    # CREATE DICT
    mapping = dict(
        zip(
            nomenclature_activites_naf2_data_frame["Code"],
            nomenclature_activites_naf2_data_frame[
                " Intitulés de la  NAF rév. 2, version finale "
            ],
        )
    )
    # FILTER
    filter = (
        sirene_unite_legale_data_frame["nomenclatureActivitePrincipaleUniteLegale"]
        == "NAFRev2"
    )
    # MAP AND UPDATE
    sirene_unite_legale_data_frame.loc[filter, "activitePrincipaleUniteLegale"] = (
        sirene_unite_legale_data_frame.loc[
            filter, "activitePrincipaleUniteLegale"
        ].map(mapping)
    )
    # SHOW
    # print(sirene_unite_legale_data_frame[sirene_columns_to_show].head(50))

    # =========================================================================
    # EXPORT CSV
    # =========================================================================
    file_path = os.path.join(
        config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME
    )
    print(f"Exporting to {file_path}...")
    sirene_unite_legale_data_frame.to_csv(
        file_path,
        index=False,
    )
    print(f'Wrote {file_path}.')

