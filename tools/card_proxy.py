"""Local MCP proxy for a pre-merge card trial.

Forwards every JSON-RPC request to the live Method Library MCP unchanged, except
the result of `read`:
- for <method_id>, its Markdown and sha256 are replaced with a local card file
  (pass "-" as card_path to keep the live card);
- with --markdown-in-structured, the card Markdown is also copied into
  structuredContent.markdown. Claude Code shows the model only structuredContent
  when it is present, so without this the card body never reaches the model.

Usage: python3 card_proxy.py <port> <method_id> <card_path|-> [--markdown-in-structured]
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


def patch_read(request: dict, reply: dict) -> dict:
    params = request.get("params") or {}
    if request.get("method") != "tools/call" or params.get("name") != "read":
        return reply
    result = reply.get("result") or {}
    if result.get("isError"):
        return reply
    structured = result.setdefault("structuredContent", {})
    if CARD_TEXT is not None and (params.get("arguments") or {}).get("method_id") == METHOD_ID:
        result["content"] = [{"type": "text", "text": CARD_TEXT}]
        structured["sha256"] = CARD_SHA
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
        reply = json.dumps(patch_read(request, json.loads(raw_reply))).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(reply)))
        self.end_headers()
        self.wfile.write(reply)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"proxy on 127.0.0.1:{PORT}, {METHOD_ID} -> {CARD_ARG} ({CARD_SHA and CARD_SHA[:12]}), "
          f"markdown_in_structured={MARKDOWN_IN_STRUCTURED}", file=sys.stderr, flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
