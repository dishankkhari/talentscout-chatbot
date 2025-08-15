import json
import os
def save_to_json_file(candidate_info: dict):
    """
    Saves a single candidate's information to a local JSON file.
    Each candidate record is appended on a new line.
    """
    # Get the directory of the current script to ensure the file is saved correctly
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "candidates.json")
    
    try:
        with open(file_path, "a") as file:
            json.dump(candidate_info, file)
            file.write("\n")
        print(f"--- [FILE MOCK] Successfully saved candidate data to {file_path}. ---")
        return f"Successfully saved candidate data to {file_path}."
    except Exception as e:
        print(f"--- [FILE MOCK] Error saving candidate information: {e} ---")
        return f"Error saving candidate information: {e}"