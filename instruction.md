There is an Apache-style access log file located at `/app/access.log`.

Please parse this log file and generate a JSON summary report saved to `/app/report.json`. The summary report must contain the total request count, the number of unique client IP addresses, and the most frequently requested path.

Success criteria:
1. The JSON summary report must be created at `/app/report.json`.
2. The report must contain the integer `total_requests` representing the total number of log entries.
3. The report must contain the integer `unique_ips` representing the number of unique client IP addresses.
4. The report must contain the string `top_path` representing the most frequently requested path.

You have 120 seconds to complete this task.
