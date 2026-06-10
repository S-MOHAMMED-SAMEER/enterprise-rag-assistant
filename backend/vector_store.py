import chromadb

from embeddings import create_embeddings

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="pdf_embeddings"
)

def clear_collection():

    global collection

    try:
        client.delete_collection(
            "pdf_embeddings"
        )
    except:
        pass

    collection = client.get_or_create_collection(
        name="pdf_embeddings"
    )

def store_embeddings(chunks, embeddings):

    ids = [str(i) for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist()
    )

def search_embeddings(query):

    query_embedding = create_embeddings(
        [query]
    )[0]

    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=5
    )

    return results