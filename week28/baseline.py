import sys, os, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)

from agent.agent import load_knowledge_base, retrieve_docs, summarize_evidence, KNOWLEDGE_BASE_DIR

# Load knowledge base
chunks = load_knowledge_base(KNOWLEDGE_BASE_DIR)

# Load eval set
eval_path = os.path.join(ROOT, "eval", "eval_set_synthetic.jsonl")

with open(eval_path) as f:
    cases = [json.loads(line) for line in f]

results = []

for case in cases:
    retrieved = retrieve_docs(case["question"], chunks)
    result = summarize_evidence(case["question"], retrieved)

    results.append({
        "id": case["id"],
        "category": case["category"],
        "fallback_triggered": result["is_fallback"],
        "citations": result["citations"],
        "top_score": retrieved[0]["score"] if retrieved else 0.0
    })

# ---- SUMMARY ----
total = len(results)

fallback_count = sum(r["fallback_triggered"] for r in results)

oos_cases = [r for r in results if r["category"] == "out_of_scope"]
oos_fallback = sum(r["fallback_triggered"] for r in oos_cases)

in_scope_cases = [r for r in results if r["category"] != "out_of_scope"]
citation_present = sum(1 for r in in_scope_cases if len(r["citations"]) > 0)

avg_score = sum(r["top_score"] for r in results) / total

print("=== BASELINE SUMMARY ===")
print(f"Total cases: {total}")

print(f"\nFallback rate: {fallback_count}/{total} ({fallback_count/total:.2%})")

if oos_cases:
    print(f"Out-of-scope fallback: {oos_fallback}/{len(oos_cases)} ({oos_fallback/len(oos_cases):.2%})")

if in_scope_cases:
    print(f"Citation rate (in-scope): {citation_present}/{len(in_scope_cases)} ({citation_present/len(in_scope_cases):.2%})")

print(f"\nAvg top retrieval score: {avg_score:.4f}")