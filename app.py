import streamlit as st
from graphs.main_graph import build_graph
from config import MODE

st.set_page_config(page_title="Deep Research Agentic System", layout="wide")

graph = build_graph()

st.title("Deep Research Agentic System")
st.write(
    f"Current mode: **{MODE}** "
    "(change in config.py between DEMO and DEEP)."
)

topic = st.text_area("Enter your research topic:", height=120)

if st.button("Run Deep Research", type="primary"):
    if not topic.strip():
        st.error("Please enter a topic.")
    else:
        with st.spinner("Running multi-stage research pipeline (this may take a while in DEEP mode)..."):
            init_state = {"topic": topic.strip()}
            final_state = graph.invoke(init_state)

        outline = final_state.get("outline", "")
        sections = final_state.get("sections", [])
        raw_results = final_state.get("raw_results", [])
        unique_snippets = final_state.get("unique_snippets", [])

        st.success("Pipeline completed.")

        st.markdown("### Outline")
        st.text_area("Generated Outline", value=outline, height=300)

        st.markdown("---")
        st.markdown("### Long-form Sections")
        if not sections:
            st.warning("No long-form sections generated.")
        else:
            for sec in sections:
                st.markdown(f"#### {sec['heading']}")
                st.markdown(sec["content"])
                st.markdown("---")

        st.markdown("### Stats")
        st.write(f"- Raw snippets from Tavily: **{len(raw_results)}**")
        st.write(f"- Unique snippets after dedup: **{len(unique_snippets)}**")
        st.write(f"- Sections expanded: **{len(sections)}**")

        with st.expander(" Sample unique snippets"):
            preview = unique_snippets[:10]
            for s in preview:
                st.markdown(f"**[{s.get('id', '?')}] {s.get('title', '').strip()}**")
                st.write(f"_Subtopic_: {s.get('subtopic', '')}")
                st.write(s.get("content", "")[:400] + "...")
                st.write(f"[Source]({s.get('url', '')})")
                st.markdown("---")