from rag import RAGSystem

rag = RAGSystem()

questions = ["What is RAG?", "How do vector databases work?", "What can Claude do?"]

for q in questions:
    print(f"\nQ: {q}")
    result = rag.ask(q)
    print(f"A: {result['answer']}")
    print("-" * 50)
