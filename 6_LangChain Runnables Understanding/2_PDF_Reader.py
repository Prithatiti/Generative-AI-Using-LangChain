from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()


# --------------------------------------------------
# 1. Load the document
# --------------------------------------------------

loader = TextLoader("docs.txt")  # Make sure docs.txt exists
documents = loader.load()


# --------------------------------------------------
# 2. Split the text into smaller chunks
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

docs = text_splitter.split_documents(documents)


# --------------------------------------------------
# 3. Convert text into embeddings & store in FAISS
# --------------------------------------------------

embeddings = OpenAIEmbeddings()

vectorstore = FAISS.from_documents(docs, embeddings)


# --------------------------------------------------
# 4. Create a retriever
# --------------------------------------------------

retriever = vectorstore.as_retriever()


# --------------------------------------------------
# 5. Manually retrieve relevant documents
# --------------------------------------------------

query = "What are the key takeaways from the document?"

retrieved_docs = retriever.invoke(query)


# --------------------------------------------------
# 6. Combine retrieved text into a single prompt
# --------------------------------------------------

retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])


# --------------------------------------------------
# 7. Initialize the LLM
# --------------------------------------------------

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)


# --------------------------------------------------
# 8. Manually pass retrieved text to the LLM
# --------------------------------------------------

prompt = f"""
Based on the following text, answer the question:

Question:
{query}

Retrieved Text:
{retrieved_text}
"""

response = llm.invoke(input=prompt)


# --------------------------------------------------
# 9. Print the answer
# --------------------------------------------------

print("Answer:", response.content)
