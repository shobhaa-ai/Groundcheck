
import argparse
from pathlib import Path

from groundcheck.checker import check_answer


def main():
    parser = argparse.ArgumentParser(
        description="Check whether an AI answer is grounded in a reference document."
    )

    parser.add_argument(
        "--reference",
        required=True,
        help="Path to the reference document."
    )

    parser.add_argument(
        "--answer",
        required=True,
        help="AI-generated answer to evaluate."
    )

    args = parser.parse_args()

    reference_path = Path(args.reference)

    if not reference_path.is_file():
        parser.error(f"Reference file not found: {args.reference}")

    reference_text = reference_path.read_text(encoding="utf-8")

    results = check_answer(reference_text, args.answer)

    if not results:
        print("No claims found in the answer.")
        return

    print("\nGROUNDING CHECK RESULTS")
    print("=" * 50)

    for index, result in enumerate(results, start=1):
        print(f"\nClaim {index}: {result.claim}")
        print(f"Verdict:  {result.verdict}")
        print(f"Score:    {result.score:.2f}")
        print(f"Evidence: {result.evidence or 'No matching evidence found'}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
