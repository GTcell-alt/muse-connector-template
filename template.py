#!/usr/bin/env python3
"""Generic API helper for a custom Muse connector.

Template modeled on the Claude connector helper. Copy this file into a new
connector folder, fill in the PLACEHOLDER values in CONFIG below, and do not
put any real key, token, password or cookie in this file.

Usage:
  python3 template.py list
  python3 template.py call --payload '{"key": "value"}'
"""

import argparse
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

# ---------------------------------------------------------------------------
# CONFIG — fill in every PLACEHOLDER before using this helper.
# ---------------------------------------------------------------------------
CONFIG = {
    # Credential name registered with credentials.request_api_access,
    # e.g. "custom.my-service". Must match the connector folder's id.
    "credential_name": "custom.PLACEHOLDER",
    # Hosts this helper may call, e.g. ["api.example.com"]. Requests to any
    # other host are refused.
    "allowed_hosts": ["PLACEHOLDER — api host, e.g. api.example.com"],
    # Base URL of the provider API, e.g. "https://api.example.com".
    "base_url": "https://PLACEHOLDER — api host, e.g. api.example.com",
    # Path for the harmless read (GET). Pick an endpoint that lists
    # resources and changes nothing, e.g. "/v1/items".
    "list_path": "PLACEHOLDER — e.g. /v1/items",
    # Path for the write call (POST), e.g. "/v1/items".
    "call_path": "PLACEHOLDER — e.g. /v1/items",
    # Extra headers the provider requires on every request, e.g.
    # {"X-Api-Version": "2024-01-01"}. Leave empty when none are needed.
    "extra_headers": {},
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _request(path, data=None, method="GET"):
    url = CONFIG["base_url"].rstrip("/") + path
    request = urllib.request.Request(url, data=data, method=method)
    for name, value in CONFIG["extra_headers"].items():
        request.add_header(name, value)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    add_surrogate_to_request(
        request,
        CONFIG["credential_name"],
        allowed_hosts=CONFIG["allowed_hosts"],
    )
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=60) as response:
        return read_json_response(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="Harmless GET read; changes nothing.")

    call = sub.add_parser("call", help="POST write with a JSON payload.")
    call.add_argument(
        "--payload",
        required=True,
        help='JSON object to send as the request body, e.g. \'{"key": "value"}\'',
    )
    args = parser.parse_args()

    if args.command == "list":
        print(json.dumps(_request(CONFIG["list_path"]), indent=2))
    elif args.command == "call":
        try:
            payload = json.loads(args.payload)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"invalid --payload JSON: {exc}") from exc
        if not isinstance(payload, dict):
            raise SystemExit("--payload must be a JSON object")
        body = json.dumps(payload).encode()
        print(json.dumps(_request(CONFIG["call_path"], data=body, method="POST"), indent=2))


if __name__ == "__main__":
    main()
