
import subprocess
import sys
import time
import re
import json
import ast

from pathlib import Path
from datetime import datetime, timezone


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

EXPECTED_OUTPUT = "30.0"

ML_THRESHOLDS = {
    "Accuracy": 0.95,
    "Precision": 0.95,
    "Recall": 0.95,
    "F1 Score": 0.95
}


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

    if not file_path.exists():
        report["status"] = "FILE NOT FOUND"
        print("STATUS: FILE NOT FOUND")
        return report

    start_time = time.perf_counter()

    try:
        result = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            timeout=15
        )

        execution_time = time.perf_counter() - start_time

        report["execution_time_seconds"] = round(
            execution_time, 6
        )

        actual_output = result.stdout.strip()

        print(f"Execution time: {execution_time:.6f} seconds")

        if result.returncode != 0:
            report["status"] = "EXECUTION ERROR"
            report["error"] = result.stderr.strip()

            print("STATUS: EXECUTION ERROR")
            print(result.stderr)

            return report

        # ML evaluation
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

                report["metrics"][metric] = {
                    "value": score,
                    "minimum_required": threshold,
                    "passed": score >= threshold
                }

                print(
                    f"{metric}: {score:.4f} "
                    f"(Minimum: {threshold:.2f})"
                )

                if score < threshold:
                    all_passed = False

            matrix_match = re.search(
                r"Confusion Matrix:\s*(\[\[.*?\]\])",
                actual_output,
                re.DOTALL
            )

            if matrix_match:
                report["confusion_matrix"] = ast.literal_eval(
                    matrix_match.group(1)
                )

                print("Confusion Matrix:")
                print(report["confusion_matrix"])

            else:
                all_passed = False
                report["error"] = "Confusion Matrix not found"

            report["status"] = (
                "PASS" if all_passed
                else "FAIL - METRIC OR MATRIX CHECK"
            )

        # Normal Python evaluation
        elif actual_output == EXPECTED_OUTPUT:

            report["status"] = "PASS"

            print("STATUS: PASS")
            print(f"Expected: {EXPECTED_OUTPUT}")
            print(f"Actual:   {actual_output}")

        else:

            report["status"] = "FAIL - OUTPUT MISMATCH"

            print("STATUS: FAIL - OUTPUT MISMATCH")
            print(f"Expected: {EXPECTED_OUTPUT}")
            print(f"Actual:   {actual_output}")

    except subprocess.TimeoutExpired:

        report["status"] = "TIMEOUT"
        report["error"] = "Execution exceeded 15 seconds"

        print("STATUS: TIMEOUT")

    except Exception as error:

        report["status"] = "ERROR"
        report["error"] = str(error)

        print("STATUS: ERROR")
        print(error)

    return report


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
        json.dump(report_data, file, indent=4)

    print("\nJSON REPORT GENERATED")
    print(f"Report location: {REPORT_FILE}")


if __name__ == "__main__":

    print("AI-GENERATED ML CODE EVALUATOR")

    evaluation_results = []

    for sample_file in SAMPLE_FILES:
        result = evaluate_code(sample_file)
        evaluation_results.append(result)

    generate_report(evaluation_results)

    print("\n" + "=" * 45)
    print("EVALUATION COMPLETED")
    print("=" * 45)
