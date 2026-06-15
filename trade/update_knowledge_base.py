import json

from utils import slugify

KB_PATH = "knowledge_base.json"


def load_knowledge_base():

    try:

        with open(
            KB_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            content = f.read().strip()

            if not content:
                return {}

            return json.loads(content)

    except FileNotFoundError:

        return {}


def save_knowledge_base(data):

    with open(
        KB_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


def save_location_info(
    location,
    location_type,
    info
):

    kb = load_knowledge_base()

    key = slugify(
        location
    )

    kb[key] = info

    save_knowledge_base(kb)


if __name__ == "__main__":

    save_location_info(
        "Panama Canal",
        "CANAL",
        {
            "entity_name":
                "Panama Canal",

            "entity_type":
                "CANAL",

            "data_path":
                "../data/panama_canal",

            "risk_score":
                0
        }
    )

    print("Saved")