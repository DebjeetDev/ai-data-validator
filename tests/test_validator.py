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


def test_rejects_invalid_and_accepts_valid():
    invalid = {
        "record_id": 0,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 0.8,
    }
    valid = {
        "record_id": 1,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 0.8,
    }

    records, errors = process_raw_records([invalid, valid])
    assert len(records) == 1
    assert len(errors) == 1

    assert errors[0]["record_number"] == 0
    assert records[0].record_id == 1


def test_confidence_score_boundaries():
    for score in [0, 1]:
        data = {
            "record_id": 1,
            "prompt": "Explain Python",
            "category": "rag",
            "confidence_score": score,
        }
        records, errors = process_raw_records([data])

        assert len(records) == 1, f"score={score} should be valid"
        assert not errors

    for score in [-1.01, 1.01]:
        data = {
            "record_id": 1,
            "prompt": "Explain Python",
            "category": "rag",
            "confidence_score": score,
        }
        records, errors = process_raw_records([data])
        assert len(errors) == 1
        assert not records, f"score={score} should be invalid"


def test_missing_required_field():
    data = {
        "record_id": 1,
        "category": "rag",
        "confidence_score": 1,
    }
    records, errors = process_raw_records([data])
    assert not records
    assert len(errors) == 1
    assert errors[0]["errors"][0]["loc"] == ("prompt",)
    assert errors[0]["errors"][0]["type"] == "missing"


def test_apply_extra_field():
    data = {
        "record_id": 1,
        "prompt": "Explain Python",
        "category": "rag",
        "confidence_score": 1,
        "speacil": "Today",
    }
    records, errors = process_raw_records([data])
    assert not records

    assert len(errors) == 1
    assert errors[0]["errors"][0]["type"] == "extra_forbidden"
    assert errors[0]["errors"][0]["loc"] == ("speacil",)
