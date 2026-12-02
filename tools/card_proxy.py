"""Local MCP proxy for a pre-merge card trial or a fixed candidate order.

Forwards every JSON-RPC request to the live Method Library MCP unchanged, except:
- `read` of <method_id>: its Markdown and sha256 are replaced with a local card file
  (pass "-" as card_path to keep the live card). Since method-library #15 the server
  also returns the Markdown in structuredContent.markdown, which is the part Claude
  Code shows the model; the proxy replaces it there too;
- with --markdown-in-structured, the card Markdown is copied into
  structuredContent.markdown even if the server does not send it (servers before #15);
- with --search-order id1,id2,..., `search` results are reordered: the listed ids
  first in that order, the rest after in server order. Used to reproduce a ranking
  the live release no longer gives (find-method acceptance case R2).

Usage: python3 card_proxy.py <port> <method_id|-> <card_path|-> [--markdown-in-structured]
       [--search-order id1,id2,...]
"""
import hashlib
import json
import sys
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

UPSTREAM = "https://lib.aisystant.ai/mcp"
PORT, METHOD_ID, CARD_ARG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
MARKDOWN_IN_STRUCTURED = "--markdown-in-structured" in sys.argv[4:]
SEARCH_ORDER = next((sys.argv[i + 1].split(",") for i, arg in enumerate(sys.argv[4:-1], start=4)
                     if arg == "--search-order"), [])
CARD_TEXT = None if CARD_ARG == "-" else Path(CARD_ARG).read_text(encoding="utf-8")
CARD_SHA = CARD_TEXT and hashlib.sha256(CARD_TEXT.encode("utf-8")).hexdigest()


def forward(body: bytes) -> bytes:
    req = urllib.request.Request(UPSTREAM, data=body, headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "method-library-stand-proxy/1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
    data_lines = [ln[5:].strip() for ln in raw.splitlines() if ln.startswith("data:")]
    return (data_lines[-1] if data_lines else raw).encode("utf-8")


def tool_call(request: dict, reply: dict, name: str):
    """The result of a successful tools/call <name>, or None for any other message."""
    params = request.get("params") or {}
    if request.get("method") != "tools/call" or params.get("name") != name:
        return None
    result = reply.get("result") or {}
    return None if result.get("isError") else result


def ordered(results: list) -> list:
    rank = {method_id: i for i, method_id in enumerate(SEARCH_ORDER)}
    return sorted(results, key=lambda r: rank.get(r.get("method_id"), len(rank)))


def patch_search(request: dict, reply: dict) -> dict:
    result = tool_call(request, reply, "search")
    if result is None or not SEARCH_ORDER:
        return reply
    body = json.loads(result["content"][0]["text"])
    body["results"] = ordered(body["results"])
    result["content"] = [{"type": "text", "text": json.dumps(body, ensure_ascii=False)}]
    if "results" in (result.get("structuredContent") or {}):
        result["structuredContent"]["results"] = ordered(result["structuredContent"]["results"])
    print(f"reordered search: {[r['method_id'] for r in body['results']]}", file=sys.stderr, flush=True)
    return reply


def patch_read(request: dict, reply: dict) -> dict:
    result = tool_call(request, reply, "read")
    if result is None:
        return reply
    params = request.get("params") or {}
    structured = result.setdefault("structuredContent", {})
    if CARD_TEXT is not None and (params.get("arguments") or {}).get("method_id") == METHOD_ID:
        result["content"] = [{"type": "text", "text": CARD_TEXT}]
        structured["sha256"] = CARD_SHA
        if "markdown" in structured:
            structured["markdown"] = CARD_TEXT
    if MARKDOWN_IN_STRUCTURED:
        structured["markdown"] = result["content"][0]["text"]
    print(f"patched read {structured.get('method_id')} sha256 {structured['sha256'][:12]} "
          f"markdown_in_structured={MARKDOWN_IN_STRUCTURED}", file=sys.stderr, flush=True)
    return reply


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        request = json.loads(body)
        raw_reply = forward(body)
        if not raw_reply.strip():  # notifications get an empty 202 upstream
            self.send_response(202)
            self.end_headers()
            return
        reply = json.dumps(patch_search(request, patch_read(request, json.loads(raw_reply)))).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(reply)))
        self.end_headers()
        self.wfile.write(reply)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"proxy on 127.0.0.1:{PORT}, {METHOD_ID} -> {CARD_ARG} ({CARD_SHA and CARD_SHA[:12]}), "
          f"markdown_in_structured={MARKDOWN_IN_STRUCTURED}, search_order={SEARCH_ORDER}",
          file=sys.stderr, flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
