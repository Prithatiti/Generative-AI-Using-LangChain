"""
File: emperature.py
Module: 2_LangChain Prompts
Purpose: Demonstrates the effect of temperature parameter on model responses
Description: This script shows how temperature affects randomness and creativity
             of generated responses from the language model.

Key Concepts:
- Temperature: Controls randomness in model outputs (0-2 scale)
  - 0: Deterministic, most likely next tokens
  - 1: Balanced randomness (typical)
  - 1.5+: Very creative but may lose coherence
- Use Cases:
  - Low (0-0.3): Factual and precise tasks
  - Medium (0.5-0.8): Balanced creativity and accuracy
  - High (1.0+): Creative writing and brainstorming

"""

# Import ChatOpenAI from langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create model instance with high temperature for creative responses
# Try different values: 0 (deterministic), 0.5 (balanced), 1.5 (very creative)
model = ChatOpenAI(model="gpt-4", temperature=1.5)
# model = ChatOpenAI(model="gpt-4", temperature=0)

# Invoke the model with a prompt
result = model.invoke(input="Write a 5 line poem on cricket")

# Print the generated response
print(result.content)

print(result.content)
