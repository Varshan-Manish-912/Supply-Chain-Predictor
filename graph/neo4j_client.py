from neo4j import GraphDatabase


URI = "bolt://127.0.0.1:7687"

USERNAME = "neo4j"
PASSWORD = "neo4jpass"


_driver = None


def get_driver():

    global _driver

    if _driver is None:

        print(
            f"Connecting to {URI}"
        )

        _driver = GraphDatabase.driver(
            URI,
            auth=(
                USERNAME,
                PASSWORD
            )
        )

    return _driver


def close_driver():

    global _driver

    if _driver is not None:

        _driver.close()

        _driver = None


if __name__ == "__main__":

    driver = get_driver()

    with driver.session() as session:

        result = session.run(
            "RETURN 'connected' AS msg"
        )

        print(
            result.single()["msg"]
        )

    close_driver()