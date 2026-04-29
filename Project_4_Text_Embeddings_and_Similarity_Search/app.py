# Setup — imports and loading data
# Search logic — similarity search function
# Streamlit UI — text input and results

# Import required libraries
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import CSVLoader
import streamlit as st

# Load Ollama embeddings using Llama 3.2
embeddings = OllamaEmbeddings(model="llama3.2")

# Load the CSV data using LangChain's CSVLoader
loader = CSVLoader(
    file_path="myData.csv",
    csv_args={
        "delimiter": ",",
        "quotechar": '"',
        "fieldnames": ["Words"]
    }
)

# Load documents and skip the header row
data = loader.load()
data = data[1:]

# Store all word embeddings in FAISS database
db = FAISS.from_documents(data, embeddings)

# Function to search for similar words in our FAISS database
def search_similar(user_query):
    # Perform similarity search and return top 3 matches
    results = db.similarity_search(user_query, k=3)
    return results

# Set up the Streamlit page
st.set_page_config(page_title="Word Similarity Search")
st.header("Word Similarity Search 🔍")
st.write("Type a word and I'll find similar things from the database")

# Text input for the user's query
with st.form(key="search_form", clear_on_submit=True):
    user_input = st.text_input("Enter a word:")
    submit = st.form_submit_button("Search")

# When user submits a word, show the top matches
if submit and user_input:
    with st.spinner("Searching..."):
        results = search_similar(user_input)
    st.subheader("Top Matches:")
    for result in results:
        st.write(result.page_content)