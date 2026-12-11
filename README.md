# HTTP Conditional Read Lab

Demonstrate ETag-based revalidation for read-only HTTP clients.

Input: `body`, a UTF-8 representation string, and optional `if_none_match`, a list of already parsed entity-tag strings or `["*"]`. Reports how a GET or HEAD would respond for this existing resource. Weak tags are treated as equivalent for `If-None-Match`; comparing a stale tag returns a full 200 response. This pure simulation has no network server and does not parse raw headers, mutate resources, or model cache lifetime.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
