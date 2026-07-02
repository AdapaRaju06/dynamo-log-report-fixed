import collections
import json
import re

paths = collections.Counter()
ips = set()
total = 0

log_pattern = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+([^\s?#]+)')

try:
    with open("/app/access.log", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            parts = line.split()
            if parts:
                ips.add(parts[0])
            match = log_pattern.search(line)
            if match:
                paths[match.group(1)] += 1
except FileNotFoundError:
    pass

top_path = paths.most_common(1)[0][0] if paths else ""

report_data = {
    "total_requests": total,
    "unique_ips": len(ips),
    "top_path": top_path,
}

with open("/app/report.json", "w") as out:
    json.dump(report_data, out, indent=4)
