"""
File: 4_RunnableLambda_Example.py
Module: 7_LangChain Runnables
Purpose: Demonstrates RunnableLambda for wrapping custom functions
Description: Shows how to convert any Python function into a Runnable
             for use in LangChain chains.
Key Concepts:
- RunnableLambda: Wrap arbitrary functions as Runnables
- Custom Logic: Integrate non-LangChain code into chains
- Function Composition: Combine functions with prompts and models
"""

# Import RunnableLambda from langchain
from langchain_core.runnables import RunnableLambda


# Define a custom function to count words in text
def word_counter(text):
    # Split text by whitespace and count resulting words
    return len(text.split())


# Wrap the function as a Runnable
runnable_word_counter = RunnableLambda(func=word_counter)

# Invoke the runnable with input text
print(runnable_word_counter.invoke(input="Hello, I am Pritha Majumder"))
