from pathlib import Path
import streamlit as st
import sys
from pathlib import Path

from pyvis.network import Network
import streamlit.components.v1 as components
from graph.neo4j_client import get_driver

TEMP_HTML = Path(__file__).parent / "graph.html"


def generate_graph(search_node=None):

    driver = get_driver()

    net = Network(

        height="900px",

        width="100%",

        bgcolor="#0F172A",

        font_color="white",

        directed=True,

        notebook=False

    )
    net.barnes_hut(

        gravity=-40000,

        central_gravity=0.15,

        spring_length=220,

        spring_strength=0.02,

        damping=0.18,

        overlap=0.25

    )

    net.set_options("""
    var options = {
      "physics": {
        "enabled": true,
        "solver": "barnesHut",
        "barnesHut": {
          "gravitationalConstant": -40000,
          "centralGravity": 0.15,
          "springLength": 220,
          "springConstant": 0.02,
          "damping": 0.18,
          "avoidOverlap": 1
        },
        "stabilization": {
          "enabled": true,
          "iterations": 500
        }
      },

      "interaction": {
        "hover": true,
        "navigationButtons": true,
        "keyboard": true,
        "zoomView": true,
        "dragView": true
      },

      "nodes": {
        "shape": "dot",
        "size": 18,
        "font": {
          "size": 18
        }
      },

      "edges": {
        "smooth": true,
        "width": 2
      }
    }
    """)

    color_map = {

        "Port": "#4F81BD",

        "Commodity": "#F1C232",

        "Country": "#6AA84F",

        "Industry": "#8E7CC3"

    }

    with driver.session(
        database="supplychaingraph"
    ) as session:

        if search_node:

            query = """
            MATCH (p)
            WHERE toLower(p.name) CONTAINS toLower($name)

            MATCH (p)-[r*1..2]-(n)

            UNWIND r AS rel

            WITH DISTINCT
                startNode(rel) AS a,
                endNode(rel) AS b,
                type(rel) AS reltype,
                p

            RETURN
                a.name AS src,
                labels(a)[0] AS srcLabel,
                b.name AS dst,
                labels(b)[0] AS dstLabel,
                reltype,
                p.name AS searched
            """

            rows = list(
                session.run(
                    query,
                    name=search_node
                )
            )

            if not rows:
                st.warning(f'No node found matching "{search_node}".')
                return

            result = rows

        else:

            query = """
            MATCH (a)-[r]->(b)
            RETURN
                a.name AS src,
                labels(a)[0] AS srcLabel,
                b.name AS dst,
                labels(b)[0] AS dstLabel,
                type(r) AS reltype
            """

            result = session.run(query)

        added = set()

        for row in result:

            if row["src"] not in added:
                net.add_node(

                    row["src"],

                    label=row["src"],

                    color=color_map.get(
                        row["srcLabel"],
                        "#AAAAAA"
                    ),

                    size=22,

                    borderWidth=2

                )

                added.add(row["src"])

            if row["dst"] not in added:

                net.add_node(

                    row["dst"],

                    label=row["dst"],

                    color=color_map.get(

                        row["dstLabel"],

                        "#AAAAAA"

                    )

                )

                added.add(row["dst"])

            net.add_edge(

                row["src"],

                row["dst"],

                title=row["reltype"],

                label=row["reltype"]

            )

    net.save_graph(

        str(TEMP_HTML)

    )


def show_graph():

    st.title(

        "Knowledge Graph Explorer"

    )

    st.caption(

        "Interactive Neo4j visualization"

    )

    col1, col2 = st.columns([6, 1])

    with col1:
        search = st.text_input(
            "Search Port / Country / Commodity",
            placeholder="Example: Brisbane, LNG, China..."
        )

    with col2:
        st.markdown("<div style='margin-top:28px'></div>", unsafe_allow_html=True)

        reset = st.button(
            "Reset",
            use_container_width=True
        )
    if reset:
        search = ""

    if search:
        generate_graph(search)
    else:
        generate_graph()

    with open(

            TEMP_HTML,

            "r",

            encoding="utf-8"

    ) as f:

        components.html(

            f.read(),

            height=900,

            scrolling=True

        )

    st.divider()

    st.subheader("Graph Legend")

    legend_col1, legend_col2 = st.columns(2)

    with legend_col1:
        st.markdown(
            """
    🟦 **Port**

    🟨 **Commodity**
    """
        )

    with legend_col2:
        st.markdown(
            """
    🟩 **Country**

    🟪 **Industry**
    """
        )