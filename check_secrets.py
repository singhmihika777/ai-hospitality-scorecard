"""Run before every upload:  python check_secrets.py   Stops you if a real key is about to leak."""
import os, re, subprocess, sys
PAT = [r"gsk_[A-Za-z0-9]{20,}", r"AIza[0-9A-Za-z_\-]{30,}", r"sk-or-[A-Za-z0-9\-_]{20,}", r"sk-[A-Za-z0-9]{32,}"]
root = os.path.dirname(os.path.abspath(__file__)); bad = []
for d, ds, fs in os.walk(root):
    ds[:] = [x for x in ds if x not in (".git", "__pycache__")]
    for f in fs:
        if f == ".env": continue
        try: txt = open(os.path.join(d, f), encoding="utf-8").read()
        except Exception: continue
        if any(re.search(p, txt) for p in PAT): bad.append(os.path.relpath(os.path.join(d, f), root))
gi = open(os.path.join(root, ".gitignore")).read() if os.path.exists(os.path.join(root, ".gitignore")) else ""
if ".env" not in gi.split(): bad.append(".gitignore does not protect .env")
try:
    if ".env" in subprocess.run(["git", "ls-files"], cwd=root, capture_output=True, text=True).stdout.split():
        bad.append(".env is tracked by git! run: git rm --cached .env")
except Exception: pass
if bad: print("STOP. Problems found:"); [print(" -", b) for b in bad]; sys.exit(1)
print("OK: no keys found in files you would upload.")
