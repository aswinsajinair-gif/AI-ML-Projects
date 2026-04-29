# AI & ML Projects Portfolio

A collection of AI, Machine Learning, and Generative AI projects built using Python, LangChain, Ollama (Llama 3.2), and Streamlit.

---

## Generative AI Projects (LangChain + Llama 3.2)

All LLM projects run completely locally using Ollama — no paid API required.

### Project 1 — Chatbot with Memory
A conversational chatbot that retains context across multiple turns using LangChain's message schema.
**Tools:** LangChain, Ollama, Llama 3.2

### Project 2 — Conversational AI Web App
A full conversational AI web application with a Streamlit UI and persistent chat history using session state.
**Tools:** LangChain, Ollama, Llama 3.2, Streamlit

### Project 3 — PDF Summarizer
Uploads any PDF, splits it into chunks, summarizes each chunk, and combines into a final summary.
**Tools:** LangChain, Ollama, Llama 3.2, PyPDF, Streamlit

### Project 4 — Text Embeddings & Similarity Search
Semantic similarity search engine using vector embeddings and FAISS. Finds similar items by meaning, not exact words.
**Tools:** LangChain, Ollama Embeddings, FAISS, Streamlit

### Project 5 — Invoice Extraction Bot
Extracts structured data from PDF invoices using an LLM and exports to CSV. Includes a flexible version that works on any invoice format without hardcoded fields.
**Tools:** LangChain, Ollama, Llama 3.2, PyPDF, Pandas, Streamlit

---

## Machine Learning Projects

### Project 6 — Rolling Stones Song Cohort Analysis
Unsupervised ML on 1,610 Spotify songs. Used PCA for dimensionality reduction and KMeans clustering to identify 3 distinct song cohorts. Identified top 2 recommended albums based on popularity analysis.
**Tools:** Pandas, Scikit-learn, PCA, KMeans, Matplotlib, Seaborn

### Project 7 — Employee Turnover Analytics
Supervised ML to predict employee turnover. Handled class imbalance with SMOTE, trained and compared Logistic Regression, Random Forest and Gradient Boosting models using 5-fold cross validation and ROC-AUC scoring.
**Tools:** Pandas, Scikit-learn, SMOTE, Matplotlib, Seaborn

---

## Tech Stack
- **Language:** Python 3.11
- **LLM:** Llama 3.2 via Ollama (local, no API cost)
- **Frameworks:** LangChain, Streamlit
- **ML:** Scikit-learn, imbalanced-learn
- **Data:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn