"""
File: 5_PydanticOutputParser.py
Module: 4_LangChain Output Parsers
Purpose: Demonstrates PydanticOutputParser for validated structured output
Description: Shows how to parse model responses into Pydantic models with
             automatic validation and type checking.
Key Concepts:
- PydanticOutputParser: Parse responses into Pydantic models
- Validation: Automatic type and constraint checking
- Field Constraints: Age > 18, required fields, etc.
- Type Safety: Ensure output matches expected schema
"""

# Import required classes from langchain and pydantic
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# Load environment variables
load_dotenv()

# Initialize HuggingFace model endpoint
llm = HuggingFaceEndpoint(repo_id="google/gemma-2-2b-it", task="text-generation")

# Wrap with ChatHuggingFace
model = ChatHuggingFace(llm=llm)


# Define Pydantic model for structured output
class Person(BaseModel):
    # Name field (required)
    name: str = Field(description="Name of the person")
    # Age field with validation constraint (must be > 18)
    age: int = Field(gt=18, description="Age of the person")
    # City field (required)
    city: str = Field(description="Name of the city the person belongs to")


# Create parser for Person model
parser = PydanticOutputParser(pydantic_object=Person)

# Create prompt template with automatic format instructions
template = PromptTemplate(
    template="Generate the name, age and city of a fictional {place} person \n {format_instruction}",
    input_variables=["place"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

# Optional: Print formatted prompt
# prompt = template.invoke(input={"place": "Sri Lankan"})

# Complete chain: Template -> Model -> Pydantic Parser
chain = template | model | parser

# Invoke chain to get validated Person object
final_result = chain.invoke(input={"place": "Sri Lankan"})

# Print the Person object
print(final_result)
