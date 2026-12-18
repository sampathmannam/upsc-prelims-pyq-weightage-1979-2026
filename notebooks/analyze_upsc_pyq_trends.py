#!/usr/bin/env python3
"""Reproduce UPSC Prelims PYQ weightage summary stats from the CC-BY-4.0 CSV."""
import csv
from collections import defaultdict
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "upsc-prelims-subject-weightage-1979-2026.csv"

def main() -> None:
    by_exam = defaultdict(int)
    cse_modern = defaultdict(int)
    cse_modern_total = 0

    with CSV_PATH.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            exam = row["exam"]
            year = int(row["year"])
            subject = row["subject"]
            count = int(row["question_count"])
            by_exam[exam] += count
            if exam == "CSE" and year >= 2020:
                cse_modern[subject] += count
                cse_modern_total += count

    print("Total Verified PYQs by Exam (1979-2026):")
    for exam, count in sorted(by_exam.items(), key=lambda kv: -kv[1]):
        print(f"  {exam:14s} {count:5d}")

    print(f"\nCSE Prelims Modern Era (2020-2026, n={cse_modern_total}):")
    for subj, count in sorted(cse_modern.items(), key=lambda kv: -kv[1]):
        pct = (count / cse_modern_total * 100) if cse_modern_total else 0.0
        print(f"  {subj:18s} {count:4d} ({pct:5.1f}%)")

    print("\nInteractive archive: https://pyqhelix.com/analysis/subject-weightage")
    print("Hindi archive:       https://pyqhelix.com/hi")

if __name__ == "__main__":
    main()
