# Import required libraries
from langchain_ollama import ChatOllama
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import streamlit as st
import tempfile
import os

# Load the Llama 3.2 model via Ollama
llm = ChatOllama(model="llama3.2")

def summarize_pdf(uploaded_file):
    # Save the uploaded file to a temporary location on disk
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    # Load the PDF from the temporary path
    loader = PyPDFLoader(tmp_path)
    pages = loader.load()

    # Split the PDF into smaller chunks for the model to handle
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )
    docs = splitter.split_documents(pages)

    # Summarize each chunk individually
    chunk_summaries = []
    for doc in docs:
        prompt = f"Summarize this text concisely:\n\n{doc.page_content}"
        response = llm.invoke(prompt)
        chunk_summaries.append(response.content)

    # Combine all chunk summaries into one final summary
    combined = "\n\n".join(chunk_summaries)
    final_prompt = f"Combine these summaries into one clear final summary:\n\n{combined}"
    final_summary = llm.invoke(final_prompt)

    # Delete the temporary file after use
    os.unlink(tmp_path)

    return final_summary.content

# Set up the Streamlit page
st.set_page_config(page_title="PDF Summarizer")
st.header("PDF Summarizer 📄")
st.write("Upload a PDF and get a summary powered by Llama 3.2")

# File uploader widget — accepts only PDF files
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

# When a file is uploaded, show a button to trigger summarization
if uploaded_file is not None:
    if st.button("Summarize"):
        with st.spinner("Summarizing... this may take a minute"):
            summary = summarize_pdf(uploaded_file)
        st.subheader("Summary:")
        st.write(summary)