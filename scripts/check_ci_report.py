"""Fail CI if its diagnostic artifact lacks a complete aggregate record."""
import json
import math
from pathlib import Path
import sys


def validate(root: Path) -> Path:
    reports = list((root / "reports").glob("run-*.json"))
    if len(reports) != 1:
        raise ValueError(f"expected one fresh aggregate report, found {len(reports)}")
    record = json.loads(reports[0].read_text(encoding="utf-8"))
    for field in ("prompt_version", "set_hash", "profile", "judge_model", "rubric_version"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            raise ValueError(f"missing or empty version field: {field}")
    elapsed = record.get("elapsed")
    if isinstance(elapsed, bool) or not isinstance(elapsed, (int, float)) or not math.isfinite(elapsed) or elapsed < 0:
        raise ValueError("missing or invalid elapsed")
    if not isinstance(record.get("cases"), list) or not record["cases"]:
        raise ValueError("no case records")
    trace_root = (root / "reports/traces").resolve()
    for case in record["cases"]:
        relative = case.get("trace_file")
        if not isinstance(relative, str) or not relative:
            raise ValueError(f"missing trace reference: {case.get('id')}")
        trace = (root / relative).resolve()
        if not trace.is_relative_to(trace_root) or not trace.is_file():
            raise ValueError(f"missing or invalid referenced trace: {case.get('id')}")
    return reports[0]


if __name__ == "__main__":
    try:
        report = validate(Path.cwd())
    except (ValueError, OSError, TypeError, AttributeError) as exc:
        print(f"Artifact contract failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"Aggregate report and all referenced traces verified: {report.name}")
