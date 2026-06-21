import streamlit as st

import pandas as pd

import plotly.express as px

from graph.neo4j_client import get_driver


@st.cache_data(show_spinner=True)
def run_query(query):

    driver = get_driver()

    with driver.session(
        database="supplychaingraph"
    ) as session:

        result = session.run(query)

        return [
            record.data()
            for record in result
        ]

def show_analytics():

    st.title(
        "Knowledge Graph Analytics"
    )

    st.caption(
        "Live statistics from Neo4j"
    )

    # ---------------------------------------
    # Metrics
    # ---------------------------------------

    ports = run_query(

        """
        MATCH (n:Port)

        RETURN count(n) AS value
        """

    )[0]["value"]

    countries = run_query(

        """
        MATCH (n:Country)

        RETURN count(n) AS value
        """

    )[0]["value"]

    commodities = run_query(

        """
        MATCH (n:Commodity)

        RETURN count(n) AS value
        """

    )[0]["value"]

    relationships = run_query(

        """
        MATCH ()-[r]->()

        RETURN count(r) AS value
        """

    )[0]["value"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Ports", ports)

    c2.metric("Countries", countries)

    c3.metric("Commodities", commodities)

    c4.metric("Relationships", relationships)

    st.divider()

    # ---------------------------------------
    # Commodity Distribution
    # ---------------------------------------

    st.subheader(
        "Top Connected Commodities"
    )

    rows = run_query(
    """
    MATCH (c:Commodity)--()

    RETURN

        c.name AS Commodity,

        COUNT(*) AS Connections

    ORDER BY Connections DESC

    LIMIT 15
    """

    )

    df = pd.DataFrame(rows)

    fig = px.bar(

        df,

        x="Commodity",

        y="Connections",

        title="Commodity Connectivity"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # ---------------------------------------

    st.subheader(
        "Top Exporting Countries"
    )

    rows = run_query(

        """
        MATCH (country:Country)-[:EXPORTS]->()

        RETURN

            country.name AS Country,

            count(*) AS Exports

        ORDER BY Exports DESC

        LIMIT 15
        """

    )

    df = pd.DataFrame(rows)

    fig = px.bar(

        df,

        x="Country",

        y="Exports"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # ---------------------------------------

    st.subheader(
        "Top Importing Countries"
    )

    rows = run_query(

        """
        MATCH ()-[:IMPORTED_BY]->(country:Country)

        RETURN

            country.name AS Country,

            count(*) AS Imports

        ORDER BY Imports DESC

        LIMIT 15
        """

    )

    df = pd.DataFrame(rows)

    fig = px.bar(

        df,

        x="Country",

        y="Imports"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # ---------------------------------------

    st.subheader(
        "Relationship Types"
    )

    rows = run_query(
    """
    MATCH ()-[r]->()

    RETURN

        type(r) AS Relationship,

        COUNT(*) AS Count

    ORDER BY Count DESC
    """

    )

    df = pd.DataFrame(rows)

    if df.empty:

        st.info("No data available.")

    else:

        fig = px.pie(

            df,

            values="Count",

            names="Relationship",

            title="Relationship Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    st.success(
        "Analytics Loaded Successfully."
    )