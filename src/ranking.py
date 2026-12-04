# Model ranking TF-IDF (cosine) di atas inverted index

import math
from collections import Counter, defaultdict

from .index import InvertedIndex
from .preprocess import preprocess


def tfidf_scores(index: InvertedIndex, query: str, return_terms: bool = False):
    q_terms = Counter(preprocess(query))
    q_w = {t: (1 + math.log(c)) * index.idf(t) for t, c in q_terms.items() if t in index.postings}
    q_norm = math.sqrt(sum(w * w for w in q_w.values())) or 1.0
    scores = defaultdict(float)
    contrib = defaultdict(lambda: defaultdict(float))
    for t, qw in q_w.items():
        idf = index.idf(t)
        for d, tf in index.postings[t].items():
            contribution = qw * (1 + math.log(tf)) * idf / (q_norm * index.doc_norm[d])
            scores[d] += contribution
            contrib[d][t] = contribution
    return (dict(scores), contrib) if return_terms else dict(scores)


def rank(scores: dict[int, float], k: int | None = None) -> list[tuple[int, float]]:
    ordered = sorted(scores.items(), key=lambda x: (-x[1], x[0]))
    return ordered[:k] if k else ordered
