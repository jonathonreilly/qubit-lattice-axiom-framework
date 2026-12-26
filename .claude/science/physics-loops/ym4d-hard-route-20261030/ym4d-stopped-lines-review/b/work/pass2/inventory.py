import json,io,re,os,glob
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
R=json.load(io.open(B+"work/rows.json",encoding="utf-8"))
READ="""2015 2028 2029 2033 2040 2048 2052 2055 2061 2079 2081 2084 2085 2086 2087 2088 2110 2127 2140 2142 2143 2145 2152 2154 2155 2188 2189 2191 2192 2193 2198 2211
2214 2236 2252 2257 2259 2261 2262 2269 2270 2271 2276 2277 2281 2283 2288 2290 2292 2293 2294 2297 2298 2309 2312 2313 2314 2317 2319
2322 2331 2335 2336 2337 2340 2349 2350 2351 2358 2410 2411 2423 2425 2431 2437""".split()
READ=set(int(x) for x in READ)
idx={}
for root,ds,fs in os.walk(B+"record"):
    for f in fs:
        if f.endswith(".md"): idx.setdefault(f,[]).append(os.path.join(root,f))
rows={}
for k,v in R.items():
    m=re.match(r"\d+",k)
    if not m: continue
    n=int(m.group())
    if 1924<=n<=2440: rows.setdefault(n,[]).append((k,v))
out=[]; seen={}
for n in sorted(rows):
    for k,v in rows[n]:
        c=v.split("|"); name=c[2].strip().strip("`") if len(c)>2 else ""
        base=re.sub(r"`","",name).split()[0] if name else ""
        cand=[]
        # output named in the row
        for m in re.findall(r"(?:Output|output|Final note|note)[^`|]{0,40}`?(library/[A-Za-z0-9_.\-]+\.md)",v): cand.append(m)
        if base: cand.insert(0,"library/"+base+".md")
        path=None
        for x in cand:
            p=B+"record/"+x
            if os.path.exists(p): path=p; break
        if not path and base and base+".md" in idx: path=idx[base+".md"][0]
        out.append((n,k,base,path))
tot=0; un=0; unt=0; none=[]
lines=[]
for n,k,base,path in out:
    if path:
        t=io.open(path,encoding="utf-8",errors="replace").read(); w=len(t); L=t.count("\n")
    else: w=L=0; none.append((k,base))
    rd="read" if n in READ else ("-" if path else "nofile")
    dup=path in seen if path else False
    if path: seen.setdefault(path,k)
    lines.append("\t".join([k,base,os.path.relpath(path,B+"record") if path else "",str(L),str(w),rd,"dup" if dup else ""]))
    if path and not dup:
        tot+=w
        if rd!="read": un+=1; unt+=w
io.open(B+"work/pass2/inventory.tsv","w",encoding="utf-8").write("\n".join(lines)+"\n")
print("rows",len(out),"unique notes",len(seen),"chars all",tot,"| unread notes",un,"chars",unt,"approx tokens",unt//3)
print("no file found:",len(none)); print(none[:80])
