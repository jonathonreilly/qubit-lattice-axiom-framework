from pathlib import Path
import hashlib,json,re,tarfile,urllib.request,urllib.error
out=Path(__file__).resolve().parents[1]
sha='3456e5e75cf8d4cd558955a5c7638fba2d68f464'
tree=json.loads((out/'dl'/('oct-tree-'+sha+'-r')/'tree.json').read_bytes())
assert tree['sha']==sha and not tree.get('truncated')
files={i['path']:i for i in tree['tree'] if i['type']=='blob' and i['path'].endswith('.lean')}
print('lean files and bytes',len(files),sum(i['size'] for i in files.values()),flush=True)
url='https://codeload.github.com/yang-mills-group/OpenAI-YM-20261028/tar.gz/'+sha
d=out/'dl'/'october-code-at-3456e5e75c'
p=d/'source.tar.gz'
if not d.exists():
 d.mkdir()
 (d/'origin').write_text(url+'\n')
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-file-index'}),timeout=120) as r:
   assert r.url.startswith('https://')
   size=0
   with p.open('xb') as f:
    while b:=r.read(262144):
     size+=len(b)
     if size>150_000_000: raise ValueError('size')
     f.write(b)
 except urllib.error.HTTPError as e:
  print('archive unavailable',e.code)
  raise SystemExit(2)
print('archive bytes',p.stat().st_size,flush=True)
pattern=re.compile(r'\b(?:[Ll]earns|[Bb]uilds|source_sections|localSection|basePrice)\b')
matches=[]
seen=set()
# Read plain Lean text as data only, never extract a path to disk.
with tarfile.open(p,'r|gz') as ar:
 for fi in ar:
  q=fi.name.partition('/')[2]
  if q not in files: continue
  assert q not in seen and fi.isfile() and fi.size==files[q]['size'] and fi.size<8_000_000
  b=ar.extractfile(fi).read()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==files[q]['sha']
  seen.add(q)
  for n,l in enumerate(b.decode('utf-8').splitlines(),1):
   if pattern.search(l):
    matches.append((q,n,l))
print('sha verified',len(seen),'missing',len(set(files)-seen))
assert seen==set(files)
(out/'scratch'/'oct-choices.tsv').write_text(''.join('%s\t%d\t%s\n'%m for m in matches))
print(len(matches),'matching lines in',len(set(q for q,n,l in matches)),'files')
