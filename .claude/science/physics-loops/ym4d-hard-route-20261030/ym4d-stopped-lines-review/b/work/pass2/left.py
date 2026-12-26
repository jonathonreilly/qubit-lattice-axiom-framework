import re,io
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/"
fp="1997, 2015, 2028-2031, 2033, 2037, 2040, 2048, 2052, 2055, 2061, 2063, 2079, 2081, 2084-2089, 2099, 2110, 2127, 2140, 2142, 2143, 2145, 2152, 2154, 2155, 2188, 2189, 2191-2193, 2196, 2198, 2211, 2214, 2222, 2236, 2252, 2257, 2259, 2261, 2262, 2269-2271, 2276, 2277, 2281, 2283, 2288, 2290, 2292-2294, 2297, 2298, 2309, 2312-2314, 2317, 2319, 2322, 2331, 2335-2337, 2340-2342, 2349-2351, 2358, 2360, 2363, 2410, 2411, 2419, 2422, 2423, 2425-2427, 2429-2431, 2435-2437"
S=set()
for t in fp.split(","):
    t=t.strip()
    if "-" in t:
        a,b=t.split("-"); S|=set(range(int(a),int(b)+1))
    else: S.add(int(t))
cov=set()
for b in ("R36","R37","R38","R39","R40"):
    for line in io.open(B+b+".list",encoding="utf-8"):
        for m in re.findall(r"\b(19[2-9]\d|2[0-4]\d\d)\b",line.split("\t")[0] if "\t" in line else line[:60]): cov.add(int(m))
print(len(S),"first-pass rows;",len(S&cov),"in R36-R40; left:",sorted(S-cov))
inv={}
for line in io.open(B+"inventory.tsv",encoding="utf-8"):
    p=line.rstrip("\n").split("\t"); inv.setdefault(p[0],[]).append(p[1:5])
for r in sorted(S-cov): print(r,inv.get(str(r)))
