from graphs.state import ResearchState
from utils.tavily_wrapper import tavily_search
from config import CFG


def research_agent(state: ResearchState) -> ResearchState:
    subtopics = state.get("subtopics", [])
    if not subtopics:
        raise ValueError("research_agent: no subtopics found in state")

    searches_per_subtopic = CFG["SEARCHES_PER_SUBTOPIC"]
    results_per_search = CFG["RESULTS_PER_SEARCH"]

    all_results = []

    for sub in subtopics:
        for i in range(searches_per_subtopic):
            query = sub if i == 0 else f"{sub} detailed analysis {i}"
            print("TAVILY SEARCH:", query)
            results = tavily_search(query, max_results=results_per_search)

            for r in results:
                content = (r.get("content") or "").strip()
                if not content:
                    continue

                all_results.append({
                    "subtopic": sub,
                    "title": (r.get("title") or "").strip(),
                    "url": r.get("url") or "",
                    "content": content,
                })

    state["raw_results"] = all_results
    print("RAW RESULTS COUNT:", len(all_results))
    return state