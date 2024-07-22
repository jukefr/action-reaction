import json
import os
from followthemoney import model
from common import config
from common import util

sirene_unite_legale_processed_data_frame = util.parse_csv(
    os.path.join(
        config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME
    ),
    dtype=config.SIRENE_UNITE_LEGALE_DTYPES,
)


def create_ftm_entities(data_frame):
    schema = model.get("Company")
    entities = []

    if schema is not None:
        for index, row in data_frame.iterrows():
            entity = model.make_entity(schema)

            entity.id = f"entity-company-{index}"
            # Entrepeneur Individuel (maybe more idk ?)
            name = ""
            if row.get("prenom1UniteLegale", "") != "":
                # First Names
                first_names = [
                    row.get("prenom1UniteLegale", ""),
                    row.get("prenom2UniteLegale", ""),
                    row.get("prenom3UniteLegale", ""),
                    row.get("prenom4UniteLegale", ""),
                ]
                name = name + " ".join([name for name in first_names if name.strip()])
                if row.get("prenomUsuelUniteLegale", "") != "":
                    name = name + " (" + row.get("prenomUsuelUniteLegale", "") + ") "
                name = name + row.get("nomUniteLegale", "")
                if row.get("nomUsageUniteLegale", "") != "":
                    name = name + " (" + row.get("nomUsageUniteLegale", "") + ")"
            # Company
            if row.get("denominationUniteLegale", "") != "":
                company_names = [
                    row.get("denominationUniteLegale", ""),
                    row.get("denominationUsuelle1UniteLegale", ""),
                    row.get("denominationUsuelle2UniteLegale", ""),
                    row.get("denominationUsuelle3UniteLegale", ""),
                ]
                name = name + " ".join([name for name in company_names if name.strip()])
            entity.add("name", name)
            entity.add("country", "France")
            entity.add("jurisdiction", "France")
            entity.add("mainCountry", "France")
            entity.add("legalForm", row.get("categorieJuridiqueUniteLegale", ""))
            entity.add("registrationNumber", row.get("siren", ""))
            entity.add("incorporationDate", row.get("dateCreationUniteLegale", ""))
            entity.add("sector", row.get("activitePrincipaleUniteLegale", ""))
            entities.append(entity)
        return entities


if sirene_unite_legale_processed_data_frame is not None:
    print("Removing not broadcasted companies...")
    sirene_unite_legale_processed_data_frame = sirene_unite_legale_processed_data_frame[
        sirene_unite_legale_processed_data_frame["statutDiffusionUniteLegale"] == "O"
    ]
    print("Filling NA with empty strings...")
    sirene_unite_legale_processed_data_frame = (
        sirene_unite_legale_processed_data_frame.fillna("")
    )
    print("Creating ftm entities...")
    ftm_entities = create_ftm_entities(sirene_unite_legale_processed_data_frame)
    if ftm_entities is not None:
        print("Converting entities to dictionary...")
        ftom_entities_dict = [entity.to_dict() for entity in ftm_entities]
        file_path = os.path.join(
            config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FTM_FILE_NAME
        )
        print(f"Creating {file_path}...")
        with open(
            file_path,
            "w",
        ) as f:
            # json.dump(ftom_entities_dict, f, indent=4)
            json.dump(ftom_entities_dict, f)
        print(f"Done creating {file_path}.")
