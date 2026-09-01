"""
File: 1_Simple_Chain.py
Module: 5_LangChain Chains
Purpose: Demonstrates basic chain composition with pipe operator
Description: Shows the simplest form of LangChain chains: PromptTemplate | ChatModel | OutputParser
Key Concepts:
- Chain Composition: Using pipe (|) operator to connect components
- Runnable Interface: All components implement Runnable protocol
- Simple Pipeline: Prompt template -> Model -> Parser
- Invocation: Call invoke() with input dictionary
"""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Create a prompt template with a topic variable
prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}", input_variables=["topic"]
)

# Initialize the ChatOpenAI model
model = ChatOpenAI()

# Create a string output parser to extract text from model response
parser = StrOutputParser()

# Compose the chain using pipe operator: Prompt -> Model -> Parser
# This creates a Runnable sequence
chain = prompt | model | parser

# Invoke the chain with input topic
result = chain.invoke(input={"topic": "cricket"})

# Print the result
print(result)

# Print ASCII representation of the chain structure/graph
chain.get_graph().print_ascii()
