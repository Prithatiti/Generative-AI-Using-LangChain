"""
File: 2_StrOutputParser.py
Module: 4_LangChain Output Parsers
Purpose: Demonstrates StrOutputParser for converting model output to strings
Description: Shows how to parse model responses and extract plain text strings
Key Concepts:
- StrOutputParser: Extract string content from model responses
- Output Handling: Convert ChatMessage objects to text
- Chain Integration: Use parsers in sequential pipelines
- String Extraction: Access .content from model output
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Initialize model
model = ChatOpenAI()

# First prompt -> Generate detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}", input_variables=["topic"]
)

# Second prompt -> Create summary from report
template2 = PromptTemplate(
    template="Write a 5 line summary on the following text. \n {text}",
    input_variables=["text"],
)

# Create string output parser
# Converts model AIMessage response to string by extracting .content
parser = StrOutputParser()

# Sequential chain with parsing at each step
# Step 1: template1 -> model -> parser (to string)
# Step 2: template2 -> model -> parser (to string)
chain = template1 | model | parser | template2 | model | parser

# Execute the chain
result = chain.invoke({"topic": "black hole"})

# Print final summarized result
print(result)
