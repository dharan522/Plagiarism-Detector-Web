from datetime import datetime
from pathlib import Path
from typing import Dict, Any


def build_report(result: Dict[str, Any]) -> str:
    lines = [
        "PLAGIARISM DETECTION REPORT",
        "=" * 44,
        f"Generated At              : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Final Plagiarism Score    : {result['final_score']}%",
        f"Risk Level                : {result['risk']}",
        f"Exact Sentence Score      : {result['exact_score']}%",
        f"Shingling Similarity      : {result['shingle_score']}%",
        f"Original Word Count       : {result['original_word_count']}",
        f"Submitted Word Count      : {result['submitted_word_count']}",
        f"Matched Word Count        : {result['matched_word_count']}",
        "",
        "MATCHED CONTENT",
        "-" * 44,
    ]
    if result["matches"]:
        for idx, item in enumerate(result["matches"], 1):
            lines.append(f"{idx}. [{item['algorithm']}] {item['text']}")
    else:
        lines.append("No exact copied sentence found.")
    return "\n".join(lines)


def save_report(result: Dict[str, Any], output_dir: str = "outputs") -> str:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    path = Path(output_dir) / f"plagiarism_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    path.write_text(build_report(result), encoding="utf-8")
    return str(path)
