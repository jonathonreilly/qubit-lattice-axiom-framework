import io,re
P="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/"
f=P+"COVERAGE.md"
L=io.open(f,encoding="utf-8").read().split("\n")
def rows(b):
    out=[]
    for line in io.open(P+b+".list",encoding="utf-8"):
        if line.startswith("#"): continue
        m=re.match(r"\s*(\d{4}[A-Za-z]?)\b",line)
        if m and m.group(1) not in out: out.append(m.group(1))
    return ", ".join(out)
def setline(prefix,new):
    i=[k for k,l in enumerate(L) if l.startswith(prefix)]
    assert len(i)==1,(prefix,i); L[i[0]]=new; return i[0]
i=[k for k,l in enumerate(L) if l.startswith("| R34 |")]; assert len(i)==1
add=["| %s | %s |"%(b,rows(b)) for b in ("R36","R37","R38","R39","R40")]
L[i[0]+1:i[0]+1]=add
setline("| R02 |","| R02 | 2428, 2438, 2439, 2440 | – |")
setline("| R11 |","| R11 | 2156–2175 | – |")
setline("| R12 |","| R12 | 2176–2187 | – |")
setline("| R20 |","| R20 | 1984, 1986, 1988, 1989, 1991–1996, 1998–2001 | of the 761 papers in 1989 only the titles (all of them) and the statements that the note quotes |")
setline("| R25 |","| R25 | 1924–1939 | – |")
setline("| R27 |","| R27 | 2375–2409, 2412–2416 | the contract text in its versions r4 to r7 (rows 2379, 2382, 2385, 2400): only through the last version (2403) and its record of every change |")
setline("| first pass |","| log rows without a note of their own | 1997, 2031, 2037, 2063, 2089, 2099, 2196, 2222, 2341, 2342, 2360, 2363, 2419, 2422, 2426, 2427, 2429, 2430, 2435, 2436 | read twice |")
k=[k for k,l in enumerate(L) if l.startswith("| log rows without a note")][0]
L[k+1:k+1]=["| single notes | 2030, 2425 | 2425 (`cmtew-block-sign.md`): from about L1088 on it is an encoded archive of code and output, not text |"]
io.open(f,"w",encoding="utf-8").write("\n".join(L))
print("\n".join(add))
