"""
File: 3_Embedding_HF_Local.py
Module: 1_LangChain Models / 3. EmbeddingModels
Purpose: Demonstrates how to create local embeddings using HuggingFace models
Description: This script shows how to use sentence-transformers for local embedding generation
             without requiring API calls, enabling offline semantic search.

Key Concepts:
- HuggingFaceEmbeddings: Local embedding using sentence-transformers
- sentence-transformers: Open-source models trained for semantic similarity
- all-MiniLM-L6-v2: Lightweight model (~80MB) great for fast local inference
- Local Processing: Keeps data private, no API calls needed

"""

# Import HuggingFace embeddings from langchain
from langchain_huggingface import HuggingFaceEmbeddings

# Initialize HuggingFace embeddings with sentence-transformers model
# all-MiniLM-L6-v2: Fast, lightweight model optimized for semantic similarity
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Sample documents to embed
documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
]

# Create embeddings for the list of documents using HuggingFace model
vector = embedding.embed_documents(texts=documents)

# Print the vector representations
print(str(vector))
