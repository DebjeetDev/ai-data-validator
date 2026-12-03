from .config import settings
from .file_handler import load_records, save_json
from .validator import process_raw_records


def main() -> int:
    raw_records = load_records(settings.input_file)
    valid_records, error_logs = process_raw_records(raw_records)

    valid_data = [record.model_dump(mode="json") for record in valid_records]

    save_json(settings.output_dir / "valid_records.json", valid_data)
    save_json(settings.output_dir / "errors.json", error_logs)

    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(error_logs)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
