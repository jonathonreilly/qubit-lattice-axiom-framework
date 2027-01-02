import re,sys
path=sys.argv[1]
lines=open(path,encoding='utf-8').read().split('\n')
s7=(1021,1277)
inlog=lambda i: s7[0]<=i<s7[1]
pats={
 'Theorem':r"Theorems?\s+((?:\d+'?|[A-Z]\b|R\b|T\b)(?:\s*\([a-z]\))?)",
 'Prop':r"Propositions?\s+([A-Z]?\.?\d+(?:\.\d+)?'*|[A-Z][A-Z-]+)",
 'Lemma':r"Lemmas?\s+([A-Z]?\.?\d+(?:\.\d+)?)",
 'Cor':r"Corollar(?:y|ies)\s+(\d+(?:\.\d+)?'*)",
 'Step':r"Steps?\s+(\d+(?:\s*\([a-z]+\))?)",
 'Remark':r"Remarks?\s+(\d+)",
 'Section':r"Sections?\s+(\d+(?:\.\d+)?|[AB]\.\d+)",
 'F':r"\(F(\d+)\)",
}
for k,p in pats.items():
    d={}
    for i,l in enumerate(lines,1):
        if inlog(i): continue
        for m in re.finditer(p,l):
            d.setdefault(m.group(1),[]).append(i)
    print('==',k)
    for kk in sorted(d,key=lambda x:(len(x),x)): print('  ',kk,d[kk])
