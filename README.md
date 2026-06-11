# Python API & JSON Handling Demo

A complete, production-ready educational repository demonstrating how Python applications communicate with external REST web services, parse responses, handle errors, and deploy.

## Features

- **HTTP Requests**: Fetching data from public APIs using the `requests` library.
- **JSON Parsing**: De-serializing raw strings into structured python dictionary lists.
- **Search & Filtering**: Implementing query parameter filters and in-memory title search.
- **Robust Error Handling**: Safely managing HTTP status errors (4xx/5xx), network timeouts, invalid domains, and malformed JSON payloads.
- **Modern Packaging**: Standalone package configuration using `pyproject.toml` so the script can be installed as a global CLI utility.
- **Containerization**: Full Docker container support.
- **Unit Testing & Mocking**: Robust test suite mocking network calls for fast, deterministic CI execution.
- **CI Automation**: Preconfigured GitHub Actions pipeline.

---

## Prerequisites

- **Python 3.8+**
- **pip** (Python package installer)
- **Docker** (Optional, for containerized run)

---

## Local Setup & CLI Installation

### 1. Install Project as a Local CLI Utility
You can install this repository directly as a package. In your terminal, navigate to this folder and run:
```bash
pip install .
```
This builds and installs the package locally and registers a global CLI shortcut named `api-demo`. You can now run the tool from anywhere in your system by typing:
```bash
api-demo
```

### 2. Standard Script Execution
If you prefer running it as a standalone script:
```bash
pip install -r requirements.txt
python api_demo.py
```

---

## Docker Containerization

To deploy and execute this application inside an isolated Docker container:

1. **Build the Docker Image**:
   ```bash
   docker build -t python-api-demo .
   ```

2. **Run the Container**:
   ```bash
   docker run --rm python-api-demo
   ```

---

## Unit Testing

To run the unit test suite locally:
```bash
python -m unittest discover tests
```
The test suite utilizes mock objects to simulate external API responses, ensuring tests run in offline environments and are isolated from rate limiting or network failures.

---

## Continuous Integration (CI)
A GitHub Actions workflow is defined in [.github/workflows/ci.yml](file:///C:/Users/sobhi/.gemini/antigravity/scratch/python_api_demo/.github/workflows/ci.yml). It automatically runs on every push and pull request to target branches, ensuring that tests pass and the script remains functional.
