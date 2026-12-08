import json
import os
import requests

URL = "https://github.com/Riya-Avasthi/Data_Project/blob/main/2_student_scores/scores.json"
LOCAL_FILE = os.path.join(os.path.dirname(__file__),"scores.json")

def get_scores():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        return response.json(), "remote JSON hosted on github"
    except requests.RequestException:
        with open(LOCAL_FILE) as f:
            return json.load(f), "local scores.json(fallback)"

if __name__ == "__main__":
    data, source = get_scores()
    print("Source:", source)
    print(data)