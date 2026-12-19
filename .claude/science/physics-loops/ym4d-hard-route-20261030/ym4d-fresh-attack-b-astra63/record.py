"""Index the supplied snapshot only. Do not follow links or run any of its code."""
from pathlib import Path
from collections import Counter
import re, os, hashlib
root=Path('../../lane')
by_ext=Counter()
by_sub=Counter()
with open('snapshot.tsv','w') as f:
    for p, dirs, files in os.walk(root, followlinks=False):
        dirs.sort()
        for name in sorted(files):
            path=Path(p)/name
            if path.is_symlink():continue
            rel=path.relative_to(root)
            doc=path.read_bytes()
            print(str(rel),len(doc),doc.count(b'\n'),hashlib.sha256(doc).hexdigest(),sep='\t',file=f)
            by_ext[path.suffix]+=1
            by_sub[rel.parts[0]]+=1
print('snapshot file count',sum(by_ext.values()),by_ext.most_common(10),by_sub.most_common(8))
rows={}
for name in ('QUEUE_DONE.md','FINISH.md'):
    if not (root/name).is_file():continue
    for n,line in enumerate((root/name).read_text().splitlines(),1):
        m=re.match(r'^\|\s*(\d+)\s*\|\s*([^|]*)\|',line)
        if m:
            k=int(m[1])
            if k in rows:print('duplicate',k)
            rows[k]=(f'{name}:{n}',m[2].strip(' '+chr(96)),line)
print('log rows',len(rows),min(rows),max(rows),'missing',sorted(set(range(1,2464))-set(rows))[:80])
with open('log.tsv','w') as f:
    for k,(where,title,line) in sorted(rows.items()):
        print(k,where,title,line,sep='\t',file=f)
for a in range(1,2464,100):
    print(a,' '.join(rows[k][1].split(' ')[0][:28] for k in range(a,min(a+100,2464),10) if k in rows))

