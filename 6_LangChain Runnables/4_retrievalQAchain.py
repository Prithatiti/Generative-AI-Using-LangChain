from dotenv import load_dotenv
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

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

vectorstore = FAISS.from_documents(documents=docs, embedding=embeddings)


# --------------------------------------------------
# 4. Create a retriever
# --------------------------------------------------

retriever = vectorstore.as_retriever()


# --------------------------------------------------
# 5. Initialize the LLM
# --------------------------------------------------

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)


# --------------------------------------------------
# 6. Create the prompt
# --------------------------------------------------

prompt = ChatPromptTemplate.from_template(
    template="""
    Answer the following question based only on the provided context.

    <context>
    {context}
    </context>

    Question:
    {input}
    """
)


# --------------------------------------------------
# 7. Create the document chain
# --------------------------------------------------

document_chain = create_stuff_documents_chain(llm, prompt)


# --------------------------------------------------
# 8. Create the retrieval chain
# --------------------------------------------------

qa_chain = create_retrieval_chain(retriever, document_chain)


# --------------------------------------------------
# 9. Ask a question
# --------------------------------------------------

query = "What are the key takeaways from the document?"

response = qa_chain.invoke({"input": query})


# --------------------------------------------------
# 10. Print the answer
# --------------------------------------------------

print("Answer:", response["answer"])
