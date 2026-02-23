import re
from typing import List, Dict
from graphs.state import ResearchState
from utils.llm_client import call_llm
from config import CFG


def split_outline_into_units(outline: str) -> List[Dict[str, str]]:
    """
    Parse outline text into a flat list of headings to expand.
    We treat any line starting with 1., 1.1, 2.3.4 etc. as a heading.
    """
    units = []
    for line in outline.splitlines():
        line = line.strip()
        if not line:
            continue
        if re.match(r"^\d+(\.\d+)*[.)]?\s+", line):
            units.append({
                "id": len(units) + 1,
                "heading": line,
            })
    return units


def expand_agent(state: ResearchState) -> ResearchState:
    outline = state.get("outline", "")
    snippets = state.get("unique_snippets", [])

    if not outline:
        raise ValueError("expand_agent: outline missing")
    if not snippets:
        raise ValueError("expand_agent: unique_snippets missing")

    max_sections = CFG["MAX_EXPAND_SECTIONS"]
    max_snippets_expand = CFG["MAX_SNIPPETS_FOR_EXPAND"]
    max_chars_snippet_expand = CFG["MAX_CHARS_PER_SNIPPET_EXPAND"]
    words_target = CFG["WORDS_PER_SECTION_TARGET"]
    max_tokens = CFG["MAX_TOKENS_PER_SECTION"]

    # Build a global corpus used for all sections (keeps it simple)
    parts = []
    for s in snippets[:max_snippets_expand]:
        sid = s.get("id", "?")
        sub = s.get("subtopic", "")
        content = (s.get("content") or "").strip()[:max_chars_snippet_expand]
        block = f"[{sid}] ({sub}) {content}"
        parts.append(block)
    global_corpus = "\n\n".join(parts)

    units = split_outline_into_units(outline)
    units = units[:max_sections]

    long_form_sections: List[Dict[str, str]] = []

    for u in units:
        heading = u["heading"]
        print("EXPANDING HEADING:", heading)

        prompt = f"""
You are a senior research analyst.

Write a detailed section based on the heading and research snippets below.

Heading:
{heading}

Research Snippets (with IDs for citation):
{global_corpus}

Requirements:
- Aim for around {words_target} words.
- Use an analytical, formal tone.
- Cover as many unique points as possible relevant to this heading.
- Use inline citations like [12] or [3] tied to the snippet IDs.
- Do NOT repeat the same ideas across different headings; focus only on what is most relevant to this heading.
- Do NOT invent sources; only cite IDs that exist in the snippets.
"""

        content = call_llm(prompt, max_tokens=max_tokens)
        long_form_sections.append({
            "heading": heading,
            "content": content.strip(),
        })

    state["sections"] = long_form_sections
    return state