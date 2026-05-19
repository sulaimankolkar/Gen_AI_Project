import streamlit as st
import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser

# Custom CSS for Netflix-style theme
def set_custom_css():
    st.markdown("""
        <style>
            .stApp {
                background-color: #141414;
                color: #FFFFFF;
            }
            .stTextInput > div > div > input {
                background-color: #333333;
                color: white;
                border: 1px solid #E50914;
            }
            .stButton > button {
                background-color: #E50914;
                color: white;
                font-weight: bold;
                border: none;
                width: 100%;
            }
            .stButton > button:hover {
                background-color: #B20710;
                color: white;
            }
            h1, h2, h3 {
                color: #E50914;
                font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            }
            .movie-card {
                background-color: #333333;
                padding: 15px;
                border-radius: 8px;
                margin-bottom: 10px;
                border-left: 4px solid #E50914;
            }
        </style>
    """, unsafe_allow_html=True)

st.set_page_config(page_title="CineMatch", page_icon="🎬", layout="centered")
set_custom_css()

st.title("🎬 CineMatch")
st.markdown("### The Semantic Movie Recommender")
st.write("Describe the exact vibe, plot, or feeling of the movie you want to watch.")

# Sidebar for API Key
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter Google Gemini API Key", type="password")
    st.markdown("[Get an API Key here](https://aistudio.google.com/app/apikey)")
    st.markdown("---")
    st.write("CineMatch uses RAG to search a database of movie plots based on semantic meaning, not just keywords.")

# Initialize vector database connection
@st.cache_resource
def load_vectorstore():
    if not os.path.exists("./chroma_db"):
        return None
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

vectorstore = load_vectorstore()

if not vectorstore:
    st.error("Vector database not found. Please run `data_setup.py` and then `ingest.py` first.")
    st.stop()

# Main Search Interface
query = st.text_area("What are you in the mood for?", placeholder="e.g., A sci-fi movie where a team goes into people's dreams...")

if st.button("Find Matches"):
    if not api_key:
        st.warning("Please enter your Google Gemini API Key in the sidebar.")
    elif not query:
        st.warning("Please enter a search query.")
    else:
        with st.spinner("Searching the database and analyzing matches..."):
            os.environ["GOOGLE_API_KEY"] = api_key
            
            try:
                # 1. Retrieve the top 3 matching movies from ChromaDB
                retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
                docs = retriever.invoke(query)
                
                # Format the retrieved documents for the prompt
                context_movies = ""
                for i, doc in enumerate(docs):
                    context_movies += f"Movie {i+1}:\n"
                    context_movies += f"{doc.page_content}\n\n"
                
                # 2. Prepare the Prompt and call Gemini API directly
                import google.generativeai as genai
                genai.configure(api_key=api_key)
                
                prompt_text = f"""
                You are CineMatch, an enthusiastic and expert movie recommender.
                A user has asked for a movie with the following criteria: "{query}"
                
                Based on your database, here are the top matching movies:
                {context_movies}
                
                Please provide a personalized recommendation to the user.
                - Start with an exciting opening sentence.
                - Discuss the top movie match and explain EXACTLY why it fits their prompt.
                - Briefly mention the other alternatives.
                - Keep the tone engaging, like a friend recommending a great film.
                """
                
                # 3. Generate response with robust fallback
                response_text = None
                models_to_try = [
                    "gemini-2.5-flash",
                    "models/gemini-2.5-flash",
                    "gemini-2.0-flash",
                    "models/gemini-2.0-flash",
                    "gemini-1.5-flash",
                    "models/gemini-1.5-flash"
                ]
                
                for model_name in models_to_try:
                    try:
                        model = genai.GenerativeModel(model_name)
                        response = model.generate_content(prompt_text)
                        response_text = response.text
                        break
                    except Exception as e:
                        last_error = str(e)
                        continue
                        
                if not response_text:
                    try:
                        available = [m.name for m in genai.list_models() if "gemini" in m.name.lower()]
                        models_str = ", ".join(available) if available else "No Gemini models found"
                    except:
                        models_str = "Could not fetch models"
                    raise Exception(f"Failed. Last error: {last_error}. Your key has access to these Gemini models: {models_str}")
                
                st.markdown("### 🍿 AI Recommendation")
                st.write(response_text)
                
                st.markdown("---")
                st.markdown("### 🗂️ Retrieved Database Matches (Behind the Scenes)")
                for doc in docs:
                    with st.container():
                        st.markdown(f"""
                        <div class="movie-card">
                            <h4 style='color: white; margin-top: 0;'>{doc.metadata.get('title', 'Unknown')} ({doc.metadata.get('year', 'N/A')})</h4>
                            <p style='color: #B0B0B0; font-size: 0.9em; margin-bottom: 5px;'>{doc.metadata.get('genre', 'Unknown')}</p>
                            <p style='color: white; font-size: 0.95em;'>{doc.page_content.split('Plot: ')[-1]}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
            except Exception as e:
                st.error(f"An error occurred: {e}")
