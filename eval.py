import time
import os
from chatbot import ask_question

test_questions = [
    "When was BMSCE established and who founded it?",
    "What undergraduate engineering courses are offered at BMSCE?",
    "Is hostel facility available for boys and girls?",
    "What are the central library timings and facilities?",
    "Where is BMSCE located in Bangalore?",
    "Who is the current principal of BMSCE?",
    "What is the average placement package and highest package at BMSCE?",
    "Which university is BMSCE affiliated to?",
    "Does BMSCE have a Computer Science and Engineering department?",
    "How to get admission into BMSCE through KCET and COMEDK?",
    "What is the fee structure and eligibility for management quota?",
    "What sports and gymnasium facilities are available on campus?",
    "Is BMSCE an autonomous institution?",
    "What are the major student clubs and technical events in BMSCE?",
    "Does BMSCE offer M.Tech and MBA postgraduate programs?",
    "What is the NAAC accreditation grade of BMSCE?",
    "Does the college provide research and startup incubation facilities?",
    "What are the cutoff ranks for CSE and ISE in COMEDK?",
    "What annual cultural and technical fests take place at BMSCE?",
    "How close is the nearest metro station to BMSCE campus?"
]

def run_evaluation():
    print("=" * 60)
    print("🎓 BMSCE AI Assistant — RAG Benchmark Evaluation")
    print("=" * 60)
    
    latencies = []
    results = []
    
    for i, q in enumerate(test_questions, 1):
        print(f"\n[Q{i}/20] Query: '{q}'")
        try:
            res = ask_question(q, mode="Hybrid RAG")
            ans = res["answer"]
            lat = res["latency"]
            source = res["source_type"]
        except Exception as e:
            ans = f"ERROR: {e}"
            lat = 0.0
            source = "Error"
            
        latencies.append(lat)
        results.append((q, ans, lat, source))
        
        print(f"   -> Latency: {lat:.2f}s | Source: {source}")
        print(f"   -> Answer snippet: {ans[:120]}...")
        
    avg_lat = sum(latencies) / len(latencies) if latencies else 0
    min_lat = min(latencies) if latencies else 0
    max_lat = max(latencies) if latencies else 0
    
    print("\n" + "=" * 60)
    print("📊 EVALUATION RESULTS SUMMARY")
    print(f"Total Test Queries: {len(test_questions)}")
    print(f"Average Latency: {avg_lat:.2f} seconds")
    print(f"Latency Range: {min_lat:.2f}s - {max_lat:.2f}s")
    print("=" * 60)
    
    eval_file = os.path.join(os.path.dirname(__file__), "eval_results.txt")
    with open(eval_file, "w", encoding="utf-8") as f:
        f.write("====================================================\n")
        f.write("🎓 BMSCE AI Assistant — Benchmark Evaluation Report\n")
        f.write("====================================================\n")
        f.write(f"Total Test Queries Evaluated: {len(test_questions)}\n")
        f.write(f"Average Latency: {avg_lat:.2f} seconds\n")
        f.write(f"Latency Range: {min_lat:.2f}s - {max_lat:.2f}s\n\n")
        f.write("----------------------------------------------------\n")
        f.write("DETAILED QUERY BENCHMARKS:\n")
        f.write("----------------------------------------------------\n\n")
        
        for idx, (q, ans, lat, source) in enumerate(results, 1):
            f.write(f"Query {idx}: {q}\n")
            f.write(f"Retrieval Method: {source}\n")
            f.write(f"Latency: {lat:.2f}s\n")
            f.write(f"Answer Output:\n{ans}\n")
            f.write("-" * 50 + "\n\n")
            
    print(f"Evaluation report successfully saved to '{eval_file}'")

if __name__ == "__main__":
    run_evaluation()
