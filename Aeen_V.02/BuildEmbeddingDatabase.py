import json
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from TextPreprocessor import TextPreprocessor

def main():
    model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')

    preprocessor = TextPreprocessor()

    base_path = Path(r"D:\Enigma\Projects\Aeen\Model\Test_model\Aeen_V.02")
    qa_file = base_path / "Q&A.json"
    store_path = base_path / "chroma_store"

    with open(qa_file, encoding="utf-8") as f:
        qa_data = json.load(f)

    client = chromadb.PersistentClient(path=str(store_path))
    collection = client.get_or_create_collection(name="qa_collection")

    try:
        collection.delete(where={})
    except Exception:
        pass

    for i, item in enumerate(qa_data):
        raw_answer = item.get("answer", "")
        raw_question = item.get("question", "")

        processed_answer = preprocessor.preprocess(raw_answer)
        processed_question = preprocessor.preprocess(raw_question)

        chunks = preprocessor.chunk_text(processed_answer, max_words=200, overlap=50)

        for j, chunk in enumerate(chunks):
            embedding = model.encode(chunk)
            try:
                emb_list = embedding.tolist()
            except Exception:
                emb_list = embedding 

            collection.add(
                ids=[f"{i}_{j}"],
                embeddings=[emb_list],
                documents=[chunk],
                metadatas=[{"question": processed_question, "source_index": i, "chunk_index": j}]
            )

    print("Embedding successfully!")

if __name__ == "__main__":
    main()


