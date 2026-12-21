import csv
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
JSON_FILE = PROJECT_DIR / "reports" / "evaluation_report.json"
CSV_FILE = PROJECT_DIR / "reports" / "evaluation_report.csv"


def generate_csv():

    if not JSON_FILE.exists():
        print("ERROR: JSON report not found.")
        return

    with open(JSON_FILE, "r", encoding="utf-8") as file:
        report = json.load(file)

    rows = []

    for result in report["results"]:
        metrics = result.get("metrics", {})

        rows.append({
            "File Name": result["file_name"],
            "Status": result["status"],
            "Execution Time (seconds)": result["execution_time_seconds"],
            "Accuracy": metrics.get("Accuracy", {}).get("value", ""),
            "Precision": metrics.get("Precision", {}).get("value", ""),
            "Recall": metrics.get("Recall", {}).get("value", ""),
            "F1 Score": metrics.get("F1 Score", {}).get("value", ""),
            "Confusion Matrix": json.dumps(result.get("confusion_matrix")),
            "Error": result.get("error") or ""
        })

    fieldnames = [
        "File Name", "Status", "Execution Time (seconds)",
        "Accuracy", "Precision", "Recall", "F1 Score",
        "Confusion Matrix", "Error"
    ]

    with open(CSV_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("CSV REPORT GENERATED SUCCESSFULLY")
    print(f"Report location: {CSV_FILE}")


if __name__ == "__main__":
    generate_csv()