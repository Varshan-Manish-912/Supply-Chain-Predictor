# Supply Chain Risk Predictor

An AI-powered Supply Chain Risk Prediction system that combines **Knowledge Graphs**, **Large Language Models (LLMs)**, and **real-world trade intelligence** to analyze the downstream impact of geopolitical events, natural disasters, port disruptions, and other supply chain risks.

The system automatically builds a trade knowledge graph from web data, enriches it using an LLM, and predicts the impact of disruptions on commodities, countries, and global supply chains.

---

## Features

* Event-based supply chain risk analysis
* AI-powered risk prediction using **Qwen 3 14B**
* Neo4j Knowledge Graph construction and visualization
* Automatic web data collection and enrichment
* Commodity, country, and trade relationship extraction
* Interactive Streamlit dashboard
* Knowledge Graph Explorer with search functionality
* Human-readable AI prediction reports
* Automatic caching of enriched entities to avoid redundant processing

---

# System Architecture

```
                     News Events
                          │
                          ▼
               Entity Extraction Pipeline
                          │
                          ▼
                 Web Data Collection
                (DuckDuckGo + Websites)
                          │
                          ▼
              LLM-Based Information Extraction
                    (Qwen 3 14B)
                          │
                          ▼
               JSON Merge & Normalization
                          │
                          ▼
                Neo4j Knowledge Graph
                          │
          ┌───────────────┴────────────────┐
          ▼                                ▼
 Knowledge Graph Explorer          Graph Context Builder
          │                                │
          └───────────────┬────────────────┘
                          ▼
                AI Risk Prediction Engine
                          │
                          ▼
                  Structured Risk Report
                          │
                          ▼
                 Streamlit Dashboard
```

---

# Project Workflow

## 1. Event Collection

The system begins with a collection of supply chain disruption events stored in:

```
data/events.json
```

Each event contains:

* Title
* Location
* Event type
* Severity
* Summary
* Supply chain impact
* Article URL

---

## 2. Entity Extraction

The pipeline automatically extracts entities such as:

* Ports
* Countries
* Canals
* Straits
* Commodities

Duplicate entities are ignored using a registry.

---

## 3. Web Enrichment

For every unseen entity, the system:

* Searches the web using DuckDuckGo
* Downloads relevant articles
* Extracts webpage text
* Builds a large context document

---

## 4. LLM Information Extraction

Qwen is used to convert raw web text into structured trade information.

Example:

```json
{
  "commodity_flows": [
    {
      "commodity": "coal",
      "major_exporters": ["Australia"],
      "major_importers": ["China","Japan"]
    }
  ]
}
```

Multiple articles are processed independently.

---

## 5. Normalization

The extracted JSON objects are:

* merged
* deduplicated
* semantically normalized

This ensures consistent commodity and country names across the dataset.

---

## 6. Knowledge Graph Construction

The normalized information is inserted into Neo4j.

The graph stores relationships between:

* Ports
* Countries
* Commodities
* Industries

Example relationships:

```
Country ──EXPORTS──► Commodity

Commodity ──IMPORTED_BY──► Country

Port ──HANDLES──► Commodity

Industry ──USES──► Commodity
```

---

## 7. Context Generation

When a prediction is requested, the system queries Neo4j to retrieve:

* alternative exporters
* alternative importers
* related commodities

This dynamic graph context is combined with the normalized trade data.

---

## 8. AI Risk Prediction

The prediction engine receives:

* disruption event
* local trade context
* graph-derived context

Qwen performs structured reasoning and returns JSON in the following format:

```json
{
  "affected_commodities": [],
  "affected_countries": [],
  "alternative_suppliers": [],
  "overall_risk": "",
  "summary": ""
}
```

---

# Streamlit Dashboard

The application provides an interactive dashboard containing:

## Event Explorer

* Browse disruption events
* View event summaries
* Open source articles directly

---

## AI Prediction

Generate structured supply chain impact predictions for any selected event.

Outputs include:

* affected commodities
* affected countries
* alternative suppliers
* overall risk assessment
* executive summary

---

## Knowledge Graph Explorer

Interactive visualization of the Neo4j graph using **PyVis**.

Features:

* Full graph visualization
* Node search
* Relationship exploration
* Color-coded entity types

---

# Technology Stack

| Category            | Technologies            |
| ------------------- | ----------------------- |
| Language            | Python                  |
| Dashboard           | Streamlit               |
| Graph Database      | Neo4j                   |
| LLM                 | Qwen 3 14B (Ollama)     |
| Web Search          | DuckDuckGo Search       |
| Web Scraping        | BeautifulSoup, Requests |
| Graph Visualization | PyVis                   |
| Data Processing     | JSON                    |

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/SupplyChainRiskPredictor.git

cd SupplyChainRiskPredictor
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Neo4j and create a database named:

```
supplychaingraph
```

Install Ollama

```bash
ollama pull qwen3:14b
```

Start the Ollama server

```bash
ollama serve
```

---

# Running the Project

### Build the Knowledge Graph

```bash
python pipeline/pipeline_starter.py
```

---

### Run Prediction

```bash
python prediction/test.py
```

---

### Launch Dashboard

```bash
streamlit run app.py
```

---

# Example Prediction Output

```json
{
  "affected_commodities": [
    {
      "commodity":"coal",
      "impact":"HIGH",
      "price_direction":"UP"
    }
  ],

  "affected_countries":[
    {
      "country":"China",
      "impact":"HIGH"
    }
  ],

  "alternative_suppliers":[
    {
      "commodity":"coal",
      "supplier":"Indonesia"
    }
  ],

  "overall_risk":"HIGH",

  "summary":"Port disruption is expected to significantly impact coal exports."
}
```

---

# Future Improvements

* Multi-hop graph reasoning
* Live news ingestion
* Automatic event detection
* Temporal knowledge graphs
* Shipment route optimization
* Supply chain simulation
* Risk trend visualization
* GraphRAG integration
* Support for multiple LLMs

---

# License

This project is intended for educational and research purposes.

---

## Author

**Varshan Manish**

VIT Vellore

B.Tech Computer Science & Engineering
