from pathlib import Path
import re, json, hashlib, collections
S=Path(__file__).resolve().parent
O=S.parent
root=O.parent.parent
def sha(p):
 d=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(65536),b''):d.update(block)
 return d.hexdigest()
def text(name):return (O/name).read_text()
report=text('transfer.md')
for out in ['reading','transfer','CHECKPOINT']:
 s=text(out+'.md')
 print(out,'words',len(s.split()),'bytes',len(s.encode()),'sha256',sha(O/(out+'.md')))
 assert s.strip().splitlines()[-1].startswith("RESULT:")
 if out!='CHECKPOINT':
  assert 'not an audit' in s.splitlines()[0]
  for a,b in [(r'\(',r'\)'),(r'\[',r'\]')]:
   na,nb=(len(re.findall(r'(?<!\\)'+re.escape(t),s)) for t in (a,b))
   print('delims',a,na,b,nb)
  print('fences',s.count(chr(96)*3))
tags=list(map(int,re.findall(r'\\tag\{([0-9]+)\}',report)))
print('tags',len(tags),max(tags),'missing',sorted(set(range(1,max(tags)+1))-set(tags)),'dupe',[k for k,v in collections.Counter(tags).items() if v>1])
pp=re.findall(r'\bExperiment ([IVXLCDM]+) ·',report)
print("experiments",len(pp),pp[-1])
ns=0
for line in text('scratch/sources.tsv').splitlines():
 h,p=line.split('\t')
 if not p.startswith(('papers/','clone/','grok-testcheck/')) or '..' in p.split('/'):
  print('scope omitted',p);continue
 ns+=1
 if sha(root/p)!=h: print("recheck source",p)
print('reading hashes',ns)
rr=json.loads(text('scratch/ranges.json'))
for line in text('scratch/codes.tsv').splitlines():
 k,p=line.split('\t')
 assert p.startswith("papers/") and '..' not in p.split('/')
 d=root/p
 if not k=='E':
  n=len(d.read_text().splitlines())
  seen=set(i for a,b in rr.get(k,[]) for i in range(a,b+1))
  print('range',k,n,'off',len(set(range(1,n+1))-seen))
 else:
  for item in d.parent.glob("*.tex"):
   key="E."+item.stem
   if item.stem=="main" and "E" in rr:key="E"
   n=len(item.read_text().splitlines())
   seen=set(i for a,b in rr.get(key,[]) for i in range(a,b+1))
   if len(set(range(1,n+1))-seen)>0:print("E missing",item.name,n,len(set(range(1,n+1))-seen))
src=collections.Counter()
for p in (O/'dl').glob('*/*.src'):
 items=p.read_text().splitlines()
 if len(items)!=2 or not re.fullmatch('[a-f0-9]{40}',items[1]):
  print('other format',p.name); continue
 f=p.with_suffix('')
 d=f.read_bytes()
 if hashlib.sha1(b'blob '+str(len(d)).encode()+b'\x00'+d).hexdigest()!=items[1]: print('blob mismatch',p.name)
 src[items[0].split('/blob/')[-1][:40]]+=1
print("extra blobs",dict(src))
good=0;bad=0;nt=0;stopped=0
for p in sorted(S.glob("*.lean")):
 name=p.stem
 if name=='CircleArithmetic':
  assert p.read_bytes()==p.with_name('CircleArithmeticReplay.lean').read_bytes()
  continue
 code=p.read_text();log=p.with_suffix(".log").read_text()
 lines=log.splitlines()
 assert lines[1].split()[0]==sha(p),p
 assert '4.36.0' in lines[2]
 pre=re.findall(r"[\d.]+",lines[0])
 assert float(pre[0])>=40 and all(float(x)<20 for x in pre[1:]),p
 assert not re.search(r'\b(sorry|native_decide|admit)\b',code),p
 decls=re.findall(r"^theorem (\w+)",code,re.M)
 names=re.findall(r"^#print axioms (\w+)",code,re.M)
 if names!=decls: print('declarations',name,decls,names)
 out=[l for l in lines if l.startswith("'R2456.")]
 if name=="BinaryLayer":
  assert not out and len(lines)==3 and "I stopped `scratch/BinaryLayer.lean`" in report
  stopped+=1;continue
 if name=="VacuumBand":
  assert "unexpected token 'partial'" in log and decls[-1]=="partial"
  assert len(out)==len(decls)-1,p
 else:
  assert len(out)==len(decls),p
 for l in out:
  if l not in report: print('axiom transcript missing',name,l)
 if 'error:' in log or 'sorryAx' in log:
  print('failed replay draft',name); bad+=1
 else:
  good+=1;nt+=len(out)
print('good arithmetic logs, declarations, failed drafts',good,nt,bad)
print('discontinued jobs',stopped)
