from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
]

vector = embedding.embed_documents(texts=documents)

<<<<<<< HEAD
print(str(object=vector))
=======
print(str(object=vector))
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
