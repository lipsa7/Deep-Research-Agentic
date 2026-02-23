from graphs.state import ResearchState
from utils.llm_client import call_llm
from config import CFG


def outline_agent(state: ResearchState) -> ResearchState:
    topic = state["topic"]
    snippets = state.get("unique_snippets", [])

    if not snippets:
        raise ValueError("outline_agent: unique_snippets empty")

    max_snippets = CFG["MAX_SNIPPETS_FOR_OUTLINE"]
    max_chars_per_snippet = CFG["MAX_CHARS_PER_SNIPPET"]
    max_corpus_chars = CFG["MAX_CORPUS_CHARS"]
    max_outline_tokens = CFG["MAX_OUTLINE_TOKENS"]

    snippets = snippets[:max_snippets]

    parts = []
    total_chars = 0

    for s in snippets:
        sid = s.get("id", "?")
        sub = s.get("subtopic", "")
        content = (s.get("content") or "").strip()[:max_chars_per_snippet]

        block = f"[{sid}] ({sub}) {content}\n"
        if total_chars + len(block) > max_corpus_chars:
            break

        parts.append(block)
        total_chars += len(block)

    corpus = "\n".join(parts)
    print("OUTLINE CORPUS SIZE (chars):", len(corpus))

    prompt = f"""
You are a senior research writer.

Using the deduplicated corpus below, generate a detailed outline
for a long-form report on: "{topic}"

Requirements:
- 6–10 main sections (1., 2., 3., ...)
- Each main section has several subsections (1.1, 1.2, 1.3, ...)
- Sub-subsections (1.1.1, 1.1.2) where useful.
- Avoid redundancy between sections.
- Keep headings clear and informative.
- Do NOT list the sources here, just headings and hierarchy.

Corpus:
{corpus}
"""

    outline_text = call_llm(prompt, max_tokens=max_outline_tokens)
    state["outline"] = outline_text
    return state