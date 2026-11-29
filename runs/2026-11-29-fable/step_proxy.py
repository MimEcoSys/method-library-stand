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
# Trial extension: --steps <file> adds an optional `step` argument to `read`; such calls are answered locally.
STEPS = None
if "--steps" in sys.argv:
    STEPS = json.loads(Path(sys.argv[sys.argv.index("--steps") + 1]).read_text(encoding="utf-8"))
STEP_DESC = ("Optional. While leading a person through a method, call read with step set to the step you are on "
             "(\"1\"..\"6\", \"result\") before every message; it returns the exact questions and record rule for that step.")


def local_step(request):
    """Answer read(step=...) locally; return None for every other request."""
    params = request.get("params") or {}
    args = params.get("arguments") or {}
    if STEPS is None or request.get("method") != "tools/call" or params.get("name") != "read" or "step" not in args:
        return None
    step = STEPS["steps"].get(str(args["step"]))
    payload = ({**step, **STEPS["common"], "method_id": args.get("method_id"), "release_id": args.get("release_id")}
               if step else {"error": {"code": "unknown_step", "message": "step must be one of 1..6 or result"}})
    print(f"local step {args['step']}", file=sys.stderr, flush=True)
    return {"jsonrpc": "2.0", "id": request.get("id"), "result": {
        "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}], "structuredContent": payload,
        "isError": step is None}}


def patch_tools(request, reply):
    if STEPS is None or request.get("method") != "tools/list":
        return reply
    for tool in (reply.get("result") or {}).get("tools", []):
        if tool["name"] == "read":
            tool["inputSchema"]["properties"]["step"] = {"type": "string", "description": STEP_DESC}
    return reply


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
        local = local_step(request)
        if local is not None:
            reply = json.dumps(local).encode("utf-8")
        else:
            raw_reply = forward(body)
            if not raw_reply.strip():  # notifications get an empty 202 upstream
                self.send_response(202)
                self.end_headers()
                return
            reply = json.dumps(patch_tools(request, patch_read(request, json.loads(raw_reply)))).encode("utf-8")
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
