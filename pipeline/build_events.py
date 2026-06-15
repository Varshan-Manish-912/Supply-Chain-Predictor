import json

from llm.qwen_extractor import extract_event


def main():

    with open(
        "../data/articles.json",
        "r",
        encoding="utf-8"
    ) as f:

        articles = json.load(f)

    events = []

    for index, article in enumerate(
        articles,
        start=1
    ):

        print(
            f"[{index}] Processing"
        )

        try:

            event = extract_event(
                article["content"]
            )

            event["title"] = article["title"]
            event["url"] = article["url"]

            events.append(event)

        except Exception as e:

            print(
                f"Failed article {index}"
            )

            print(e)

    with open(
        "../data/events.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            events,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"\nSaved {len(events)} events"
    )


if __name__ == "__main__":
    main()