from typing import List, Dict, Any
from graphs.state import ResearchState
from utils.embeddings import embed_texts, cosine_sim
from config import CFG

SIM_THRESHOLD = 0.85 # above this = too similar / duplicate


def dedup_agent(state: ResearchState) -> ResearchState:
    raw: List[Dict[str, Any]] = state.get("raw_results", [])
    if not raw:
        raise ValueError("dedup_agent: 'raw_results' is empty")

    texts = []
    for r in raw:
        txt = (r.get("content") or "").strip()
        texts.append(txt if txt else "")

    print("DEDUPE: embedding", len(texts), "snippets...")
    embeddings = embed_texts(texts)

    unique_snippets: List[Dict[str, Any]] = []
    unique_embeds = []

    for r, emb in zip(raw, embeddings):
        if not unique_embeds:
            unique_snippets.append(r)
            unique_embeds.append(emb)
            continue

        max_sim = max(cosine_sim(emb, ue) for ue in unique_embeds)

        if max_sim < SIM_THRESHOLD:
            unique_snippets.append(r)
            unique_embeds.append(emb)
        # else: drop as duplicate

    max_unique = CFG["MAX_UNIQUE_SNIPPETS"]
    unique_snippets = unique_snippets[:max_unique]

    for i, snip in enumerate(unique_snippets, start=1):
        snip["id"] = i

    print(f"DEDUPE: raw={len(raw)} → unique={len(unique_snippets)} (cap={max_unique})")
    state["unique_snippets"] = unique_snippets
    return state