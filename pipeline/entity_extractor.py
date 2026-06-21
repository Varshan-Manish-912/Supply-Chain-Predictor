def extract_entities_from_events(events):

    entities = {}

    for event in events:

        if not event.get(
            "is_supply_chain_risk",
            False
        ):
            continue

        location = (
            event.get(
                "location",
                ""
            ).strip()
        )

        location_type = (
            event.get(
                "location_type",
                ""
            ).strip()
        )

        if (
            location
            and location_type
            and location_type != "OTHER"
        ):

            entities[
                (
                    location,
                    location_type
                )
            ] = True

        for port in event.get(
            "affected_ports",
            []
        ):

            port = port.strip()

            if port:

                entities[
                    (
                        port,
                        "PORT"
                    )
                ] = True

    return [
        {
            "name": name,
            "type": entity_type
        }
        for name, entity_type
        in entities.keys()
    ]