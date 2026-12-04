
import re
from dataclasses import dataclass


SUPPORTED_THRESHOLD = 0.80
PARTIAL_THRESHOLD = 0.40

STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were",
    "of", "to", "and", "in", "for", "on", "with",
    "their", "they", "it", "this", "that"
}


@dataclass
class ClaimResult:
    claim: str
    verdict: str
    score: float
    evidence: str


def split_sentences(text: str) -> list[str]:
    """Split text into individual sentences."""
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", text.strip())
        if sentence.strip()
    ]


def normalize(text: str) -> set[str]:
    """Convert text into normalized words."""
    words = re.findall(r"\b\w+\b", text.lower())

    return {
        word
        for word in words
        if word not in STOP_WORDS
    }


def calculate_score(claim: str, evidence: str) -> float:
    """Calculate the proportion of claim words found in evidence."""
    claim_words = normalize(claim)
    evidence_words = normalize(evidence)

    if not claim_words:
        return 0.0

    matching_words = claim_words.intersection(evidence_words)

    return len(matching_words) / len(claim_words)


def evaluate_claim(claim: str, reference_sentences: list[str]) -> ClaimResult:
    """Evaluate one claim against the reference document."""

    if not reference_sentences:
        return ClaimResult(
            claim=claim,
            verdict="UNSUPPORTED",
            score=0.0,
            evidence=""
        )

    best_evidence = ""
    best_score = 0.0

    for sentence in reference_sentences:
        score = calculate_score(claim, sentence)

        if score > best_score:
            best_score = score
            best_evidence = sentence

    # Avoid treating conflicting numerical facts as supported.
    claim_numbers = set(re.findall(r"\b\d+(?:\.\d+)?\b", claim))
    evidence_numbers = set(
        re.findall(r"\b\d+(?:\.\d+)?\b", best_evidence)
    )

    conflicting_numbers = (
        claim_numbers
        and evidence_numbers
        and claim_numbers.isdisjoint(evidence_numbers)
    )

    if conflicting_numbers:
        verdict = "UNSUPPORTED"
    elif best_score >= SUPPORTED_THRESHOLD:
        verdict = "SUPPORTED"
    elif best_score >= PARTIAL_THRESHOLD:
        verdict = "PARTIALLY_SUPPORTED"
    else:
        verdict = "UNSUPPORTED"

    return ClaimResult(
        claim=claim,
        verdict=verdict,
        score=round(best_score, 2),
        evidence=best_evidence
    )


def check_answer(reference_text: str, answer: str) -> list[ClaimResult]:
    """Evaluate every claim in an AI-generated answer."""

    reference_sentences = split_sentences(reference_text)
    claims = split_sentences(answer)

    return [
        evaluate_claim(claim, reference_sentences)
        for claim in claims
    ]
