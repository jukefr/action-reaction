# action-reaction
open french data processing scripts to make it ingestible by Aleph

/!\ WIP /!\

## sirene
```bash
# DO PYTHON VIRTUAL ENV SHENANIGANS
mkdir venvs
python -m venv venvs/sirene
source ./venvs/sirene/activate

cd sirene
pip install -r requirements.txt
```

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

lastly we import it into aleph
```bash
alephclient --host="xxx" --api-key="xxx" write-entities --infile datasets/sirene_unite_legale.ftm.json --foreign-id sirene_unite_legale
```
