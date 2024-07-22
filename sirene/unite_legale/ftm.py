import json
import os
import pandas as pd
from followthemoney import model
from common import config


def create_ftm_entities(data_frame):
    schema = model.get("Company")
    entities = []

    if schema is not None:
        for index, row in data_frame.iterrows():
            entity = model.make_entity(schema)

            entity.id = f"entity-company-{index}"
            name = ""

            # Combine first names and last name
            if row.get("prenom1UniteLegale", "") != "":
                first_names = [
                    row.get("prenom1UniteLegale", ""),
                    row.get("prenom2UniteLegale", ""),
                    row.get("prenom3UniteLegale", ""),
                    row.get("prenom4UniteLegale", ""),
                ]
                name = " ".join([fname for fname in first_names if fname.strip()])
                if row.get("prenomUsuelUniteLegale", "") != "":
                    name += f" ({row.get('prenomUsuelUniteLegale', '')}) "
                name += row.get("nomUniteLegale", "")
                if row.get("nomUsageUniteLegale", "") != "":
                    name += f" ({row.get('nomUsageUniteLegale', '')})"

            # Combine company names
            if row.get("denominationUniteLegale", "") != "":
                company_names = [
                    row.get("denominationUniteLegale", ""),
                    row.get("denominationUsuelle1UniteLegale", ""),
                    row.get("denominationUsuelle2UniteLegale", ""),
                    row.get("denominationUsuelle3UniteLegale", ""),
                ]
                name += " ".join([cname for cname in company_names if cname.strip()])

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


# File paths
input_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_PROCESSED_FILE_NAME
)
output_file_path = os.path.join(
    config.DATASETS_DIRECTORY, config.SIRENE_UNITE_LEGALE_FTM_FILE_NAME
)

# Process the CSV file in chunks
chunk_size = 1000000  # 100k

with open(output_file_path, "w") as f:
    f.write("[")  # Start the JSON array
    first_entity = True  # Flag to indicate the first entity

    chunk_index = 0  # Track the chunk index for logging
    for chunk in pd.read_csv(
        input_file_path, chunksize=chunk_size, dtype=config.SIRENE_UNITE_LEGALE_DTYPES
    ):
        chunk_index += 1
        print(f"Processing chunk {chunk_index}...")

        # Filter and fill NA values in the chunk
        chunk = chunk[chunk["statutDiffusionUniteLegale"] == "O"]
        chunk = chunk.fillna("")

        # Create FTM entities
        print(f"Creating FTM entities for chunk {chunk_index}...")
        ftm_entities = create_ftm_entities(chunk)
        print(f"Created {len(ftm_entities)} entities for chunk {chunk_index}.")

        # Write each entity dictionary directly to file
        for entity in ftm_entities:
            if not first_entity:
                f.write(",")
            json.dump(entity.to_dict(), f)
            first_entity = False

    f.write("]")  # End the JSON array

print(f"Done creating {output_file_path}.")

