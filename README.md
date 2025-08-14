# AI Import Tool Accuracy

This repository contains a tiny utility to check the quality of extractions produced by an AI system.

## Usage

1. Prepare two JSON files containing lists of objects:
   - `expected.json` – the reference data you expect.
   - `actual.json` – the data produced by the AI extraction.
2. Run the validator:

```bash
python validate_extraction.py expected.json actual.json
```

The script will print precision, recall and F1 score.

## Development

Run the tests with:

```bash
pytest
```
