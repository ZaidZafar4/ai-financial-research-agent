from rag.embedder import Embedder
from rag.vector_store import VectorStore


class Retriever:
    """
    Handles retrieving relevant knowledge documents
    from the vector store.
    """

    def __init__(self, knowledge_path: str):

        self.embedder = Embedder()

        # Load documents
        documents = self.embedder.load_documents(knowledge_path)

        # Create embeddings
        embeddings = []

        for doc in documents:
            emb = self.embedder.embed_text(doc["content"])
            embeddings.append(emb)

        # Initialize vector store
        dimension = len(embeddings[0])

        self.vector_store = VectorStore(dimension)

        # Add documents to vector store
        self.vector_store.add_embeddings(embeddings, documents)

    def retrieve(self, query: str, k: int = 3):
        """
        Retrieve top-k relevant documents for a query.
        """

        query_embedding = self.embedder.embed_text(query)

        results = self.vector_store.search(query_embedding, k)

        return results