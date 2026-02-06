from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def semantic_match(source_col, target_cols):
    corpus = [source_col] + target_cols

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(corpus)

    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    best_idx = similarities.argmax()
    best_score = similarities[best_idx]

    if best_score > 0.6:
        return target_cols[best_idx], round(float(best_score), 2), "Semantic similarity"

    return None, 0, None
