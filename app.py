"""Validate and filter the existing YAML student data."""
from pathlib import Path
import argparse
import csv
import yaml

def load_data(file_path):
    with Path(file_path).open(encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict) or not isinstance(data.get("students"), list):
        raise ValueError("Expected a mapping containing a students list")
    for i, student in enumerate(data["students"], start=1):
        if not isinstance(student, dict) or not isinstance(student.get("name"), str) or not student["name"].strip():
            raise ValueError(f"Record {i}: name required")
        gpa = student.get("gpa")
        if isinstance(gpa, bool) or not isinstance(gpa, (int,float)) or not 0 <= gpa <= 4:
            raise ValueError(f"Record {i}: GPA must be numeric and 0–4")
    return data

def filter_students_by_gpa(students, min_gpa):
    if not 0 <= min_gpa <= 4:
        raise ValueError("Minimum GPA must be 0–4")
    return [s for s in students if s["gpa"] >= min_gpa]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("students.yaml"))
    parser.add_argument("--minimum", type=float, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        rows = filter_students_by_gpa(load_data(args.input)["students"], args.minimum)
        for s in rows:
            print(f"{s['name']}: GPA {s['gpa']}")
        if args.output:
            with args.output.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["name", "age", "major", "gpa"], extrasaction="ignore")
                writer.writeheader()
                for r in rows:
                    writer.writerow({k: ("'"+v if isinstance(v,str) and v.lstrip().startswith(("=","+","-","@")) else v) for k,v in r.items()})
        print(f"{len(rows)} matching records")
    except (ValueError, OSError, yaml.YAMLError) as exc:
        parser.exit(2, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
