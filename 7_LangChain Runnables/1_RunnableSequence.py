"""
File: 1_RunnableSequence.py
Module: 7_LangChain Runnables
Purpose: Demonstrates explicit RunnableSequence composition
Description: Shows how to create chains using RunnableSequence class explicitly,
             as an alternative to using the pipe operator.
Key Concepts:
- RunnableSequence: Explicit sequential composition of Runnables
- Pipe Operator Alternative: Same as prompt | model | parser syntax
- Multiple Stages: Connect multiple prompts and models in sequence
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

# Load environment variables
load_dotenv()

# First prompt: Generate a joke about a topic
prompt1 = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

# Initialize the model
model = ChatOpenAI()

# Output parser to convert model response to string
parser = StrOutputParser()

# Example: Simple sequence (commented out)
# chain = RunnableSequence(prompt1, model, parser)
# print(chain.invoke(input={"topic": "AI"}))

# Second prompt: Explain the joke
prompt2 = PromptTemplate(
    template="Explain the following joke - {text}", input_variables=["text"]
)

# Multi-step sequence: Generate joke -> Explain it
# Equivalent to: prompt1 | model | parser | prompt2 | model | parser
final_chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

# Invoke the full chain
print(final_chain.invoke(input={"topic": "AI"}))
