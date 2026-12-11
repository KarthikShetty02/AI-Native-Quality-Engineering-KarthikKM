from rag.retriever import retrieve, tokenize


def test_tokenize_drops_stopwords_and_punctuation():
    assert tokenize("What is the API timeout?") == ["api", "timeout"]


def test_relevant_question_ranks_expected_document_first():
    results = retrieve("Which status code should an unauthorized caller receive?")
    assert results[0]["source"] == "api-testing-standards.md"


def test_results_are_sorted_by_score_and_limited():
    results = retrieve("defect severity critical release", limit=2)
    assert len(results) <= 2
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_out_of_scope_question_abstains():
    assert retrieve("What is the capital of France?") == []


def test_empty_or_stopword_only_query_abstains():
    assert retrieve("") == []
    assert retrieve("what is the") == []
