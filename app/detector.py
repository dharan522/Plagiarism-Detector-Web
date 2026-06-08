from dataclasses import dataclass, asdict
from typing import List, Dict, Any
from .algorithms import naive_search, kmp_search, rabin_karp_search
from .preprocessing import clean_text, split_sentences, tokenize, generate_shingles


@dataclass
class MatchItem:
    text: str
    words: int
    algorithm: str


def jaccard_similarity(a: set, b: set) -> float:
    if not a and not b:
        return 0.0
    return round((len(a.intersection(b)) / len(a.union(b))) * 100, 2)


def risk_label(score: float) -> str:
    if score >= 70:
        return "High"
    if score >= 40:
        return "Moderate"
    if score >= 15:
        return "Low"
    return "Very Low"


def collect_matches(original_sentences: List[str], submitted_text: str) -> List[MatchItem]:
    seen = set()
    matches: List[MatchItem] = []
    for sentence in original_sentences:
        if len(sentence.split()) < 4:
            continue
        checks = [
            ("Naive", naive_search(submitted_text, sentence)),
            ("KMP", kmp_search(submitted_text, sentence)),
            ("Rabin-Karp", rabin_karp_search(submitted_text, sentence)),
        ]
        found_algorithms = [name for name, pos in checks if pos]
        if found_algorithms and sentence not in seen:
            seen.add(sentence)
            matches.append(MatchItem(sentence, len(sentence.split()), ", ".join(found_algorithms)))
    return matches


def highlight_text(submitted_text: str, matches: List[MatchItem]) -> str:
    highlighted = submitted_text
    # longest first prevents nested partial replacements
    for item in sorted(matches, key=lambda x: len(x.text), reverse=True):
        highlighted = highlighted.replace(item.text, f"<mark>{item.text}</mark>")
    return highlighted


def analyze_text(original: str, submitted: str, shingle_size: int = 5) -> Dict[str, Any]:
    original_clean = clean_text(original)
    submitted_clean = clean_text(submitted)

    original_sentences = split_sentences(original_clean)
    original_words = tokenize(original_clean)
    submitted_words = tokenize(submitted_clean)

    matches = collect_matches(original_sentences, submitted_clean)
    matched_word_count = sum(item.words for item in matches)
    exact_score = round((matched_word_count / max(len(submitted_words), 1)) * 100, 2)

    original_shingles = generate_shingles(original_words, shingle_size)
    submitted_shingles = generate_shingles(submitted_words, shingle_size)
    shingle_score = jaccard_similarity(original_shingles, submitted_shingles)

    final_score = min(100.0, max(exact_score, shingle_score))

    return {
        "final_score": final_score,
        "exact_score": exact_score,
        "shingle_score": shingle_score,
        "risk": risk_label(final_score),
        "matches": [asdict(m) for m in matches],
        "original_word_count": len(original_words),
        "submitted_word_count": len(submitted_words),
        "matched_word_count": matched_word_count,
        "highlighted_text": highlight_text(submitted_clean, matches),
        "algorithm_summary": {
            "naive": "Baseline O(n*m) exact pattern matcher",
            "kmp": "Linear-time O(n+m) pattern matcher using LPS array",
            "rabin_karp": "Rolling-hash matcher useful for multiple pattern checks",
            "shingling": "Sliding-window phrase similarity using Jaccard score"
        }
    }
