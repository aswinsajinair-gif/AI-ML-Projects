# Import required libraries
from langchain_ollama import ChatOllama
from pypdf import PdfReader
import pandas as pd
import re
import streamlit as st

# Initialize Llama 3.2 via Ollama
llm = ChatOllama(model="llama3.2")

# Function to extract raw text from a PDF file
def get_pdf_text(pdf_doc):
    text = ""
    pdf_reader = PdfReader(pdf_doc)
    # Loop through every page and extract text
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

# Function to send raw text to Llama and extract ALL fields it can find
def extracted_data(raw_text):
    
    # Flexible prompt — no hardcoded fields
    # Llama will extract whatever key-value pairs exist in the invoice
    prompt = f"""You are an invoice data extractor. 
Extract all key-value pairs you can find from this invoice text.

Rules:
- Return ONLY a valid Python dictionary
- No explanation, no extra text, just the dictionary
- Use the exact field names as they appear in the invoice
- If a field has no value, skip it entirely

Invoice text:
{raw_text}

Return only a Python dictionary like this example format:
{{'field1': 'value1', 'field2': 'value2'}}
"""
    # Send to Llama and return response
    response = llm.invoke(prompt)
    return response.content

# Function to process multiple PDFs and combine into one DataFrame
def create_docs(user_pdf_list):
    
    # Start with empty list to collect all invoice dictionaries
    all_data = []
    
    for filename in user_pdf_list:
        print(f"Processing {filename.name}...")
        
        # Step 1: Extract raw text from PDF
        raw_text = get_pdf_text(filename)
        
        # Step 2: Send to Llama for flexible extraction
        llm_response = extracted_data(raw_text)
        
        # Step 3: Parse dictionary from Llama's response
        pattern = r'\{[^{}]+\}'
        match = re.search(pattern, llm_response, re.DOTALL)
        
        if match:
            try:
                # Convert matched text to Python dictionary
                data_dict = eval(match.group())
                all_data.append(data_dict)
                print(f"Done: {filename.name}")
            except Exception as e:
                # If parsing fails, log and skip this invoice
                print(f"Failed to parse {filename.name}: {e}")
        else:
            print(f"No data found in {filename.name}")
    
    # Convert list of dictionaries to DataFrame
    # pandas automatically handles missing fields with NaN
    df = pd.DataFrame(all_data)
    return df

# Set up Streamlit page
st.set_page_config(page_title="Invoice Extraction Bot")
st.title("Invoice Extraction Bot 💁")
st.subheader("Upload any invoices and I'll extract all the data automatically")

# Initialize session state to persist results after download
if "df" not in st.session_state:
    st.session_state.df = None

# File uploader — accepts multiple PDFs
pdfs = st.file_uploader(
    "Upload invoice PDFs here",
    type=["pdf"],
    accept_multiple_files=True
)

# Extract button
if st.button("Extract Data") and pdfs:
    with st.spinner("Extracting data... this may take a moment"):
        st.session_state.df = create_docs(pdfs)

# Show results if they exist in session state
if st.session_state.df is not None:
    st.subheader("Extracted Data:")
    st.dataframe(st.session_state.df)
    
    # Offer CSV download
    csv = st.session_state.df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="invoices_extracted.csv",
        mime="text/csv"
    )
    st.success("Done! ❤️")