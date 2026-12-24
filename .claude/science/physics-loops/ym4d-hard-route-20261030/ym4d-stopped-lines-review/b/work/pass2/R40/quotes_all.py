import io, re, glob, os
def norm(t):
    t = t.replace("\u2013", "-").replace("\u2014", "-").replace("\u2019","'")
    return re.sub(r"\s+", " ", t).strip()
s = io.open("work/pass2/R40.md", encoding="utf-8").read()
head = s[:s.index("# Candidates")]
files = glob.glob("record/library/*.md") + glob.glob("record/library/prior/*.md") + glob.glob("record/ym4d-exercise-1208/committee-snapshot/**/*.*", recursive=True) + [
 "record/FINISH.md",
 "record/ym4d-method-transfer-astra63/transfer.md",
 "record/ym4d-method-transfer-1214-astra63/transfer.md",
 "record/ym4d-fresh-attack-astra63/build.md",
 "record/ym4d-fresh-attack-b-astra63/build.md",
 "record/ym4d-opus56-free/b/ref4/report.md"]
txt = {}
for f in files:
    if os.path.isfile(f):
        try: txt[f] = norm(io.open(f, encoding="utf-8", errors="replace").read())
        except Exception as e: print("skip", f, e)
bad = 0
for para in head.split("\n\n"):
    for q in re.findall(r'"([^"]{12,})"', para):
        for part in re.split(r"\s*…\s*", norm(q)):
            if len(part) < 12: continue
            if not any(part in t for t in txt.values()):
                bad += 1
                print("MISS", part[:170])
print("missing:", bad)
