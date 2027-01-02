from inventory import *
import subprocess, urllib.request, urllib.error, os, time
G='0a7d702ba75db81ba09de7600adeefcd637588c1'
def tree(folder):
 return subprocess.check_output(['git','-C',str(A),'ls-tree','-r',G,'--',folder],env=dict(os.environ,GIT_NO_LAZY_FETCH='1'),text=True).splitlines()
def get(p):
 folder=S.parent/'dl'/p.split('/')[-1]
 if p.startswith('preprints/'):folder=S.parent/'dl'/p.split('/')[1]
 if p.startswith('lean/docs'):folder=S.parent/'dl'/p.split('/')[-1].split('.')[0]
 for line in tree(p):
  left,name=line.split('\t')
  if not name.endswith(('.md','.tex','.yaml','.pdf')):continue
  assert '..' not in name and not name.startswith('/')
  dest=folder/('/'.join(name.split('/')[2:]) if name.startswith(('preprints/','lean/docs/')) else name.split('/')[-1])
  if dest.exists():assert verify(dest.read_bytes(),left.split()[-1]);continue
  dest.parent.mkdir(parents=True,exist_ok=True)
  url='https://raw.githubusercontent.com/openai/math/'+G+'/'+name
  try:
   with urllib.request.urlopen(url,timeout=20) as f:
    buf=f.read(10000000)
    assert f.geturl().startswith('https://') and verify(buf,left.split()[-1])
   with dest.open('xb') as out:out.write(buf)
   print(name,len(buf),left.split()[-1],flush=True)
  except (urllib.error.URLError,TimeoutError) as err:
   print('error',name,str(err.reason) if hasattr(err,'reason') else 'timeout',flush=True)
   break
def verify(b,x):
 return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==x
for p in sys.argv[1:]:get(p)
