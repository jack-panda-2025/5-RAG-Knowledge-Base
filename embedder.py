import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHROMA_PATH, CHUNK_SIZE, CHUNK_OVERLAP


class DocumentEmbedder:

    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        self.collection = self.chroma_client.get_or_create_collection(
            "knowledge_base", embedding_function=DefaultEmbeddingFunction()
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
        )
        print("Embedder initialized!")

    def add_document(self, text, metadata=None):
        if metadata is None:
            metadata = {}
        chunks = self.text_splitter.split_text(text)
        base_id = self.collection.count()
        for i, chunk in enumerate(chunks):
            self.collection.add(
                documents=[chunk],
                ids=[f"chunk_{base_id}_{i}"],
                metadatas=[metadata],
            )
        print(f"Added {len(chunks)} chunks to vector store")
        return len(chunks)

    def search(self, query, k=3):
        results = self.collection.query(query_texts=[query], n_results=k)
        return results["documents"][0]
