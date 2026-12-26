# Independent comparison of the literal run bodies in the plan with the files in briefs/ (data only).
import re, sys, pathlib, hashlib
root = pathlib.Path(sys.argv[1])
doc = (root/"library/next-plan-2564-astra63.md").read_text()
for name in ["P","0","S","C","R"]:
    m = re.search(r"^### "+re.escape(name)+r" · [^\n]*\n\n```text\n(.*?)```", doc, re.M|re.S)
    body = m.group(1)
    f = (root/"ym4d-plan-2564/briefs"/(name+".txt")).read_text()
    print(name, len(body), "identical" if body==f else "DIFFERENT")
brief = pathlib.Path(sys.argv[2]).read_text()
z = (root/"ym4d-plan-2564/briefs/0.txt").read_text()
print("BRIEF.txt starts with body 0:", brief.startswith(z.rstrip("\n")))
