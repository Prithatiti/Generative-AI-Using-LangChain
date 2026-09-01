"""
File: 2_Sequential_Chain.py
Module: 5_LangChain Chains
Purpose: Demonstrates sequential chaining - multiple prompts in sequence
Description: Shows how to chain multiple prompt-model-parser sequences together.
             Output from first chain becomes input to next chain.
Key Concepts:
- Sequential Processing: Output of step N feeds input to step N+1
- Multiple Prompts: Multiple PromptTemplates in single chain
- Data Transformation: Each step transforms data for next step
- Workflow: Report generation -> Summarization example
"""

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# First prompt: Generate detailed report
prompt1 = PromptTemplate(
    template="Generate a detailed report on {topic}", input_variables=["topic"]
)

# Second prompt: Create summary from report
prompt2 = PromptTemplate(
    template="Generate a 5 pointer summary from the following text \n {text}",
    input_variables=["text"],
)

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Sequential chain: prompt1 -> model -> parser -> prompt2 -> model -> parser
# Step 1: Generate report from topic
# Step 2: Generate summary from the generated report
chain = prompt1 | model | parser | prompt2 | model | parser

# Invoke the full chain with initial input
result = chain.invoke({"topic": "Unemployment in India"})

# Print the final summary result
print(result)

# Print ASCII representation of the chain structure
chain.get_graph().print_ascii()
