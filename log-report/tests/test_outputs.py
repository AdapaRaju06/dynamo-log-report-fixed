import json
from pathlib import Path

def test_report_metrics_are_accurate():
    """1. The verifier validates that the metrics in report.json accurately match the expected access.log analysis values."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json file was not produced"
    
    with open(report_path, "r") as f:
        data = json.load(f)
        
    assert "total_requests" in data, "Missing key: total_requests"
    assert "unique_ips" in data, "Missing key: unique_ips"
    assert "top_path" in data, "Missing key: top_path"
    
    # Expected metrics compiled against the ground truth access.log dataset
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"Expected top path to be '/index.html', got {data['top_path']}"