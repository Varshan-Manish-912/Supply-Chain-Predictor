import requests
from bs4 import BeautifulSoup
from text_cleaner import clean_text

def extract_article(url):

    try:

        response = requests.get(url)

        if response.status_code != 200:
            return None

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        article = soup.find("article")

        if article is None:
            return None

        title = soup.title.text.strip()

        content = article.get_text(
            separator="\n",
            strip=True
        )
        content = clean_text(content)

        return {
            "title": title,
            "url": url,
            "content": content
        }

    except Exception as e:

        print(f"Error scraping {url}")
        print(e)

        return None