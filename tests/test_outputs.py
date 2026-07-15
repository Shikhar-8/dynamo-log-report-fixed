import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """Criterion 1: The JSON summary report must be created at /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_total_requests():
    """Criterion 2: The report must contain the integer total_requests representing the total number of log entries."""
    assert REPORT_PATH.exists(), "report.json does not exist"
    data = json.loads(REPORT_PATH.read_text())
    assert "total_requests" in data, "key 'total_requests' missing in report"
    assert (
        data["total_requests"] == 6
    ), f"Expected total_requests to be 6, got {data['total_requests']}"


def test_unique_ips():
    """Criterion 3: The report must contain the integer unique_ips representing the number of unique client IP addresses."""
    assert REPORT_PATH.exists(), "report.json does not exist"
    data = json.loads(REPORT_PATH.read_text())
    assert "unique_ips" in data, "key 'unique_ips' missing in report"
    assert (
        data["unique_ips"] == 3
    ), f"Expected unique_ips to be 3, got {data['unique_ips']}"


def test_top_path():
    """Criterion 4: The report must contain the string top_path representing the most frequently requested path."""
    assert REPORT_PATH.exists(), "report.json does not exist"
    data = json.loads(REPORT_PATH.read_text())
    assert "top_path" in data, "key 'top_path' missing in report"
    assert (
        data["top_path"] == "/index.html"
    ), f"Expected top_path to be '/index.html', got '{data['top_path']}'"
