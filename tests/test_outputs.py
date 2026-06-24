import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

REQUEST_RE = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) '
)


def load_report():
    assert REPORT_PATH.is_file(), "missing /app/report.json"

    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc

    assert isinstance(report, dict), "/app/report.json must contain a JSON object"
    return report


def expected_report():
    total_requests = 0
    unique_ips = set()
    path_counts = Counter()
    first_seen = {}

    for line_number, raw_line in enumerate(
        LOG_PATH.read_text(encoding="utf-8").splitlines()
    ):
        line = raw_line.strip()
        if not line:
            continue

        total_requests += 1
        unique_ips.add(line.split(maxsplit=1)[0])

        match = REQUEST_RE.search(line)
        if match:
            path = match.group(1)
            path_counts[path] += 1
            first_seen.setdefault(path, line_number)

    highest_count = max(path_counts.values())
    tied_paths = [
        path for path, count in path_counts.items()
        if count == highest_count
    ]
    top_path = min(tied_paths, key=lambda path: first_seen[path])

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }


def test_report_schema():
    """Success criterion 1: report.json has exactly the required JSON fields and types."""
    report = load_report()

    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_total_requests():
    """Success criterion 2: total_requests equals the non-empty access-log line count."""
    assert load_report()["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Success criterion 3: unique_ips equals the count of distinct first-field client IPs."""
    assert load_report()["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Success criterion 4: top_path follows the stated frequency and first-occurrence tie rule."""
    assert load_report()["top_path"] == expected_report()["top_path"]
