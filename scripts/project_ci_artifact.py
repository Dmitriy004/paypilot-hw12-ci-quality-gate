"""Publish unchanged aggregate JSON and prompt-free trace evidence copies."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path


ALLOWED_ATTRIBUTES = ("tool.", "gen_ai.usage", "gen_ai.request.model", "gen_ai.response.model", "request_id", "session_id")


def project_span(span):
    if not isinstance(span, dict):
        return span
    return {
        **{k: v for k, v in span.items() if k not in ("attributes", "children")},
        "attributes": {k: v for k, v in span.get("attributes", {}).items() if k.startswith(ALLOWED_ATTRIBUTES)},
        "children": [project_span(child) for child in span.get("children", [])],
    }


def project(source: Path, destination: Path):
    reports = list(source.glob("run-*.json"))
    if len(reports) != 1:
        raise ValueError(f"Expected exactly one aggregate report, found {len(reports)}")
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(reports[0], destination / reports[0].name)
    for path in (source / "traces").rglob("*.json"):
        raw = path.read_bytes()
        payload = json.loads(raw)
        if "trace" in payload:
            payload["trace"] = project_span(payload["trace"])
        else:
            payload = project_span(payload)
        payload["evidence_projection"] = {
            "original_sha256": hashlib.sha256(raw).hexdigest(),
            "omitted": "LLM prompt/messages and unrelated span attributes",
        }
        target = destination / path.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path("reports"))
    parser.add_argument("--destination", type=Path, default=Path(".task/public-eval-report"))
    args = parser.parse_args()
    project(args.source, args.destination)
