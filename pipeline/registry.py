# pipeline/registry.py

import json
import os


# --------------------------------------------------
# Project Root
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

REGISTRY_PATH = os.path.join(
    BASE_DIR,
    "data",
    "entity_registry.json"
)


# --------------------------------------------------
# Load Registry
# --------------------------------------------------

def load_registry():

    if not os.path.exists(
        REGISTRY_PATH
    ):
        return {}

    try:

        with open(
            REGISTRY_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except Exception:

        print(
            "[Registry] Corrupted registry. Starting fresh."
        )

        return {}


# --------------------------------------------------
# Save Registry
# --------------------------------------------------

def save_registry(registry):

    os.makedirs(
        os.path.dirname(
            REGISTRY_PATH
        ),
        exist_ok=True
    )

    with open(
        REGISTRY_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            registry,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"[Registry] Saved -> {REGISTRY_PATH}"
    )


# --------------------------------------------------
# Check Entity
# --------------------------------------------------

def entity_exists(
    entity_name,
    entity_type
):

    registry = load_registry()

    key = (
        f"{entity_type}::{entity_name}"
    )

    return key in registry


# --------------------------------------------------
# Register Entity
# --------------------------------------------------

def register_entity(
    entity_name,
    entity_type
):

    registry = load_registry()

    key = (
        f"{entity_type}::{entity_name}"
    )

    registry[key] = {
        "status": "completed"
    }

    save_registry(
        registry
    )

    print(
        f"[Registry] Added -> {key}"
    )


# --------------------------------------------------
# Debug
# --------------------------------------------------

if __name__ == "__main__":

    print(
        "Registry Path:"
    )

    print(
        REGISTRY_PATH
    )

    register_entity(
        "Port of Brisbane",
        "PORT"
    )

    print(
        load_registry()
    )