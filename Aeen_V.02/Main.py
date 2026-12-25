from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import chromadb
from sentence_transformers import SentenceTransformer
from TextPreprocessor import TextPreprocessor
import difflib
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')

preprocessor = TextPreprocessor()

with open(r"D:\Enigma\Projects\Aeen\Model\Test_model\Aeen_V.02\Q&A.json", encoding="utf-8") as f:
    qa_data = json.load(f)

client = chromadb.PersistentClient(path="./chroma_store")
collection = client.get_or_create_collection(name="qa_collection")

def search_semantic(query: str):

    processed_query = preprocessor.preprocess(query)
    query_embedding = model.encode(processed_query).tolist()
    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=1
    )
    if result["documents"] and result["documents"][0]:
        return {
            "answer": result["documents"][0][0],
            "matched_question": result["metadatas"][0][0]["question"],
            "score": result["distances"][0][0]
        }
    return {"answer": None, "matched_question": None, "score": None}

def search_difflib(query: str):
    """
    جستجوی متنی با difflib
    """
    processed_query = preprocessor.preprocess(query)
    questions = [preprocessor.preprocess(q["question"]) for q in qa_data]
    best_match = difflib.get_close_matches(processed_query, questions, n=1, cutoff=0.3)
    if best_match:
        for q in qa_data:
            if preprocessor.preprocess(q["question"]) == best_match[0]:
                return {
                    "answer": q["answer"],
                    "matched_question": q["question"],
                    "score": difflib.SequenceMatcher(None, processed_query, best_match[0]).ratio()
                }
    return {"answer": None, "matched_question": None, "score": None}

def search_hybrid(query: str):

    semantic_result = search_semantic(query)
    difflib_result = search_difflib(query)
    
    if semantic_result["score"] and difflib_result["score"]:
        if semantic_result["score"] < 0.8:  
            return semantic_result
        if difflib_result["score"] > 0.3:  
            return difflib_result
    elif semantic_result["score"]:
        return semantic_result
    elif difflib_result["score"]:
        return difflib_result
    
    return {"answer": "متأسفم، پاسخی برای سؤال شما پیدا نشد.", "matched_question": None}

@app.get("/ask")
async def ask(query: str):
    response = search_hybrid(query)
    return {
        "answer": response["answer"],
        "matched_question": response["matched_question"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

