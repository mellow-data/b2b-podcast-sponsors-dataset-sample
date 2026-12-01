"""Minimal Python client for the Apify Standby HTTP & Streamable HTTP MCP endpoint."""

import json
import os
import urllib.request

STANDBY_URL = "https://BAa78tZeq00qbqztu.apify.actor"
TOKEN = os.environ["APIFY_TOKEN"]

def call_mcp_tool(arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "query_b2b_podcast_sponsors",
            "arguments": arguments,
        },
    }
    req = urllib.request.Request(
        f"{STANDBY_URL}/mcp",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    res = call_mcp_tool({'category': 'B2B SaaS', 'onlySponsored': True, 'maxItems': 25})
    print(json.dumps(res, indent=2)[:2000])
