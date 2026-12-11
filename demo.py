'Demonstrate ETag-based revalidation for read-only HTTP clients.'

from hashlib import sha256
import re


def analyze(data):
    body = data["body"].encode("utf-8")
    method = data.get("method", "GET")
    if method not in {"GET", "HEAD"}:
        raise ValueError("only GET and HEAD are supported")
    etag = f'"{sha256(body).hexdigest()}"'
    tags = data.get("if_none_match", [])
    if not isinstance(tags, list) or ("*" in tags and tags != ["*"]):
        raise ValueError("supply a list of tags or a wildcard on its own")
    if any(tag != "*" and not re.fullmatch(r'(?:W/)?"[^"\x00-\x20\x7f]*"', tag) for tag in tags):
        raise ValueError("invalid entity tag")
    matched = tags == ["*"] or etag in [tag.removeprefix("W/") for tag in tags]
    return {"etag": etag, "status": 304 if matched else 200,
            "body": None if matched or method == "HEAD" else data["body"]}


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
