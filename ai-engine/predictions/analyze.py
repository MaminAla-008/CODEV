
import json
from datetime import datetime, timezone

from models.priority_model import calculate_priority


def analyze_reports(data):
    results = []

    for index, report in data.iterrows():
        analysis = calculate_priority(report)

        results.append({
            "report_id": int(index + 1),
            "damage_type": str(report["damage_type"]),
            "people_affected": int(report["people_affected"]),
            "priority": analysis["priority"],
            "score": analysis["score"],
            "reasons": analysis["reasons"]
        })

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_reports": len(results),
        "reports": results
    }


def save_results(results, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)
