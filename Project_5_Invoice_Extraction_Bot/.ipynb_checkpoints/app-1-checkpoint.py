# Import required libraries
import streamlit as st
from utils import create_docs

# Set up the Streamlit page
st.set_page_config(page_title="Invoice Extraction Bot")
st.title("Invoice Extraction Bot 💁")
st.subheader("Upload invoices and I'll extract the data for you")

# File uploader — accepts multiple PDF files at once
pdfs = st.file_uploader(
    "Upload invoice PDFs here",
    type=["pdf"],
    accept_multiple_files=True  # allows uploading more than one file
)

# Button to trigger extraction
submit = st.button("Extract Data")

if submit and pdfs:
    with st.spinner("Extracting data from invoices... this may take a moment"):
        # Process all uploaded PDFs and get a DataFrame back
        df = create_docs(pdfs)
    
    # Display the extracted data as a table
    st.subheader("Extracted Data:")
    st.dataframe(df)
    
    # Convert DataFrame to CSV and offer download button
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="invoices.csv",
        mime="text/csv"
    )
    
    st.success("Done! Hope I saved you some time ❤️")