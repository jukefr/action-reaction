# action-reaction
open french data processing scripts to make it ingestible by Aleph

/!\ WIP /!\

## sirene
```bash
mkdir venvs
python -m venv venvs/sirene
source ./venvs/sirene/activate
cd sirene
pip install -r requirements.txt
python downloader.py
python process.py
```
