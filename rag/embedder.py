# from sentence_transformers import SentenceTransformer
# import os


# class Embedder:
#     """
#     Responsible for converting text documents into embeddings
#     using a sentence transformer model.
#     """

#     def __init__(self):
#         # Lightweight and strong embedding model
#         self.model = SentenceTransformer("all-MiniLM-L6-v2")

#     def embed_text(self, text: str):
#         """
#         Convert text into a vector embedding.
#         """
#         return self.model.encode(text)

#     def load_documents(self, folder_path: str):
#         """
#         Load all .txt documents from the knowledge base.
#         """

#         documents = []

#         for filename in os.listdir(folder_path):

#             if filename.endswith(".txt"):

#                 path = os.path.join(folder_path, filename)

#                 with open(path, "r", encoding="utf-8") as f:
#                     text = f.read()

#                     documents.append({
#                         "title": filename,
#                         "content": text
#                     })

#         return documents

#----working without chunking----

from sentence_transformers import SentenceTransformer
import os


class Embedder:
    """
    Converts text into embeddings and prepares
    chunked documents for the vector store.
    """

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_text(self, text: str):
        return self.model.encode(text)

    def load_documents(self, folder_path: str):

        documents = []

        for filename in os.listdir(folder_path):

            if filename.endswith(".txt"):

                path = os.path.join(folder_path, filename)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

                    # split document into chunks
                    chunks = self.chunk_text(text)

                    for chunk in chunks:
                        documents.append({
                            "title": filename,
                            "content": chunk
                        })

        return documents

    def chunk_text(self, text, chunk_size=200):

        words = text.split()

        chunks = []

        for i in range(0, len(words), chunk_size):

            chunk = " ".join(words[i:i + chunk_size])

            chunks.append(chunk)

        return chunks