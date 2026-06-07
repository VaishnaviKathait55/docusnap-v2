from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from config import GROQ_API_KEY, MODEL, TEMPERATURE, CHUNK_SIZE, CHUNK_OVERLAP
from prompts import map_prompt, combine_prompt


def get_llm():
    return ChatGroq(
        model=MODEL,
        temperature=TEMPERATURE,
        api_key=GROQ_API_KEY
    )


def get_splitter():
    return RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )


def text_to_docs(text):
    splitter = get_splitter()
    chunks = splitter.split_text(text)
    return [Document(page_content=chunk) for chunk in chunks]


def map_phase(docs, llm):
    map_chain = map_prompt | llm
    summaries = []
    for i, doc in enumerate(docs):
        print(f"    summarising chunk {i+1}/{len(docs)}...")
        result = map_chain.invoke({"text": doc.page_content})
        summaries.append(result.content)
    return summaries


def reduce_phase(summaries, llm):
    combined_text = "\n\n".join(summaries)
    combine_chain = combine_prompt | llm
    result = combine_chain.invoke({"text": combined_text})
    return result.content


def summarize(text):
    print(f"\n--- Input received: {len(text)} characters ---")

    docs = text_to_docs(text)
    print(f"--- Split into {len(docs)} chunks ---")

    llm = get_llm()

    print("--- Map phase: summarising each chunk ---")
    summaries = map_phase(docs, llm)

    print("--- Reduce phase: combining summaries ---")
    final = reduce_phase(summaries, llm)

    return final