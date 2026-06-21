import json
import os

from pipeline.entity_extractor import (
    extract_entities_from_events
)

from pipeline.registry import (
    entity_exists,
    register_entity
)

from trade.web_fetcher import fetch_entity

from trade.enrichment_runner import (
    run_enrichment_pipeline
)

from graph.graph_builder import (
    ingest_trade_json
)


EVENTS_FILE = "../data/events.json"


def load_events():

    with open(
        EVENTS_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def process_entity(
    entity_name,
    entity_type
):

    print(
        f"\nProcessing: {entity_name} ({entity_type})"
    )

    if entity_exists(
        entity_name,
        entity_type
    ):

        print(
            "Already enriched. Skipping."
        )

        return

    try:

        result = fetch_entity(
            entity_name,
            entity_type
        )

        normalized_json = (
            run_enrichment_pipeline(
                result["context_path"],
                result["data_dir"]
            )
        )

        ingest_trade_json(
            location_name=entity_name,
            trade_json=normalized_json
        )

        register_entity(
            entity_name,
            entity_type
        )

        print(
            "Completed."
        )

    except Exception as e:

        print(
            f"FAILED: {entity_name}"
        )

        print(e)


def main():

    print(
        "\nLoading events..."
    )

    events = load_events()

    entities = (
        extract_entities_from_events(
            events
        )
    )

    print(
        f"\nFound {len(entities)} entities"
    )

    for entity in entities:

        process_entity(
            entity["name"],
            entity["type"]
        )

    print(
        "\nPipeline Complete."
    )


if __name__ == "__main__":
    main()