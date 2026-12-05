from ai_data_validator.validator import process_raw_records


def test_mixed_records_are_saparated():
    valid = {
        "record_id": 1,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 0.8,
    }
    invalid = {
        "record_id": 0,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 0.8,
    }

    records, errors = process_raw_records([valid, invalid])
    print("valid", records[0])

    # test-A asserr
    assert len(records) == 1
    assert records[0].record_id == 1

    assert len(errors) == 1
    assert errors[0]["record_number"] == 1

    assert any(error["loc"] == ("record_id",) for error in errors[0]["errors"])


def test_passsed_empty_records():
    records, errors = process_raw_records([])

    # test-B assert
    assert len(records) == 0
    assert len(errors) == 0


def test_prompt_whitespace_is_stripped():
    data = {
        "record_id": 1,
        "prompt": " hellllo ",
        "category": "rag",
        "confidence_score": 0.8,
    }
    records, errors = process_raw_records([data])

    # Test-C assert
    assert len(records) == 1
    assert records[0].record_id == 1
    assert records[0].prompt == "hellllo"

    assert len(errors) == 0


def test_all_valid_records():
    valid1 = {
        "record_id": 1,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 0.8,
    }
    valid2 = {
        "record_id": 2,
        "prompt": "Explain Python in pro",
        "category": "agent",
        "confidence_score": 0.6,
    }
    records, errors = process_raw_records([valid1, valid2])

    assert len(records) == 2
    assert records[0].record_id == 1
    assert records[1].record_id == 2

    assert not errors


def test_all_invalid_records():
    invalid1 = {
        "record_id": 1,
        "prompt": "Explain Python",
        "category": "jeet",
        "confidence_score": 2.5,
    }
    invalid2 = {
        "record_id": -2,
        "prompt": "Explain Python in pro",
        "category": "agent",
        "confidence_score": 0.6,
    }
    records, errors = process_raw_records([invalid1, invalid2])

    assert not records

    assert len(errors) == 2
    assert errors[0]["record_number"] == 0
    assert errors[1]["record_number"] == 1
