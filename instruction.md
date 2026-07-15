There's an Apache-style access log at /app/access.log. Parse it and write a summary
report as JSON to /app/report.json.

The report must be a JSON object with exactly these three keys:

1. "total_requests" (integer) — the total number of log lines in /app/access.log.
2. "unique_ips" (integer) — the number of distinct client IP addresses that appear
   in the log (the first field of each line).
3. "top_path" (string) — the request path (e.g. "/index.html") that was requested
   more often than any other path, taken from the request line
   (e.g. "GET /index.html HTTP/1.1").

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. total_requests equals the exact number of log lines in /app/access.log.
3. unique_ips equals the exact number of distinct client IPs in /app/access.log.
4. top_path equals the single most-requested path in /app/access.log.
