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
