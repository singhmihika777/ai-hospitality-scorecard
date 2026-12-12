"""Measures how often the AI judge agrees with YOU.
  python agreement.py make    -> creates labels.csv (only if it does not exist yet)
  python agreement.py score   -> reads your y/n answers and writes agreement.json"""
import csv, json, os, sys, datetime
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, "labels.csv")
mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode == "make":
    if os.path.exists(L): sys.exit("labels.csv already exists. Not overwriting your work.")
    recs = [r for r in json.load(open(os.path.join(H, "results.json"), encoding="utf-8"))["records"] if r["by"] == "judge"]
    with open(L, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["model", "id", "answer", "judge_pass", "YOUR_pass_y_or_n"])
        for r in recs: w.writerow([r["model"], r["id"], r["answer"], "y" if r["passed"] else "n", ""])
    print("Made labels.csv with", len(recs), "rows. Fill the last column with y or n for ~30 rows, then run: python agreement.py score")
elif mode == "score":
    rows = [r for r in csv.DictReader(open(L, encoding="utf-8")) if r["YOUR_pass_y_or_n"].strip().lower() in ("y", "n")]
    if not rows: sys.exit("No y/n answers found in the last column.")
    ag = sum(r["judge_pass"] == r["YOUR_pass_y_or_n"].strip().lower() for r in rows)
    json.dump(dict(labeled=len(rows), agree=ag, rate=round(100 * ag / len(rows)), updated=datetime.date.today().isoformat()), open(os.path.join(H, "agreement.json"), "w"))
    print(f"Judge agreed with you on {ag} of {len(rows)} ({round(100*ag/len(rows))}%).")
else: print(__doc__)
