"""Transcript review page for the noisy YouTube test set.

    python review.py            # http://localhost:7862
    python review.py --pass2    # second pass: three unnamed systems' outputs beside each verified transcript

Shows each clip in ytnoisy/candidates.jsonl with its draft transcript (ytnoisy/drafts.json) and saves every decision
to ytnoisy/verified.json at once, so the review can stop and resume at any time.
"""
import json, os, sys, threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "ytnoisy")
CLIPS = [json.loads(l) for l in open(os.path.join(D, "candidates.jsonl"), encoding="utf8")]
DRAFTS = json.load(open(os.path.join(D, "drafts.json"), encoding="utf8"))
PASS2 = "--pass2" in sys.argv
SAVED = os.path.join(D, "adjudicated.json" if PASS2 else "verified.json")
if PASS2:   # only usable clips; the system order key never leaves the server
    P2 = json.load(open(os.path.join(D, "pass2_items.json"), encoding="utf8"))
    CLIPS = [c for c in CLIPS if c["id"] in {x["id"] for x in P2}]
    P2 = {x["id"]: dict(ref_words=x["ref_words"], hyps=x["hyps"]) for x in P2}
    DRAFTS = {i: json.load(open(os.path.join(D, "verified.json"), encoding="utf8"))[i]["text"] for i in P2}
LOCK = threading.Lock()
STATUSES = {"correct", "fixed", "unusable"}


def verified():
    return json.load(open(SAVED, encoding="utf8")) if os.path.exists(SAVED) else {}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.path = "/pass2.html" if PASS2 else "/review.html"
        if self.path == "/api/items":
            return self.send_json(dict(clips=[dict(id=c["id"], dur=c["dur"], draft=DRAFTS.get(c["id"], ""), **(P2[c["id"]] if PASS2 else {})) for c in CLIPS], verified=verified()))
        if not (self.path in ("/review.html", "/pass2.html") or self.path.startswith("/ytnoisy/clips/")):
            return self.send_error(404)
        return super().do_GET()

    def do_POST(self):
        if self.path != "/api/save":
            return self.send_error(404)
        d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        ids = {c["id"] for c in CLIPS}
        if d.get("id") not in ids or d.get("status") not in STATUSES or not isinstance(d.get("text", ""), str):
            return self.send_json(dict(error="bad request"), 400)
        with LOCK:
            v = verified()
            v[d["id"]] = dict(status=d["status"], text=d.get("text", "").strip(), reason=str(d.get("reason", ""))[:40])
            tmp = SAVED + ".tmp"
            json.dump(v, open(tmp, "w", encoding="utf8"), ensure_ascii=False, indent=1)
            os.replace(tmp, SAVED)          # never leave a half-written file
        self.send_json(dict(ok=True, done=len(v)))

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print("Review page: http://localhost:7862")
    HTTPServer(("127.0.0.1", 7862), Handler).serve_forever()
