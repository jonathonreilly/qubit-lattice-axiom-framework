"""Companion checks. Use python3 -B scratch/evidence.py from the report folder."""
from times import *
from datetime import datetime
def table():
    text=R.read_text()
    print('Review',digest(R.read_bytes()),'named memory files',sorted(p.name for p in M.glob('*.md') if p.name in text))
    report=Path('process-review-check-astra63.md').read_bytes()
    a=report[:report.index(b'## B.')]
    print('section A',len(a),digest(a))
    assert digest(a)=='dea6b18db6808f87faaa2988d2b68afb7f78d14926e1d955dd068b845d8d8722'
    assert digest(base('library/cmtev-contract-r8.md')) in base('GOAL.md').decode().splitlines()[23]
    # Second parser: field positions rather than the row regex, retain letter suffixes.
    dates={}
    for t in raw.split('\n'):
        fields=t.split('|')
        if len(fields)<4 or fields[0] or not fields[1].strip()[:1].isdigit(): continue
        code=fields[1].strip()
        if not re.fullmatch(r'[0-9]+[a-zA-Z]*',code): continue
        assert code not in dates
        ds=re.findall(r'\d{4}-\d\d-\d\d','|'.join(fields[3:]))
        dates[code]=ds[0] if ds else ''
    assert {int(k) for k in dates if k.isdecimal()}==D.keys()
    assert all(date(n)==dates[str(n)] for n in W)
    print('supplementary labels',[(k,v) for k,v in dates.items() if not k.isdecimal()])
    print('dated with suffixes',sum('2026-11-28'<=v<='2026-12-12' and int(re.match('[0-9]+',k)[0])>=1643 for k,v in dates.items()))
    print('daily check fraction',[(s,len(ns),sum(category(n)=='check' for n in ns)) for s in ('2026-12-09','other') for ns in [[n for n in W if date(n)>='2026-12-07' and (date(n)=='2026-12-09')==(s!='other')]]])
    checks=[n for n in W if category(n)=='check']
    print('check tags',len(checks),'with RESULT',sum('RESULT' in D[n] for n in checks))
    after={n:body(n).rsplit('RESULT',1)[-1] for n in checks if 'RESULT' in D[n]}
    print('last RESULT literal uppercase',Counter(('HOLD' in s,'FAIL' in s) for s in after.values()))
    print('last RESULT case-insensitive words',Counter((bool(re.search(r'\bHOLDS?\b',s,re.I)),bool(re.search(r'\bFAILS?\b',s,re.I))) for s in after.values()))
    print('no FAILS', [n for n,s in after.items() if 'no FAILS' in s])
    print('coverage',[(a,b,len([n for n in W if a<=n<=b]),len([n for n in rep if a<=n<=b])) for a,b in ((1643,1756),(2196,2452))])
    print('named attack cruxes after Dec 7',[n for n in W if 'crux' in ID[n] and date(n)>='2026-12-08' and category(n)=='attack'])
    tags=dict(zip(W,labels))
    for i,k in enumerate(keys):
        r=text.splitlines()[139+i].split('|')
        z=Counter(tags[n] for n in W if category(n)==k)
        row=[z[c] for c in 'aoflcgn']+[z['?']+z['x']]
        assert sum(row)==int(r[2]) and row==[int(x) for x in r[4:-1]]
    print('matrix matches')
    sets=[[2364,2373],[2367,2372,2379,2382,2385,2400,2403],
          [n+i for n in [2365,2369,2377,2380,2383,2398,2401,2408] for i in [0,1]],[2371],
          [2374,2375,2376,*range(2389,2398),2410],[2386,2387,2388,*range(2404,2408),*range(2411,2417)]]
    assert sorted(sum(sets,[]))==sorted(n for n in D if 2364<=n<=2416)
    print('registry block',[(len(ns),Counter(date(n) for n in ns)) for ns in sets])
    xlines=(C/'X-opus/brief-crux-x.txt').read_text().splitlines()
    x=set(map(int,re.findall(r'\b\d{4}\b',xlines[229])))
    f=set(map(int,re.findall(r'^\| (\d+) \|','\n'.join(text.splitlines()[185:198]),re.M)))
    print('crux overlap',len(f),len(x),sorted(x&f),len(f|x))
    print('prior credit items',len(re.findall(r'^\d+\. ',base('library/prior/outside-credit-2026-12-12.md').decode(),re.M)))
    print('file inventory',len(F),'library top',len(cmd('ls-tree','--name-only',index,'--','library/').splitlines()),'including hidden')
    print('approx git count',len(cmd('log','-4000','--format=%H','--since=2026-11-28T08:23:00-0500',index,'--','.').splitlines()))
    if b'## F.' in report:
        final=report.split(b'## F.')[-1]
        print('owner section inc. title and RESULT',len(final.split()), 'words')
        assert len(final.split()) < 300 and report.rstrip().splitlines()[-1].startswith(b'RESULT:')
def overlap():
    cap={n:60*int(m[1] or m[2]) for n in W if (m:=re.search(r'\b(\d+)-hour ceiling|[,;] (\d+) h\b',body(n)[:400]))}
    print('first 400',Counter(category(n) for n in cap))
    samples={'corrected':rep,'expanded':exp}
    if (tmp/'win.json').exists():
        z=compare()
        for k in ('mins','mins2'):
            samples[k]={n:t[k] for n,t in z.items() if k in t}
    for name,h in samples.items():
        p={n:h[n]/v for n,v in cap.items() if n in h}
        print(name,len(p),median(p.values()),sum(v<.25 for v in p.values()),max(p.values()))
    cl=(C/'committee.log').read_text().splitlines()
    def t(n):
        return datetime.strptime(re.search(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ',cl[n-1])[0],'%Y-%m-%dT%H:%M:%SZ')
    for a,b in [(118,119),(131,133),(239,240),(239,242),(249,251),(283,286)]:
        print('CL',a,b,t(b)-t(a))
    when=cmd('log','-1','--format=%ci',index,'--','library/cmtev-crux-grok-4.7.md').strip()
    from datetime import timezone
    end=datetime.strptime(when,'%Y-%m-%d %H:%M:%S %z').astimezone(timezone.utc).replace(tzinfo=None)
    print('2418 landing after',end-t(239))
    print('five elapsed sums (min)',[sum(rep[n] for n in (2431,2432,2437))+(t(240)-t(239)+dt-t(239)).total_seconds()/60 for dt in (t(240),end)])
if __name__=='__main__':table();overlap()
