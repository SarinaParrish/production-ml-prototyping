import random

KNOWLEDGE_BASE_DIR = "dummy"

def load_knowledge_base(_):
    return ["doc1", "doc2", "doc3"]

def retrieve_docs(question, chunks):
    return [{"text": random.choice(chunks), "score": random.uniform(0.5, 1.0)}]

def summarize_evidence(question, retrieved):
    is_fallback = "weather" in question.lower()

    return {
        "is_fallback": is_fallback,
        "citations": ["doc1"] if not is_fallback else []
    }