"""
File: llm_demo.py
Module: 1_LangChain Models / 1. LLMs
Purpose: Demonstrates how to use OpenAI's LLM (Large Language Model) with LangChain
Description: This script shows the basic usage of the OpenAI LLM class for text generation
             using the older GPT-3.5-turbo-instruct model endpoint.

Key Concepts:
- LLM (Language Model): Models that take text input and produce text output
- OpenAI: Provider of the GPT models
- gpt-3.5-turbo-instruct: Text completion model (different from chat models)
"""

# Import OpenAI LLM from langchain
from langchain_openai import OpenAI
from dotenv import load_dotenv

# Load environment variables (OPENAI_API_KEY) from .env file
load_dotenv()

# Initialize the LLM with gpt-3.5-turbo-instruct model for text completion
# Note: This is different from ChatOpenAI which uses chat-based models
llm = OpenAI(model="gpt-3.5-turbo-instruct")

# Invoke the LLM with a question
result = llm.invoke(input="What is Pluto?")

# Print the generated response
print(result)