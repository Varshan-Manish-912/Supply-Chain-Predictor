from web_fetcher import fetch_entity
from enrichment_runner import (
    run_enrichment_pipeline
)


result = fetch_entity(
    "Masirah, Oman",
    "PORT"
)

normalized_json = run_enrichment_pipeline(
    result["context_path"],
    result["data_dir"]
)

print("\nDone.")