
import subprocess
import sys
import time
import re
import json
import ast

from pathlib import Path
from datetime import datetime, timezone


# ==================================================
# PROJECT CONFIGURATION
# ==================================================

PROJECT_DIR = Path(__file__).parent
SAMPLE_DIR = PROJECT_DIR / "sample_solutions"
REPORT_DIR = PROJECT_DIR / "reports"

REPORT_FILE = REPORT_DIR / "evaluation_report.json"

SAMPLE_FILES = [
    "correct_solution.py",
    "incorrect_solution.py",
    "buggy_solution.py",
    "ml_classification_solution.py"
]

# Expected outputs for normal Python programs
EXPECTED_OUTPUTS = {
    "correct_solution.py": "30.0",
    "incorrect_solution.py": "30.0"
}

# Minimum ML performance thresholds
ML_THRESHOLDS = {
    "Accuracy": 0.95,
    "Precision": 0.95,
    "Recall": 0.95,
    "F1 Score": 0.95
}

EXECUTION_TIMEOUT = 15


# ==================================================
# CODE EVALUATION
# ==================================================

def evaluate_code(file_name):

    file_path = SAMPLE_DIR / file_name

    print("\n" + "=" * 45)
    print(f"Evaluating: {file_name}")
    print("=" * 45)

    report = {
        "file_name": file_name,
        "status": "ERROR",
        "execution_time_seconds": None,
        "metrics": {},
        "confusion_matrix": None,
        "error": None
    }

    # Check file availability
    if not file_path.exists():

        report["status"] = "FILE NOT FOUND"
        report["error"] = "Sample file does not exist"

        print("STATUS: FILE NOT FOUND")

        return report

    start_time = time.perf_counter()

    try:

        # Execute Python program
        result = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT
        )

        execution_time = time.perf_counter() - start_time

        report["execution_time_seconds"] = round(
            execution_time, 6
        )

        actual_output = result.stdout.strip()

        print(f"Execution time: {execution_time:.6f} seconds")

        # Detect runtime errors
        if result.returncode != 0:

            report["status"] = "EXECUTION ERROR"
            report["error"] = result.stderr.strip()

            print("STATUS: EXECUTION ERROR")
            print(result.stderr)

            return report

        # ==========================================
        # MACHINE LEARNING EVALUATION
        # ==========================================

        if file_name == "ml_classification_solution.py":

            all_passed = True

            for metric, threshold in ML_THRESHOLDS.items():

                match = re.search(
                    rf"{re.escape(metric)}:\s*([0-9]*\.?[0-9]+)",
                    actual_output
                )

                if match is None:

                    report["status"] = "FAIL - METRIC NOT FOUND"
                    report["error"] = f"{metric} not found"

                    print(f"STATUS: FAIL - {metric} NOT FOUND")

                    return report

                score = float(match.group(1))

                metric_passed = score >= threshold

                report["metrics"][metric] = {
                    "value": score,
                    "minimum_required": threshold,
                    "passed": metric_passed
                }

                print(
                    f"{metric}: {score:.4f} "
                    f"(Minimum: {threshold:.2f})"
                )

                if not metric_passed:
                    all_passed = False

            # Validate confusion matrix
            matrix_match = re.search(
                r"Confusion Matrix:\s*(\[\[.*?\]\])",
                actual_output,
                re.DOTALL
            )

            if matrix_match:

                try:

                    matrix = ast.literal_eval(
                        matrix_match.group(1)
                    )

                    if (
                        not isinstance(matrix, list)
                        or not matrix
                        or not all(
                            isinstance(row, list)
                            and len(row) == len(matrix)
                            for row in matrix
                        )
                    ):
                        raise ValueError(
                            "Confusion matrix must be a non-empty square matrix"
                        )

                    report["confusion_matrix"] = matrix

                    print("Confusion Matrix:")
                    print(matrix)

                except (ValueError, SyntaxError) as error:

                    all_passed = False
                    report["error"] = str(error)

            else:

                all_passed = False
                report["error"] = "Confusion Matrix not found"

            report["status"] = (
                "PASS"
                if all_passed
                else "FAIL - METRIC OR MATRIX CHECK"
            )

            print(f"STATUS: {report['status']}")

        # ==========================================
        # NORMAL PYTHON PROGRAM EVALUATION
        # ==========================================

        else:

            if file_name not in EXPECTED_OUTPUTS:

                report["status"] = "CONFIGURATION ERROR"
                report["error"] = "Expected output is not configured"

                print("STATUS: CONFIGURATION ERROR")
                print(report["error"])

                return report

            expected_output = EXPECTED_OUTPUTS[file_name]

            if actual_output == expected_output:

                report["status"] = "PASS"

                print("STATUS: PASS")
                print(f"Expected: {expected_output}")
                print(f"Actual:   {actual_output}")

            else:

                report["status"] = "FAIL - OUTPUT MISMATCH"

                print("STATUS: FAIL - OUTPUT MISMATCH")
                print(f"Expected: {expected_output}")
                print(f"Actual:   {actual_output}")

    except subprocess.TimeoutExpired:

        report["status"] = "TIMEOUT"
        report["error"] = (
            f"Execution exceeded {EXECUTION_TIMEOUT} seconds"
        )

        print("STATUS: TIMEOUT")

    except Exception as error:

        report["status"] = "ERROR"
        report["error"] = str(error)

        print("STATUS: ERROR")
        print(error)

    return report


# ==================================================
# JSON REPORT GENERATION
# ==================================================

def generate_report(results):

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    passed = sum(
        1 for item in results
        if item["status"] == "PASS"
    )

    report_data = {
        "project": "AI-Generated ML Code Evaluator",
        "generated_at": datetime.now(timezone.utc).isoformat(),

        "summary": {
            "total_files": len(results),
            "passed": passed,
            "failed_or_errors": len(results) - passed
        },

        "results": results
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            report_data,
            file,
            indent=4
        )

    print("\nJSON REPORT GENERATED")
    print(f"Report location: {REPORT_FILE}")


# ==================================================
# MAIN PROGRAM
# ==================================================

if __name__ == "__main__":

    print("\nAI-GENERATED ML CODE EVALUATOR")

    evaluation_results = []

    for sample_file in SAMPLE_FILES:

        result = evaluate_code(sample_file)

        evaluation_results.append(result)

    generate_report(evaluation_results)

    print("\n" + "=" * 45)
    print("EVALUATION COMPLETED")
    print("=" * 45)
