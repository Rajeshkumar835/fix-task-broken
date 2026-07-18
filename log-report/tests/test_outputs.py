import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_report_exists_and_valid_json():
    """1. The agent produced a valid JSON report file."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    try:
        with open(REPORT_PATH, 'r') as f:
            data = json.load(f)
        assert isinstance(data, dict), "Root of JSON must be an object/dict"
    except json.JSONDecodeError:
        assert False, "report.json contains invalid JSON syntax"

def test_report_contents():
    """2. The report contains accurate data matching the access log metrics."""
    with open(REPORT_PATH, 'r') as f:
        data = json.load(f)
    
    assert "total_requests" in data, "Missing key: total_requests"
    assert "unique_ips" in data, "Missing key: unique_ips"
    assert "top_path" in data, "Missing key: top_path"
    
    # Asserting correct values from the target access log dataset
    assert data["total_requests"] == 6, f"Expected 6 requests, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"Expected '/index.html', got {data['top_path']}"