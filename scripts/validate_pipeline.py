import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = ["run_id", "stage", "status", "duration_seconds", "version"]


def validate_csv(file_path: str) -> tuple[bool, str]:
    path = Path(file_path)
    if not path.exists():
        return False, f"ERROR: File not found -> {file_path}"

    with path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return False, "ERROR: CSV file is empty or missing headers."

        missing_cols = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing_cols:
            return False, f"ERROR: Missing required columns -> {missing_cols}"

        rows = list(reader)
        if not rows:
            return False, "ERROR: CSV contains headers but zero data rows."

        for idx, row in enumerate(rows, start=2):
            for col in REQUIRED_COLUMNS:
                val = (row.get(col) or "").strip()
                if not val:
                    return False, f"ERROR: Row {idx} has missing/empty value in '{col}'."

            raw_duration = row["duration_seconds"].strip()
            try:
                duration = float(raw_duration)
            except ValueError:
                return False, f"ERROR: Row {idx} has non-numeric duration_seconds='{raw_duration}'."

            if duration < 0:
                return False, f"ERROR: Row {idx} has negative duration_seconds={duration}."

    return True, f"PASS: {file_path} validated successfully ({len(rows)} rows)."


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_pipeline.py <path-to-csv>")
        sys.exit(1)

    is_valid, message = validate_csv(sys.argv[1])
    print(message)
    sys.exit(0 if is_valid else 1)
