import io,os,sys
B="record/library/"
def go(name,title,items):
    out=[f"# {name}: {title}","# row | file (under record/) | lines to read | characters in that range"]
    tot=0
    for row,f,a,b in items:
        L=io.open(B+f,encoding="utf-8").read().split("\n")
        if b is None: b=len(L)
        c=sum(len(x)+1 for x in L[a-1:b]); tot+=c
        out.append(f"{row} | library/{f} | {a}-{b} | {c}")
    out.append(f"# total characters: {tot}")
    io.open("work/pass2/"+name+".list","w",encoding="utf-8").write("\n".join(out)+"\n")
    print(name,len(items),tot)
R33=[("2002","gap-bndense-astra62.md",1,None),("2003","gap-bndense-astra62-check-opus.md",1,None),("2004","gap-bntyp-fable-check-astra62.md",1,None),
("2006","gap-m1r51-astra62.md",193,241),("2007","gap-crux-after-bn-check-astra62.md",1,55),("2008","gap-gbn-guide-astra62.md",1,None),
("2009","gap-gbn-astra62.md",1,472),("2009","gap-gbn-astra62.md",641,697),("2010","gap-gbn-scan-astra62.md",1,None),("2012","gap-gbn-adv-astra62.md",1,None),
("2013","gap-gbn-astra62-check-opus.md",1,None),("2014","gap-gbn12-astra62.md",1,None),("2034","gap-step1-cub-check-opus.md",1,None),
("2036","gap-citation-pass-opus.md",140,161),("2038","gap-tn-guide-astra62.md",347,401),("2041","gap-suscept-guide-astra62.md",83,99),("2042","gap-drift-guide-astra62.md",253,305),
("2132","gap-flatprice-check-opus.md",1,None),("2134","gap-nodeweights-check-astra62.md",1,None),("2135","gap-annealed-fable-2135.md",139,None),("2136","gap-annealed-check-astra62.md",1,46),
("2138","gap-consumer-fable-2138.md",92,None),("2139","gap-consumer2-astra62.md",108,None),("2146","gap-dilution-check-astra62.md",1,None),("2149","gap-ent-check-opus.md",1,None),("2151","gap-vdsign-astra62.md",1,None)]
go("R33","rest of rows 2002-2042 (GUIDE and BN' line) and 2132-2151 (dilution line)",R33)
R34=[("2106","gap-shen-aniso-astra62.md",77,None),("2107","gap-cells-check-astra62.md",1,29),("2108","gap-seed1-astra62.md",1,None),("2109","gap-sfsheet-check-astra62.md",1,None),
("2111","gap-sfsheet2-astra62.md",1,None),("2112","gap-seed1b-astra62.md",1,None),("2113","gap-typical-lit-luna.md",1,60),("2115","gap-cells-repair-astra62.md",1,None),
("2116","gap-sfsheet-repair-astra62.md",1,None),("2117","gap-sfsheet-repair-check-opus.md",1,None),("2118","gap-walks-push-astra62.md",1,None),("2119","gap-walks-push-check-opus.md",1,None),
("2120","gap-seed1c-astra62.md",1,None),("2121","gap-decim-carbon.md",1,None),("2122","gap-seed1d-astra62.md",1,None),("2126","gap-branch-repair-opus.md",1,149)]
go("R34","rest of rows 2106-2126 (sheet expansion, fixed-coupling seeds, repairs)",R34)
R35=[("2157","gap-surfaces-astra62.md",138,None),("2159","gap-forest-astra62.md",1,None),
("2165","gap-inner-astra62.md",1,179),
("2169","gap-sheet-astra62.md",1,235),("2172","gap-walk45-repair-fable.md",1,224),("2173","gap-walk45-check-astra62.md",1,None),
("2174","gap-walk45-lean-astra62.md",1,None),("2175","gap-walk45-lean-check-opus.md",1,235)]
go("R35","rest of rows 2157-2175 (surface sums, forests, inner law, sheets, walk count 4.5)",R35)
