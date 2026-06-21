from prediction.graph_context import get_graph_context
from prediction.context_builder import build_llm_context
from prediction.llm_predictor import predict_supply_chain_risk as llm_predict
import time
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def slugify(name: str):

    return (
        name.lower()
        .replace("/", "_")
        .replace("\\", "_")
        .replace(" ", "_")
        .replace("-", "_")
    )


def load_normalized_enrichment(location: str):

    folder = DATA_DIR / slugify(location)

    file = folder / "normalized_enrichment.json"

    if not file.exists():

        raise FileNotFoundError(
            f"Normalized enrichment not found:\n{file}"
        )

    with open(
        file,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def predict_supply_chain_risk(

    location,

    severity="HIGH",

    event_type="PORT_DISRUPTION",

    summary="Port disruption.",

    impact=""

):

    total = time.perf_counter()

    print("\nLoading normalized enrichment...")
    t = time.perf_counter()

    normalized = load_normalized_enrichment(location)

    MAX_COMMODITIES = 12

    normalized["commodity_flows"] = normalized.get(
        "commodity_flows",
        []
    )[:MAX_COMMODITIES]

    print(f"Done in {time.perf_counter() - t:.3f}s")

    print("\nGenerating graph context...")
    t = time.perf_counter()

    graph_context = get_graph_context(normalized)

    print(f"Done in {time.perf_counter() - t:.3f}s")

    event = {

        "title": f"Disruption at {location}",

        "event_type": event_type,

        "severity": severity,

        "location": location,

        "location_type": "PORT",

        "country": "",

        "summary": summary,

        "supply_chain_impact": impact

    }

    print("\nBuilding context...")
    t = time.perf_counter()

    context = build_llm_context(

        event,

        normalized,

        graph_context

    )

    print(f"Done in {time.perf_counter() - t:.3f}s")
    print(f"Done in {time.perf_counter() - t:.3f}s")

    print("\nCalling Qwen...")
    t = time.perf_counter()

    prediction = llm_predict(context)

    print(f"Done in {time.perf_counter() - t:.3f}s")

    print(f"\nTOTAL TIME = {time.perf_counter() - total:.3f}s")

    return prediction