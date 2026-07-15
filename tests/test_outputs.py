import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Expected values, independently computed from environment/access.log:
# 6 lines total; IPs {192.168.0.1, 192.168.0.2, 10.0.0.5} (3 unique);
# /index.html requested 3x, /about.html 2x, /api/login 1x -> top_path is /index.html.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), f"{REPORT_PATH} does not exist"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the exact number of log lines."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips equals the exact number of distinct client IPs."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path equals the single most-requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH
