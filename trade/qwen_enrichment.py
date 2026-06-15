import json
import ollama
import os
import re

MODEL_NAME = "qwen3:14b"

EXTRACTION_EXAMPLE = """
Context:
TITLE: Beyond oil: 9 commodities impacted by the Strait of Hormuz crisis
SNIPPET: The Strait of Hormuz disruption is affecting more than oil and gas.

Output:
{
    "commodity_flows": [
        {
            "commodity": "oil",
            "major_exporters": [],
            "major_importers": []
        },
        {
            "commodity": "gas",
            "major_exporters": [],
            "major_importers": []
        }
    ],
    "industries_affected": [],
    "importance_score": 0,
    "trade_role": ""
}
"""

SCHEMA = """
{
    "commodity_flows": [
        {
            "commodity": "",
            "major_exporters": [],
            "major_importers": []
        }
    ],
    "industries_affected": [],
    "importance_score": 0,
    "trade_role": ""
}
"""


def extract_json_from_context(
    context,
    entity_name=None
):
    entity_section = ""

    if entity_name:
        entity_section = f"""
    Primary Entity:

    {entity_name}

    """
    prompt = f"""
    /no_think
    
    CRITICAL:
    
    This task is deterministic extraction.
    
    DO NOT explain.
    DO NOT justify.
    DO NOT summarize.
    DO NOT provide reasoning.
    DO NOT provide analysis.
    
    Return JSON immediately.
    
    Any output that is not valid JSON is incorrect.

    You are a supply chain intelligence extraction engine.

    TASK:

    Extract structured information from the provided context.

    IMPORTANT:

    This is an extraction task.

    Use ONLY information present in the provided context.

    DO NOT:

    - Use external knowledge
    - Invent information
    - Guess missing information
    - Create relationships not supported by the text
    - Explain your reasoning

    ALLOWED:

    You may extract relationships that are explicitly stated.

    Examples:

    Context:

    Brazil exports soybeans and coffee.

    Output:

    {{
        "commodity_flows": [
            {{
                "commodity": "soybeans",
                "major_exporters": ["Brazil"],
                "major_importers": []
            }},
            {{
                "commodity": "coffee",
                "major_exporters": ["Brazil"],
                "major_importers": []
            }}
        ],
        "industries_affected": [],
        "importance_score": 0,
        "trade_role": ""
    }}

    Context:

    Japan imports crude oil and LNG.

    Output:

    {{
        "commodity_flows": [
            {{
                "commodity": "crude oil",
                "major_exporters": [],
                "major_importers": ["Japan"]
            }},
            {{
                "commodity": "LNG",
                "major_exporters": [],
                "major_importers": ["Japan"]
            }}
        ],
        "industries_affected": [],
        "importance_score": 0,
        "trade_role": ""
    }}

    Context:

    The Port of Rotterdam handles crude oil, LNG, chemicals and containers.
    Its major trading partners include Germany, China and the United States.

    Output:

    {{
        "commodity_flows": [
            {{
                "commodity": "crude oil",
                "major_exporters": [],
                "major_importers": ["Germany", "China", "United States"]
            }},
            {{
                "commodity": "LNG",
                "major_exporters": [],
                "major_importers": ["Germany", "China", "United States"]
            }}
        ],
        "industries_affected": [],
        "importance_score": 0,
        "trade_role": ""
    }}

    Rules:

    1. Extract commodities explicitly mentioned.

    2. If the context explicitly states that a country, port, canal,
       strait, region, terminal, company, or entity exports a commodity,
       add that entity to major_exporters.

    3. If the context explicitly states that a country, port, canal,
       strait, region, terminal, company, or entity imports a commodity,
       add that entity to major_importers.

    4. If a commodity is mentioned but no commodity-specific exporter
       or importer is provided:

       You MAY use general trade partners mentioned for the same
       country, port, canal, strait, region, terminal, company,
       or entity.

    5. General trade partners may only be used if they are explicitly
       described in the context as:

       - major trading partners
       - export partners
       - import partners
       - key destinations
       - key sources of imports
       - major markets
       - major buyers
       - major suppliers

    6. Never invent trade partners.

    7. If no exporter information exists anywhere in the context:
       use [].

    8. If no importer information exists anywhere in the context:
       use [].

    9. Extract industries only when explicitly mentioned.

    10. Extract trade_role only when explicitly described.

    11. If no commodities are mentioned:
        return an empty commodity_flows array.

    12. If importance_score is not explicitly stated:
        use 0.

    13. Preserve commodity names exactly as written.

    14. Return VALID JSON ONLY.

    Schema:

    {SCHEMA}

    Context:

    {context}
    """

    response = ollama.chat(
        format="json",
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        think = False,
    )

    content = response["message"]["content"].strip()

    if content.startswith("```json"):
        content = content[7:]

    if content.endswith("```"):
        content = content[:-3]
    content = content.strip()

    print("\nRAW RESPONSE:")
    print("=" * 80)
    print(content)
    print("=" * 80)

    return json.loads(content)

    # return json.loads(content.strip())


def merge_jsons_python(json_list):

    merged = {
        "commodity_flows": [],
        "industries_affected": [],
        "importance_score": 0,
        "trade_role": ""
    }

    commodity_map = {}
    industries = set()
    trade_roles = []

    for data in json_list:

        merged["importance_score"] = max(
            merged["importance_score"],
            data.get("importance_score", 0)
        )

        role = data.get("trade_role", "")
        if role:
            trade_roles.append(role)

        industries.update(
            data.get("industries_affected", [])
        )

        for flow in data.get("commodity_flows", []):

            commodity = flow.get(
                "commodity",
                ""
            ).strip()

            if not commodity:
                continue

            key = commodity.lower()

            if key not in commodity_map:

                commodity_map[key] = {
                    "commodity": commodity,
                    "major_exporters": set(),
                    "major_importers": set()
                }

            commodity_map[key]["major_exporters"].update(
                flow.get("major_exporters", [])
            )

            commodity_map[key]["major_importers"].update(
                flow.get("major_importers", [])
            )

    for flow in commodity_map.values():

        merged["commodity_flows"].append(
            {
                "commodity": flow["commodity"],
                "major_exporters": sorted(
                    flow["major_exporters"]
                ),
                "major_importers": sorted(
                    flow["major_importers"]
                )
            }
        )

    merged["industries_affected"] = sorted(
        industries
    )

    if trade_roles:
        merged["trade_role"] = max(
            trade_roles,
            key=len
        )

    return merged


def normalize_json(
    merged_json
):
    """
    Final semantic normalization pass.

    Uses Qwen ONLY once after Python merging.

    Responsibilities:
    - Merge equivalent commodities
    - Merge equivalent industries
    - Merge exporter/importer lists
    - Deduplicate everything
    - Preserve all information
    """

    prompt = f"""
    You are a supply chain ontology normalization engine.

    Input JSON:

    {json.dumps(merged_json, indent=4)}

    TASK:

    Normalize equivalent entities while preserving all information.

    Guidelines:

    1. Merge entities that clearly refer to the same commodity.
    2. Merge entities that clearly refer to the same country.
    3. Merge entities that clearly refer to the same industry.
    4. Merge exporter lists.
    5. Merge importer lists.
    6. Remove duplicates.
    7. Preserve ALL information.
    8. Keep the highest importance_score.
    9. Keep the most descriptive trade_role.
    10. Do NOT invent information.
    11. Return ONLY valid JSON.
    12. Do NOT explain.
    13. Do NOT use markdown.

    Examples:

    Commodity Examples:

    "oil"
    "crude oil"

    → may become

    "crude oil"


    "LNG"
    "liquefied natural gas"
    "liquified natural gas"

    → may become

    "LNG"


    "fertilizers"
    "fertilizer-related products"

    → may become

    "fertilizers"


    Country Examples:

    "UAE"
    "United Arab Emirates"

    → may become

    "United Arab Emirates"


    Industry Examples:

    "shipping"
    "shipping/transportation"

    → may become

    "shipping"


    Your goal is semantic normalization.

    If two values represent the same real-world entity,
    merge them.

    If they represent different entities,
    keep them separate.

    Schema:

    {{
        "commodity_flows": [
            {{
                "commodity": "",
                "major_exporters": [],
                "major_importers": []
            }}
        ],

        "industries_affected": [],

        "importance_score": 0,

        "trade_role": ""
    }}

    Return JSON only.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        format = "json",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        think = False,
    )

    content = response[
        "message"
    ][
        "content"
    ].strip()

    if content.startswith(
        "```json"
    ):
        content = content[7:]

    if content.endswith(
        "```"
    ):
        content = content[:-3]

    content = content.strip()

    return json.loads(
        content
    )

def slugify(name):

    return re.sub(
        r"[^a-z0-9]+",
        "_",
        name.lower()
    ).strip("_")

def save_json(
    data,
    path
):

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )