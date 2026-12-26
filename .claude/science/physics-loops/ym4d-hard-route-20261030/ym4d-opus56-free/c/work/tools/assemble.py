# usage: python3 -I tools/assemble.py    (run from work/) : fills the placeholders, sets the STATUS paragraph, rebuilds ../attack.md
import subprocess,re
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
T={}
for block in rd('build/fill.txt').split("@@@")[1:]:
    k,v=block.split("\n",1); T[k.strip()]=v.strip("\n")
b=rd('brief_section.md'); l=rd('log18.md')
for k in ("REFEREES",): b=b.replace("@@"+k+"@@",T[k])
for k in ("REFEREE8","REFEREE10","REFEREE11","REFEREE12","REFEREE13","REFEREE14","REFEREE15","REFEREE16","REFEREE17","REFEREE19"): l=l.replace("@@"+k+"@@",T[k])
assert "@@" not in b and "@@" not in l
wr('build/brief.md',b); wr('build/log18.md',l)
parts=["anchor3/q%d.md"%i for i in range(10)]+["anchor3/r1.md","anchor3/r2.md","anchor3/r3.md","anchor3/s1.md"]
wr('anchor-gap-v9.md',"".join(rd(p) if rd(p).endswith("\n") else rd(p)+"\n" for p in parts))
s=rd('../attack.md'); i=s.index("STATUS ("); j=s.index("## 0. RESULT IN BRIEF"); s=s[:i]+T["STATUS"]+"\n\n"+s[j:]; wr('../attack.md',s)
print(subprocess.run(["python3","-I","tools/build_attack.py","../attack.md","anchor-gap-v9.md",T["LABEL"]],capture_output=True,text=True))
print(subprocess.run(["python3","-I","tools/finish_attack.py","../attack.md","build/brief.md","build/log18.md"],capture_output=True,text=True))
s=rd('../attack.md'); print("placeholders left:",s.count("@@"))
print("\n".join(x[:110] for x in s.split("\n") if re.match(r"#+ ",x)))
