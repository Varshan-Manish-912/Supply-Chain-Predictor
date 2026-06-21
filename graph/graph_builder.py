# graph/graph_builder.py

from graph.neo4j_client import get_driver


def ingest_trade_json(
    location_name: str,
    trade_json: dict
):
    """
    Converts extracted trade JSON into Neo4j graph.

    Nodes:
        Port
        Commodity
        Country
        Industry

    Relationships:

        (Port)-[:HANDLES]->(Commodity)

        (Country)-[:EXPORTS]->(Commodity)

        (Commodity)-[:IMPORTED_BY]->(Country)

        (Port)-[:AFFECTS]->(Industry)
    """

    driver = get_driver()

    with driver.session(
            database="supplychaingraph"
    ) as session:

        # ------------------------------------------------
        # Create Port
        # ------------------------------------------------

        session.run(
            """
            MERGE (p:Port {name:$port})
            """,
            port=location_name
        )

        # ------------------------------------------------
        # Commodity Flows
        # ------------------------------------------------

        for flow in trade_json.get(
            "commodity_flows",
            []
        ):

            commodity = flow.get(
                "commodity",
                ""
            ).strip()

            if not commodity:
                continue

            # Commodity Node

            session.run(
                """
                MERGE (c:Commodity {name:$commodity})
                """,
                commodity=commodity
            )

            # Port -> Commodity

            session.run(
                """
                MATCH (p:Port {name:$port})
                MATCH (c:Commodity {name:$commodity})

                MERGE (p)-[:HANDLES]->(c)
                """,
                port=location_name,
                commodity=commodity
            )

            # --------------------------------------------
            # Exporters
            # --------------------------------------------

            for exporter in flow.get(
                "major_exporters",
                []
            ):

                exporter = exporter.strip()

                if not exporter:
                    continue

                session.run(
                    """
                    MERGE (country:Country {name:$country})
                    """,
                    country=exporter
                )

                session.run(
                    """
                    MATCH (country:Country {name:$country})
                    MATCH (commodity:Commodity {name:$commodity})

                    MERGE (country)-[:EXPORTS]->(commodity)
                    """,
                    country=exporter,
                    commodity=commodity
                )

            # --------------------------------------------
            # Importers
            # --------------------------------------------

            for importer in flow.get(
                "major_importers",
                []
            ):

                importer = importer.strip()

                if not importer:
                    continue

                session.run(
                    """
                    MERGE (country:Country {name:$country})
                    """,
                    country=importer
                )

                session.run(
                    """
                    MATCH (commodity:Commodity {name:$commodity})
                    MATCH (country:Country {name:$country})

                    MERGE (commodity)-[:IMPORTED_BY]->(country)
                    """,
                    country=importer,
                    commodity=commodity
                )

        # ------------------------------------------------
        # Industries
        # ------------------------------------------------

        for industry in trade_json.get(
            "industries_affected",
            []
        ):

            industry = industry.strip()

            if not industry:
                continue

            session.run(
                """
                MERGE (i:Industry {name:$industry})
                """,
                industry=industry
            )

            session.run(
                """
                MATCH (p:Port {name:$port})
                MATCH (i:Industry {name:$industry})

                MERGE (p)-[:AFFECTS]->(i)
                """,
                port=location_name,
                industry=industry
            )

        # ------------------------------------------------
        # Trade Role
        # ------------------------------------------------

        trade_role = trade_json.get(
            "trade_role",
            ""
        ).strip()

        if trade_role:

            session.run(
                """
                MATCH (p:Port {name:$port})

                SET p.trade_role = $trade_role
                """,
                port=location_name,
                trade_role=trade_role
            )

        # ------------------------------------------------
        # Importance Score
        # ------------------------------------------------

        importance_score = trade_json.get(
            "importance_score",
            0
        )

        session.run(
            """
            MATCH (p:Port {name:$port})

            SET p.importance_score = $score
            """,
            port=location_name,
            score=importance_score
        )

    print(
        f"[Neo4j] Loaded graph for {location_name}"
    )