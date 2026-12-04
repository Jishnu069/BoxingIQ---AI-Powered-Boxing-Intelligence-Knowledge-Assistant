import os
import time

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings


class GeminiEmbeddings:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY not found in .env file."
            )

        self.embedding_model = GoogleGenerativeAIEmbeddings(
            model="gemini-embedding-001",
            google_api_key=api_key
        )

    def embed_documents(self, texts):

        if not texts:
            raise ValueError("No text provided for embedding.")

        all_embeddings = []

        batch_size = 20

        total_batches = (
            len(texts) + batch_size - 1
        ) // batch_size

        for batch_number, start in enumerate(
            range(0, len(texts), batch_size),
            start=1
        ):

            batch = texts[start:start + batch_size]

            print(
                f"Processing batch {batch_number}/{total_batches} "
                f"({len(batch)} documents)"
            )

            for attempt in range(3):

                try:

                    embeddings = (
                        self.embedding_model.embed_documents(batch)
                    )

                    all_embeddings.extend(embeddings)
                    break

                except Exception as error:

                    if "429" in str(error):

                        if attempt == 2:
                            raise

                        wait_time = 65

                        print(
                            f"API rate limit reached. "
                            f"Waiting {wait_time} seconds..."
                        )

                        time.sleep(wait_time)

                    else:
                        raise

            if batch_number < total_batches:
                time.sleep(2)

        print("\nAll document embeddings generated.")

        return all_embeddings

    def embed_query(self, query):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        return self.embedding_model.embed_query(query)