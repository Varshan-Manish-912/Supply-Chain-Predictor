import copy


def build_llm_context(
    event: dict,
    normalized_enrichment: dict,
    graph_context: dict
):
    """
    Combines all information that will be sent to the LLM.

    Returns one structured JSON object.
    """

    context = {

        "event": {

            "title": event.get("title", ""),

            "event_type": event.get("event_type", ""),

            "severity": event.get("severity", ""),

            "location": event.get("location", ""),

            "location_type": event.get("location_type", ""),

            "country": event.get("country", ""),

            "summary": event.get("summary", ""),

            "supply_chain_impact":
                event.get(
                    "supply_chain_impact",
                    ""
                )

        },

        "local_trade_context":
            copy.deepcopy(
                normalized_enrichment
            ),

        "graph_context":
            copy.deepcopy(
                graph_context
            )

    }

    return context


if __name__ == "__main__":

    sample_event = {

        "title":
            "Storm hits Brisbane",

        "event_type":
            "WEATHER_EVENT",

        "severity":
            "HIGH",

        "location":
            "Port of Brisbane",

        "location_type":
            "PORT",

        "country":
            "Australia",

        "summary":
            "Major storm disrupted operations.",

        "supply_chain_impact":
            "Port closed."
    }

    sample_local = {

        "commodity_flows": [

            {

                "commodity":
                    "coal"

            }

        ]

    }

    sample_graph = {

        "alternative_exporters": {

            "coal": [

                "Australia",

                "Indonesia"

            ]

        }

    }

    import json

    context = build_llm_context(

        sample_event,

        sample_local,

        sample_graph

    )

    print(

        json.dumps(

            context,

            indent=4,

            ensure_ascii=False

        )

    )