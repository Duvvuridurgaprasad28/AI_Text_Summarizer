## ===================================================
# Text summarizer App using Streamlit and LangChain
## ===================================================
# -------------------Importing modules-------------------
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter


model = 'llama3.2:3b'

def get_summarization_chain():
    # Initialize the LLM with Llama 3.2:3b model
    llm = ChatOllama(
    model=model,
    temperature=0,
    )
    
    # Build reusable ChatPromptTemplate with anti-hallucination guardrail
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an assistant for Summarizing tasks. Summarize the provided text clearly and concisely using ONLY the facts given.
            Do NOT use outside knowledge, abbreviations, or assumptions.
            """
        ),
        ("user", "Summarize the following text:\n{chunk}")
        ])
    # Connect Prompt -> Model -> String Output Parser via LCEL
    chain = prompt | llm | StrOutputParser()
    return chain

def generate_summary(text: str) -> str:
    """Clean, chunk, and summarize short or long text using Map-Reduce LCEL."""
    clean_text = " ".join(text.split())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=150
    )
    chunks = splitter.split_text(clean_text)

    chain = get_summarization_chain()
    summaries = []

    for chunk in chunks:
        chunk_summary = chain.invoke({"chunk": chunk})
        summaries.append(chunk_summary.strip())

    # If multiple chunks were summarized, combine them into one cohesive final summary
    if len(summaries) > 1:
        combined_notes = "\n\n".join(summaries)
        final_summary = chain.invoke({"chunk": combined_notes})
        return final_summary.strip()

    return summaries[0] 

if __name__ == "__main__":
    print("Testing summarizer.py...")
    text = (
        """In Ithaca, years have passed since King Odysseus departed for the Trojan War. 
        His wife, Queen Penelope, has refused to accept that he is dead, delaying the suitors 
        who have overtaken the royal palace while Telemachus sets out to seek news of his father."""
    )
    print("\nFinal Summary:\n", generate_summary(text)) 
