OpenExtract

An open-source toolkit for reliable AI document extraction, structured outputs, evidence tracing, and evaluation.

OpenExtract aims to help developers build more reliable document-processing systems using Large Language Models (LLMs).

Extracting information from documents with AI is not just about generating answers. Developers also need to validate outputs, trace extracted information back to its source, handle uncertainty, and evaluate model performance.

OpenExtract is being developed to make these processes easier to understand, implement, and test.

The Problem

AI-powered document extraction can produce incorrect, incomplete, or unsupported information.

Common challenges include:

* Inconsistent structured outputs.
* Missing or incorrectly extracted information.
* Difficulty tracing extracted values to their original sources.
* Limited visibility into model uncertainty.
* Challenges evaluating extraction accuracy.

OpenExtract aims to provide practical, reusable tools and examples for addressing these problems.

Project Goals

1. Provide reusable document extraction workflows.
2. Demonstrate structured outputs using JSON and schemas.
3. Explore source evidence and traceability.
4. Develop approaches for evaluating extraction quality.
5. Document common LLM extraction failures and practical solutions.
6. Encourage collaboration and contributions from the open-source community.

Planned Features

* [ ]	Document extraction examples using LLMs.
* [ ]	Structured JSON output and schema validation.
* [ ]	Source evidence mapping.
* [ ]	Missing-field and uncertainty detection.
* [ ]	Extraction evaluation and testing utilities.
* [ ]	Example datasets using synthetic documents.
* [ ]	Model comparison experiments.
* [ ]	Developer guides and tutorials.

Features will be implemented and documented as development progresses.

Intended Audience

OpenExtract is intended for:

* AI and machine learning developers.
* LLM application builders.
* Automation engineers.
* Researchers exploring information extraction.
* Developers building document-processing applications.

Proposed Technology Stack

* Python: Core development language.
* Pydantic: Data validation and structured schemas.
* LLM APIs: Model integration and extraction experiments.
* Pytest: Testing and quality assurance.
* GitHub Actions: Automated testing and continuous integration.

The implementation may evolve as the project develops.

Project Structure

The repository will gradually adopt a structure similar to:

open-extract/
├── docs/
├── examples/
├── tests/
├── src/
│   └── open_extract/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml

Contributing

OpenExtract welcomes meaningful contributions from developers and researchers.

Potential contributions include:

* Improving extraction examples.
* Adding tests and validation utilities.
* Identifying edge cases.
* Improving documentation.
* Suggesting new evaluation methods.

Please open an issue to discuss significant changes before submitting a pull request.

See CONTRIBUTING.md for contribution guidelines as they become available.

Development Status

Early development.

The project is currently establishing its documentation, technical foundation, and initial implementation.

Licence

This project is licensed under the MIT License. See LICENSE for details.

Maintainer

Created and maintained by @Kimprudy.

OpenExtract is an independent open-source project exploring practical approaches to reliable AI document extraction.
