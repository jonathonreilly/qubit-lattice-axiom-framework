from pathlib import Path
import hashlib,json,tarfile
out=Path(__file__).resolve().parents[1]
sha='3456e5e75cf8d4cd558955a5c7638fba2d68f464'
tree=json.loads((out/'dl'/('oct-tree-'+sha+'-r')/'tree.json').read_bytes())
files={i['path']:i for i in tree['tree'] if i['type']=='blob' and i['path'].endswith('.lean')}
p=out/'dl'/'october-code-at-3456e5e75c'/'source.tar.gz'
seen=set()
# Static line index to query against the downloaded archive.
with tarfile.open(p,'r|gz') as ar, (out/'scratch'/'octlines.tsv').open('xb') as dst:
 for fi in ar:
  q=fi.name.partition('/')[2]
  if q not in files: continue
  assert q not in seen and fi.isfile() and fi.size==files[q]['size'] and fi.size<8_000_000
  b=ar.extractfile(fi).read()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==files[q]['sha']
  seen.add(q)
  dst.writelines(q.encode()+b'\t'+str(i).encode()+b'\t'+l+b'\n' for i,l in enumerate(b.splitlines(),1))
assert seen==set(files)
print('Checked and indexed',len(seen))
