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
