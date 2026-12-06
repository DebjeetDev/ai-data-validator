# AI Data Validator

A Python tool for validating AI-related records stored in JSON.
It checks each record against a defined schema and separates valid
records from validation errors.

Built with Python and Pydantic.

## How It Works

1. Loads as JSON array of records from the input file
2. Validates ech record against the pydantic schema
3. Separates valid records from records with validation errors
4. saved the results to two JSON file

 - `valid_records.json` — records that passed validation.
 - `errors.json` — rejected records and their validation errors.

    ```text
    Input JSON
        ↓
    Load records
        ↓
    Validate each record
        ├── Valid   → valid_records.json
        └── Invalid → errors.json
    ```
 ## Validation Rules

Each record is checked against the following schema:

| Field | Rule |
|---|---|
| `record_id` | Integer greater than or equal to `1`. |
| `prompt` | Text with at least 5 characters after surrounding whitespace is removed. |
| `category` | One of `rag`, `agent`, `etl`, or `synthetic`. |
| `confidence_score` | Number between `0` and `1`, inclusive. |
| `tags` | Optional list of strings; defaults to an empty list. |

Additional fields are not allowed.

## Example Input and Output

The Input file contain a JSON array of records

   ```json
   [
     {
    "record_id": 1,
    "prompt": "Explain quantum computing",
    "category": "rag",
    "confidence_score": 0.95,
    "tags": ["physics", "ai"]
   },
   {
    "record_id": -5,
    "prompt": "Hi",
    "category": "unknown",
    "confidence_score": 1.5,
    "tags": []
   ]
```

### Valid output

`valid_records.json` contains:

```json
[
  {
    "record_id": 1,
    "prompt": "Explain quantum computing",
    "category": "rag",
    "confidence_score": 0.95,
    "tags": ["physics", "ai"]
  }
]
```

### Error output

`errors.json` contains the rejected raw record, its zero-based
`record_number`, and details of its validation errors. For this input,
the second record has `record_number` 1.

## Requirements
 - Python 3.14 or newer
 - [uv](https://docs.astral.sh/uv/) for dependency management

## Setup

 Clone the repository and install its locked dependency:

 ```bash
  git clone https://github.com/DebjeetDev/ai-data-validator.git
  cd ai-data-validator
  uv sync --locked
```

## Usage

 Run the validator from the project directory

 ```bash
 uv run ai-data-validator
 ```

By default, the project reads:

```text
data/raw/records.json
```

It writes the results to:

```text
data/processed/valid_records.json
data/processed/errors.json
```

> Running the command can overwrite existing output files at these paths.

## Configuration

The input file and output directory can be configured using environment
variables. For example:

```bash
AI_VALIDATOR_INPUT_FILE=data/raw/records.json \
AI_VALIDATOR_OUTPUT_DIR=data/processed \
uv run ai-data-validator
```

Relative paths are resolved from the project root.

## Running Tests

```bash
uv run pytest -q
```

To check code with Ruff:

```bash
uv run ruff check .
```

## Project Structure

```text
ai-data-validator/
├── data/
│   ├── raw/                 # Input records
│   └── processed/           # Validation outputs
├── src/ai_data_validator/
│   ├── config.py            # Project settings
│   ├── file_handler.py      # JSON loading and saving
│   ├── schemas.py           # Pydantic record schema
│   ├── validator.py         # Record validation
│   └── main.py              # Pipeline entry point
├── tests/                   # Automated tests
├── pyproject.toml           # Project configuration
└── README.md
```

## Limitations

- The input must be a JSON array of objects.
- A malformed JSON file or invalid top-level structure stops loading.
- The project validates defined schema rules; it does not judge the
  factual quality of prompts using an AI model.
- Error output includes rejected raw data. Avoid using sensitive data
  unless you have an appropriate handling policy.
