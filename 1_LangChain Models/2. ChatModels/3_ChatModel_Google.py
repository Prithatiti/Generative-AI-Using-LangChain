"""
File: 3_ChatModel_Google.py
Module: 1_LangChain Models / 2. ChatModels
Purpose: Demonstrates how to use Google's Gemini models with LangChain
Description: This script shows the basic usage of ChatGoogleGenerativeAI for conversational AI
             using Google's Gemini 1.5 Pro model.

Key Concepts:
- Google Generative AI: Google's AI service providing Gemini models
- ChatGoogleGenerativeAI: LangChain wrapper for Google's models
- Gemini 1.5 Pro: Latest Gemini model with multimodal capabilities
- API Integration: Each provider requires its own API key

"""

# Import ChatGoogleGenerativeAI from langchain
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables (GOOGLE_API_KEY) from .env file
load_dotenv()

# Initialize ChatGoogleGenerativeAI with Gemini model
# Gemini 1.5 Pro: Latest Google Gemini model
model = ChatGoogleGenerativeAI(model="gemini-1.5-pro")

# Invoke the model with a question
result = model.invoke(input="What is the capital of India")

# Print the response content
print(result.content)
