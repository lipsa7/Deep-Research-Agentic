# Change this between "DEMO" and "DEEP"
MODE = "DEEP"   # for your 40-page-style runs; use "DEMO" while debugging
 
DEMO = {
    "MAX_SUBTOPICS": 8,
    "SEARCHES_PER_SUBTOPIC": 1,
    "RESULTS_PER_SEARCH": 3,
 
    "MAX_UNIQUE_SNIPPETS": 40,
 
    "MAX_SNIPPETS_FOR_OUTLINE": 25,
    "MAX_CHARS_PER_SNIPPET": 250,
    "MAX_CORPUS_CHARS": 6000,
    "MAX_OUTLINE_TOKENS": 1200,
 
    "MAX_EXPAND_SECTIONS": 8,
    "MAX_SNIPPETS_FOR_EXPAND": 25,
    "MAX_CHARS_PER_SNIPPET_EXPAND": 250,
    "WORDS_PER_SECTION_TARGET": 300,
    "MAX_TOKENS_PER_SECTION": 900,
}
 
DEEP = {
    "MAX_SUBTOPICS": 25,          # you can push to 32 or 40 later
    "SEARCHES_PER_SUBTOPIC": 3,
    "RESULTS_PER_SEARCH": 5,
 
    "MAX_UNIQUE_SNIPPETS": 160,   # after dedup
 
    "MAX_SNIPPETS_FOR_OUTLINE": 80,
    "MAX_CHARS_PER_SNIPPET": 400,
    "MAX_CORPUS_CHARS": 16000,
    "MAX_OUTLINE_TOKENS": 2500,
 
    "MAX_EXPAND_SECTIONS": 25,            # how many headings we'll write out
    "MAX_SNIPPETS_FOR_EXPAND": 80,
    "MAX_CHARS_PER_SNIPPET_EXPAND": 400,
    "WORDS_PER_SECTION_TARGET": 650,      # ~600–800 words per section
    "MAX_TOKENS_PER_SECTION": 1900,
}
 
CFG = DEMO if MODE == "DEMO" else DEEP