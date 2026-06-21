def create_country(tx, name):

    tx.run(
        """
        MERGE (:Country {name:$name})
        """,
        name=name
    )


def create_commodity(tx, name):

    tx.run(
        """
        MERGE (:Commodity {name:$name})
        """,
        name=name
    )


def create_port(tx, name):

    tx.run(
        """
        MERGE (:Port {name:$name})
        """,
        name=name
    )