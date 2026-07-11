There is an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary report to `/app/report.json`.

The report must be one JSON object with exactly these fields:

1. `total_requests`: an integer count of all non-blank lines in the log.
2. `unique_ips`: an integer count of distinct client IP addresses. The IP address is the first whitespace-separated field on each log line.
3. `top_path`: a string containing the most frequently requested path, taken from the quoted HTTP request—for example, `"GET /index.html HTTP/1.1"` has path `/index.html`.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. Its `total_requests` value is correct.
3. Its `unique_ips` value is correct.
4. Its `top_path` value is correct.
