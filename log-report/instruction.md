# Log Analysis Task

Parse the Apache-style access log located at `/app/access.log` and generate a summary report containing statistical computations extracted from the traffic records.

## Success Criteria
1. Parse every log entry to calculate the total number of lines, the number of distinct unique client IP addresses, and identify the single most frequent request path string.
2. Produce a valid JSON artifact structure saved precisely to `/app/report.json`.

## Target JSON Schema Format
The output document must contain the following keys:
- `total_requests`: (Integer) Total valid traffic requests processed.
- `unique_ips`: (Integer) Count of unique visitor IP records.
- `top_path`: (String) Absolute route path requested most frequently.
-