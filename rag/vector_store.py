import faiss
import numpy as np


class VectorStore:
    """
    Stores embeddings in a FAISS vector index
    and allows semantic similarity search.
    """

    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.documents = []

    def add_embeddings(self, embeddings, documents):
        """
        Add embeddings and corresponding documents to the FAISS index.
        """

        embeddings = np.array(embeddings).astype("float32")

        self.index.add(embeddings)

        self.documents.extend(documents)

    def search(self, query_embedding, k=3):
        """
        Search for the most relevant documents.
        """

        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, k)

        results = []

        for idx in indices[0]:
            results.append(self.documents[idx])

        return results