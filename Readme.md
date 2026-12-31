# 📝 AI Text Summarizer

A local AI-powered text summarization application built with **Python**, **Streamlit**, **LangChain**, and **Ollama**. The application uses the locally running **Llama 3.2 (3B)** model to produce concise, fact-grounded summaries from user-provided text without relying on external cloud APIs.

---

## Overview

The application accepts articles, study notes, or long documents and generates a concise summary along with character count, word count, and compression metrics. For longer inputs, the text is automatically split into overlapping chunks, each chunk is summarized independently, and the intermediate summaries are combined into a single cohesive final summary.

Because it runs on a local Ollama server, all data stays private on the user's machine with zero API costs.

---

## How It Works

![Document-to-summary workflow](assets/summarization-workflow.png)

1. The user pastes a document or notes into the Streamlit interface.
2. The text is cleaned and split into overlapping chunks (`chunk_size=1500`, `chunk_overlap=150`).
3. Each chunk is passed to the local **Llama 3.2 (3B)** model through a LangChain prompt template.
4. Generated chunk summaries are collected and combined.
5. If there is more than one chunk, the combined notes are passed through the summarization chain a second time to produce one cohesive summary.

---

## Application Interface

![AI Text Summarizer Streamlit interface](assets/streamlit-app-screenshot.png)

The Streamlit interface provides:
- A text area for pasting articles or notes.
- Real-time **Original Characters** and **Original Words** counters.
- A **Summarize** button to trigger the LangChain summarization pipeline.
- A **Clear** button to reset the input and session state.
- Output metrics displaying **Summary Characters**, **Summary Words**, and **Word Count Reduction (%)**.
- A sidebar showing a quick architecture overview.

---

## Architecture & Technologies

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| User Interface | Streamlit | Provides the interactive web interface and live text metrics |
| LLM Orchestration | LangChain LCEL | Connects the prompt, model, and output parser (`prompt \| llm \| StrOutputParser()`) |
| Language Model | Llama 3.2 (3B) via Ollama | Generates summaries locally on the user's machine |
| Text Splitting | `RecursiveCharacterTextSplitter` | Splits long text into overlapping chunks |
| Prompt Template | `ChatPromptTemplate` | Defines strict, fact-only summarization instructions |
| Output Parsing | `StrOutputParser` | Extracts clean string responses from the model |

---

## Summarization Workflow

The core summarization logic uses a **map-reduce-style approach**:

- **Map step:** Each text chunk is sent independently to the same LCEL summarization chain.
- **Reduce step:** When multiple chunks exist, their summaries are joined and passed back through the chain to produce one unified final summary.

Text splitter configuration:
- `chunk_size=1500`
- `chunk_overlap=150` (preserves context across chunk boundaries)

---

## Prompt Design

The system prompt instructs the model (`temperature=0`) to:
- Summarize clearly and concisely.
- Use **only** facts explicitly present in the supplied text.
- Avoid outside knowledge, abbreviations, or assumptions.

---

## Code Structure

### 1. `summarizer.py`
Contains the core LangChain summarization logic:
- **`get_summarization_chain()`**: Initializes `ChatOllama(model="llama3.2:3b", temperature=0)`, builds the `ChatPromptTemplate`, and connects them via LCEL (`prompt | llm | StrOutputParser()`).
- **`generate_summary(text)`**: Cleans whitespace, splits text into chunks, runs the map-reduce summarization flow, and returns the final summary.
- **CLI Test Block (`if __name__ == "__main__":`)**: Runs a quick standalone test directly from the terminal.

### 2. `streamlit_app.py`
Contains the interactive Streamlit web application:
- Manages session state (`st.session_state.summary`) and the **Clear** callback.
- Displays input/output character counts, word counts, and percentage reduction metrics.
- Handles empty-input warnings and Ollama runtime errors cleanly.

---

## Project Structure

```text
ai-text-summarizer/
│
├── streamlit_app.py            # Streamlit user interface
├── summarizer.py               # LangChain LCEL summarization logic
├── requirements.txt            # Python dependencies
├── assets/
│   ├── summarization-workflow.png
│   └── streamlit-app-screenshot.png
└── README.md                   # Project documentation
```

---

## Prerequisites

- **Python 3.10+**
- **[Ollama](https://ollama.com/)** installed and running locally
- The **`llama3.2:3b`** model pulled in Ollama:

```bash
ollama pull llama3.2:3b
```

---

## Installation

1. Clone or download this repository:

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

- **Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Ensure Ollama is running in the background with `llama3.2:3b` available.

### Launch the Streamlit Web App
```bash
streamlit run streamlit_app.py
```

### Run the Standalone CLI Test
```bash
python summarizer.py
```

---

## Future Improvements

- Add document upload support (`PDF`, `DOCX`, and `TXT`).
- Allow users to select target summary length (short, medium, detailed) or bullet-point format.
- Add one-click summary download (`.txt` / `.md`).
- Add unit tests for text cleaning, chunking, and summary generation.

---

## Author

**Duvvuri Durga Prasad**
