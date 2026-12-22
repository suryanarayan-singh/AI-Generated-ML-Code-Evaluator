# AI-Generated ML Code Evaluator

A Python-based portfolio project for evaluating sample Python programs and machine learning classification solutions through automated execution, output validation, metric checks, and test reporting.

## Overview

The AI-Generated ML Code Evaluator demonstrates practical skills in Python programming, debugging, automated testing, and machine learning evaluation.

It runs predefined sample programs, captures execution errors, measures execution time, validates expected outputs, and checks machine learning evaluation metrics against configurable thresholds.

The project also includes automated testing with pytest and a GitHub Actions workflow for Continuous Integration (CI).

## Features

- **Python Code Execution:** Runs predefined Python sample solutions in separate processes.
- **Output Validation:** Compares actual program output with expected results.
- **Error Detection:** Identifies runtime errors, missing files, and execution failures.
- **Execution Time Measurement:** Records the time taken by each sample program.
- **ML Metric Validation:** Checks Accuracy, Precision, Recall, and F1 Score against configurable minimum thresholds.
- **Confusion Matrix Handling:** Extracts and records a confusion matrix from the ML sample output.
- **JSON Reporting:** Generates a structured evaluation report in JSON format.
- **CSV Reporting:** Converts evaluation results into a CSV report.
- **Automated Testing:** Uses pytest to verify evaluator behaviour.
- **Continuous Integration (CI):** Uses GitHub Actions to automatically run tests on pushes and pull requests.
- **Manual Workflow Execution:** Supports manually triggering the GitHub Actions test workflow.

## Technology Stack

- Python
- scikit-learn
- NumPy
- pytest
- Git
- GitHub
- GitHub Actions

## Project Structure

```text
AI-Generated-ML-Code-Evaluator/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── sample_solutions/
│   ├── correct_solution.py
│   ├── incorrect_solution.py
│   ├── buggy_solution.py
│   └── ml_classification_solution.py
│
├── tests/
│   └── test_evaluator.py
│
├── reports/                  # Generated locally; Git-ignored
├── main.py
├── generate_csv_report.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/suryanarayan-singh/AI-Generated-ML-Code-Evaluator.git
```

### 2. Open the project directory

```bash
cd AI-Generated-ML-Code-Evaluator
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

### 1. Run the evaluator

```bash
python main.py
```

The evaluator processes the predefined sample solutions, checks their outputs and execution status, and generates a JSON report.

### 2. Generate the CSV report

```bash
python generate_csv_report.py
```

The CSV report is generated from the JSON evaluation results.

### 3. Run automated tests

```bash
python -m pytest tests -v
```

## Sample Evaluation Scenarios

| Sample | Purpose |
|---|---|
| `correct_solution.py` | Checks expected output validation |
| `incorrect_solution.py` | Checks output mismatch detection |
| `buggy_solution.py` | Checks runtime error detection |
| `ml_classification_solution.py` | Checks ML metrics and confusion matrix |

## Machine Learning Evaluation

The current ML sample uses a Logistic Regression classifier on the Iris dataset with scikit-learn.

The evaluator checks the following metrics against configured minimum thresholds:

| Metric | Minimum threshold |
|---|---:|
| Accuracy | 0.95 |
| Precision | 0.95 |
| Recall | 0.95 |
| F1 Score | 0.95 |

It also extracts and records the confusion matrix printed by the sample program.

These values represent the current sample configuration and are not universal benchmark standards.

## Testing

The project currently includes **7 automated pytest tests**, covering:

- Correct output validation
- Incorrect output detection
- Runtime error detection
- ML classification evaluation
- ML metric validation
- Confusion matrix handling
- CSV report generation

The local automated test suite completed successfully:

```text
7 passed
```

The GitHub Actions workflow also completed successfully, confirming that the automated test suite runs in the CI environment.

### GitHub Actions Workflow

The project includes a GitHub Actions workflow located at:

```text
.github/workflows/python-tests.yml
```

The workflow:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Runs the pytest test suite.

It is configured to run automatically on pushes and pull requests targeting the `main` branch. It also supports manual execution through the GitHub Actions interface.

## Current Limitations and Security

- The evaluator currently processes predefined local sample files.
- ML metrics are read from the sample program's printed output and checked against configured thresholds.
- The current execution mechanism uses Python subprocesses with a timeout.
- A subprocess timeout alone does **not** provide secure isolation or sandboxing for arbitrary code.
- Only trusted local sample programs should be executed.

Further work is required for secure isolated execution, resource limits, broader test coverage, and more comprehensive ML benchmarking.

## Future Improvements

- Add regression model evaluation.
- Add more classification datasets and test cases.
- Improve structured result validation.
- Add more edge-case and robustness tests.
- Introduce secure isolated code execution.
- Expand evaluation reports and benchmarking capabilities.

## Author

**Suryanarayan Singh**

- GitHub: https://github.com/suryanarayan-singh
- LinkedIn: https://www.linkedin.com/in/suryanarayan-singh-57095a299

---

This project is developed as a practical portfolio project to demonstrate Python programming, automated testing, debugging, and machine learning evaluation skills.