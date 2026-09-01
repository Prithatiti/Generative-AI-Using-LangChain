"""
File: chat_prompt_template.py
Module: 2_LangChain Prompts
Purpose: Demonstrates ChatPromptTemplate with system and human message roles
Description: This script shows how to structure multi-turn conversations
             with system instructions and user queries.

Key Concepts:
- ChatPromptTemplate: Template for chat-based conversations
- System Messages: Instructions for model behavior
- Human Messages: User queries
- Message Roles: Different types of messages in conversations
- Variable Substitution: Filling placeholders in messages

"""

# Import ChatPromptTemplate from langchain
from langchain_core.prompts import ChatPromptTemplate

# Create a chat prompt template with system and user messages
# System message: Sets behavior context for the model
# Human message: User input with variables
chat_template = ChatPromptTemplate(
    [
        ("system", "You are a helpful {domain} expert"),
        ("human", "Explain in simple terms, what is {topic}"),
    ]
)

# Fill in the template variables
prompt = chat_template.invoke(
    input={
        "domain": "cricket",  # Substitute domain variable
        "topic": "Dusra",  # Substitute topic variable
    }
)

# Print the formatted prompt
print(prompt)
