import json



def load_json(file_location: str):
    with open(file_location, 'r') as f:
        data = json.load(f)
    return data

def edit_json(file_location: str, edited_json: str):
    with open(file_location, 'w') as f:
        json.dump(edited_json, f)