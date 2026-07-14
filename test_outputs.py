import json

REPORT = "/app/report.json"


def test_report_is_valid_json():
    # SC-1: report.json exists and is valid JSON
    with open(REPORT) as f:
        data = json.load(f)
    assert isinstance(data, dict), f"expected a JSON object, got {type(data).__name__}"


def test_report_has_correct_total_requests():
    # SC-2: total_requests equals the number of log lines
    with open(REPORT) as f:
        data = json.load(f)
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_report_has_correct_unique_ips():
    # SC-3: unique_ips equals the number of distinct client IPs
    with open(REPORT) as f:
        data = json.load(f)
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_report_has_correct_top_path():
    # SC-4: top_path is the most-requested path
    with open(REPORT) as f:
        data = json.load(f)
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']}"
