import os
import requests
import chromadb
from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE_PATH = os.path.join(BASE_DIR, 'Data', 'vectorstore_export')
OLLAMA_URL = 'http://localhost:11434/api/generate'
LLM_NAME = 'llama3.2:1b'

app = FastAPI(title='NLP Notes RAG Assistant')

embedder = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.PersistentClient(path=STORE_PATH)
collection = client.get_collection('nlp_notes')


class Question(BaseModel):
    question: str
    k: int = 4


@app.get('/')
def root():
    return {'status': 'ok'}


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/ask')
@app.post('/query')
def ask(body: Question):
    q_emb = embedder.encode([body.question]).tolist()
    res = collection.query(query_embeddings=q_emb, n_results=body.k)
    docs = res['documents'][0]
    metas = res['metadatas'][0]

    context = ''
    for i, (d, m) in enumerate(zip(docs, metas)):
        context += '[' + str(i + 1) + '] (' + m['source'] + ')\n' + d + '\n\n'

    prompt = (
        'Answer the question using only the context below. '
        'Cite the sources like [1] or [2]. '
        'If the answer is not in the context, say you do not know.\n\n'
        'Context:\n' + context + '\nQuestion: ' + body.question + '\nAnswer:'
    )

    r = requests.post(OLLAMA_URL, json={'model': LLM_NAME, 'prompt': prompt, 'stream': False})
    answer = r.json()['response']

    sources = [{'id': i + 1, 'source': m['source'], 'chunk': m['chunk'], 'text': d}
               for i, (d, m) in enumerate(zip(docs, metas))]
    return {'answer': answer, 'sources': sources}
