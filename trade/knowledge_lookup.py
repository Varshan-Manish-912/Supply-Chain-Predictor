# trade/knowledge_lookup.py

import json


KB_PATH = "knowledge_base.json"


def load_knowledge_base():

    with open(
        KB_PATH,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)

def make_key(
    location,
    location_type
):
    return f"{location}|{location_type}"

def get_location_info(
    location,
    location_type
):

    kb = load_knowledge_base()

    key = make_key(
        location,
        location_type
    )

    return kb.get(key)

if __name__ == "__main__":

    print(
        get_location_info(
            "Strait of Hormuz",
            "STRAIT"
        )
    )