import json
from pathlib import Path
from typing import Any


def load_records(path: Path) -> list[dict[str, Any]]:
    """Load a JSON file and return its top-level list of records.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file contains invalid JSON syntax.
        TypeError: If the top-level is not a list, or any item is not a dict.
    """
    try:
        with path.open(mode="r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON in {path}: {e}") from e
    except FileNotFoundError:
        raise FileNotFoundError(f"Input file not found: {path}")

    if not isinstance(data, list):
        raise TypeError(
            f"Expected a JSON array at the top level, but got {type(data).__name__}."
        )
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise TypeError(
                f"Record #{index} is not a JSON object (got {type(item).__name__})."
            )
    return data


def save_json(path: Path, data: Any) -> None:
    """Serialize *data* to *path* as pretty-printed JSON.
    Creates parent directories if they don't exist.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
