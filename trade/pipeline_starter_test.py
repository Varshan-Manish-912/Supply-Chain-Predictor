from web_fetcher import fetch_entity
from enrichment_runner import (
    run_enrichment_pipeline
)

from graph.graph_builder import (
    ingest_trade_json
)


ENTITY_NAME = "Port Safaga"
ENTITY_TYPE = "PORT"


# ------------------------------------
# Fetch data
# ------------------------------------

result = fetch_entity(
    ENTITY_NAME,
    ENTITY_TYPE
)

# ------------------------------------
# Run extraction pipeline
# ------------------------------------

normalized_json = run_enrichment_pipeline(
    result["context_path"],
    result["data_dir"]
)

# ------------------------------------
# Build Neo4j graph
# ------------------------------------

ingest_trade_json(
    location_name=ENTITY_NAME,
    trade_json=normalized_json
)

print("\nDone.")