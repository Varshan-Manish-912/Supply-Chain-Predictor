from graph.neo4j_client import get_driver


def get_graph_context(
    normalized_trade_json: dict
):
    """
    Uses Neo4j to enrich the normalized trade JSON
    with graph-derived context.

    Returns

    {
        "alternative_exporters": {...},
        "alternative_importers": {...},
        "related_commodities": {...}
    }
    """

    driver = get_driver()

    context = {

        "alternative_exporters": {},

        "alternative_importers": {},

        "related_commodities": {}

    }

    with driver.session(
        database="supplychaingraph"
    ) as session:

        commodity_flows = normalized_trade_json.get(
            "commodity_flows",
            []
        )

        for flow in commodity_flows:

            commodity = flow.get(
                "commodity",
                ""
            ).strip()

            if not commodity:
                continue

            # -----------------------------------
            # Alternative Exporters
            # -----------------------------------

            exporters = []

            result = session.run(
                """
                MATCH (c:Commodity {name:$commodity})

                <-[:EXPORTS]-

                (country)

                RETURN DISTINCT

                country.name AS name
                """,
                commodity=commodity
            )

            for row in result:

                name = row["name"]

                if name:

                    exporters.append(name)

            context[
                "alternative_exporters"
            ][commodity] = exporters

            # -----------------------------------
            # Alternative Importers
            # -----------------------------------

            importers = []

            result = session.run(
                """
                MATCH (c:Commodity {name:$commodity})

                -[:IMPORTED_BY]->

                (country)

                RETURN DISTINCT

                country.name AS name
                """,
                commodity=commodity
            )

            for row in result:

                name = row["name"]

                if name:

                    importers.append(name)

            context[
                "alternative_importers"
            ][commodity] = importers

            # -----------------------------------
            # Related Commodities
            # -----------------------------------

            related = []

            result = session.run(
                """
                MATCH

                (c1:Commodity {name:$commodity})

                <-[:EXPORTS]-

                (country)

                -[:EXPORTS]->

                (c2:Commodity)

                WHERE c1 <> c2

                RETURN DISTINCT

                c2.name AS commodity
                """,
                commodity=commodity
            )

            for row in result:

                item = row["commodity"]

                if item:

                    related.append(item)

            context[
                "related_commodities"
            ][commodity] = related


    return context


if __name__ == "__main__":

    sample = {

        "commodity_flows": [

            {

                "commodity": "coal"

            },

            {

                "commodity": "LNG"

            }

        ]

    }

    import json

    graph = get_graph_context(
        sample
    )

    print(

        json.dumps(

            graph,

            indent=4,

            ensure_ascii=False

        )

    )