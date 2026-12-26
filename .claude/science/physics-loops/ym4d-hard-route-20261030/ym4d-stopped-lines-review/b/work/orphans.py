# forward citations: for each row R in 1924..2440, which later rows' own notes or log texts cite R?
import json,re,os,collections
R=json.load(open('work/rows.json')); rl=json.load(open('work/result_lines.json'))
def rowsitems():
    if isinstance(R,dict):
        for k,v in R.items():
            m=re.match(r'\d+',str(k))
            if m: yield int(m.group()), (v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
    else:
        for e in R:
            m=re.match(r'\d+',str(e.get('n') or e.get('row')))
            if m: yield int(m.group()), json.dumps(e,ensure_ascii=False)
num=re.compile(r'(?<![\d.,/^\-])(19[2-9]\d|2[0-5]\d\d)(?![\d/,.]\d|\d)')
rowctx=re.compile(r'\b[Rr]ows?\b[^.;|]{0,160}')
cites=collections.defaultdict(set)   # R -> set of citing rows
def scan(text,src):
    for m in rowctx.finditer(text):
        for x in num.findall(m.group()):
            x=int(x)
            if 1924<=x<=2440 and src>x: cites[x].add(src)
for n,t in rowsitems():
    if n>=1924: scan(t,n)
# notes
own={}
for k,(o,r,u,n) in rl.items():
    kk=int(re.match(r'\d+',k).group())
    if o: own.setdefault(o,kk)
for o,kk in own.items():
    p='record/library/'+o
    if os.path.exists(p): scan(open(p,errors='replace').read(),kk)
out=[]
for r in range(1924,2441):
    late=sorted(c for c in cites[r] if c>r+12)
    out.append((r,len(cites[r]),late))
json.dump({r:late for r,_,late in out},open('work/cites.json','w'))
orph=[r for r,n,late in out if len(late)==0]
few=[(r,late) for r,n,late in out if 0<len(late)<=2]
print('never cited more than 12 rows later:',len(orph)); print(orph)
print('cited by 1-2 later rows:',len(few)); print(few)
