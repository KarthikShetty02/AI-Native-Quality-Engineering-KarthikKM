from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

def retrieve(query, limit=3):
    terms = {t.lower() for t in query.split() if len(t) > 2}
    scored = []
    for path in KNOWLEDGE_DIR.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        score = sum(text.lower().count(term) for term in terms)
        if score:
            scored.append((score, path.name, text))
    return [
        {"source": name, "text": text, "score": score}
        for score, name, text in sorted(scored, reverse=True)[:limit]
    ]
