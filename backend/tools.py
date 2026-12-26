import os
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()


@tool
def search_websites(subject: str) -> list[dict]:
    """Search the web using Tavily and return top 3 relevant URLs with titles and snippets."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY is missing in your .env file.")

    client = TavilyClient(api_key=api_key)
    response = client.search(query=subject, max_results=3)

    results = []
    for item in response.get("results", []):
        results.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "snippet": item.get("content", "")
        })
    return results


@tool
def scrape_website(url: str) -> str:
    """Fetch and clean the main text content from a webpage using BeautifulSoup."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        paragraphs = [
            p.get_text(" ", strip=True)
            for p in soup.find_all(["h1", "h2", "h3", "p"])
        ]
        clean_text = "\n".join([p for p in paragraphs if len(p) > 30])

        return clean_text[:4500] if clean_text else "No readable text found."
    except Exception as e:
        return f"Failed to scrape {url}: {str(e)}"


if __name__ == "__main__":
    print("1. Testing Tavily Search...")
    sites = search_websites.invoke({"subject": "What is Retrieval Augmented Generation"})
    for i, site in enumerate(sites, 1):
        print(f"   {i}. {site['title']} -> {site['url']}")

    if sites:
        print("\n2. Testing BeautifulSoup Scraper on first URL...")
        text = scrape_website.invoke({"url": sites[0]["url"]})
        print(f"   Extracted {len(text)} characters.")
        print("   Preview:\n", text[:300], "...")