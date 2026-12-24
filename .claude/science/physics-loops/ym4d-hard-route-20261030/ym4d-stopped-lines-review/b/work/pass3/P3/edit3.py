p="work/pass3/P3/report.md"
s=open(p,encoding="utf-8").read()
a="I listed the names in `work/`, `work/pass2/` and `work/pass3/` and ran"
assert s.count(a)==1
s=s.replace(a,"I listed the file names in `work/`, `work/pass2/`, `work/pass3/`, `work/agentF/` and `work/agentG/` and ran")
open(p,"w",encoding="utf-8").write(s)
