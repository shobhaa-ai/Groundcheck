
import json
from pathlib import Path

from groundcheck.checker import check_answer


ROOT_DIR = Path(__file__).resolve().parents[1]


def load_reference():
    return (ROOT_DIR / "examples" / "reference.txt").read_text(
        encoding="utf-8"
    )


def load_cases():
    with (ROOT_DIR / "examples" / "cases.json").open(
        encoding="utf-8"
    ) as file:
        return json.load(file)


def test_example_cases():
    reference = load_reference()

    for case in load_cases():
        results = check_answer(reference, case["answer"])

        actual_verdicts = [
            result.verdict for result in results
        ]

        assert actual_verdicts == case["expected_verdicts"], (
            f"Case '{case['name']}' failed: "
            f"expected {case['expected_verdicts']}, "
            f"got {actual_verdicts}"
        )


def test_empty_reference_returns_unsupported():
    results = check_answer(
        "",
        "Employees receive 20 days of annual paid leave."
    )

    assert results[0].verdict == "UNSUPPORTED"
    assert results[0].score == 0.0
