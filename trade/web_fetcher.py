import requests
from bs4 import BeautifulSoup
from trade.utils import slugify
from ddgs import DDGS
import os
import json

def build_search_queries(
    location,
    location_type
):

    if location_type == "PORT":

        return [
            f"{location} major commodities handled",
            f"{location} major export commodities",
            f"{location} major import commodities",
            f"{location} major trading partners",
            f"{location} trade statistics"
        ]

    elif location_type in [
        "STRAIT",
        "CANAL"
    ]:

        return [
            f"{location} commodities transported",
            f"{location} trade flows",
            f"countries dependent on {location}",
            f"{location} shipping statistics",
            f"{location} economic importance"
        ]

    elif location_type == "COUNTRY":

        return [
            f"{location} major exports",
            f"{location} major imports",
            f"{location} major trading partners",
            f"{location} key commodities",
            f"{location} trade statistics"
        ]

    else:

        return [
            f"{location} trade flows",
            f"{location} major commodities",
            f"{location} economic importance",
            f"{location} shipping statistics",
            f"{location} trade statistics"
        ]


def search_query(
    query,
    max_results=2
):

    with DDGS() as ddgs:

        results = list(
            ddgs.text(
                query,
                max_results=max_results
            )
        )

    return results


def get_page_text(url):

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/137.0.0.0 Safari/537.36"
                )
            },
            timeout=15
        )

        if response.status_code != 200:
            return None

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for tag in soup([
            "script",
            "style",
            "noscript"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text

    except Exception as e:

        print(
            f"Failed: {url}"
        )

        print(e)

        return None


def build_enrichment_context(
    results,
    max_chars=5000
):

    context = ""

    for result in results:

        title = result.get(
            "title",
            ""
        )

        url = result.get(
            "href",
            ""
        )

        snippet = result.get(
            "body",
            ""
        )

        context += (
            f"TITLE: {title}\n"
        )

        context += (
            f"URL: {url}\n"
        )

        context += (
            f"SNIPPET: {snippet}\n"
        )

        text = get_page_text(url)

        if text:

            context += (
                "\nFULL_TEXT:\n"
            )

            context += text[:max_chars]

        context += (
            "\n\n"
            + "=" * 80
            + "\n\n"
        )

    return context

def fetch_entity(
    entity_name,
    entity_type
):

    entity_slug = slugify(
        entity_name
    )

    data_dir = os.path.join(
        "..\\data",
        entity_slug
    )

    os.makedirs(
        data_dir,
        exist_ok=True
    )

    queries = build_search_queries(
        entity_name,
        entity_type
    )

    all_results = []

    for query in queries:

        results = search_query(
            query,
            max_results=2
        )

        all_results.extend(
            results
        )

    context = build_enrichment_context(
        all_results
    )

    articles_path = os.path.join(
        data_dir,
        "articles.json"
    )

    with open(
        articles_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            all_results,
            f,
            indent=4,
            ensure_ascii=False
        )

    context_path = os.path.join(
        data_dir,
        "raw_context.txt"
    )

    with open(
        context_path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(context)

    print(
        f"Saved {articles_path}"
    )

    print(
        f"Saved {context_path}"
    )

    return {
    "data_dir": data_dir,
    "context_path": context_path,
    "articles_path": articles_path
    }
if __name__ == "__main__":

    fetch_entity(
        "Strait of Hormuz",
        "STRAIT"
    )