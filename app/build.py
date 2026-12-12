import csv, json, sys, os
src = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
INT = {"default_reps","hold_sec","reps","sort_order","id","done_count","feeling","session_id","pain_level","chair_stands"}
def load(name):
    rows = []
    for r in csv.DictReader(open(os.path.join(src, name + ".csv"), encoding="utf-8")):
        o = {}
        for k, v in r.items():
            if v == "": o[k] = None
            elif k == "enabled": o[k] = v == "true"
            elif k in INT and v.lstrip("-").isdigit(): o[k] = int(v)
            else: o[k] = v
        rows.append(o)
    return rows
data = {n: load(n) for n in ["patients","exercises","patient_exercises","sessions","session_events","skip_reasons","body_checks"]}
t = open(os.path.join(here, "template.html"), encoding="utf-8").read()
assert "/*DATA*/" in t
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(t.replace("/*DATA*/", json.dumps(data, ensure_ascii=False, separators=(",", ":"))))
print("ok", {k: len(v) for k, v in data.items()})
