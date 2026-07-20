# Create an access-log report

The Apache-style access log is at `/app/access.log`. Analyze its non-empty records
and write `/app/report.json`.

Your report must meet all of these success criteria:

1. `/app/report.json` exists and is a valid JSON object with exactly these fields:
   `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is the JSON integer `6`, the number of non-empty log records.
3. `unique_ips` is the JSON integer `3`, the number of distinct client IP addresses.
4. `top_path` is the JSON string `"/index.html"`, the request path appearing most often.
