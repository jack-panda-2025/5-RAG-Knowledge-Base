from pdf_loader import PDFLoader
from rag import RAGSystem

# Load PDF
loader = PDFLoader()
text = loader.load("test_document.pdf")
print(f"Extracted text length: {len(text)} chars")

# Add to RAG
rag = RAGSystem()
rag.embedder.add_document(text, metadata={"source": "company_policy.pdf"})

# Ask questions about the PDF
questions = [
    "What is the data retention period?",
    "Which AI tool is approved for internal use?",
    "What happens when an anomaly is detected?",
    "How should API keys be handled?",
]

for q in questions:
    print(f"\nQ: {q}")
    result = rag.ask(q)
    print(f"A: {result['answer']}")
    print("-" * 50)
