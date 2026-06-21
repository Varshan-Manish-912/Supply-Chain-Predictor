import json
import ollama


def extract_event(article_text):

    prompt = f"""
You are an expert maritime supply chain analyst.

Analyze the maritime news article below.

Return ONLY valid JSON.

Schema:

{{
    "is_supply_chain_risk": false,

    "event_status": "",

    "risk_score": 0,

    "event_type": "",

    "location": "",

    "location_type": "",

    "country": "",

    "severity": null,

    "affected_ports": [],

    "commodities": [],

    "companies": [],

    "summary": "",

    "supply_chain_impact": ""
}}

Rules:

1. event_type must be one of:

PORT_CONGESTION
PORT_STRIKE
CANAL_RESTRICTION
EXPORT_DISRUPTION
IMPORT_DISRUPTION
SHIP_COLLISION
GEOPOLITICAL_RISK
WEATHER_EVENT
INFRASTRUCTURE_DAMAGE
LABOR_STRIKE
OTHER

2. location_type must be one of:

PORT
CANAL
STRAIT
COUNTRY
REGION
OTHER

3. severity must be one of:

LOW
MEDIUM
HIGH
CRITICAL

4. event_status must be one of:

ACTUAL
POTENTIAL
ANALYSIS
RECOVERY

5. If is_supply_chain_risk is false:

- risk_score must be 0
- event_type must be OTHER
- severity must be null

Examples:

Investment article → OTHER
Shipbuilding contract → OTHER
Fleet expansion → OTHER
Corporate acquisition → OTHER
Technology announcement → OTHER

6. affected_ports must contain only ports explicitly mentioned.

7. commodities must contain only commodities explicitly mentioned.

Examples:

["Crude Oil"]
["LNG"]
["Coal"]
["Containers"]
["Iron Ore"]

8. companies must contain only companies explicitly mentioned.

9. summary should be 1-2 sentences.

10. supply_chain_impact should explain the likely impact on trade flows.

11. If information is missing:

- Use empty string ""
- Use empty list []
- Use null only for severity when not applicable

12. Determine event_status as follows:

ACTUAL
- A disruption, incident, closure, strike,
  collision, weather event, sanction,
  blockade, or conflict is currently occurring
  or has already occurred.

POTENTIAL
- The article discusses a possible future
  disruption, warning, threat, expected
  closure, or emerging risk that has not
  yet occurred.

ANALYSIS
- Opinion pieces, commentary, forecasts,
  cybersecurity discussions, policy analysis,
  investment analysis, or general industry
  analysis.

RECOVERY
- The article discusses reopening,
  restoration, rebuilding, recovery,
  resumption of trade, or return to
  normal operations after a disruption.

13. is_supply_chain_risk must be true if article discusses:

- Port congestion
- Port closure
- Canal restrictions
- Export disruptions
- Import disruptions
- Geopolitical conflicts
- Sanctions
- Labor strikes
- Weather disruptions
- Shipping delays
- Infrastructure damage
- Trade route disruptions

Otherwise false.

14. risk_score must be an integer from 0 to 100.

Suggested scale:

0-20   = Minimal impact
21-40  = Low impact
41-60  = Moderate impact
61-80  = High impact
81-100 = Severe global supply chain impact

15. Risk scoring guidance:

ANALYSIS:
0-20

POTENTIAL:
0-60 unless disruption is imminent

ACTUAL:
Use full 0-100 range

RECOVERY:
0-40 depending on remaining impact

16. Ship orders, ferry construction,
investments, fleet expansion, financing deals,
acquisitions, technology announcements,
shipyard modernization, and corporate
partnerships are usually NOT supply chain
risk events.

17. Do not speculate.

Only extract information explicitly supported
by the article.

Do not invent commodities, ports,
countries, companies, or impacts.

18. Return ONLY valid JSON.

No markdown.
No explanation.
No reasoning.

Article:

{article_text}
"""

    response = ollama.chat(
        model="qwen3:14b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        think = False,
        format = "json"
    )

    text = response["message"]["content"].strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        return json.loads(text)

    except json.JSONDecodeError:

        start = text.find("{")
        end = text.rfind("}")

        if start != -1 and end != -1:
            text = text[start:end + 1]
            return json.loads(text)

        raise