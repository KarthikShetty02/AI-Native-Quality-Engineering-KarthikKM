"""Small deterministic retriever over the markdown files in rag/knowledge.

Scoring is TF-IDF style: rare words that match count more than common ones.
If the best score is below MIN_SCORE the retriever abstains (returns []),
so out-of-scope questions are not answered with unrelated documents.
"""
import math
import re
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
MIN_SCORE = 2.0

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for",
    "from", "how", "i", "in", "is", "it", "must", "of", "on", "or", "our", "should",
    "so", "the", "this", "to", "we", "what", "when", "which", "who", "why", "with",
    "you", "your", "use", "used", "test", "tests", "testing",
}


def tokenize(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS and len(t) > 1]


def _load_documents():
    return {path.name: path.read_text(encoding="utf-8") for path in sorted(KNOWLEDGE_DIR.glob("*.md"))}


def retrieve(query, limit=3, min_score=MIN_SCORE):
    docs = _load_documents()
    doc_tokens = {name: tokenize(text) for name, text in docs.items()}
    n_docs = len(docs)
    terms = set(tokenize(query))
    if not terms or not n_docs:
        return []

    def idf(term):
        df = sum(1 for tokens in doc_tokens.values() if term in tokens)
        return math.log((n_docs + 1) / (df + 0.5)) if df else 0.0

    weights = {term: idf(term) for term in terms}
    scored = []
    for name, tokens in doc_tokens.items():
        score = sum(weights[t] * (1 + math.log(tokens.count(t))) for t in terms if t in tokens)
        if score >= min_score:
            scored.append((round(score, 3), name))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [{"source": name, "text": docs[name], "score": score} for score, name in scored[:limit]]
