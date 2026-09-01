"""
File: chatbot.py
Module: 2_LangChain Prompts
Purpose: Demonstrates multi-turn conversation with chat history
Description: This script shows how to build an interactive chatbot
             that maintains conversation history for context-aware responses.

Key Concepts:
- Conversation History: Stores all previous messages for context
- SystemMessage: Sets behavior/role of the assistant
- HumanMessage: User inputs in conversation
- AIMessage: Model responses
- Multi-turn: Back-and-forth conversation with context

"""

# Import message types from langchain
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the chat model
model = ChatOpenAI()

# Initialize chat history with a system message that defines the bot's role
chat_history = [SystemMessage(content="You are a helpful AI assistant")]

# Interactive conversation loop
while True:
    # Get user input
    user_input = input("You: ")

    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))

    # Exit condition
    if user_input == "exit":
        break

    # Get model response
    result = model.invoke(input=chat_history)

    # Add model response to history for context in next turn
    chat_history.append(AIMessage(content=result.content))

    # Print model response to user
    print("AI: ", result.content)

# Print entire conversation history after exit
print(chat_history)
