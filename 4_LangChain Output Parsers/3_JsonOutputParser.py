"""
File: 3_JsonOutputParser.py
Module: 4_LangChain Output Parsers
Purpose: Demonstrates JsonOutputParser for extracting structured JSON from responses
Description: Shows how to parse model output into JSON format with schema validation
Key Concepts:
- JsonOutputParser: Extract JSON objects from model responses
- Format Instructions: Automatically instruct model on output format
- JSON Parsing: Validate and parse JSON structure
- Schema: Define expected JSON structure for parsing
"""

# Import required classes from langchain
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# Load environment variables
load_dotenv()

# Initialize HuggingFace model endpoint
llm = HuggingFaceEndpoint(
    model="google/gemma-2-2b-it",
    repo_id="google/gemma-2-2b-it",
    task="text-generation",
)

# Wrap with ChatHuggingFace
model = ChatHuggingFace(llm=llm)

# Create JSON output parser
parser = JsonOutputParser()

# Create prompt template with format instructions
# get_format_instructions() adds JSON format hints to the prompt
template = PromptTemplate(
    template="Give me 5 facts about {topic} \n {format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

# Note: Commented examples showing step-by-step parsing
# prompt = template.format()
# result = model.invoke(input=prompt)
# final_result = parser.parse(text=result.content)

# Complete chain: Template -> Model -> JSON Parser
chain = template | model | parser

# Invoke chain to get parsed JSON result
result = chain.invoke(input={"topic": "black hole"})

# Print the parsed JSON result
print(result)
