import chromadb
from pathlib import Path


class ChromaVectorStore:

    def __init__(self, collection_name="boxingiq_knowledge"):

        base_dir = Path(__file__).resolve().parent.parent

        self.persist_directory = (
            base_dir / "VectorStore" / "chroma_db"
        )

        self.persist_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory)
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks, embeddings):

        if not chunks:
            raise ValueError("No document chunks provided.")

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match."
            )

        ids = [
            f"boxing_chunk_{chunk['metadata']['chunk_id']}"
            for chunk in chunks
        ]

        documents = [
            chunk["page_content"]
            for chunk in chunks
        ]

        metadatas = [
            chunk["metadata"]
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings
        )

        print("=" * 60)
        print("CHROMADB STORAGE COMPLETED")
        print("=" * 60)
        print(f"Documents Stored : {self.collection.count()}")
        print(f"Database Location: {self.persist_directory}")
        print("=" * 60)

    def search(self, query_embedding, top_k=5):

        if not query_embedding:
            raise ValueError("Query embedding cannot be empty.")

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, self.collection.count()),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        return results