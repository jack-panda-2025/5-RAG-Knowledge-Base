from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import tempfile
import os
from rag import RAGSystem
from pdf_loader import PDFLoader

app = FastAPI(title="RAG Knowledge Base API")
rag = RAGSystem()
loader = PDFLoader()


class Question(BaseModel):
    question: str


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RAG Knowledge Base</title>
        <style>
            body { font-family: Arial; background: #1a1a2e; color: white; padding: 30px; max-width: 800px; margin: 0 auto; }
            h1 { color: #e94560; }
            .section { background: #16213e; padding: 20px; border-radius: 10px; margin: 20px 0; }
            input, textarea { width: 100%; padding: 10px; margin: 10px 0; background: #0f3460; color: white; border: 1px solid #e94560; border-radius: 5px; }
            button { background: #e94560; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #c73652; }
            #answer { background: #0f3460; padding: 15px; border-radius: 5px; margin-top: 10px; min-height: 50px; }
            .success { color: #4caf50; }
            .error { color: #e94560; }
        </style>
    </head>
    <body>
        <h1>📚 RAG Knowledge Base</h1>
        
        <div class="section">
            <h2>Upload Document</h2>
            <input type="file" id="fileInput" accept=".pdf,.txt">
            <button onclick="uploadFile()">Upload</button>
            <p id="uploadStatus"></p>
        </div>
        
        <div class="section">
            <h2>Ask a Question</h2>
            <input type="text" id="question" placeholder="Ask anything about your documents...">
            <button onclick="askQuestion()">Ask</button>
            <div id="answer"></div>
        </div>

        <script>
            async function uploadFile() {
                const file = document.getElementById('fileInput').files[0];
                if (!file) { alert('Please select a file'); return; }
                
                const formData = new FormData();
                formData.append('file', file);
                
                document.getElementById('uploadStatus').innerHTML = 'Uploading...';
                const res = await fetch('/upload', { method: 'POST', body: formData });
                const data = await res.json();
                
                document.getElementById('uploadStatus').className = data.status === 'success' ? 'success' : 'error';
                document.getElementById('uploadStatus').innerHTML = data.message;
            }

            async function askQuestion() {
                const question = document.getElementById('question').value;
                if (!question) { alert('Please enter a question'); return; }
                
                document.getElementById('answer').innerHTML = 'Thinking...';
                const res = await fetch('/ask', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ question })
                });
                const data = await res.json();
                document.getElementById('answer').innerHTML = data.answer;
            }
        </script>
    </body>
    </html>
    """


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        # Save to temp file
        suffix = ".pdf" if file.filename.endswith(".pdf") else ".txt"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        # Load and embed
        if suffix == ".pdf":
            text = loader.load(tmp_path)
        else:
            text = open(tmp_path).read()

        chunks = rag.embedder.add_document(text, metadata={"source": file.filename})
        os.unlink(tmp_path)

        return {
            "status": "success",
            "message": f"Successfully uploaded {file.filename} — {chunks} chunks added",
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.post("/ask")
def ask_question(body: Question):
    result = rag.ask(body.question)
    return {"answer": result["answer"], "sources": result["sources"]}
