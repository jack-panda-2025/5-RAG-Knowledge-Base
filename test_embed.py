from embedder import DocumentEmbedder

embedder = DocumentEmbedder()

# Add a sample document
sample_text = """
Artificial Intelligence is transforming industries across the globe.
Machine learning models can now detect anomalies in real-time data streams.
Natural language processing enables computers to understand human language.
Large language models like Claude can generate human-like text responses.
Vector databases store embeddings for efficient similarity search.
RAG systems combine retrieval with generation for accurate AI responses.
"""

embedder.add_document(sample_text, metadata={"source": "sample"})

# Test search
results = embedder.search("How do RAG systems work?")
for i, result in enumerate(results):
    print(f"\nResult {i+1}:")
    print(result)
