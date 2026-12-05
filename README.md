# OpenExtract

An open-source Python toolkit exploring reliable document extraction, structured outputs, evidence tracing, and evaluation.

OpenExtract aims to help developers build more reliable document-processing systems, particularly those powered by Large Language Models (LLMs).

Extracting information from documents is not just about generating answers. Developers also need to validate outputs, identify missing information, trace extracted values to their sources, handle uncertainty, and evaluate extraction quality.

OpenExtract is being developed to make these processes easier to understand, implement, and test.

## The Problem

Document extraction systems can produce incorrect, incomplete, or unsupported information.

Common challenges include:

- Inconsistent structured outputs.
- Missing or incorrectly extracted information.
- Difficulty tracing extracted values to their original sources.
- Limited visibility into model uncertainty.
- Challenges evaluating extraction accuracy.

OpenExtract explores practical, reusable approaches to addressing these problems.

## Current Features

The initial version includes:

- Basic invoice extraction from labeled plain-text input.
- Structured invoice data models using Pydantic.
- Automatic missing-field detection.
- Validation of extracted field values.
- Unit tests covering extraction and validation.
- A basic working extraction example.

**Current implementation note:** The initial extractor uses Python regular expressions (pattern matching). It does not yet use an LLM or support PDF/OCR extraction.

## Quick Start

### Requirements

- Python 3.10 or later.

### Installation

Clone the repository:

```bash
git clone https://github.com/Kimprudy/Open-extract.git
cd Open-extract
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install OpenExtract:

```bash
python -m pip install -e ".[dev]"
```

### Basic Example

```python
from openextract import extract_invoice

invoice_text = """
Invoice Number: INV-2026-001
Vendor: Acme Supplies
Date: 2026-12-01
Total: 1,250.50
Currency: USD
"""

invoice = extract_invoice(invoice_text)

print(invoice.model_dump_json(indent=2))
```

### Run Tests

```bash
python -m pytest -v
```

## Planned Features

- [ ] LLM-powered document extraction examples.
- [ ] Structured JSON output and schema validation.
- [ ] Source evidence mapping and traceability.
- [ ] Missing-field and uncertainty detection improvements.
- [ ] Extraction evaluation and testing utilities.
- [ ] Synthetic document datasets.
- [ ] Model comparison experiments.
- [ ] PDF and OCR extraction support.
- [ ] Developer guides and tutorials.

Features will be implemented and documented as development progresses.

## Project Goals

1. Provide reusable document extraction workflows.
2. Demonstrate structured outputs using JSON and schemas.
3. Explore source evidence and traceability.
4. Develop approaches for evaluating extraction quality.
5. Document common extraction failures and practical solutions.
6. Encourage collaboration and contributions from the open-source community.

## Intended Audience

OpenExtract is intended for:

- AI and machine learning developers.
- LLM application builders.
- Automation engineers.
- Researchers exploring information extraction.
- Developers building document-processing applications.

## Technology Stack

- **Python:** Core development language.
- **Pydantic:** Data validation and structured schemas.
- **Pytest:** Testing and quality assurance.
- **LLM APIs:** Planned model integration and extraction experiments.
- **GitHub Actions:** Planned automated testing and continuous integration.

## Project Structure

```text
Open-extract/
├── examples/
├── tests/
├── src/
│   └── openextract/
├── README.md
├── LICENSE
└── pyproject.toml
```

The project structure will evolve as new capabilities are introduced.

## Contributing

OpenExtract welcomes meaningful contributions from developers and researchers.

Potential contributions include:

- Improving extraction examples.
- Adding tests and validation utilities.
- Identifying edge cases.
- Improving documentation.
- Suggesting new evaluation methods.

Please open an issue to discuss significant changes before submitting a pull request.

Contribution guidelines will be expanded as the project grows.

## Development Status

**Early development — version 0.1.0**

The initial invoice extraction toolkit is implemented, with further development focused on improving reliability, expanding extraction capabilities, and introducing evaluation tools.

## Licence

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Maintainer

Created and maintained by [@Kimprudy](https://github.com/Kimprudy).

OpenExtract is an independent open-source project exploring practical approaches to reliable document extraction.