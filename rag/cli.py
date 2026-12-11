import sys
from rag.retriever import retrieve

def main():
    query = " ".join(sys.argv[1:]).strip()
    if not query:
        print('Usage: python -m rag.cli "your question"')
        raise SystemExit(2)
    results = retrieve(query)
    if not results:
        print("No supporting knowledge found; abstaining.")
        return
    for item in results:
        print(f"[{item['source']}] (score={item['score']})")
        print(item["text"])

if __name__ == "__main__":
    main()
