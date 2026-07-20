# Task Instructions

Analyze the HTTP access log located at `/var/log/access.log` and generate a JSON summary report saved to `/workspace/summary.json`.

### Requirements

1. **Output Location**: Save your result to `/workspace/summary.json`.
2. **JSON Structure**: The JSON file must be a valid JSON object containing exactly three top-level keys:
   - `total_requests`: (Integer) Total number of log entries in `access.log`.
   - `status_codes`: (Object) Key-value pairs mapping HTTP status code strings (e.g., `"200"`, `"404"`, `"500"`) to their respective integer counts.
   - `top_ips`: (List of strings or Object) The top IP addresses sorted by request volume.

### Success Criteria
- `/workspace/summary.json` exists upon task completion.
- The output parses as valid JSON with `total_requests`, `status_codes`, and `top_ips` fields.
- Metrics accurately match the parsed data from `/var/log/access.log`.
