
import subprocess
import sys
import pytest
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
MAIN_FILE = PROJECT_DIR / "main.py"


@pytest.fixture(scope="module")
def evaluator_result():

    return subprocess.run(
        [sys.executable, str(MAIN_FILE)],
        capture_output=True,
        text=True,
        timeout=40
    )


def test_correct_solution_passes(evaluator_result):

    assert "correct_solution.py" in evaluator_result.stdout
    assert "STATUS: PASS" in evaluator_result.stdout


def test_incorrect_solution_is_detected(evaluator_result):

    assert "STATUS: FAIL - OUTPUT MISMATCH" in evaluator_result.stdout


def test_buggy_solution_error_is_detected(evaluator_result):

    assert "STATUS: EXECUTION ERROR" in evaluator_result.stdout
    assert "ZeroDivisionError" in evaluator_result.stdout


def test_ml_classification_passes(evaluator_result):

    assert "ml_classification_solution.py" in evaluator_result.stdout
    assert "STATUS: PASS" in evaluator_result.stdout


def test_all_ml_metrics_are_evaluated(evaluator_result):

    output = evaluator_result.stdout

    assert "Accuracy:" in output
    assert "Precision:" in output
    assert "Recall:" in output
    assert "F1 Score:" in output


def test_confusion_matrix_is_displayed(evaluator_result):

    assert "Confusion Matrix:" in evaluator_result.stdout


def test_csv_report_is_generated():

    import subprocess
    import sys

    csv_script = PROJECT_DIR / "generate_csv_report.py"
    csv_file = PROJECT_DIR / "reports" / "evaluation_report.csv"

    result = subprocess.run(
        [sys.executable, str(csv_script)],
        capture_output=True,
        text=True,
        timeout=15
    )

    assert result.returncode == 0
    assert "CSV REPORT GENERATED SUCCESSFULLY" in result.stdout
    assert csv_file.exists()
