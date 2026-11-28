"""Artifact contracts: interruptions and incomplete reports must fail visibly."""
import json
from pathlib import Path
import subprocess
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_ci_report.py"


def check(root):
    return subprocess.run([sys.executable, str(SCRIPT)], cwd=root, capture_output=True, text=True)


def complete(root):
    folder = root / "reports/traces/stamp"
    folder.mkdir(parents=True)
    (folder / "CASE-1.json").write_text("{}")
    report = dict(prompt_version="base.v1", set_hash="123456789abc", profile="clean",
                  judge_model="not-used", rubric_version="rubric.v1", elapsed=0.1,
                  cases=[dict(id="CASE-1", trace_file="reports/traces/stamp/CASE-1.json")])
    (root / "reports/run-stamp.json").write_text(json.dumps(report))
    return report


def test_partial_traces_without_aggregate_fail(tmp_path):
    folder = tmp_path / "reports/traces/stamp"
    folder.mkdir(parents=True)
    (folder / "CASE-1.json").write_text("{}")
    assert check(tmp_path).returncode == 1


def test_complete_report_and_trace_pass(tmp_path):
    complete(tmp_path)
    assert check(tmp_path).returncode == 0


def test_missing_version_field_fails(tmp_path):
    report = complete(tmp_path)
    del report["set_hash"]
    (tmp_path / "reports/run-stamp.json").write_text(json.dumps(report))
    assert check(tmp_path).returncode == 1


def test_missing_referenced_trace_fails(tmp_path):
    complete(tmp_path)
    (tmp_path / "reports/traces/stamp/CASE-1.json").unlink()
    assert check(tmp_path).returncode == 1


def test_trace_outside_reports_cannot_satisfy_contract(tmp_path):
    report = complete(tmp_path)
    (tmp_path / "outside.json").write_text("{}")
    report["cases"][0]["trace_file"] = "outside.json"
    (tmp_path / "reports/run-stamp.json").write_text(json.dumps(report))
    assert check(tmp_path).returncode == 1
