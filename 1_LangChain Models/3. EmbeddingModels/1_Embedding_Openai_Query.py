"""
File: 1_Embedding_Openai_Query.py
Module: 1_LangChain Models / 3. EmbeddingModels
Purpose: Demonstrates how to create embeddings for a single query using OpenAI
Description: This script shows how to convert text into vector embeddings
             that can be used for semantic similarity searches and RAG systems.

Key Concepts:
- Embeddings: Dense vector representations of text (e.g., 3072 dimensions)
- Semantic Search: Finding similar content based on meaning, not keywords
- text-embedding-3-large: OpenAI's latest embedding model
- dimensions: Parameter to control embedding dimensionality (32-3072)
- Query Embedding: Embedding for a search query

"""

# Import OpenAI embeddings from langchain
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# Load environment variables (OPENAI_API_KEY) from .env file
load_dotenv()

# Initialize OpenAI embeddings with specific model and dimensions
# - model: text-embedding-3-large (latest OpenAI embedding model)
# - dimensions: 32 (reduced from 3072 for faster processing, good for demos)
embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=32)

# Embed a single query text into a vector representation
vector = embedding.embed_query(text="Delhi is the capital of India")

# Print the vector representation of the query
print(str(vector))
