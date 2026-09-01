"""
File: 1_ChatModel_OpenAI.py
Module: 1_LangChain Models / 2. ChatModels
Purpose: Demonstrates how to use OpenAI's ChatGPT models with LangChain
Description: This script shows the basic usage of ChatOpenAI for conversational AI
             using the GPT-4o model with specific parameters.

Key Concepts:
- ChatOpenAI: Wrapper for OpenAI's chat models (different from LLM)
- Chat Models: Take a list of messages and return a message response
- temperature: Controls randomness (0=deterministic, 1.5=creative)
- max_completion_tokens: Limits the response length

Note: The temperature value of 1.5 is high; typical values are 0-1
"""

# Import ChatOpenAI from langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load environment variables (OPENAI_API_KEY) from .env file
load_dotenv()

# Initialize ChatOpenAI with specific model and parameters
# - model: gpt-4o-2024-08-06 (latest version)
# - temperature: 1.5 (very creative responses)
# - max_completion_tokens: 1000 (limit output to 1000 tokens)
model = ChatOpenAI(
    model="gpt-4o-2024-08-06",
    temperature=1.5,
    max_completion_tokens=1000,
)

# Invoke the model with a question
result = model.invoke(input="What is Pluto?")

# Print the response content (ChatOpenAI returns message objects with .content)
print(result.content)
