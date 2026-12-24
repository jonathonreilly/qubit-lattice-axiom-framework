import re,io,sys,collections
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
pats={
 'untried':r'\b(untried|not tried|never tried|not been tried|nobody (has )?tried|not attempted|unattempted|not pursued|unexplored|did not try|did not attempt)\b',
 'notrun':r'\b(not run|was not run|did not run|no run|never run|not computed|not evaluated|not checked here)\b',
 'next':r'\b(next step|next steps|what next|next move|next lemma|next row|cheapest next|next test|smallest next|the next (one|estimate|input|target))\b',
 'survive':r'\b(survives|survived|still alive|alive|not killed|not excluded|not refuted|worth (a|another|one)|promising)\b',
}
rows=[l.rstrip("\n").split("\t") for l in io.open(B+"work/pass2/inventory.tsv",encoding="utf-8")]
hdr=rows[0]; print(hdr)
cnt=collections.Counter(); n=0
for r in rows[1:]:
    if len(r)<6 or r[5]=='read' or r[5]=='nofile': continue
    if r[-1]=='dup': continue
    n+=1
    try: s=io.open(B+"record/"+r[2],encoding="utf-8",errors="replace").read()
    except Exception as e: continue
    for k,p in pats.items(): cnt[k]+=len(re.findall(p,s,flags=re.I))
print(n,cnt)
