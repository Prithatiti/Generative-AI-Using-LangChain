"""
File: 1_TextLoader.py
Module: RAG / 8_LangChain Document Loaders
Purpose: Text document loading for RAG applications
Key Concepts: TextLoader, Document loading, RAG pattern, Chain pipelines
"""

from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate(
    template="Write a summary for the following poem - \n {poem}",
    input_variables=["poem"],
)

parser = StrOutputParser()
text_file_path = "./8_LangChain Document Loaders/Narendra_Modi_Detailed_Profile.txt"

loader = TextLoader(file_path=text_file_path, encoding="utf-8")

docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | model | parser

print(chain.invoke(input={"poem": docs[0].page_content}))
