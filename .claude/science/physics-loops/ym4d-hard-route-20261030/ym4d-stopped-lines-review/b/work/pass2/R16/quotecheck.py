# scratch: locate every quoted string of R16.md in the source files, print file:line
import re, os, sys
ROOT = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b"
rec = ROOT + "/record"
src = open(ROOT + "/work/pass2/R16.md", encoding="utf-8").read().split("\n")
names = """gap-engine-screen-astra62 gap-e2-read-luna gap-net-screen-astra62 gap-uvrate-astra62 gap-onevertex-astra62
gap-p4-slab-astra62 gap-p4-slab-carbon gap-wholecell-astra62 gap-onecell-astra62 gap-p4-iter-astra62 gap-exit-astra62
gap-forml3-astra62 gap-p4-slab-carbon-check-astra62 gap-adjoint-astra62 gap-exit-check-astra62 cmte-screens-opus
cmtei-formLnoise-astra62 cmtei-noisevertex-opus gap-weak-j-astra62 cmte-carry-opus cmteh-dressedshell-opus
cmtei-checkformL-astra62 cmtej-compact-block gap-crux-sketch-opus gap-crux-sketch-carbon gap-crux-skeleton-combined
gap-p4-1w-carbon gap-p4-band-astra62 cmtel-wallrunning gap-pressure-level-astra62 cmteh-checkmixture-astra62
gap-next-opus gap-next-fable gap-next-neon gap-next-carbon cmtej-loop-transfer cmtei-scalereach-astra62""".split()
files = [rec + "/library/" + n + ".md" for n in names]
files += [rec + "/FINISH.md", rec + "/ym4d-fresh-attack-astra63/build.md", rec + "/ym4d-fresh-attack-astra63/plan.md",
          rec + "/ym4d-method-transfer-astra63/transfer.md"]
def norm(s):
    return re.sub(r"[\s\*]+", "", s)
idx = []
for f in files:
    if not os.path.exists(f):
        print("MISSING", f); continue
    lines = open(f, encoding="utf-8", errors="replace").read().split("\n")
    buf = []; pos = []
    for i, l in enumerate(lines, 1):
        n = norm(l)
        buf.append(n); pos.extend([i] * len(n))
    idx.append((os.path.basename(f), "".join(buf), pos))
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 1
hi = int(sys.argv[2]) if len(sys.argv) > 2 else len(src)
searchwords = 0
for i, l in enumerate(src, 1):
    if i < lo or i > hi: continue
    for m in re.finditer(r'"([^"]{12,})"', l):
        q = m.group(1)
        parts = [p for p in re.split(r"\.\.\.", q) if len(norm(p)) >= 8]
        for p in parts:
            n = norm(p).rstrip(".,;")
            hits = []
            for (b, t, pos) in idx:
                k = t.find(n)
                while k >= 0 and len(hits) < 6:
                    hits.append("%s:%d" % (b, pos[k])); k = t.find(n, k + 1)
            print("R16 L%d | %s | %s" % (i, p.strip()[:70], ", ".join(hits) if hits else "NOT FOUND"))
