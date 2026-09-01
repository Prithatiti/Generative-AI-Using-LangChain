"""
File: 4_ChatModel_HF_Api.py
Module: 1_LangChain Models / 2. ChatModels
Purpose: Demonstrates how to use HuggingFace API models with LangChain
Description: This script shows how to use open-source models from HuggingFace via their API endpoint
             with ChatHuggingFace wrapper.

Key Concepts:
- HuggingFaceEndpoint: Uses HuggingFace Inference API (requires internet)
- ChatHuggingFace: LangChain wrapper for HuggingFace models
- TinyLlama: Lightweight open-source model suitable for demonstrations
- API-based: Requires HuggingFace API token but good for testing

"""

# Import required classes from langchain
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# Load environment variables (HF_API_TOKEN) from .env file
load_dotenv()

# Initialize HuggingFaceEndpoint with TinyLlama model via API
# - repo_id: Model identifier on HuggingFace Hub
# - task: Type of task (text-generation)
# Note: Requires HF_API_TOKEN environment variable
llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", task="text-generation"
)

# Wrap the endpoint with ChatHuggingFace for chat interface
model = ChatHuggingFace(llm=llm)

# Invoke the model with a question
result = model.invoke(input="What is the capital of India")

# Print the response content
print(result.content)
