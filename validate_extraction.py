import argparse
import json
from typing import List, Dict, Any, Set

def load_json(path: str) -> List[Dict[str, Any]]:
    """Load a JSON file containing a list of objects."""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def to_set(records: List[Dict[str, Any]]) -> Set[str]:
    """Represent a list of dictionaries as a set of canonical JSON strings."""
    return {json.dumps(r, sort_keys=True) for r in records}

def compute_metrics(expected: List[Dict[str, Any]], actual: List[Dict[str, Any]]) -> Dict[str, float]:
    """Compute precision, recall and F1 score between expected and actual records."""
    expected_set = to_set(expected)
    actual_set = to_set(actual)

    true_positive = len(expected_set & actual_set)
    precision = true_positive / len(actual_set) if actual_set else 0.0
    recall = true_positive / len(expected_set) if expected_set else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0

    return {"precision": precision, "recall": recall, "f1": f1}

def main() -> None:
    parser = argparse.ArgumentParser(description="Validate extraction results against expected data")
    parser.add_argument("expected", help="Path to JSON file with expected records")
    parser.add_argument("actual", help="Path to JSON file with extraction results")
    args = parser.parse_args()

    expected = load_json(args.expected)
    actual = load_json(args.actual)

    metrics = compute_metrics(expected, actual)
    for name, value in metrics.items():
        print(f"{name}: {value:.2%}")

if __name__ == "__main__":
    main()
