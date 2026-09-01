"""
File: message_placeholder.py
Module: 2_LangChain Prompts
Purpose: Demonstrates MessagesPlaceholder for dynamic chat history insertion
Description: This script shows how to use MessagesPlaceholder to dynamically
             inject chat history into prompt templates.

Key Concepts:
- MessagesPlaceholder: Dynamic placeholder for variable-length message lists
- Chat History: Previous messages injected into new prompts
- Dynamic vs Static: Allows flexible number of history messages
- Customer Support: Example use case for support agent systems

"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Create a chat prompt template with a placeholder for chat history
# MessagesPlaceholder allows injecting variable number of messages
chat_template = ChatPromptTemplate(
    messages=[
        ("system", "You are a helpful customer support agent"),
        MessagesPlaceholder(
            variable_name="chat_history"
        ),  # Dynamic history placeholder
        ("human", "{query}"),  # Current user query
    ]
)

# Initialize empty chat history
chat_history = []

# Read chat history from file (assumes file exists)
# Note: Production code should handle FileNotFoundError
with open(file="chat_history.txt") as file:
    chat_history.extend(file.readlines())

# Print the chat history
print(chat_history)

# Invoke the template with chat history and query
prompt = chat_template.invoke(
    input={"chat_history": chat_history, "query": "Where is my refund"}
)

# Print the formatted prompt with history
print(prompt)
