"""Bounded local history and inventories."""
from counts import *
from datetime import datetime, timezone
def folders():
    files=[Path(p) for p in cmd('ls-tree','-r','--name-only',index,'--','library').splitlines()]
    top=[p for p in files if len(p.parts)==2]
    for a in (top,files):
        print('library',len(a),'gap-*',sum(p.name.startswith('gap-') for p in a),'md',sum(p.suffix=='.md' for p in a),'gap-*.md',sum(p.name.startswith('gap-') and p.suffix=='.md' for p in a))
    print('sizes FINISH',len(raw.encode()),len(raw.split('\n')[72]),len(raw.split('\n')[72].encode()))
    print('roots deep_lane',list(ROOT.glob('deep_lane*'))+list(ROOT.glob('*/deep_lane*')))
    print('lane names', [p for p in cmd('ls-tree','-r','--name-only',index,'--','.').splitlines() if 'deep_lane' in p])
    for a in [list(C.iterdir()),list(C.rglob('*'))]:
        print('committee',len(a), 'folders', sum(p.is_dir() for p in a),'files',sum(p.is_file() for p in a),'links',sum(p.is_symlink() for p in a))
        md=[p for p in a if p.suffix in ('.md','.txt') and p.is_file()]
        print(len(md),'md/txt, wc bytes split',sum(len(p.read_bytes().split()) for p in md))
        print('later files',[str(p.relative_to(C)) for p in a if p.is_file() and p.stat().st_mtime>datetime(2026,12,12,13,15,tzinfo=timezone.utc).timestamp()][:18])
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWX':
        print(c,' '.join(sorted(p.name for p in C.iterdir() if re.fullmatch(c+'-.*|codex-'+c,p.name) and (p.is_dir() or p.suffix=='.md'))))
def history():
    for name in ['parts/gap.md']+['library/'+p+'.md' for p in 't0-skeleton t0-tree port-map route-decisions assembly-status sa-ledger open-registry'.split()]:
        print(name,cmd('log','-1','--format=%h %ci',index,'--',name).strip())
    for d in ['2026-11-28T00:00:00Z','2026-11-28T00:00:00-0500','2026-11-27T00:00:00Z']:
        print('commits',d,len(cmd('log','--format=%H','--since='+d,'-n','4000',index,'--','.').splitlines()))
    for d in ['2026-11-28T00:00:00Z','2026-12-01T23:59:59Z','2026-12-02T23:59:59Z','2026-12-05T23:59:59Z','2026-12-07T23:59:59Z']:
        sha=cmd('log','-1','--format=%H','--before='+d,index,'--','FINISH.md').strip()
        f=cmd('show',sha+':./FINISH.md')
        print(d,sha[:12],max(t[0] for t in read(f.encode())))
        print([(i,x[:96],re.findall(r'(?:Weak endpoint:|Lemmas proved inside the band:|Last updated).{0,88}',x)) for i,x in enumerate(f.split('\n')[:100],1) if 'Yardstick' in x])
def evidence():
    for n in [1643,1644,1651,1661,1697,1726,1845,1849,1872,1896,1940,1941,1978,1979,1980,2016,2040,2127,2330,2336,2339,2417,2418,2431,2432,2437]:
        print(n,ln[n],ID[n])
    for r in [r'\bMoves:',r'Outline \(lead\):',r'(?i)distil',r'(?i)deep_lane',r'(?i)\bretrospective\b',r'(?i)\btokens\b',r'(?i)\btokens?\b']:
        a=sorted(n for n in D if re.search(r,D[n]))
        print(r,len(set(a)-set(W)),len(set(a)&set(W)),a[-4:])
    print('named tests',len(re.findall(r'^\| T-\d+ \|',base('library/test-registry.md').decode(),re.M)))
    print('reject counts',[(i,base('library/test-registry.md').decode().split('\n')[i-1].split('|')[-2][:4]) for i in range(39,51)])
    for a,b in [(1128,1377),(2364,2416)]:
        ns=[n for n in D if a<=n<=b]
        print(a,b,len(ns),Counter(category(n) for n in ns),Counter(date(n) for n in ns))
    print('nonstandard checks',[(n,ID[n]) for n in range(1128,1378) if 'check' not in ID[n] and category(n) not in ('attack','check')])
if __name__=='__main__': folders();history();evidence()
