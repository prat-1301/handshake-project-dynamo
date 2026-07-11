import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_is_exactly_correct():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"

    with REPORT_PATH.open() as report_file:
        report = json.load(report_file)

    assert set(report) == set(EXPECTED)
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str
    assert report == EXPECTED


