# Manual Burp observation

**Status** Pending personal execution

**Scope** Loopback listener and its two fixture routes

| Case | Expected | Observed | Sanitized evidence |
| --- | --- | --- | --- |
| GET /baseline | 200, no X-Content-Type-Options | Pending | Pending |
| GET /hardened | 200 with nosniff and restrictive frame-ancestors | Pending | Pending |
| GET /missing | 404 | Pending | Pending |

Record the date, Burp version, fixture version, relevant headers and the delivery limitation. Exclude personal browser traffic, project session files, cookie values and credentials.
