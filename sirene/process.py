import pandas

# ==============================================================================
# Helper Functions
# ==============================================================================
def parse_xls(file_path):
    try:
        data_frame = pandas.read_excel(file_path, engine='xlrd')
        print(f'Parsed {file_path}.')
        return data_frame
    except Exception as _:
        print(f'Error parsing {file_path}')
        return None

