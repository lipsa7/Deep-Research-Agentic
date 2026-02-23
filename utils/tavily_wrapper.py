from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

_api_key = os.getenv("TAVILY_API_KEY")
if not _api_key:
    raise RuntimeError("Missing TAVILY_API_KEY in .env")

client = TavilyClient(api_key=_api_key)


def tavily_search(query: str, max_results: int = 5):
    """
    Light wrapper around Tavily advanced search.
    """
    result = client.search(
        query=query,
        search_depth="advanced",
        max_results=max_results,
    )
    return result["results"]