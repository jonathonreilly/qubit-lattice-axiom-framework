from pathlib import Path
import re,sys,tarfile,hashlib,json
out=Path(__file__).resolve().parents[1]
sha='3456e5e75cf8d4cd558955a5c7638fba2d68f464'
tree=json.loads((out/'dl'/('oct-tree-'+sha+'-r')/'tree.json').read_bytes())
files={i['path']:i for i in tree['tree'] if i['type']=='blob' and i['path'].endswith('.lean')}
p=out/'dl'/'october-code-at-3456e5e75c'/'source.tar.gz'
# Use as data only.
rows=sys.argv[1:]
patterns=[re.compile(x) for x in json.loads(rows[0])]
lineset=[[] for _ in patterns]
with tarfile.open(p,'r|gz') as ar:
 for fi in ar:
  q=fi.name.partition('/')[2]
  if q not in files: continue
  assert fi.isfile() and fi.size==files[q]['size'] and fi.size<8_000_000
  b=ar.extractfile(fi).read()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==files[q]['sha']
  content=b.decode('utf8')
  for j,pat in enumerate(patterns):
   if not pat.search(content): continue
   for n,l in enumerate(content.splitlines(),1):
    if pat.search(l): lineset[j].append((q,n,l))
for j,lines in enumerate(lineset):
 name=rows[j+1]
 if not re.fullmatch('[0-9A-Za-z-]+',name):raise ValueError()
 (out/'scratch'/('octscan-'+name+'.tsv')).write_text(''.join('%s\t%d\t%s\n'%m for m in lines))
 print(name,len(lines),'matching in',len({x[0] for x in lines}))
