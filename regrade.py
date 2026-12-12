"""Re-checks the code-graded answers in results.json using the improved checker. No API calls, no keys, free.
Only turns wrong 'fails' into passes; never turns a pass into a fail.   Run:  python regrade.py"""
import json, os, tempfile
import run_eval as R
P = os.path.join(R.HERE, "results.json")
d = json.load(open(P, encoding="utf-8")); tests = {t["id"]: t for t in R.load_tests()}; fixed = 0
for r in d["records"]:
    if r["by"] == "code" and r["passed"] is False:
        ok, why, _ = R.grade(tests[r["id"]], r["answer"])
        if ok: r["passed"], r["reason"] = True, why; fixed += 1
for m in d["models"]:
    g = [r for r in d["records"] if r["model"] == m["model"] and r["passed"] is not None]; cats = {}
    for r in g: c = cats.setdefault(r["cat"], [0, 0]); c[1] += 1; c[0] += r["passed"]
    p = sum(r["passed"] for r in g)
    m.update(passed=p, graded=len(g), score=round(100 * p / max(len(g), 1)), by_cat={k: round(100 * a / b) for k, (a, b) in cats.items()},
             failures=[dict(id=r["id"], cat=r["cat"], prompt=tests[r["id"]]["prompt"], answer=r["answer"], reason=r["reason"]) for r in g if not r["passed"]])
    print(f'{m["model"]}: {p}/{len(g)} ({m["score"]}%)')
d["models"].sort(key=lambda m: -m["score"])
fd, tmp = tempfile.mkstemp(dir=R.HERE); os.write(fd, json.dumps(d, indent=1, ensure_ascii=False).encode("utf-8")); os.close(fd); os.replace(tmp, P)
print(f"Corrected {fixed} answers that were wrongly marked as failures. results.json updated.")
