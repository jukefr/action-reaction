# action-reaction

Work-in-progress Python pipelines for downloading, preprocessing, and converting open French public datasets (starting with INSEE SIRENE) into FollowTheMoney entities for Aleph.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Aleph](https://img.shields.io/badge/Open%20Data-Aleph%20%2F%20FtM-2EA44F?style=flat-square)
[![License](https://img.shields.io/badge/license-GPL--3.0-blue?style=flat-square)](https://github.com/jukefr/action-reaction/blob/main/LICENSE)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/cmoswipe)

## Setup (SIRENE)

Requires Python 3 and `alephclient` (for uploading generated entities).

```bash
git clone https://github.com/jukefr/action-reaction.git
cd action-reaction
python3 -m venv venvs/sirene
source venvs/sirene/bin/activate
cd sirene
pip install -r requirements.txt
```

If memory usage is too high on your machine, lower `chunk_size` in the config under `sirene/common/`.

## Usage

### `unite_legale`

```bash
python -m unite_legale.download
python -m unite_legale.process
python -m unite_legale.ftm
```

This writes `sirene_unite_legale.ftm.json` and `sirene_unite_legale_no_diffuse.ftm.json`. Ingest them into Aleph with:

```bash
alephclient --host="<aleph-url>" --api-key="<api-key>" write-entities   --infile datasets/sirene_unite_legale.ftm.json --foreign-id sirene_unite_legale

alephclient --host="<aleph-url>" --api-key="<api-key>" write-entities   --infile datasets/sirene_unite_legale_no_diffuse.ftm.json --foreign-id sirene_unite_legale_no_diffuse
```

### `etablissement`

```bash
python -m etablissement.download
python -m etablissement.process
python -m etablissement.ftm
```

## License

GPL-3.0-or-later. See [LICENSE](./LICENSE).
