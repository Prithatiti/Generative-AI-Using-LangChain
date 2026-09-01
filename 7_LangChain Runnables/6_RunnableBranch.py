"""
File: 6_RunnableBranch.py
Module: 7_LangChain Runnables
Purpose: Demonstrates RunnableBranch for conditional routing logic
Description: Shows how to route inputs to different chains based on conditions,
             enabling decision trees and branching logic.
Key Concepts:
- RunnableBranch: Conditional routing of Runnables
- Lambda Predicates: Condition evaluation functions
- RunnablePassthrough: Pass through unchanged when no condition matches
- Workflow: Generate report -> conditionally summarize if too long
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import (
    RunnableSequence,
    RunnablePassthrough,
    RunnableBranch,
)

# Load environment variables
load_dotenv()

# Prompt for generating detailed report
prompt1 = PromptTemplate(
    template="Write a detailed report on {topic}", input_variables=["topic"]
)

# Prompt for summarizing long text
prompt2 = PromptTemplate(
    template="Summarize the following text \n {text}", input_variables=["text"]
)

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Chain for generating the initial report
report_gen_chain = prompt1 | model | parser

# Branching logic: if report > 300 words, summarize it; otherwise pass through
branch_chain = RunnableBranch(
    # Condition: if text has more than 300 words, summarize it
    (lambda x: len(x.split()) > 300, prompt2 | model | parser),
    # Default: pass text through unchanged if condition not met
    RunnablePassthrough(),
)

# Combine: Generate report -> Apply conditional branching
final_chain = RunnableSequence(report_gen_chain, branch_chain)

# Invoke the chain
print(final_chain.invoke(input={"topic": "Russia vs Ukraine"}))
