import json
from typing import Any

from pydantic import ValidationError

from .schemas import AIInputRecord


def process_raw_records(
    raw_data: list[dict[str, Any]],
) -> tuple[list[AIInputRecord], list[dict[str, Any]]]:
    """Records validate karke valid records aur error logs return kare."""
    valid_records: list[AIInputRecord] = []
    error_logs: list[dict[str, Any]] = []

    for record_number, item in enumerate(raw_data):
        try:
            record = AIInputRecord.model_validate(item)
        except ValidationError as e:
            error_logs.append(
                {
                    "record_number": record_number,
                    "raw_data": item,
                    "errors": e.errors(include_url=False),
                }
            )
        else:
            valid_records.append(record)

    return valid_records, error_logs


if __name__ == "__main__":
    sample_data = [
        {
            "record_id": 1,
            "prompt": "Explain quantum computing",
            "category": "rag",
            "confidence_score": 0.95,
            "tags": ["physics", "ai"],
        },
        {
            "record_id": -5,
            "prompt": "Hi",
            "category": "unknown",
            "confidence_score": 1.5,
            "tags": [],
        },
    ]
    valid_records, error_logs = process_raw_records(sample_data)
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(error_logs)}")

    if valid_records:
        print("\nFirst valid record:")
        print(valid_records[0].model_dump())

    if error_logs:
        print("\nValidation errors:")
        print(json.dumps(error_logs, indent=2, default=str))
