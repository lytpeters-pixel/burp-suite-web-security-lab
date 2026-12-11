# Burp Suite Web Application Security Lab

Practice gathering request and response evidence using Burp Proxy and a read-only HTTP fixture bound to IPv4 loopback. Both sample pages serve the same synthetic body. A header difference isolates the configuration under review.

## Setup and reproduce

Use Python 3.9 or newer. The automated checks use the standard library. The manual exercise uses Burp Suite with its built-in browser. [PortSwigger Burp Proxy documentation](https://portswigger.net/burp/documentation/desktop/tools/proxy)

```sh
python3 -m burp_lab --port 8766
python3 -m unittest discover -s tests -v
```

Use a dedicated lab project in Burp. Open the built-in browser with interception off and visit `http://127.0.0.1:8766/baseline` and `http://127.0.0.1:8766/hardened`. Use HTTP history to compare the two GET responses. Record statuses and the relevant headers using the [manual observation template](exercises/evidence-template.md). Remove unrelated history from any export. Stop the fixture with Ctrl+C.

```mermaid
flowchart LR
    A[Burp lab browser] --> B[Proxy HTTP history]
    B --> C[Loopback fixture]
    C --> D[Baseline or hardened response]
```

`burp_lab/` contains the fixture and `tests/` contains programmatic checks. Header presence supports a configuration observation. Effective browser enforcement and proxy placement need separate evidence.

## Provenance

AI-assisted fixture development and automated verification for Peter Olaitan's portfolio. Burp use and personal evidence collection are pending.
