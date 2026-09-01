"""
File: 4_Document_Similarity.py
Module: 1_LangChain Models / 3. EmbeddingModels
Purpose: Demonstrates semantic similarity search between query and documents
Description: This script shows how to find the most similar document to a query
             using embeddings and cosine similarity - key for RAG systems.

Key Concepts:
- Cosine Similarity: Measures angle between vectors (0-1 scale, 1 = identical)
- Semantic Search: Find similar content by meaning, not keyword matching
- Query-Document Matching: Essential for RAG and recommendation systems
- Embedding-based Search: Much faster and more accurate than keyword search

Workflow:
1. Create embeddings for all documents
2. Create embedding for the query
3. Calculate similarity scores between query and all documents
4. Return the document with highest similarity score

"""

# Import required libraries
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

# Load environment variables
load_dotenv()

# Initialize OpenAI embeddings with larger dimension for better accuracy
embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)

# Sample documents about famous cricketers
documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers.",
]

# Query to search for
query = "tell me about bumrah"

# Create embeddings for all documents
doc_embeddings = embedding.embed_documents(texts=documents)
# Create embedding for the query
query_embedding = embedding.embed_query(text=query)

# Calculate cosine similarity between query and documents
# Returns array of similarity scores (0-1, higher = more similar)
scores = cosine_similarity([query_embedding], doc_embeddings)[0]

# Find document with maximum similarity score
index, score = max(enumerate(scores), key=lambda item: item[1])

# Print results
print(query)
print(documents[index])  # Most similar document
print("similarity score is:", score)  # Similarity score
