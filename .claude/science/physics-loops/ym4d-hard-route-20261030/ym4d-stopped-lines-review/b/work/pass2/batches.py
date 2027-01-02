import io,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
inv=[l.rstrip("\n").split("\t") for l in io.open(B+"work/pass2/inventory.tsv",encoding="utf-8")]
def num(k):
    s=""
    for ch in k:
        if ch.isdigit(): s+=ch
        else: break
    return int(s)
batches=[
("R01",[(2417,2418),(2420,2421),(2424,2424),(2432,2434)],"crux attempts of phases V and W, with their checks"),
("R02",[(2428,2428),(2438,2440)],"one-block step check, slab check, slice estimate and the check of the last crux note"),
("R03",[(2315,2329)],"contact radius, slab logarithm, October anchor, cuts and collars"),
("R04",[(2330,2348)],"pinned clusters, Carbon crux note, flat flow, kernel seeds, sparse Haar grid"),
("R05",[(2289,2311)],"neutral phase and volume, mixed growth, slow levels, twists, wall tail, crossover checks"),
("R06",[(2272,2287)],"signed seams, loop witness, selected fields, wide stiffness, neutral phase, ledgers"),
("R07",[(2246,2268)],"signed extension, wall floor, windows, nexit, checks of committee H and I"),
("R08",[(2230,2245)],"committee G: crossover literature, Ward moment, calibration carry, short step, local weight, exits"),
("R09",[(2212,2229)],"committee E and G: slab kernel, sewing, local specification, exact block, long step, period"),
("R10",[(2190,2210),(2223,2224)],"weak explicit, effective actions, committee D and E notes"),
("R11",[(2156,2175)],"bootstrap, surfaces, forest, twist, inner, sheet, walk45"),
("R12",[(2176,2187)],"walk85 family"),
("R13",[(2128,2155)],"exercise, flat price, node weights, annealed, consumer, panel, vd, thick"),
("R14",[(2104,2126)],"new mechanisms, small-field sheet, seeds, repairs"),
("R15",[(2084,2103),(2076,2083)],"one-window variance, cells, ecut, neutral seed; band and engine"),
("R16",[(2060,2075)],"engine and net screens, uv rate, one vertex, slab, iteration, exit, Form L3, adjoint"),
("R17",[(2043,2059)],"five crux sketches, susceptibility, drift, action A, skeleton check"),
("R18",[(2016,2030)],"Carbon 3 crux note and checks, evaluation, obstruction inventory and its checks"),
("R19",[(2032,2042),(2002,2014)],"cubic step, citation pass, drift; G-BN notes"),
("R20",[(1984,2001)],"disorder in axial directions, EC, BN"),
("R21",[(1967,1977),(1982,1983),(1985,1985),(1987,1987),(1990,1990),(2006,2006)],"directions, marked cuts, conjunction of certificates, M1R"),
("R22",[(1978,1981)],"exercise, ladder and brainstorm of a Gemini model and their check"),
("R23",[(1949,1949),(1951,1951),(1953,1966)],"weak return classes, core, transported Gaussian domination"),
("R24",[(1940,1948),(1950,1950),(1952,1952)],"cubic defect, staple, selection, certificate tool"),
("R25",[(1924,1939)],"middle of the band, wrapping"),
("R26",[(2352,2374)],"campaign check, exercise of 8 December, skeleton, contracts r2 and r3, test registry"),
("R27",[(2375,2416)],"contracts r4 to r8 (last version and its checks), repeated old rows"),
]
used={}
tot=0
for name,rngs,title in batches:
    L=[];c=0
    for r in inv:
        n=num(r[0])
        if any(a<=n<=b for a,b in rngs):
            if r[5]=="read" or r[6]=="dup": 
                L.append((r[0],r[1],r[2],r[3],r[4],r[5] or r[6])); used[r[0]]=name; continue
            L.append((r[0],r[1],r[2],r[3],r[4],r[5])); used[r[0]]=name
            if r[5]=="-": c+=int(r[4])
    tot+=c
    k=sum(1 for x in L if x[5]=="-")
    print("%s %3d notes %7d chars  %s"%(name,k,c,title))
    with io.open(B+"work/pass2/%s.list"%name,"w",encoding="utf-8") as f:
        f.write("# %s: %s\n# row | note | file (under record/) | lines | characters\n"%(name,title))
        for x in L:
            if x[5]=="-": f.write(" | ".join(x[:5])+"\n")
print("total",tot)
miss=[r[0] for r in inv if r[0] not in used and r[5]!="read"]
print("not assigned:",miss)
