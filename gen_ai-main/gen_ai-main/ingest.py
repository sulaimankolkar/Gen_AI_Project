import os
import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# In some windows environments, chromadb complains about sqlite3 version.
# If you get an error, uncomment these lines:
# __import__('pysqlite3')
# import sys
# sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

def ingest_data():
    if not os.path.exists("movies.csv"):
        print("movies.csv not found. Please run data_setup.py first.")
        return

    print("Loading movies.csv...")
    df = pd.read_csv("movies.csv")
    
    # We will combine the title, genre, year, and plot into the page_content for better semantic search
    documents = []
    for index, row in df.iterrows():
        content = f"Title: {row['title']}\nGenre: {row['genre']}\nYear: {row['year']}\nPlot: {row['plot']}"
        metadata = {"title": row['title'], "genre": row['genre'], "year": row['year']}
        doc = Document(page_content=content, metadata=metadata)
        documents.append(doc)
    
    print(f"Loaded {len(documents)} movies.")
    print("Initializing embedding model (this may download the model on first run)...")
    
    # Use a small, fast local embedding model
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    print("Creating Chroma vector store...")
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    
    print("Ingestion complete. Vector store saved to ./chroma_db")

if __name__ == "__main__":
    ingest_data()
