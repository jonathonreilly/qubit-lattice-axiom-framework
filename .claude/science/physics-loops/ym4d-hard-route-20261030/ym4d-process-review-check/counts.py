"""Read-only. Published row proxies, fresh counts and a source-to-cache comparison."""
from record import *
from statistics import median, mean
from collections import Counter,defaultdict
import json
index='1020af32b6c8e5b31e12f684b31c7d5f9d1df55e'
tail='8ea007bfbb70f56a55cde9c6affb7fb4ae8d5926'
def cmd(*a):
    return subprocess.check_output(['git',*a],cwd=L).decode()
raw=cmd('show',index+':./FINISH.md')
I=read(raw.encode())
D={n:t for n,i,k,t in I}
ID={n:k for n,i,k,t in I}
ln={n:i for n,i,k,t in I}
def body(n):
    s=D[n].split('|')
    return ' | '.join([s[3].strip(),s[4].strip() if len(s)>4 else '', '|'.join(s[5:])])
def date(n):
    m=re.search(r'20\d\d-\d\d-\d\d',body(n))
    return m[0] if m else ''
def category(n):
    name=ID[n].lower()
    lead=body(n).lower()
    if 'check' in name or 'cross-provider check' in lead[:200]:return 'check'
    if re.search('-lit|lit-|read|luna|scan|watch|screen|inventory|history',name):return 'read'
    for k in ['guide','lean']:
        if k in name:return k
    if re.search('owner-decisions|committee|synthesis|registry|contract|skeleton|adopt|lead reading',name) or 'lead record' in lead[:80]:return 'governance'
    for k in ['redo','repair']:
        if k in name:return k
    return 'attack'
W=sorted(n for n in D if n>=1643)
stated=W[1:]
days=[n for n in W if date(n)>='2026-11-28']
keys='attack check read governance lean redo repair guide'.split()
models='astra opus fable luna carbon grok neon lead'.split()
tmp=Path('(tmp path))
def compare():
    w=json.loads((tmp/'win.json').read_text())
    print('win.json sha',digest((tmp/'win.json').read_bytes()))
    print('bad cache entries',[r['n'] for r in w if r['kind']!=category(r['n']) or r['text']!=body(r['n']) or r['ln']!=ln[r['n']] or (r['date'] or '')!=date(r['n']) or r['item'].strip(chr(96))!=ID[r['n']]])
    assert sorted(r['n'] for r in w)==W
    return {r['n']:r for r in w}
def stats(v):
    v=sorted(v)
    if not v: return '-'
    return (len(v),median(v),v[(len(v)-1)*9//10],max(v),sum(v),round(mean(v),3),sum(x<60 for x in v),sum(x<90 for x in v))
# Only first-pass labels, no source text. Saved here so the check survives scratch expiry.
labels='folano?aoaoafaaaoaaaflofaofaofafaaoaaaofallflfaloaollffolaflaoofafalafaaaffaaaafafoaalafofafafoaalfaoaafoofafafaaoaaaoaaannaoaoaoolnaoaoaononaoonlaooaafoaaoaafooaaaoaoaonoaaoafononaolnaoaaofanaoalonaaagcafocaoaoaaoaffaffacoafaoaonoaocoaoaoaaocaofaacaoofcaoaafaoloaoaooaaofoacoaaaofaofaafoalfalcfafafofaafafaaoaafoaoaoafaoaofaalooaaalocccaaafalollaafaaflloaoaaoafaaaaafaoaacaanooaaooaaafoaafoaoxaacaafoacnoaaaaoaaaoaaaal?aaaacaaaaaaaaacaaaacancfo?aacllaaaaoaoaalnaaaacaalaaaxaoacaaoffaalofafaafaalfoaaafaofaalofaaxaafxaoaxflalxfaaofaaofaaofaaoaaaafaafxofaaaoaafoooooaaaooaafoooollaaaaalaaaofofooaoaaoaoaaoooaaaaoolfoafoaoalaoaoaaoaoaooaoafaolaoaoaoaooaaafoalaooaaoaooaoaoaoooaaaoaaoaoacfoacfonogn????n???????lfaafnaloa?lagoagnoolaaagoagoagogggaaaaaaaaaagoagoggggaglggggggagxagofgaxgfolfccfaoafcaflfaca?fc?aa'
def output():
    for label,rr in [('decimal',list(D)),('actual',W),('stated',stated),('dated',days)]:
        print(label,len(rr),'length chars and bytes incl LF',sum(len(D[n])+1 for n in rr),sum(len(D[n].encode())+1 for n in rr),Counter(category(n) for n in rr))
    print('extra',re.findall(r'^\| (\d+[A-Za-z]+) \|',raw,re.M))
    print('date menu')
    for dt in sorted(set(map(date,W))):
        a=[n for n in W if date(n)==dt]
        print(dt,len(a),*[sum(category(n)==k for n in a) for k in keys])
    for l,h in [('11-27','12-04'),('11-28','12-04'),('11-28','12-01'),('12-02','12-06'),('12-05','12-06'),('12-07','12-12'),('12-07','12-08'),('12-10','12-12')]:
        a=[n for n in W if l<=date(n)[5:]<=h]
        print(l,h,len(a),*[sum(category(n)==k for n in a) for k in keys])
    for group in [W,stated,days]:
        for regex in ['-',r'[-_]',r'\W+']:
            f=defaultdict(list)
            for n in group:
                f[tuple(re.split(regex,ID[n])[:2])].append(n)
            one=[a for a in f.values() if len(set(date(n) for n in a))==1]
            print('topic',len(group),regex,len(f),median(list(map(len,f.values()))),len(one),sum(map(len,one)),sum(len(a)>=10 for a in f.values()))
            if regex=='-':print(sorted([(len(v),'-'.join(k),min(v),max(v)) for k,v in f.items()],reverse=True)[:8])
    for r in [r'Moves:',r'Outline \(lead\):',r'distil',r't0-tree',r't0-skeleton',r'open-registry',r'port-map',r'route-decisions',r'deep_lane',r'\bretrospective\b',r'\btokens\b',r'\btoken\b']:
        a=sorted(n for n in D if re.search(r,D[n],re.I))
        print(r,len(set(a)-set(W)),len(set(a)&set(W)),a[-5:])
    tags=dict(zip(W,labels))
    for k in keys:
        print('saved labels',k,Counter(tags[n] for n in W if category(n)==k))
    if (tmp/'win.json').exists():
        z=compare()
        assert all(tags[n]=='aoflcgn?x'[models.index(z[n]['exec']) if z[n]['exec']!='unknown' else 8] for n in W)
        for k in keys:
            a=[n for n in W if category(n)==k]
            print(k,'cache matrix',*[sum(z[n]['exec'].replace('unknown','lead')==m for n in a) for m in models])
            print('times excluding 2h variables',stats([z[n]['mins2'] for n in a if 'mins2' in z[n] and n not in [1963,2098]]))
        print("all",stats([r['mins2'] for n,r in z.items() if 'mins2' in r and n not in [1963,2098]]))
if __name__=='__main__':output()
