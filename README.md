
# AI-Generated ML Code Evaluator

A Python-based portfolio project that evaluates sample Python and machine learning programs by checking execution results, detecting runtime errors, comparing expected output, and validating ML evaluation metrics.

## Project Overview

This project demonstrates a basic automated evaluation workflow for AI-generated Python and ML code.

It runs sample solutions, captures their output, checks evaluation criteria, and generates JSON and CSV reports.

## Features

- Execute Python sample solutions.
- Detect runtime errors.
- Identify incorrect output.
- Measure execution time.
- Validate ML classification metrics.
- Check Accuracy, Precision, Recall and F1 Score.
- Capture confusion matrices.
- Generate JSON evaluation reports.
- Export evaluation results to CSV.
- Run automated tests using pytest.

## Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Pytest
- JSON
- CSV
- VS Code
- Git

## Project Structure

```text
AI-Generated-ML-Code-Evaluator/
│
├── main.py
├── generate_csv_report.py
├── reports/
│   ├── evaluation_report.json
│   └── evaluation_report.csv
├── sample_solutions/
│   ├── correct_solution.py
│   ├── incorrect_solution.py
│   ├── buggy_solution.py
│   └── ml_classification_solution.py
└── tests/
    └── test_evaluator.py
```

## Sample Evaluation Results

| Sample | Expected Evaluation |
|---|---|
| correct_solution.py | PASS |
| incorrect_solution.py | FAIL - OUTPUT MISMATCH |
| buggy_solution.py | EXECUTION ERROR |
| ml_classification_solution.py | PASS |

### ML Classification Metrics

The sample Logistic Regression model was evaluated using the Iris dataset.

| Metric | Result |
|---|---:|
| Accuracy | 0.9667 |
| Precision | 0.9697 |
| Recall | 0.9667 |
| F1 Score | 0.9666 |

## Automated Testing

The project currently includes seven pytest tests.

Latest verified result:

**7 passed, 0 failed**

## How to Run

1. Install Python.
2. Install required packages:

```bash
python -m pip install numpy pandas scikit-learn pytest
```

3. Run the evaluator:

```bash
python main.py
```

4. Generate the CSV report:

```bash
python generate_csv_report.py
```

5. Run automated tests:

```bash
python -m pytest tests -v
```

## Limitations and Future Improvements

- Add stronger validation for different types of Python and ML programs.
- Improve structured output parsing.
- Add more test cases and datasets.
- Improve execution isolation and resource restrictions.
- Develop a more flexible evaluation framework.

**Security note:** The current subprocess-based evaluator is not a secure sandbox. Only run trusted sample code. Do not execute untrusted external code with this version.

## Project Status

Portfolio MVP — actively developed.

Built to demonstrate Python programming, ML evaluation, automated testing, debugging, and report generation.
