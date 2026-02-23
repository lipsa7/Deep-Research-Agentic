from typing import TypedDict, List, Dict, Any


class ResearchState(TypedDict, total=False):
    topic: str
    subtopics: List[str]

    raw_results: List[Dict[str, Any]]
    unique_snippets: List[Dict[str, Any]]

    outline: str
    sections: List[Dict[str, str]]