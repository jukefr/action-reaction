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

# DOWNLOAD RESSOURCES
python downloader.py

# PROCESS INTO FINAL FILE
python process.py
```
