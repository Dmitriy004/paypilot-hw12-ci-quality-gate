import importlib.util
import json
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("projection", Path(__file__).parents[1] / "scripts/project_ci_artifact.py")

def _module():
    mod = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(mod)
    return mod


def test_projection_retains_tool_evidence_and_removes_nested_prompts(tmp_path):
    source = tmp_path / "reports"
    trace = source / "traces" / "stamp" / "CASE.json"
    trace.parent.mkdir(parents=True)
    raw = {"case_id": "CASE", "tool_calls": [{"name": "check_limits", "result": {"monthly_remaining_eur": 964666}}], "trace": {"request_id": "r1", "span_id": "root1", "attributes": {"gen_ai.prompt": "PRIVATE_SENTINEL"}, "children": [{"name": "llm.call", "attributes": {"gen_ai.prompt": "PRIVATE_SENTINEL", "gen_ai.usage.input_tokens": 9, "gen_ai.request.model": "snapshot"}, "children": []}]}}
    trace.write_text(json.dumps(raw), encoding="utf-8")
    aggregate = source / "run-a.json"
    aggregate.write_bytes(b'{"cases":[{"trace_file":"reports/traces/stamp/CASE.json"}]}\n')
    target = tmp_path / "public"
    _module().project(source, target)
    assert (target / "run-a.json").read_bytes() == aggregate.read_bytes()
    text = (target / "traces/stamp/CASE.json").read_text(encoding="utf-8")
    assert "PRIVATE_SENTINEL" not in text
    obj = json.loads(text)
    assert obj["tool_calls"][0]["result"]["monthly_remaining_eur"] == 964666
    assert obj["trace"]["children"][0]["attributes"]["gen_ai.usage.input_tokens"] == 9
    assert obj["trace"]["request_id"] == "r1"
    assert len(obj["evidence_projection"]["original_sha256"]) == 64
    assert "PRIVATE_SENTINEL" in trace.read_text(encoding="utf-8")
