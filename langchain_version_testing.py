"""
Script: langchain_version_testing.py
Purpose: Check the current version of LangChain installed in the environment
Description: This utility script helps verify the LangChain version to ensure compatibility
             with the code examples and demonstrations in the learning repository.
Usage: python langchain_version_testing.py
Expected Output: The version number of LangChain (e.g., 0.1.13)
"""

# Import the main langchain module
import langchain

# Print the current version of LangChain
print(langchain.__version__)
