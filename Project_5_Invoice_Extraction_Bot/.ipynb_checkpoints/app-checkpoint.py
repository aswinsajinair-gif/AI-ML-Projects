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
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

# Function to send raw text to Llama and extract invoice fields
def extracted_data(raw_text):
    prompt = f"""Please extract all the following values: 
invoice no., Description, Quantity, Date, Unit price, Amount, Total, Email, Phone number and Address 
from this data: {raw_text}

Return ONLY a Python dictionary, no other text, no explanation:
{{'Invoice no.': '1001329', 'Description': 'Office Chair', 'Quantity': '2', 'Date': '5/4/2023', 'Unit price': '1100.00', 'Amount': '2200.00', 'Total': '2200.00', 'Email': 'Santoshvarma0988@gmail.com', 'Phone number': '9999999999', 'Address': 'Mumbai, India'}}
"""
    response = llm.invoke(prompt)
    return response.content

# Function to process multiple PDFs and return a DataFrame
def create_docs(user_pdf_list):
    df = pd.DataFrame(columns=[
        'Invoice no.', 'Description', 'Quantity', 'Date',
        'Unit price', 'Amount', 'Total', 'Email',
        'Phone number', 'Address'
    ])
    for filename in user_pdf_list:
        print(f"Processing {filename.name}...")
        raw_text = get_pdf_text(filename)
        llm_response = extracted_data(raw_text)
        
        # Try to find a dictionary in the response
        pattern = r'\{[^{}]+\}'
        match = re.search(pattern, llm_response, re.DOTALL)
        if match:
            data_dict = eval(match.group())
            df = pd.concat([df, pd.DataFrame([data_dict])], ignore_index=True)
        else:
            print(f"Could not extract data from {filename.name}")
    return df

# Set up Streamlit page
st.set_page_config(page_title="Invoice Extraction Bot")
st.title("Invoice Extraction Bot 💁")
st.subheader("Upload invoices and I'll extract the data for you")

# Initialize session state to store results between reruns
if "df" not in st.session_state:
    st.session_state.df = None

# File uploader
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
    
    # Download button
    csv = st.session_state.df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="invoices.csv",
        mime="text/csv"
    )
    st.success("Done! Hope I saved you some time ❤️")