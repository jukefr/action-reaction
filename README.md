# action-reaction
open french data processing scripts to make it ingestible by Aleph

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Aleph](https://img.shields.io/badge/Open%20Data-Aleph%20%2F%20FtM-2EA44F?style=flat-square)
[![License](https://img.shields.io/badge/license-GPL--3.0-blue?style=flat-square)](https://github.com/jukefr/action-reaction/blob/main/LICENSE)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/cmoswipe)

/!\ WIP /!\

## sirene
we need to setup a virtual environment for the dependencies
```bash
mkdir venvs
python -m venv venvs/sirene
source ./venvs/sirene/activate

cd sirene
pip install -r requirements.txt
```

**chunk_size**

to be able to run this on any device there is an adjustable `chunk_size` in the config file.

if you are running out of memory while running this feel free to adjust it.

### unite_legale
first we need to download the datasets
```bash
python -m unite_legale.download
```

then we preprocess the data
```bash
python -m unite_legale.process
```

finally we generate aleph followthemoney data
```bash
python -m unite_legale.ftm
```
this will generate `sirene_unite_legale.ftm.json` and `sirene_unite_legale_no_diffuse.ftm.json`

lastly we import them into aleph
```bash
alephclient --host="xxx" --api-key="xxx" write-entities --infile datasets/sirene_unite_legale.ftm.json --foreign-id sirene_unite_legale
```

```bash
alephclient --host="xxx" --api-key="xxx" write-entities --infile datasets/sirene_unite_legale_no_diffuse.ftm.json --foreign-id sirene_unite_legale_no_diffuse
```

### etablissement
first we need to download the datasets
```bash
python -m etablissement.download
```

then we preprocess the data
```bash
python -m etablissement.process
```
