import os
import pickle
import numpy as np

def build_vector_index():
    print("Loading knowledge base data from data.txt...")
    data_path = os.path.join(os.path.dirname(__file__), "data.txt")
    
    with open(data_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Split into logical sections/paragraphs
    sections = content.split("\n\n")
    texts = [sec.strip() for sec in sections if sec.strip()]
    
    print(f"Total knowledge sections extracted: {len(texts)}")
    
    output_dir = os.path.join(os.path.dirname(__file__), "faiss_index")
    os.makedirs(output_dir, exist_ok=True)
    
    # Try creating FAISS index with sentence-transformers
    faiss_built = False
    try:
        from sentence_transformers import SentenceTransformer
        import faiss
        
        print("Encoding sections using SentenceTransformer ('all-MiniLM-L6-v2')...")
        model = SentenceTransformer("all-MiniLM-L6-v2")
        embeddings = model.encode(texts, show_progress_bar=False)
        embeddings = np.array(embeddings).astype("float32")
        
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings)
        
        faiss_path = os.path.join(output_dir, "index.faiss")
        faiss.write_index(index, faiss_path)
        
        texts_path = os.path.join(output_dir, "texts.pkl")
        with open(texts_path, "wb") as f:
            pickle.dump(texts, f)
            
        print(f"FAISS index successfully saved to '{faiss_path}'")
        faiss_built = True
    except Exception as e:
        print(f"Notice: FAISS / SentenceTransformer unavailable ({e}). Using TF-IDF fallback indexer.")

    # Always generate lightweight TF-IDF fallback index for fast keyword/semantic matching
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        tfidf_path = os.path.join(output_dir, "fallback_tfidf.pkl")
        with open(tfidf_path, "wb") as f:
            pickle.dump({
                "vectorizer": vectorizer,
                "matrix": tfidf_matrix,
                "texts": texts
            }, f)
        print(f"Fallback TF-IDF index saved to '{tfidf_path}'")
    except Exception as e:
        print(f"Creating simple python keyword fallback index ({e})...")
        fallback_path = os.path.join(output_dir, "texts.pkl")
        if not os.path.exists(fallback_path):
            with open(fallback_path, "wb") as f:
                pickle.dump(texts, f)
        print("Simple text index saved.")

    print("Index creation complete!")

if __name__ == "__main__":
    build_vector_index()