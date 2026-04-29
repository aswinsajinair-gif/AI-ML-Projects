# Import required libraries
from langchain_ollama import ChatOllama
from pypdf import PdfReader
import pandas as pd
import re

# Initialize Llama 3.2 via Ollama
llm = ChatOllama(model="llama3.2")

# Function to extract raw text from a PDF file
def get_pdf_text(pdf_doc):
    text = ""
    pdf_reader = PdfReader(pdf_doc)
    # Loop through all pages and extract text
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

# Function to send raw text to Llama and extract invoice fields
def extracted_data(raw_text):
    
    # Prompt telling Llama exactly what to extract and what format to return
    prompt = f"""Please extract all the following values: 
invoice no., Description, Quantity, Date, Unit price, Amount, Total, Email, Phone number and Address 
from this data: {raw_text}

Expected output format (return only this dictionary, nothing else):
{{'Invoice no.': '1001329', 'Description': 'Office Chair', 'Quantity': '2', 'Date': '5/4/2023', 'Unit price': '1100.00', 'Amount': '2200.00', 'Total': '2200.00', 'Email': 'Santoshvarma0988@gmail.com', 'Phone number': '9999999999', 'Address': 'Mumbai, India'}}
"""
    # Send prompt to Llama and return the response
    response = llm.invoke(prompt)
    return response.content


# Function to process multiple invoice PDFs and return a DataFrame
def create_docs(user_pdf_list):
    
    # Create empty DataFrame with all required columns
    df = pd.DataFrame(columns=[
        'Invoice no.', 'Description', 'Quantity', 'Date',
        'Unit price', 'Amount', 'Total', 'Email',
        'Phone number', 'Address'
    ])
    
    # Loop through each uploaded PDF file
    for filename in user_pdf_list:
        print(f"Processing {filename.name}...")
        
        # Step 1: Extract raw text from PDF
        raw_text = get_pdf_text(filename)
        
        # Step 2: Send to Llama for extraction
        llm_response = extracted_data(raw_text)
        
        # Step 3: Parse the dictionary from Llama's response
        pattern = r'\{[^{}]+\}'
        match = re.search(pattern, llm_response, re.DOTALL)
        
        if match:
            # Use the full match instead of just the group
            data_dict = eval(match.group())
            df = pd.concat([df, pd.DataFrame([data_dict])], ignore_index=True)
        else:
            print(f"Could not extract data from {filename.name}")
    
    return df