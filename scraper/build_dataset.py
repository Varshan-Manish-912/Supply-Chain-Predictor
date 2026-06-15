from get_urls import get_article_urls
from extract_article import extract_article
import json


def main():

    urls = get_article_urls()

    print(f"Found {len(urls)} URLs\n")

    articles = []

    for index, url in enumerate(urls, start=1):

        print(f"[{index}] Scraping")

        article = extract_article(url)

        if article:
            articles.append(article)

    print(f"\nCollected {len(articles)} articles")

    with open(
        "../data/articles.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            articles,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("\nSaved to data/articles.json")


if __name__ == "__main__":
    main()