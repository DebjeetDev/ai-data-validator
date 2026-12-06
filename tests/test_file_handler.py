import pytest

from ai_data_validator.file_handler import load_records, save_json


def test_malformed_json_raises(tmp_path):
    bad_file = tmp_path / "data.json"
    bad_file.write_text('[{"record_id:1","prompt":}]')

    with pytest.raises(ValueError):
        load_records(bad_file)


def test_file_not_found(tmp_path):
    file_path = tmp_path / "raw"

    with pytest.raises(FileNotFoundError):
        load_records(file_path)


def test_save_and_load_records(tmp_path):
    records = [
        {
            "record_id": 1,
            "prompt": "Explain Python",
            "category": "rag",
            "confidence_score": 0.8,
        },
        {
            "record_id": 2,
            "prompt": "Explain ML",
            "category": "agent",
            "confidence_score": 0.6,
        },
    ]

    file_path = tmp_path / "output" / "records.json"

    save_json(file_path, records)
    loaded_records = load_records(file_path)

    assert loaded_records == records
