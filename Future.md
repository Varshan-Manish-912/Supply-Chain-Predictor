# Maritime Supply Chain Risk Intelligence System

# Remaining Work and Future Roadmap

This document describes everything that still needs to be implemented.

---

# Current Status

Completed:

✔ Scraper

✔ Article Extraction

✔ Dataset Generation

✔ Local LLM Integration

✔ Event Extraction

✔ Event Schema Design

Current output:

events.json

---

# Next Major Stage

Trade Intelligence Enrichment

This is the most important remaining component.

---

# Why Enrichment Is Needed

Current event:

{
"event_type": "GEOPOLITICAL_RISK",
"location": "Strait of Hormuz"
}

This tells us:

* What happened
* Where it happened

It does NOT tell us:

* Which commodities move through Hormuz
* Which countries export them
* Which countries import them
* Who gets affected

Therefore enrichment is required.

---

# Future Enrichment Output

Example:

{
"location": "Strait of Hormuz",

```
"major_commodities": [
    "Crude Oil",
    "LNG",
    "Petroleum Products"
],

"major_exporters": [
    "Saudi Arabia",
    "Iran",
    "UAE"
],

"major_importers": [
    "China",
    "India",
    "Japan",
    "South Korea"
],

"importance_score": 95
```

}

---

# Trade Enrichment Design

Important:

Trade information should NOT come from Qwen.

Reason:

Local LLM outputs cannot be fully trusted for trade intelligence.

Instead use:

* Knowledge Base
* Web Search
* Trade Databases
* Port Information Sources

---

# Recommended Enrichment Strategy

Hybrid Approach

Step 1:

Check local knowledge base.

If location exists:

Use local data.

Step 2:

If location unknown:

Use web search.

Step 3:

Cache discovered information.

---

# Planned File Structure

trade/

├── enrichment_data.json

├── enrich_events.py

---

# Initial Enrichment Knowledge Base

Manually create entries for:

Strait of Hormuz

Panama Canal

Suez Canal

Port of Singapore

Port of Rotterdam

Port of Shanghai

Port of Brisbane

Port of Los Angeles

Port of Long Beach

Port of Antwerp

These represent high-impact maritime locations.

---

# Enrichment Responsibilities

Given:

Location

Return:

Major Commodities

Major Exporters

Major Importers

Importance Score

Trade Route Importance

---

# Knowledge Graph Stage

After enrichment.

---

# Neo4j Nodes

Event

Location

Port

Commodity

Country

Company

---

# Neo4j Relationships

(Event)-[:AFFECTS]->(Location)

(Location)-[:HANDLES]->(Commodity)

(Country)-[:EXPORTS]->(Commodity)

(Country)-[:IMPORTS]->(Commodity)

(Company)-[:OPERATES_AT]->(Port)

---

# Example Graph

Hormuz Blockade
↓
AFFECTS
↓
Strait of Hormuz
↓
HANDLES
↓
Crude Oil
↓
IMPORTED_BY
↓
India

---

# Automatic Pipeline

Current:

Manual

Future:

Scheduler
↓
Scrape Website
↓
Find New URLs
↓
Extract Articles
↓
Qwen Extraction
↓
Trade Enrichment
↓
Neo4j Update

---

# Duplicate Prevention

Future File:

processed_urls.json

Purpose:

Avoid re-processing old articles.

Pipeline:

New URL?
↓
Yes
↓
Process

No
↓
Skip

---

# Future Risk Engine

After Knowledge Graph.

Input:

Event

Commodity

Importer Countries

Output:

Affected Countries

Affected Commodities

Impact Level

Potential Trade Disruption

Potential Price Risk

---

# Future Price Prediction

Optional Extension.

Possible Inputs:

Event Severity

Commodity

Historical Commodity Prices

Trade Volume

Route Importance

Outputs:

Expected Price Increase

Expected Supply Shock

Risk Category

---

# Current Priority Order

1. Finalize events.json

2. Build enrichment_data.json

3. Build enrich_events.py

4. Build Neo4j graph

5. Automate pipeline

6. Risk engine

7. Price prediction

Everything else is lower priority.

End of Roadmap.
