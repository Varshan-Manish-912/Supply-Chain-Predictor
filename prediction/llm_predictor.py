import json

import ollama


SYSTEM_PROMPT = """
You are an expert supply chain risk analyst.

You are given:

1. A disruption event.

2. Local trade context extracted for the disrupted location.

3. Additional knowledge graph context.

Reason about the downstream effects.

Return ONLY valid JSON.

Schema:

{
    "affected_commodities":[
        {
            "commodity":"",
            "impact":"LOW|MEDIUM|HIGH|CRITICAL",
            "price_direction":"UP|DOWN|STABLE",
            "reason":""
        }
    ],

    "affected_countries":[
        {
            "country":"",
            "impact":"LOW|MEDIUM|HIGH|CRITICAL",
            "reason":""
        }
    ],

    "alternative_suppliers":[
        {
            "commodity":"",
            "supplier":""
        }
    ],

    "overall_risk":"LOW|MEDIUM|HIGH|CRITICAL",

    "summary":""
}

Return JSON only.

Do not explain.
"""


def predict_supply_chain_risk(
    context_json
):


    prompt = json.dumps(

        context_json,

        indent=2,

        ensure_ascii=False

    )

    response = ollama.chat(

        model="qwen3:14B",
        format= "json",
        messages=[

            {

                "role": "system",

                "content": SYSTEM_PROMPT

            },

            {

                "role": "user",

                "content": prompt

            }

        ],

        options={

            "temperature": 0.2,

            "num_predict": 2048

        },

        think=False

    )

    content = response["message"]["content"]

    print()

    print("=" * 80)

    print("RAW LLM RESPONSE")

    print("=" * 80)

    print(content)

    print()

    try:

        return json.loads(content)

    except Exception:

        start = content.find("{")

        end = content.rfind("}")

        if start != -1 and end != -1:

            try:

                return json.loads(

                    content[start:end + 1]

                )

            except Exception:

                pass

        return {

            "raw_output": content

        }


if __name__ == "__main__":

    sample = {

        "event": {

            "location": "Port of Brisbane",

            "severity": "HIGH",

            "event_type": "WEATHER_EVENT"

        },

        "local_trade_context": {

            "commodity_flows": [

                {

                    "commodity": "coal",

                    "major_importers": [

                        "China",

                        "Japan"

                    ]

                }

            ]

        },

        "graph_context": {

            "alternative_exporters": {

                "coal": [

                    "Indonesia",

                    "South Africa"

                ]

            }

        }

    }

    prediction = predict_supply_chain_risk(

        sample

    )

    print()

    print("=" * 80)

    print("PARSED JSON")

    print("=" * 80)

    print(

        json.dumps(

            prediction,

            indent=4,

            ensure_ascii=False

        )

    )