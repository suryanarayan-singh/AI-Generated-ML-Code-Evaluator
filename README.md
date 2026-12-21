# AI-Generated ML Code Evaluator

A Python-based portfolio project for evaluating sample Python programs and machine learning classification solutions through automated execution, output validation, metric checks, and test reporting.

## Overview

The AI-Generated ML Code Evaluator is designed to demonstrate practical skills in Python execution, debugging, automated testing, and machine learning evaluation.

It runs predefined sample programs, captures execution errors, measures execution time, validates expected outputs, and checks machine learning evaluation metrics against configurable thresholds.

## Features

- **Python Code Execution:** Runs predefined Python sample solutions in separate processes.
- **Output Validation:** Compares actual program output with the expected result.
- **Error Detection:** Identifies execution errors and missing files.
- **Execution Time Measurement:** Records the time taken by each sample program.
- **ML Metric Validation:** Checks Accuracy, Precision, Recall, and F1 Score against configurable thresholds.
- **Confusion Matrix Handling:** Extracts and records a confusion matrix from the ML sample output.
- **JSON Reporting:** Generates a structured evaluation report.
- **CSV Reporting:** Converts evaluation results into a CSV file.
- **Automated Testing:** Uses pytest to verify evaluator behaviour.

## Technology Stack

- Python
- scikit-learn
- NumPy (used through the scikit-learn environment)
- pytest
- Git and GitHub

## Project Structure

```text
AI-Generated-ML-Code-Evaluator/
│
├── main.py
├── generate_csv_report.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── sample_solutions/
│   ├── correct_solution.py
│   ├── incorrect_solution.py
│   ├── buggy_solution.py
│   └── ml_classification_solution.py
│
└── tests/
    └── test_evaluator.py
```

Generated reports are stored locally in the `reports/` directory and excluded from Git using `.gitignore`.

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

The evaluator processes the predefined sample solutions and generates a JSON report.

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

The evaluator checks these metrics against configurable minimum thresholds:

| Metric | Minimum threshold |
|---|---:|
| Accuracy | 0.95 |
| Precision | 0.95 |
| Recall | 0.95 |
| F1 Score | 0.95 |

It also extracts the confusion matrix printed by the sample program.

These values represent the current sample configuration, not a general benchmark standard.

## Testing

The project currently has **7 automated pytest tests**, covering:

- Correct output validation
- Incorrect output detection
- Runtime error detection
- ML classification evaluation
- ML metric validation
- Confusion matrix handling
- CSV report generation

The current local test run completed successfully:

```text
7 passed
```

## Current Limitations and Security

- The evaluator currently processes predefined local sample files.
- ML metrics are read from the sample program's printed output and checked against configured thresholds.
- The current execution mechanism uses Python subprocesses with a timeout. It is **not a secure sandbox** for executing arbitrary or untrusted code.
- Only trusted local sample programs should be executed.
- Further work is needed for isolated execution, resource limits, broader test coverage, and more comprehensive ML benchmarking.

## Future Improvements

- Add regression model evaluation.
- Add more classification datasets and test cases.
- Improve structured result validation.
- Add stronger edge-case and robustness testing.
- Introduce secure isolated code execution.
- Expand evaluation reports and benchmarking capabilities.

## Author

**Suryanarayan Singh**

GitHub: https://github.com/suryanarayan-singh

LinkedIn: https://www.linkedin.com/in/suryanarayan-singh-57095a299

---

This project is developed as a practical portfolio project to demonstrate Python programming, automated testing, debugging, and machine learning evaluation skills.