import requests
from bs4 import BeautifulSoup
from typing import List

MIN_PARAGRAPH_LENGTH = 50


def clean_paragraphs(paragraphs: List[str]) -> str:
    """
    Phase 3: Content cleaning
    """
    seen = set()
    clean_text = []

    for para in paragraphs:
        para = " ".join(para.split())

        if len(para) < MIN_PARAGRAPH_LENGTH:
            continue

        key = para.lower()
        if key in seen:
            continue

        seen.add(key)
        clean_text.append(para)

    return "\n\n".join(clean_text)


def scrape_article(url: str) -> str:
    """
    Phase 2: URL scraping
    Phase 3: Content extraction
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/114.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        raise Exception("Request timed out.")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch URL: {e}")

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove noise
    for tag in soup(["script", "style", "noscript", "footer", "header", "nav"]):
        tag.extract()

    paragraphs = []

    # Prefer <article>
    article = soup.find("article")
    if article:
        paragraphs = [p.get_text(strip=True) for p in article.find_all("p")]

    # Fallback
    if not paragraphs:
        paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]

    cleaned_text = clean_paragraphs(paragraphs)

    if len(cleaned_text) < 100:
        raise Exception("Unable to extract meaningful article content.")

    return cleaned_text
