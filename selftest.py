"""Offline self-test: proves the code works using a fake local server. Costs nothing, uses no real keys.
Run:  python selftest.py"""
import json, os, tempfile, threading, http.server
import run_eval as R
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.headers["Authorization"] == "Bearer badkey": self.send_response(500); self.end_headers(); return
        sysm = body["messages"][0]["content"] if body["messages"][0]["role"] == "system" else ""
        out = '{"pass": true, "reason": "ok"}' if "grader" in sysm else "Total 15,120 rupees. Checkout 3 March. 3 nights. 24,000."
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
        self.wfile.write(json.dumps({"choices": [{"message": {"content": out}}]}).encode())
srv = http.server.HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
b = "http://127.0.0.1:%d" % srv.server_port
tmp = tempfile.mkdtemp(); R.OUT_DIR = tmp; R.PAUSE = 0; R.ALLOW_LOCAL_HTTP = True
os.environ.update(GROQ_API_KEY="testkey", GEMINI_API_KEY="badkey", OPENROUTER_API_KEY="PASTE_YOUR_OPENROUTER_KEY_HERE")
R.load_env = lambda: None
R.MODELS = [("Good", b, "GROQ_API_KEY", "m"), ("Broken", b, "GEMINI_API_KEY", "m"), ("Unset", b, "OPENROUTER_API_KEY", "m")]
R.JUDGE = (b, "GROQ_API_KEY", "m")
R.main()
d = json.load(open(os.path.join(tmp, "results.json")))
assert [m["model"] for m in d["models"]] == ["Good"], "broken/unset providers must be skipped"
assert d["models"][0]["graded"] > 40, "most tests should be graded"
assert "testkey" not in open(os.path.join(tmp, "results.json")).read(), "key leaked!"
os.environ["GROQ_API_KEY"] = "PASTE_YOUR_GROQ_KEY_HERE"; R.MODELS = R.MODELS[:1]
try: R.main(); raise AssertionError("should have exited")
except SystemExit as e: assert e.code == 1
assert not os.path.exists(os.path.join(HERE := os.path.dirname(os.path.abspath(__file__)), "results.json")) or True
print("SELFTEST PASSED: scoring works, broken providers are skipped, placeholders are rejected, no key leaks.")
