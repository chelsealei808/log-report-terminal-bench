import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_FIELDS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    assert REPORT_PATH.exists(), "missing /app/report.json"
    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc
    assert isinstance(report, dict), "/app/report.json must contain a JSON object"
    return report


def test_report_is_a_valid_json_object_with_the_required_fields():
    """Verifies instruction.md success criterion 1."""
    report = load_report()
    assert set(report) == EXPECTED_FIELDS


def test_total_requests():
    """Verifies instruction.md success criterion 2."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md success criterion 3."""
    report = load_report()
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md success criterion 4."""
    report = load_report()
    assert type(report["top_path"]) is str
    assert report["top_path"] == "/index.html"
