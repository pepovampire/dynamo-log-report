import json
import os
import pytest

# Success Criterion 1: Verifies summary.json exists at root directory
def test_summary_file_exists():
    """Verifies instruction.md criterion: 'Output summary metrics to /workspace/summary.json'"""
    assert os.path.exists("summary.json"), "summary.json file does not exist in workspace root."

# Success Criterion 2: Verifies summary.json is valid JSON with required keys
def test_summary_json_schema():
    """Verifies instruction.md criterion: 'summary.json must contain total_requests, status_codes, and top_ips keys'"""
    assert os.path.exists("summary.json"), "summary.json missing."
    with open("summary.json", "r") as f:
        data = json.load(f)

    required_keys = ["total_requests", "status_codes", "top_ips"]
    for key in required_keys:
        assert key in data, f"Missing required key: {key}"

# Success Criterion 3: Verifies exact total request count and status code math
def test_summary_values_accuracy():
    """Verifies instruction.md criterion: 'Accurately report total requests and status code counts from access.log'"""
    assert os.path.exists("summary.json"), "summary.json missing."
    with open("summary.json", "r") as f:
        data = json.load(f)

    # Values based on actual parsing of standard test access.log
    assert data["total_requests"] == 100, f"Expected 100 total requests, got {data['total_requests']}"
    assert isinstance(data["status_codes"], dict), "status_codes must be an object/dict"
    assert data["status_codes"].get("200") == 75, f"Expected 75 HTTP 200 responses, got {data['status_codes'].get('200')}"
    assert data["status_codes"].get("404") == 15, f"Expected 15 HTTP 404 responses, got {data['status_codes'].get('404')}"
    assert data["status_codes"].get("500") == 10, f"Expected 10 HTTP 500 responses, got {data['status_codes'].get('500')}"
