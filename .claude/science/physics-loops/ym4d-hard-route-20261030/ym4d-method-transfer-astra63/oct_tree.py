from pathlib import Path
from urllib.request import urlopen,Request
import json
out=Path(__file__).resolve().parents[1]
sha='3456e5e75cf8d4cd558955a5c7638fba2d68f464'
base='https://api.github.com/repos/yang-mills-group/OpenAI-YM-20261028/git/trees/'
def get(g,rec=False):
 p=out/'dl'/('oct-tree-'+g+('-r' if rec else ''))
 dst=p/'tree.json'
 if not p.exists():
  p.mkdir()
  url=base+g+('?recursive=1' if rec else '')
  with urlopen(Request(url,headers={'User-Agent':'research-file-index'}),timeout=60) as r:
   if not r.url.startswith('https://'): raise RuntimeError('bad redirect')
   s=r.read(2**26)
  dst.write_bytes(s)
  (p/'source').write_text(url+'\n')
 return json.loads(dst.read_bytes())
tree=get(sha)
print('root',len(tree['tree']))
print([x['path'] for x in tree['tree']][:45])
tree=get(sha,True)
print(len(tree['tree']),'truncated?',tree.get('truncated'))
files=[item['path'] for item in tree['tree'] if item['type']=='blob' and item['path'].endswith('.lean')]
(out/'scratch'/'octfiles.txt').write_text('\n'.join(files)+'\n')
print('Lean',len(files))
print(sorted(set(f.split('/')[1] for f in files if f.startswith('YM/'))))
