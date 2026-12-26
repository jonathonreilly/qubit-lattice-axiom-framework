import io, re, glob, os
root = "."
def norm(t):
    t = t.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", t).strip()
s = io.open("work/pass2/R40.md", encoding="utf-8").read()
sec = s[s.index("# Table check"):]
files = ["review.md"] + glob.glob("record/library/*.md") + [
 "record/ym4d-method-transfer-astra63/transfer.md",
 "record/ym4d-method-transfer-1214-astra63/transfer.md",
 "record/ym4d-fresh-attack-astra63/build.md",
 "record/committee-Y/opus/report.md","record/committee-Y/carbon/index.md"]
cited = set(re.findall(r"`([a-zA-Z0-9_./-]+\.md)`", sec))
want = [f for f in files if f in ("review.md",) or os.path.basename(f) in {os.path.basename(c) for c in cited} or f.endswith("transfer.md") or f.endswith("build.md")]
txt = {f: norm(io.open(f, encoding="utf-8", errors="replace").read()) for f in want}
for q in re.findall(r'"([^"]{12,})"', sec):
    qn = norm(q)
    hit = [f for f in want if qn in txt[f]]
    print(("OK  " if hit else "MISS"), qn[:110], "|", [os.path.basename(h) for h in hit][:3])
