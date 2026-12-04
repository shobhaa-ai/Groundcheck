# GroundCheck

A lightweight, deterministic checker that evaluates whether claims in an AI-generated answer are supported by a reference document.

## Features

- Accepts a reference text file and an AI-generated answer.
- Splits answers into individual claims.
- Compares claims against reference sentences using normalized word overlap.
- Assigns one of three verdicts:
  - `SUPPORTED`
  - `PARTIALLY_SUPPORTED`
  - `UNSUPPORTED`
- Displays matching evidence for each claim.
- Includes example cases and automated tests.

## Tech Stack

- Python
- uv
- pytest

## Setup

Clone the repository and navigate to the project directory.

Install dependencies:

```bash
uv sync
```

## Usage

Run the checker:

```bash
uv run groundcheck --reference examples/reference.txt --answer "Employees receive 20 days of annual paid leave per year."
```

The output includes each claim, its verdict, matching score, and supporting evidence.

## Running Tests

```bash
uv run pytest -v
```

## Evaluation Approach

GroundCheck uses deterministic word-overlap matching.

Text is normalized by converting it to lowercase, removing punctuation, and excluding common stop words.

For each claim, the checker finds the reference sentence with the highest overlap score.

Verdict thresholds:

| Score | Verdict |
|---|---|
| 0.80 or higher | SUPPORTED |
| 0.40–0.79 | PARTIALLY_SUPPORTED |
| Below 0.40 | UNSUPPORTED |

A basic numerical conflict check prevents claims with different numerical values from being marked as supported.

## Limitations

Word overlap does not understand semantic meaning. It can miss valid paraphrases, fail to detect negation, and struggle with facts that require multiple reference sentences.

The numerical conflict check is also intentionally simple and is not a complete contradiction detector.

## What I Would Improve

I would improve evidence matching to understand semantic similarity and contradictions, while retaining transparent evidence for every verdict.
