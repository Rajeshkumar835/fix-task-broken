There is an Apache-style access log located at `/app/access.log`. Write a script to parse this log, extract specific traffic metrics, and save the summary.

### Success Criteria
1. Parse `/app/access.log` completely.
2. Generate a JSON report file exactly at `/app/report.json`.
3. The JSON object must contain exactly the following keys with their calculated values:
   * `total_requests`: The total number of HTTP request lines.
   * `unique_ips`: The total count of unique client IP addresses.
   * `top_path`: The single most frequently requested URL path.