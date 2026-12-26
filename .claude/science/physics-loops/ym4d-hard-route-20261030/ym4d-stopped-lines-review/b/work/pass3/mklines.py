import io,re,glob
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/"
out=["# The stopped lines of rows 1924 to 2440 (rows, what it was, where it stopped)",
"","Reasons and verdicts are left out on purpose. File names without a folder are in `record/library/`. `cmteXX-` files may also be in `record/committee-Y/` or `record/ym4d-exercise-1208/`.",""]
for f in sorted(glob.glob(B+"tab*.md")):
    for l in io.open(f,encoding="utf-8").read().split("\n"):
        if not l.startswith("|"): continue
        c=[x.strip() for x in re.split(r"(?<!\\)\|",l)[1:-1]]
        if len(c)<3: continue
        if set(c[0])<=set("-: "): continue
        if c[0]=="Rows": continue
        if c[0].startswith("**") and not c[1]:
            out.append(""); out.append("## "+c[0].strip("*")); out.append(""); out.append("| Rows | What it was | Where it stopped |"); out.append("|---|---|---|"); continue
        out.append("| "+" | ".join(c[:3])+" |")
io.open(B+"pass3/LINES.md","w",encoding="utf-8").write("\n".join(out)+"\n")
print(len(out))
