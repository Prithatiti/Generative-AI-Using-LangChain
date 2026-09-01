"""
File: messages.py
Module: 2_LangChain Prompts
Purpose: Demonstrates different message types in LangChain
Description: This script shows how to create and use different message types
             (System, Human, AI) for structuring conversations.

Key Concepts:
- SystemMessage: Instructions for model behavior
- HumanMessage: User input/question
- AIMessage: Model responses
- Message Roles: Different participants in conversation

"""

# Import message classes from langchain
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# Initialize the chat model
model = ChatOpenAI()

# Create a list of messages for the conversation
# Order matters: system message first, then conversation
messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content="Tell me about LangChain"),
]

# Invoke the model with the messages
result = model.invoke(input=messages)

# Append the AI response to messages (good practice for context)
messages.append(AIMessage(content=result.content))

# Print all messages in the conversation
print(messages)
