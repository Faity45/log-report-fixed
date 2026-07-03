There is an Apache-style access log at `/app/access.log`. Write a JSON summary
report of the traffic to `/app/report.json`.

Each log line has the form:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>
```

## Success criteria

Your task is complete when ALL of the following are true:

1. The file `/app/report.json` exists and contains a single valid JSON object.
2. The object has exactly these three keys:
   - `"total_requests"` — an integer: the number of non-empty lines in `/app/access.log`.
   - `"unique_ips"` — an integer: the number of distinct client IP addresses
     (the first whitespace-separated field of each line).
   - `"top_path"` — a string: the request path that appears most often in the log
     (e.g. `"/index.html"`). If several paths tie, any one of the tied paths is accepted.
3. The values must be computed from `/app/access.log` — the verifier independently
   re-parses the log and compares your values against its own.
