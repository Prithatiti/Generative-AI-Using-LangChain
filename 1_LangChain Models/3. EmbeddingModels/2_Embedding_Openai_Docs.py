"""
File: 2_Embedding_Openai_Docs.py
Module: 1_LangChain Models / 3. EmbeddingModels
Purpose: Demonstrates how to create embeddings for multiple documents using OpenAI
Description: This script shows how to convert multiple documents into vector embeddings
             for building document vectorstores used in RAG (Retrieval Augmented Generation).

Key Concepts:
- Batch Embedding: Processing multiple documents at once (more efficient)
- Document Embeddings: Embeddings for passages, articles, or text chunks
- Vectorstore: Collection of embeddings indexed for fast similarity search
- Semantic Search: Find similar documents based on meaning

"""

# Import OpenAI embeddings from langchain
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# Load environment variables (OPENAI_API_KEY) from .env file
load_dotenv()

# Initialize OpenAI embeddings with specific model and dimensions
embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=32)

# Sample documents to embed (geographic facts about Indian capitals)
documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
]

# Convert multiple documents into their vector representations
vectors = embedding.embed_documents(texts=documents)

# Print the vectors for all documents
print(str(vectors))
