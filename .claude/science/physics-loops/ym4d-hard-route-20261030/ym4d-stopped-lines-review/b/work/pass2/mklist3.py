import io
B="record/library/"
def go(name,title,items):
    out=[f"# {name}: {title}","# row | file (under record/) | lines to read | characters in that range"]
    tot=0
    for row,f in items:
        L=io.open(B+f,encoding="utf-8").read().split("\n"); b=len(L)
        c=sum(len(x)+1 for x in L); tot+=c
        out.append(f"{row} | library/{f} | 1-{b} | {c}")
    out.append(f"# total characters: {tot}")
    io.open("work/pass2/"+name+".list","w",encoding="utf-8").write("\n".join(out)+"\n")
    print(name,len(items),tot)
inv=[l.rstrip("\n").split("\t") for l in io.open("work/pass2/inventory.tsv",encoding="utf-8")]
by={}
for x in inv:
    if len(x)>4 and x[3].isdigit() and int(x[3])>0: by.setdefault(x[0],[]).append(x[2].split("/")[-1])
def rows(rs): return [(str(r),f) for r in rs for f in by.get(str(r),[])]
go("R36","neutral seed, flux, wall running, infrared stress (rows 2257 to 2322)",rows([2257,2259,2261,2262,2271,2277,2281,2288,2293,2294,2297,2309,2312,2317,2322]))
go("R37","ranked cruxes, periodic flux, October anchor, signed stiffness, boundary influence (rows 2236 to 2335)",rows([2236,2252,2269,2270,2276,2283,2290,2292,2298,2313,2314,2319,2331,2335,2336]))
go("R38","skeleton, crux notes, drift and pressure level, next-step panels (rows 2015 to 2127)",rows([2015,2028,2029,2033,2048,2052,2055,2061,2079,2081,2084,2085,2086,2087,2088,2110,2127]))
go("R39","G-BN carbon, inequality search, panels, coherence, weak endpoint, slab and two-box committee notes (rows 2040 to 2214)",rows([2040,2140,2142,2143,2145,2152,2154,2155,2188,2189,2191,2192,2193,2198,2211,2214]))
go("R40","cut hulls, owner decisions, registries, last cruxes (rows 2337 to 2437)",rows([2337,2340,2349,2350,2351,2358,2410,2411,2423,2431,2437]))
