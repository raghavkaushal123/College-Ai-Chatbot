import os
import time
import pickle
import numpy as np
from dotenv import load_dotenv

load_dotenv()

# Global variables for index cache
_INDEX_CACHE = None
_TEXTS_CACHE = None
_TFIDF_CACHE = None
_TRANSFORMER_MODEL = None

def get_faiss_context(query, top_k=3):
    global _INDEX_CACHE, _TEXTS_CACHE, _TFIDF_CACHE, _TRANSFORMER_MODEL
    
    base_dir = os.path.dirname(__file__)
    faiss_dir = os.path.join(base_dir, "faiss_index")
    faiss_file = os.path.join(faiss_dir, "index.faiss")
    texts_file = os.path.join(faiss_dir, "texts.pkl")
    tfidf_file = os.path.join(faiss_dir, "fallback_tfidf.pkl")

    retrieved_chunks = []
    
    # 1. Try FAISS vector search
    if os.path.exists(faiss_file) and os.path.exists(texts_file):
        try:
            import faiss
            from sentence_transformers import SentenceTransformer
            
            if _INDEX_CACHE is None:
                _INDEX_CACHE = faiss.read_index(faiss_file)
            if _TEXTS_CACHE is None:
                with open(texts_file, "rb") as f:
                    _TEXTS_CACHE = pickle.load(f)
            if _TRANSFORMER_MODEL is None:
                _TRANSFORMER_MODEL = SentenceTransformer("all-MiniLM-L6-v2")
                
            query_vector = _TRANSFORMER_MODEL.encode([query]).astype("float32")
            distances, indices = _INDEX_CACHE.search(query_vector, top_k)
            
            for idx in indices[0]:
                if 0 <= idx < len(_TEXTS_CACHE):
                    retrieved_chunks.append(_TEXTS_CACHE[idx])
            
            if retrieved_chunks:
                return "\n\n".join(retrieved_chunks), "FAISS Vector Search"
        except Exception as e:
            pass

    # 2. Try TF-IDF fallback search
    if os.path.exists(tfidf_file):
        try:
            if _TFIDF_CACHE is None:
                with open(tfidf_file, "rb") as f:
                    _TFIDF_CACHE = pickle.load(f)
            
            vec = _TFIDF_CACHE["vectorizer"]
            mat = _TFIDF_CACHE["matrix"]
            txts = _TFIDF_CACHE["texts"]
            
            q_vec = vec.transform([query])
            scores = (mat * q_vec.T).toarray().flatten()
            top_indices = scores.argsort()[-top_k:][::-1]
            
            for idx in top_indices:
                if scores[idx] > 0.05:
                    retrieved_chunks.append(txts[idx])
                    
            if retrieved_chunks:
                return "\n\n".join(retrieved_chunks), "TF-IDF Knowledge Search"
        except Exception as e:
            pass

    # 3. Simple text keyword match fallback
    if os.path.exists(texts_file):
        try:
            if _TEXTS_CACHE is None:
                with open(texts_file, "rb") as f:
                    _TEXTS_CACHE = pickle.load(f)
            query_words = set(query.lower().split())
            matching_chunks = []
            for chunk in _TEXTS_CACHE:
                chunk_words = set(chunk.lower().split())
                overlap = len(query_words.intersection(chunk_words))
                if overlap > 0:
                    matching_chunks.append((overlap, chunk))
            matching_chunks.sort(key=lambda x: x[0], reverse=True)
            for _, chunk in matching_chunks[:top_k]:
                retrieved_chunks.append(chunk)
            if retrieved_chunks:
                return "\n\n".join(retrieved_chunks), "Keyword Knowledge Match"
        except Exception as e:
            pass

    return "", "None"


def search_web_duckduckgo(query, max_results=2):
    try:
        from ddgs import DDGS
    except ImportError:
        from duckduckgo_search import DDGS
    import requests
    from bs4 import BeautifulSoup

        search_query = f"BMS College of Engineering Bangalore {query}"
        snippets = []
        links = []
        
        with DDGS() as ddgs:
            results = list(ddgs.text(search_query, max_results=max_results))
            for r in results:
                links.append(r.get("href", ""))
                snippets.append(f"Title: {r.get('title','')}\nSnippet: {r.get('body','')}")
                
        web_context = "\n\n".join(snippets)
        return web_context, links
    except Exception as e:
        return "", []


def ask_question(query, mode="Hybrid RAG"):
    start_time = time.time()
    
    # Step 1: Local KB Retrieval
    local_context, ret_method = get_faiss_context(query)
    
    # Step 2: Web Search Retrieval if requested or needed
    web_context = ""
    web_links = []
    if mode in ["Hybrid RAG", "Web Search"] or not local_context:
        web_context, web_links = search_web_duckduckgo(query)
        
    combined_context = ""
    if local_context:
        combined_context += f"--- Verified BMSCE Knowledge Base ---\n{local_context}\n"
    if web_context:
        combined_context += f"\n--- Live Web Search Results ---\n{web_context}\n"
        
    if not combined_context:
        combined_context = "No specific context retrieved. Use general knowledge about BMS College of Engineering, Bangalore."

    # Step 3: Groq LLM Generation
    api_key = os.getenv("GROQ_API_KEY")
    answer_text = ""
    source_type = "BMSCE Knowledge Base (RAG)"
    
    if api_key and api_key.strip() and api_key != "your_api_key":
        try:
            from groq import Groq
            client = Groq(api_key=api_key)
            
            system_prompt = (
                "You are BMSCE AI Assistant, an expert, polite, and helpful AI assistant for BMS College of Engineering (BMSCE), Bangalore. "
                "Answer the student's question clearly, accurately, and professionally based on the provided college context. "
                "Use bullet points, bold key highlights, and bold terms where helpful. "
                "If information comes from official BMSCE records or web search, state so clearly."
            )
            
            user_prompt = f"""Context:
{combined_context}

Question:
{query}

Answer:"""

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2,
                max_tokens=600
            )
            answer_text = response.choices[0].message.content
            if web_context and local_context:
                source_type = "Hybrid (FAISS Vector RAG + Web)"
            elif web_context:
                source_type = "DuckDuckGo Web Search"
        except Exception as e:
            # Fallback to local response generator if API call fails
            answer_text = generate_fallback_answer(query, local_context or web_context)
            source_type = "Local RAG (Offline Mode)"
    else:
        # Fallback when API Key is missing
        answer_text = generate_fallback_answer(query, local_context or web_context)
        source_type = "Verified BMSCE Knowledge Base (Local RAG)"

    latency = round(time.time() - start_time, 2)
    
    sources = []
    if local_context:
        sources.append("BMSCE Official Records & Syllabus Guide")
    if web_links:
        sources.extend(web_links)

    return {
        "answer": answer_text,
        "source_type": source_type,
        "sources": sources,
        "latency": latency,
        "confidence": "High (Verified)" if local_context else "Medium"
    }


def generate_fallback_answer(query, context):
    if not context or "No specific context" in context:
        return (
            "### 🎓 BMS College of Engineering (BMSCE)\n\n"
            "BMS College of Engineering, established in 1946 in Basavanagudi, Bangalore, is an autonomous institution affiliated with VTU and accredited with NAAC A++ (3.83 CGPA).\n\n"
            f"Regarding **'{query}'**: For complete details, please visit the official BMSCE portal at [bmsce.ac.in](https://www.bmsce.ac.in) or contact the admissions office at +91-80-26622130."
        )
    
    # Extract clean bullet points from local context
    lines = [line.strip() for line in context.split("\n") if line.strip() and not line.startswith("---")]
    summary_lines = lines[:6]
    formatted = "\n".join([f"- {line}" if not line.startswith("-") else line for line in summary_lines])
    
    return f"### 🏛️ BMSCE Information Response\n\n{formatted}\n\n*Source: Official BMSCE Autonomous Knowledge Base & Campus Records.*"


if __name__ == "__main__":
    print("Testing chatbot logic...")
    res = ask_question("When was BMSCE established?")
    print("Answer:", res["answer"])
    print("Source Type:", res["source_type"])
    print("Latency:", res["latency"])