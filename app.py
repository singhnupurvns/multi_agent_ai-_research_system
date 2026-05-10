import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · Multi-Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,300;0,400;1,300&display=swap');

/* ── reset & base ── */
html, body, [class*="css"] { font-family: 'Syne', sans-serif; }

.stApp {
    background: #0a0a0f;
    color: #e8e4dc;
}

/* ── top hero bar ── */
.hero {
    background: linear-gradient(135deg, #0d0d18 0%, #111128 50%, #0d1a14 100%);
    border: 1px solid #1e1e3a;
    border-radius: 16px;
    padding: 3rem 3.5rem 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(100,255,180,0.07) 0%, transparent 70%);
    pointer-events: none;
}
.hero-tag {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.18em;
    color: #4ade80;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
    color: #f0ece4;
    margin: 0 0 0.4rem 0;
}
.hero-title span { color: #4ade80; }
.hero-sub {
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    color: #666680;
    margin: 0;
}

/* ── input card ── */
.input-card {
    background: #0f0f1c;
    border: 1px solid #1e1e3a;
    border-radius: 12px;
    padding: 1.6rem 2rem;
    margin-bottom: 1.6rem;
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div > input {
    background: #13131f !important;
    border: 1px solid #2a2a4a !important;
    border-radius: 8px !important;
    color: #e8e4dc !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: #4ade80 !important;
    box-shadow: 0 0 0 2px rgba(74,222,128,0.12) !important;
}
.stTextInput label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    color: #555570 !important;
    text-transform: uppercase !important;
}

/* ── button ── */
.stButton > button {
    background: #4ade80 !important;
    color: #080810 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.05em !important;
    padding: 0.65rem 2.2rem !important;
    transition: all 0.18s ease !important;
}
.stButton > button:hover {
    background: #86efac !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 24px rgba(74,222,128,0.25) !important;
}

/* ── pipeline steps ── */
.pipeline-steps {
    display: flex;
    gap: 0.6rem;
    margin-bottom: 1.8rem;
    flex-wrap: wrap;
}
.step-pill {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    background: #0f0f1c;
    border: 1px solid #1e1e3a;
    border-radius: 100px;
    padding: 0.35rem 1rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #444460;
    transition: all 0.3s ease;
}
.step-pill.active {
    border-color: #4ade80;
    color: #4ade80;
    background: rgba(74,222,128,0.06);
}
.step-pill.done {
    border-color: #22c55e44;
    color: #22c55e;
    background: rgba(34,197,94,0.04);
}
.step-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: currentColor;
}

/* ── result panels ── */
.result-panel {
    background: #0d0d1a;
    border: 1px solid #1a1a32;
    border-radius: 12px;
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.panel-header {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    padding: 0.9rem 1.4rem;
    background: #0f0f20;
    border-bottom: 1px solid #1a1a32;
}
.panel-icon {
    font-size: 1rem;
    width: 28px; height: 28px;
    display: flex; align-items: center; justify-content: center;
    background: #13132a;
    border-radius: 6px;
}
.panel-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #666688;
    margin: 0;
}
.panel-body {
    padding: 1.2rem 1.4rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    line-height: 1.75;
    color: #b0aec8;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 360px;
    overflow-y: auto;
}
.panel-body::-webkit-scrollbar { width: 4px; }
.panel-body::-webkit-scrollbar-track { background: #0d0d1a; }
.panel-body::-webkit-scrollbar-thumb { background: #2a2a4a; border-radius: 4px; }

/* ── final report ── */
.report-panel {
    background: linear-gradient(145deg, #0d1a10, #0d0d1a);
    border: 1px solid #1e3a26;
    border-radius: 14px;
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.report-panel .panel-header {
    background: #0e1e13;
    border-bottom-color: #1e3a26;
}
.report-panel .panel-body {
    color: #c8e8d0;
    max-height: 520px;
}

/* ── critic panel ── */
.critic-panel {
    background: linear-gradient(145deg, #1a100d, #0d0d1a);
    border: 1px solid #3a2010;
    border-radius: 14px;
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.critic-panel .panel-header {
    background: #1e1208;
    border-bottom-color: #3a2010;
}
.critic-panel .panel-body {
    color: #e8d0b8;
    max-height: 400px;
}

/* ── divider ── */
.divider {
    border: none;
    border-top: 1px solid #1a1a2e;
    margin: 1.6rem 0;
}

/* ── misc ── */
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #444460;
    margin-bottom: 0.8rem;
}

/* hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-tag">● Multi-Agent Research System</div>
    <h1 class="hero-title">Research<span>Mind</span></h1>
    <p class="hero-sub">search → scrape → write → critique &nbsp;|&nbsp; powered by LangChain agents</p>
</div>
""", unsafe_allow_html=True)


# ── Input ─────────────────────────────────────────────────────────────────────
col1, col2 = st.columns([5, 1], gap="small")
with col1:
    topic = st.text_input(
        "RESEARCH TOPIC",
        placeholder="e.g. Latest advances in quantum error correction",
        label_visibility="visible",
    )
with col2:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    run_btn = st.button("Run Pipeline →", use_container_width=True)


# ── Pipeline step tracker ─────────────────────────────────────────────────────
def render_steps(active: int):
    steps = [
        ("01", "Search Agent"),
        ("02", "Reader Agent"),
        ("03", "Writer Chain"),
        ("04", "Critic Review"),
    ]
    pills = ""
    for i, (num, label) in enumerate(steps):
        cls = "active" if i == active else ("done" if i < active else "step-pill")
        if i < active:
            cls = "step-pill done"
        elif i == active:
            cls = "step-pill active"
        else:
            cls = "step-pill"
        pills += f'<div class="{cls}"><span class="step-dot"></span>{num} · {label}</div>'
    st.markdown(f'<div class="pipeline-steps">{pills}</div>', unsafe_allow_html=True)


def to_str(content) -> str:
    """Normalize agent output to a plain string regardless of type."""
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict):
                parts.append(item.get("text", str(item)))
            else:
                parts.append(str(item))
        return "\n".join(parts)
    return str(content) if not isinstance(content, str) else content


def result_panel(icon, title, content, extra_class=""):
    content = to_str(content)
    safe = content.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    st.markdown(f"""
    <div class="result-panel {extra_class}">
        <div class="panel-header">
            <div class="panel-icon">{icon}</div>
            <p class="panel-title">{title}</p>
        </div>
        <div class="panel-body">{safe}</div>
    </div>
    """, unsafe_allow_html=True)


# ── Run ───────────────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown('<p class="section-label">Pipeline Execution</p>', unsafe_allow_html=True)

        status_box = st.empty()
        steps_box  = st.empty()
        results    = st.container()

        # ── Step 1: Search ───────────────────────────────────────────────────
        with steps_box:
            render_steps(0)
        with status_box:
            st.info("🔍 &nbsp;Search agent is gathering information…")

        from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        search_content = to_str(search_result['messages'][-1].content)

        with results:
            result_panel("🔍", "Search Results", search_content)

        # ── Step 2: Reader ───────────────────────────────────────────────────
        with steps_box:
            render_steps(1)
        with status_box:
            st.info("📄 &nbsp;Reader agent is scraping top resources…")

        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{search_content[:800]}"
            )]
        })
        scraped_content = to_str(reader_result['messages'][-1].content)

        with results:
            result_panel("📄", "Scraped Content", scraped_content)

        # ── Step 3: Writer ───────────────────────────────────────────────────
        with steps_box:
            render_steps(2)
        with status_box:
            st.info("✍️ &nbsp;Writer is drafting the research report…")

        research_combined = (
            f"SEARCH RESULTS:\n{search_content}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{scraped_content}"
        )
        report = to_str(writer_chain.invoke({
            "topic":    topic,
            "research": research_combined,
        }))

        with results:
            result_panel("📝", "Research Report", report, extra_class="report-panel")

        # ── Step 4: Critic ───────────────────────────────────────────────────
        with steps_box:
            render_steps(3)
        with status_box:
            st.info("🧐 &nbsp;Critic is reviewing the report…")

        feedback = to_str(critic_chain.invoke(report))

        with results:
            result_panel("🧐", "Critic Feedback", feedback, extra_class="critic-panel")

        # ── Done ─────────────────────────────────────────────────────────────
        with steps_box:
            render_steps(4)   # all done → render past the last step
        with status_box:
            st.success("✅ &nbsp;Pipeline complete!")

        # ── Download ─────────────────────────────────────────────────────────
        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        full_output = (
            f"# Research Report: {topic}\n\n"
            f"## Search Results\n{search_content}\n\n"
            f"## Scraped Content\n{scraped_content}\n\n"
            f"## Report\n{report}\n\n"
            f"## Critic Feedback\n{feedback}\n"
        )
        st.download_button(
            label="⬇ Download Full Report (.txt)",
            data=full_output,
            file_name=f"research_{topic[:40].replace(' ','_')}.txt",
            mime="text/plain",
        )