# Chatbot

This project is a web-based AI chatbot that answers questions using a retrieval-augmented generation (RAG) approach. It combines a Flask frontend with a vector database and a generative AI model to provide context-aware responses based on stored knowledge.

## Features

- Simple chat interface built with Flask
- Question answering using RAG over a FAISS vector store
- Context-based responses powered by Google Gemini
- Lightweight project structure for easy customization and extension

## Project Structure

- app.py - Main Flask application and chat route
- config.py - Configuration values such as API keys
- rag/ - Retrieval and generation pipeline
- templates/ - HTML templates for the frontend
- static/ - CSS and other static assets
- vectorstore/ - Prebuilt FAISS index files

## Setup

1. Create and activate a virtual environment
   ```bash
   python -m venv myvenv
   myvenv\Scripts\activate
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your API key
   - Add your Google Gemini API key to your environment before running the app.

4. Run the application
   ```bash
   python app.py
   ```

Then open your browser and visit http://127.0.0.1:5000/.

## How It Works

1. A user submits a question through the web interface.
2. The RAG pipeline searches the FAISS vector store for relevant documents.
3. The retrieved context is passed to the language model.
4. The model generates a response grounded in the retrieved content.

## Notes

This project is designed as a beginner-friendly example of building an AI chatbot with retrieval-based knowledge search. You can expand the knowledge base, improve the prompt design, or replace the backend model as needed.
