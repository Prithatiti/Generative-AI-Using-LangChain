"""
File: 2_ChatModel_Anthropic.py
Module: 1_LangChain Models / 2. ChatModels
Purpose: Demonstrates how to use Anthropic's Claude models with LangChain
Description: This script shows the basic usage of ChatAnthropic for conversational AI
             using Claude 3.5 Sonnet model.

Key Concepts:
- Anthropic: AI company that developed Claude models
- ChatAnthropic: LangChain wrapper for Anthropic's Claude models
- Claude 3.5 Sonnet: Latest Claude model with improved reasoning
- Multi-provider support: LangChain supports multiple AI providers
"""

# Import ChatAnthropic from langchain
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

# Load environment variables (ANTHROPIC_API_KEY) from .env file
load_dotenv()

# Initialize ChatAnthropic with Claude model
# Claude 3.5 Sonnet: Latest Claude model with best performance/cost balance
model = ChatAnthropic(model="claude-3-5-sonnet-20241022")

# Invoke the model with a question
result = model.invoke(input="What is the capital of India")

# Print the response content
print(result.content)
