Read `/app/access.log` and write one JSON object to `/app/report.json`. Do not modify `/app/access.log`.

1. `/app/report.json` must be valid JSON containing exactly these keys: `total_requests`, `unique_ips`, and `top_path`. `total_requests` and `unique_ips` must be JSON integers, and `top_path` must be a JSON string.

2. Set `total_requests` to the number of non-empty lines in `/app/access.log`.

3. Set `unique_ips` to the number of distinct client IP strings in the non-empty lines. The client IP is the first whitespace-separated field on each line.

4. Set `top_path` to the path that occurs most often in quoted HTTP requests whose method is one of `GET`, `POST`, `PUT`, `DELETE`, `HEAD`, or `PATCH`. The path is the token immediately after the method inside the quoted request. If multiple paths have the same highest count, choose the tied path whose first qualifying request appears earliest in `/app/access.log`.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
