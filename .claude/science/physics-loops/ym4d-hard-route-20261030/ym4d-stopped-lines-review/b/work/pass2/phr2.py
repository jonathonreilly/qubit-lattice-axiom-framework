import re,io,sys
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
which=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 170
pats={
 'untried':r'\b(untried|not tried|never tried|not been tried|nobody (has )?tried|not attempted|unattempted|not pursued|unexplored|did not try|did not attempt)\b',
 'notrun':r'\b(not run|was not run|did not run|no run|never run|not computed|not evaluated|not checked here)\b',
 'next':r'\b(next step|next steps|what next|next move|next lemma|next row|cheapest next|next test|smallest next|the next (one|estimate|input|target))\b',
 'survive':r'\b(survives|survived|still alive|alive|not killed|not excluded|not refuted|worth (a|another|one)|promising)\b',
}
p=re.compile(pats[which],re.I)
rows=[l.rstrip("\n").split("\t") for l in io.open(B+"work/pass2/inventory.tsv",encoding="utf-8")]
seen=set()
for r in rows:
    if len(r)<6 or r[5]=='read' or r[5]=='nofile' or r[2] in seen: continue
    seen.add(r[2])
    try: s=io.open(B+"record/"+r[2],encoding="utf-8",errors="replace").read()
    except Exception: continue
    last=-10**9
    for m in p.finditer(s):
        if m.start()-last<w: continue
        last=m.start()
        ln=s.count("\n",0,m.start())+1
        a=max(0,m.start()-w); b=min(len(s),m.end()+w)
        print("[%s %s L%d] %s"%(r[0],r[1],ln," ".join(s[a:b].split())))
