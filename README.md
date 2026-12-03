# NLP Notes RAG Assistant

A RAG (Retrieval-Augmented Generation) web app that answers questions about NLP lecture notes. Answers are grounded in the notes and cite their sources.

## How it works
1. The lecture notebooks are converted to text and split into chunks (500 characters, 100 overlap).
2. Each chunk is embedded with `all-MiniLM-L6-v2` and stored in a Chroma vector database.
3. For each question, the top 4 chunks are retrieved and sent to a local Ollama LLM (`llama3.2:1b`) with instructions to answer only from the context and cite the sources.
4. A FastAPI backend serves the pipeline and a Streamlit frontend shows the answer with its sources.

## Project structure
```
rag-assistant-project/
├── notebooks/
│   ├── rag_pipeline.ipynb
│   └── evaluation_results.csv
├── Backend/
│   ├── app/main.py
│   ├── Data/vectorstore_export/
│   └── requirements.txt
├── frontend/app.py
└── README.md
```

## Setup
1. Install Ollama and pull the model:
```
ollama pull llama3.2:1b
```
2. Create a virtual environment and install the backend requirements:
```
cd Backend
pip install -r requirements.txt
```
3. Run the backend:
```
uvicorn app.main:app --port 8000
```
4. In another terminal, run the frontend:
```
pip install streamlit
cd frontend
streamlit run app.py
```

## API
### GET /
Returns `{"status": "ok"}`.

### POST /ask
Request body:
```
{"question": "What is topic modeling?", "k": 4}
```
Response:
```
{
  "answer": "...",
  "sources": [{"id": 1, "source": "file.txt", "chunk": 0, "text": "..."}]
}
```

## Vector store schema
Chroma collection `nlp_notes`:
- documents: chunk text
- embeddings: 384-dimensional vectors from `all-MiniLM-L6-v2`
- metadata: `source` (file name) and `chunk` (chunk number)
- ids: `<file name>_<chunk number>`

## Evaluation
The notebook tests 10 questions, including one out-of-scope question. Results are in `notebooks/evaluation_results.csv`. The assistant answers with "I don't know" when the answer is not in the notes.

## Screenshot

![App screenshot](Screenshot%202026-12-03%20120742.png)

## Demo Video

[Watch the walkthrough](https://drive.google.com/file/d/1nCKtdzAio7EkVtacRNN8vgzy2UDe1E52/view?usp=drivesdk)
