"""
File: prompt_generator.py
Module: 2_LangChain Prompts
Purpose: Demonstrates prompt template generation and saving
Key Concepts:
- PromptTemplate: Reusable template with variable substitution
- Template Validation: Ensure all variables are properly defined
- Template Saving: Export templates to JSON for reuse
"""

# Import PromptTemplate from langchain
from langchain_core.prompts import PromptTemplate

# Create a prompt template for research paper summarization
# Uses multi-line string with variables for customization
template = PromptTemplate(
    template="""
Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}  
Explanation Length: {length_input}  
1. Mathematical Details:  
   - Include relevant mathematical equations if present in the paper.  
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.  
2. Analogies:  
   - Use relatable analogies to simplify complex ideas.  
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.  
Ensure the summary is clear, accurate, and aligned with the provided style and length.
""",
    input_variables=[
        "paper_input",
        "style_input",
        "length_input",
    ],  # Required variables
    validate_template=True,  # Validate all variables are present
)

# Save template to JSON file for reuse across applications
template.save("template.json")
