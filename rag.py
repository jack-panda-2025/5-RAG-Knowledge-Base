from anthropic import Anthropic
from embedder import DocumentEmbedder

client = Anthropic()


class RAGSystem:

    def __init__(self):
        self.embedder = DocumentEmbedder()
        print("RAG System ready!")

    def ask(self, question):
        # Step 1: Retrieve relevant chunks
        chunks = self.embedder.search(question, k=3)
        context = "\n\n".join(chunks)

        # Step 2: Send to Claude with context
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": f"""Answer the question based only on the context below.
If the answer is not in the context, say "I don't have enough information".

Context:
{context}

Question: {question}

Answer:""",
                }
            ],
        )

        return {"answer": response.content[0].text, "sources": chunks}
