import requests
from bs4 import BeautifulSoup


def get_article_urls():
    url = "https://www.maritime-executive.com"

    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to fetch homepage")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    article_links = set()

    for a in soup.find_all("a", href=True):

        href = a["href"]

        if "maritime-executive.com/article/" in href:
            article_links.add(href)

    return sorted(article_links)