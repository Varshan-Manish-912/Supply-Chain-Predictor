import streamlit as st


def show_home():

    st.title(
        "Supply Chain Risk Intelligence Platform"
    )

    st.caption(
        "Knowledge Graph + LLM based Global Supply Chain Risk Prediction"
    )

    st.divider()

    # -------------------------------------------------------
    # KPI Cards
    # -------------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Ports",
        16
    )

    c2.metric(
        "Countries",
        80
    )

    c3.metric(
        "Commodities",
        258
    )

    c4.metric(
        "Relationships",
        988
    )

    st.divider()

    # -------------------------------------------------------
    # Overview
    # -------------------------------------------------------

    left, right = st.columns(
        [2, 1]
    )

    with left:

        st.subheader(
            "Project Overview"
        )

        st.markdown(
            """
This platform predicts downstream supply chain disruptions using

- Maritime News Events
- Large Language Models (Qwen)
- Neo4j Knowledge Graph
- Graph Retrieval
- Supply Chain Risk Prediction

The system enriches disrupted locations into a global trade knowledge graph
and performs reasoning using both structured graph data and LLM inference.
"""
        )

    with right:

        st.subheader(
            "Technology Stack"
        )

        st.success("Python")

        st.success("Neo4j")

        st.success("Ollama")

        st.success("Qwen")

        st.success("Streamlit")

    st.divider()

    # -------------------------------------------------------
    # Pipeline
    # -------------------------------------------------------

    st.subheader(
        "Prediction Pipeline"
    )

    st.code(
        """
News Articles
      │
      ▼
Event Extraction
      │
      ▼
Entity Enrichment
      │
      ▼
Knowledge Graph Construction
      │
      ▼
Graph Retrieval
      │
      ▼
LLM Reasoning
      │
      ▼
Supply Chain Risk Prediction
""",
        language="text"
    )

    st.divider()

    # -------------------------------------------------------
    # Features
    # -------------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "Current Capabilities"
        )

        st.checkbox(
            "Event Extraction",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Entity Enrichment",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Knowledge Graph",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Graph Retrieval",
            value=True,
            disabled=True
        )

        st.checkbox(
            "LLM Prediction",
            value=True,
            disabled=True
        )

    with col2:

        st.subheader(
            "Project Summary"
        )

        st.info(
            """
Select **Prediction** from the sidebar to run
the complete pipeline.

The dashboard retrieves graph context from Neo4j,
combines it with local trade knowledge,
and generates downstream supply chain predictions
using Qwen.
"""
        )

    st.divider()

    st.success(
        "System Ready."
    )