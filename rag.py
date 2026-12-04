import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from embeddings import GeminiEmbeddings
from VectorStore.Chromadb import ChromaVectorStore


class BoxingRAG:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY not found in .env file."
            )

        print("Initializing BoxingIQ RAG Pipeline...")

        # Initialize Gemini Embeddings
        self.embedding = GeminiEmbeddings()

        # Initialize ChromaDB
        self.vector_store = ChromaVectorStore()

        if self.vector_store.collection.count() == 0:
            raise ValueError(
                "ChromaDB is empty. Please index the rulebook first."
            )

        # Initialize Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.8-flash",
            google_api_key=api_key,
            max_output_tokens=2048
        )

        print("BoxingIQ RAG Pipeline Initialized Successfully.")

    # --------------------------------------------------
    # DOCUMENT RETRIEVAL
    # --------------------------------------------------

    def retrieve_documents(self, question, top_k=5):

        query_embedding = self.embedding.embed_query(question)

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        retrieved_documents = []

        if not results["documents"] or not results["documents"][0]:
            return retrieved_documents

        for index, document in enumerate(results["documents"][0]):

            metadata = results["metadatas"][0][index]

            retrieved_documents.append({
                "content": document,
                "page": metadata.get("page"),
                "source": metadata.get("source"),
                "distance": results["distances"][0][index]
            })

        return retrieved_documents

    # --------------------------------------------------
    # GEMINI RESPONSE EXTRACTION
    # --------------------------------------------------

    @staticmethod
    def extract_answer(response):

        content = response.content

        if isinstance(content, str):
            return content.strip()

        if isinstance(content, list):

            text_parts = []

            for block in content:

                if isinstance(block, dict):

                    if block.get("type") == "text":
                        text_parts.append(block.get("text", ""))

                elif isinstance(block, str):
                    text_parts.append(block)

            return "\n".join(text_parts).strip()

        return str(content)

    # --------------------------------------------------
    # RAG ANSWER GENERATION
    # --------------------------------------------------

    def generate_answer(self, question):

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        print("\nRetrieving relevant rulebook sections...")

        documents = self.retrieve_documents(question)

        if not documents:

            return {
                "answer": (
                    "I could not find relevant information "
                    "in the provided USA Boxing Rulebook."
                ),
                "sources": []
            }

        # Prepare rulebook context
        context_parts = []

        for document in documents:

            context_parts.append(
                f"""
[Page {document['page']}]

{document['content']}
"""
            )

        context = "\n\n".join(context_parts)

        # RAG Prompt
        prompt = f"""
You are BoxingIQ, an AI-powered USA Boxing
Rulebook Knowledge Assistant.

Your responsibility is to answer questions about
USA Boxing amateur competition rules.

Follow these instructions carefully:

1. Answer using ONLY the provided rulebook context.
2. Never invent or assume boxing rules.
3. If the answer is not available in the context,
   clearly state that the information could not
   be found in the provided USA Boxing Rulebook.
4. Explain the rules in simple and understandable language.
5. Include relevant rule numbers and page references
   whenever available in the context.
6. Do not confuse USA Boxing amateur rules with
   professional boxing rules.
7. For questions involving multiple requirements,
   organize the answer using bullet points.
8. If the context does not fully answer the question,
   explain what information is available and what is missing.

RULEBOOK CONTEXT:

{context}

USER QUESTION:

{question}

ANSWER:
"""

        print("Generating answer using Gemini...")

        response = self.llm.invoke(prompt)

        answer = self.extract_answer(response)

        if not answer:
            answer = (
                "I could not generate an answer from "
                "the provided USA Boxing Rulebook context."
            )

        # Prepare source references
        sources = []

        seen_sources = set()

        for document in documents:

            source_key = (
                document["source"],
                document["page"]
            )

            if source_key not in seen_sources:

                sources.append({
                    "page": document["page"],
                    "source": document["source"],
                    "distance": document["distance"]
                })

                seen_sources.add(source_key)

        return {
            "answer": answer,
            "sources": sources
        }