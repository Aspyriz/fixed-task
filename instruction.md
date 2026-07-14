You have an Apache-style access log at /app/access.log. Parse it and produce a JSON report at /app/report.json with exactly three keys:

1. "total_requests": the total number of log entries.
2. "unique_ips": the count of client IP addresses. all are distinct IP's.
3. "top_path": the request path that appears most frequently. in the form of string

Success criteria:
1. /app/report.json exists and is valid JSON.
2. "total_requests" equals the number of lines in the access log.
3. "unique_ips" equals the number of distinct source IPs in the log.
4. "top_path" is the path with the highest request count.
