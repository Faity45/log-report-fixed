import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _expected():
    """Independently re-parse /app/access.log to compute ground truth."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    top_count = paths.most_common(1)[0][1]
    tied_top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), tied_top_paths


def test_criterion_1_report_exists_and_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_criterion_2_has_exactly_the_three_required_keys():
    """Success criterion 2: the object has exactly the keys total_requests (int), unique_ips (int), top_path (string)."""
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly the keys total_requests, unique_ips, top_path; got {sorted(data.keys())}"
    )
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(data["top_path"], str), "top_path must be a string"


def test_criterion_3_values_match_independent_reparse_of_log():
    """Success criterion 3: values are computed from /app/access.log - the verifier re-parses the log and compares (any tied top path accepted)."""
    expected_total, expected_ips, tied_top_paths = _expected()
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == expected_total, (
        f"total_requests should be {expected_total}, got {data['total_requests']}"
    )
    assert data["unique_ips"] == expected_ips, (
        f"unique_ips should be {expected_ips}, got {data['unique_ips']}"
    )
    assert data["top_path"] in tied_top_paths, (
        f"top_path should be one of {sorted(tied_top_paths)}, got {data['top_path']!r}"
    )
