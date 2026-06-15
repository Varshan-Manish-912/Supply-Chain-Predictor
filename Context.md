# Maritime Supply Chain Risk Intelligence System

## Project Goal

Build an automated maritime supply chain risk intelligence platform that:

1. Continuously scrapes maritime news.
2. Identifies supply chain risk events.
3. Extracts structured event information.
4. Enriches events with trade intelligence.
5. Builds a knowledge graph.
6. Determines which commodities, countries, ports, and trade routes are affected.
7. Eventually supports risk analysis and commodity price impact prediction.

The project is intended as a conference-paper-level mini project.

---

# Current Architecture

Current implemented pipeline:

Maritime Executive Website
↓
get_urls.py
↓
extract_article.py
↓
text_cleaner.py
↓
articles.json
↓
qwen_extractor.py
↓
events.json

---

# Technology Stack

Python

BeautifulSoup

Requests

Ollama

Qwen3:14B

Future:

Neo4j

Knowledge Graph

Trade Enrichment Layer

Risk Engine

---

# Current Folder Structure

scraper/
│
├── get_urls.py
├── extract_article.py
├── text_cleaner.py
├── build_dataset.py

llm/
│
└── qwen_extractor.py

pipeline/
│
└── build_events.py

data/
│
├── articles.json
└── events.json

---

# Implemented Components

## 1. URL Discovery

File:

get_urls.py

Purpose:

Scrapes Maritime Executive homepage and collects article URLs.

Current logic:

* Downloads homepage.
* Finds all anchor tags.
* Filters URLs containing:

maritime-executive.com/article/

* Returns unique article URLs.

---

## 2. Article Extraction

File:

extract_article.py

Purpose:

Downloads and extracts article content.

Current logic:

* Requests article page.
* Parses HTML.
* Finds article tag.
* Extracts article text.
* Extracts title.
* Returns:

{
"title": "...",
"url": "...",
"content": "..."
}

---

## 3. Text Cleaning

File:

text_cleaner.py

Purpose:

Removes newsletter and subscription garbage.

Examples removed:

Stay on Top of the Daily Maritime News

Subscribe Now

Get the latest maritime news delivered to your inbox daily.

---

## 4. Dataset Generation

File:

build_dataset.py

Purpose:

Generates articles.json

Pipeline:

Homepage
↓
URLs
↓
Articles
↓
articles.json

Current output:

[
{
"title": "...",
"url": "...",
"content": "..."
}
]

---

## 5. LLM Migration

Originally:

Gemini 2.5 Flash API

Problems:

* Daily request limits
* Frequent 503 errors
* High demand failures
* Not reliable for large datasets

Decision:

Migrate completely to local LLMs.

Selected:

Ollama + Qwen3:14B

Reason:

* Unlimited requests
* No API costs
* Local inference
* Better project reproducibility

---

## 6. Event Extraction

File:

qwen_extractor.py

Purpose:

Convert raw article text into structured maritime supply chain events.

Current Model:

qwen3:14b

---

# Current Event Schema

{
"is_supply_chain_risk": false,

```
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
```

}

---

# Supported Event Types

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

---

# Supported Event Status Types

ACTUAL

POTENTIAL

ANALYSIS

RECOVERY

---

# Risk Scoring System

0-20
Minimal

21-40
Low

41-60
Moderate

61-80
High

81-100
Severe Global Impact

---

# Current Design Philosophy

Important Design Decision:

Qwen is ONLY used for:

* Event identification
* Event classification
* Event extraction

Qwen is NOT trusted for:

* Global trade intelligence
* Major importers
* Major exporters
* Commodity flow statistics

These will be obtained separately.

---

# Key Insight Reached

Event Extraction and Trade Intelligence are separate problems.

Wrong Architecture:

Article
↓
LLM
↓
Everything

Correct Architecture:

Article
↓
LLM
↓
Event
↓
Trade Enrichment
↓
Knowledge Graph

---

# Current Output Quality

Observed:

Qwen3:14B correctly identifies:

* Geopolitical risks
* Weather events
* Port disruptions
* Non-risk investment articles
* Fleet expansion articles
* Shipbuilding announcements

Performance judged good enough for project continuation.

Prompt tuning is considered complete.

Schema is frozen unless critical issues appear.

---

# Important Future Principle

Do NOT continuously modify schema.

Current priority is:

Data → Enrichment → Knowledge Graph

NOT more prompt engineering.

End of Project Context.
