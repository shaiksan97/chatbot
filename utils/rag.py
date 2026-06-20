import os
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

# Load embedding model
#model = SentenceTransformer("all-MiniLM-L6-v2")
model=None

# Create ChromaDB client
client = chromadb.Client()

# Create collection
collection = client.get_or_create_collection("support_docs")

# Prevent duplicate loading
loaded = False


def load_documents():

    global loaded

    if loaded:
        return

    docs_folder = "docs"

    doc_id = 0

    for file in os.listdir(docs_folder):

        path = os.path.join(docs_folder, file)

        text = ""

        # PDF
        if file.endswith(".pdf"):

            reader = PdfReader(path)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        # TXT
        elif file.endswith(".txt"):

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

        else:
            continue

        # Chunking
        chunks = []

        chunk_size = 400

        for i in range(0, len(text), chunk_size):
            chunks.append(text[i:i + chunk_size])

        # Embeddings
        #embeddings = model.encode(chunks).tolist()

        ids = []

        metadatas = []

        for chunk in chunks:

            ids.append(str(doc_id))

            metadatas.append(
                {
                    "source": file
                }
            )

            doc_id += 1

        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas
        )

    loaded = True


def get_answer(query):

    load_documents()

    #query_embedding = model.encode(query).tolist()

    result = collection.query(

        query_embeddings=[query_embedding],

        n_results=3

    )

    documents = result["documents"][0]

    metadata = result["metadatas"][0]

    context = "\n\n".join(documents)

    sources = []

    for item in metadata:
        sources.append(item["source"])

    return context, sources