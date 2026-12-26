# scan all md/txt files of the record for upper bounds "beta <= X" with X in (0.8166, 2.0], decimals or fractions
import re,os,sys
root='record'
num=r'(?:\d+\.\d+|\d+\s*/\s*\d+|\\t?d?frac\s*\{\s*\d+\s*\}\s*\{\s*\d+\s*\}|\\frac\d\d|\d+/10\^\d+)'
pat=re.compile(r'(?:\\beta|beta|β|\bb\b|\|b\||\\beta_p|b_\*|beta_0|beta_W|\\beta_W|\\beta_0)[^A-Za-z0-9]{0,14}(?:<=|≤|\\le(?:q|qslant)?|<|at most|up to|through|to)\s*\$?\s*('+num+')',re.I)
def val(s):
    s=s.replace(' ','')
    m=re.match(r'^(\d+\.\d+)$',s)
    if m: return float(s)
    m=re.match(r'^(\d+)/10\^(\d+)$',s)
    if m: return int(m[1])/10**int(m[2])
    m=re.match(r'^(\d+)/(\d+)$',s)
    if m: return int(m[1])/int(m[2]) if int(m[2]) else None
    m=re.match(r'^\\t?d?frac\{(\d+)\}\{(\d+)\}$',s)
    if m: return int(m[1])/int(m[2]) if int(m[2]) else None
    m=re.match(r'^\\frac(\d)(\d)$',s)
    if m: return int(m[1])/int(m[2]) if int(m[2]) else None
    return None
skip=('ym4d-method-transfer-astra63',)
hits=[]
for dp,dn,fn in os.walk(root):
    if any(s in dp for s in skip): continue
    for f in fn:
        if not f.endswith(('.md','.txt')): continue
        p=os.path.join(dp,f)
        if f=='FINISH.md': continue
        try: t=open(p,encoding='utf-8',errors='replace').read()
        except Exception as e: continue
        for ln,line in enumerate(t.split('\n'),1):
            for m in pat.finditer(line):
                v=val(m.group(1))
                if v is not None and 0.8166<v<=2.0:
                    hits.append((v,p,ln,line[max(0,m.start()-110):m.end()+130].replace('\n',' ')))
hits.sort()
out=open('work/attack2/h1/betascan.out','w')
for h in hits: out.write('%.6f\t%s:%d\t%s\n'%h)
print(len(hits))
