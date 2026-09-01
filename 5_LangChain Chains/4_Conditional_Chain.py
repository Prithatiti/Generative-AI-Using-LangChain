"""
File: 4_Conditional_Chain.py
Module: 5_LangChain Chains
Purpose: Demonstrates conditional branching logic in chains
Description: Shows how to use RunnableBranch for routing inputs based on conditions,
             enabling decision-tree-like logic flows in chains.
Key Concepts:
- RunnableBranch: Conditional routing of inputs
- Lambda Functions: Condition evaluation predicates
- Dynamic Routing: Different chains based on data values
- Workflow: Sentiment classification -> different responses based on sentiment
"""

from transformers.data.metrics.squad_metrics import get_final_text
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

# Load environment variables
load_dotenv()

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Define output schema for sentiment classification
class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="Give the sentiment of the feedback"
    )

# Create Pydantic parser for structured output
parser2 = PydanticOutputParser(pydantic_object=Feedback)

# Sentiment classification prompt with format instructions
prompt1 = PromptTemplate(
    template="Classify the sentiment of the following feedback text into postive or negative \n {feedback} \n {format_instruction}",
    input_variables=["feedback"],
    partial_variables={"format_instruction": parser2.get_format_instructions()},
)

# Chain to classify sentiment
classifier_chain = prompt1 | model | parser2
# print(classifier_chain.invoke({'feedback':'This is a terrible smartphone.'}))

# Prompt for responding to positive feedback
prompt2 = PromptTemplate(
    template="Write an appropriate response to this positive feedback \n {feedback}",
    input_variables=["feedback"],
)

# Prompt for responding to negative feedback
prompt3 = PromptTemplate(
    template="Write an appropriate response to this negative feedback \n {feedback}",
    input_variables=["feedback"],
)

# Conditional branch: Route based on sentiment classification
# If positive: use prompt2, if negative: use prompt3, else: default message
branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(func=lambda x: "could not find sentiment"),
)

# Final chain: Classify sentiment -> Route to appropriate response handler
final_chain = classifier_chain | branch_chain

# Test with sample feedback
print(final_chain.invoke(input={"feedback": "This is a beautiful phone"}))

# Print ASCII representation of the chain structure
final_chain.get_graph().print_ascii()

final_chain = classifier_chain | branch_chain

# Test with negative feedback
print(final_chain.invoke(input={"feedback": "This is a terrible phone"}))
# Test with positive feedback
print(final_chain.invoke(input={"feedback": "This is a beautiful phone"}))

# Print ASCII representation of the chain structure
final_chain.get_graph().print_ascii()
