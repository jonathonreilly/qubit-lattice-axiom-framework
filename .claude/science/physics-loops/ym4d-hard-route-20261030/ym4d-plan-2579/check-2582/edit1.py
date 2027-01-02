p='check.md'; s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
sub("Maxwell has \\(\\Theta=0\\), so (4), (7), (22) and (30) all return zero while \\(S_j>0\\). For a photon next to a massive sector, (1) is not available, because",
    "Maxwell has \\(\\Theta=0\\), so (1) and (4) are not available, and (7), (22) and (30) return zero while \\(S_j>0\\). For a photon next to a massive sector (1) is not available either, because")
sub("Exponents of (1), (11), (14), (15), (29): `residual_orders`,","Exponents of (1), (3), (11), (14), (15), (29): `residual_orders`,")
sub("Rows 2515, 2517 and 2575 read the clause the same way.","Rows 2515 and 2517 read the clause this way, and rows 2575 and 2578 applied it to continuum results in the same way.")
sub("PLAN:190 asks for one changed, falsifiable obligation, a surviving estimate, and the link that the repair would restore. I tried four candidates, and none qualifies:",
    "Rule 13(g) makes a K4 whose last failure was a K3 formally eligible for one repair by a different model. PLAN:190 asks for more: one changed, falsifiable obligation, a surviving estimate, and the link that the repair would restore. I tried four candidates, and none qualifies:")
sub("**No repair is eligible.** The K3 items above are recorded for rule 13(g), but no repair is designated.",
    "**No repair is eligible under PLAN:190, and none is designated.** The K3 items above are on record for rule 13(g).")
open(p,'w',encoding='utf-8').write(s)
