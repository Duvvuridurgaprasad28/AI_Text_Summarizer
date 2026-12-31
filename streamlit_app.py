
import streamlit as st
from summarizer import generate_summary


# 1. Page Configuration
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)


# 2. Initialise Session State
if "summary" not in st.session_state:
    st.session_state.summary = None


# 3. Clear Function
def clear_app():
    st.session_state.user_input = ""
    st.session_state.summary = None


# 4. Sidebar
with st.sidebar:
    st.header("Architecture Overview")
    st.markdown("""
    - **Splitter:** RecursiveCharacterTextSplitter
    - **Orchestration:** LangChain LCEL
    - **LLM:** Llama 3.2 (Ollama)
    - **Interface:** Streamlit
    """)
    st.divider()
    st.caption("Built by Duvvuri Durga Prasad")


# 5. Main Interface
st.title("📝 AI Text Summarizer")
st.write(
    "Paste your text below to generate a concise summary."
)


# 6. Text Input
pasted_text = st.text_area(
    "Paste your text here",
    height=250,
    placeholder="Paste your article or notes here...",
    key="user_input"
)


# 7. Original Text Metrics
if pasted_text.strip():
    col1, col2 = st.columns(2)

    col1.metric(
        "Original Characters",
        len(pasted_text)
    )

    col2.metric(
        "Original Words",
        len(pasted_text.split())
    )


# 8. Action Buttons
col1, col2 = st.columns(2)

with col1:
    summarize_clicked = st.button(
        "Summarize",
        type="primary",
        use_container_width=True
    )

with col2:
    st.button(
        "Clear",
        on_click=clear_app,
        use_container_width=True
    )


# 9. Summarization Logic
if summarize_clicked:

    if not pasted_text.strip():
        st.warning("Please paste some text first.")

    else:
        with st.spinner("Generating summary..."):

            try:
                st.session_state.summary = generate_summary(
                    pasted_text
                )

            except Exception as e:
                st.session_state.summary = None
                st.error(f"Error generating summary: {e}")


# 10. Display Summary
if st.session_state.summary:

    summary = st.session_state.summary

    st.subheader("Generated Summary")
    st.success(summary)


    # Summary Metrics
    original_words = len(pasted_text.split())
    summary_words = len(summary.split())

    col1, col2 = st.columns(2)

    col1.metric(
        "Summary Characters",
        len(summary)
    )

    col2.metric(
        "Summary Words",
        summary_words
    )


    # Percentage Reduction
    if original_words > 0:

        reduction = (
            (original_words - summary_words)
            / original_words
        ) * 100

        st.metric(
            "Word Count Reduction",
            f"{reduction:.2f}%"
        )
