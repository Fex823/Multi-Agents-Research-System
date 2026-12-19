import os
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.tools import tool
import requests
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_searcher(query: str) -> str:
  """Search the web for a given query and return Title, Url, and snippets."""
  response = tavily.search(query=query, max_results=5)

  if isinstance(response, dict):
    results = response.get("results", [])
  else:
    results = getattr(response, "results", []) or []

  if not results:
    return "No results found."

  out = []
  for r in results:
    if isinstance(r, dict):
      title = r.get("title", "No Title")
      url = r.get("url", "")
      snippet = r.get("content", "")
    else:
      title = getattr(r, "title", "No Title")
      url = getattr(r, "url", "")
      snippet = getattr(r, "content", "")

    out.append(f"Title: {title}\nUrl: {url}\nSnippet: {snippet}\n")

  return "\n----\n".join(out)


@tool
def web_scraper(url: str) -> str:
  """Scrape and return cleaned text from a URL for deeper reading."""
  try:
    response = requests.get(
        url, timeout=10, headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
      tag.decompose()
    return soup.get_text(separator=" ", strip=True)[:3000]

  except Exception as e:
    return f"Unable to scrape url: {str(e)}"