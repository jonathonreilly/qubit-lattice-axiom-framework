from pathlib import Path
from hashlib import sha256
import re
root=Path('ym4d-plan-2498')
p=Path('next-plan-2498.md')
s=p.read_text()
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
assert s.startswith('**My prompt in the voice of Tadeusz Bałaban')
assert s.count('\nRESULT:')==1 and s.splitlines()[-1].startswith('RESULT:')
assert s.index('### 4 ·') < s.index('## 5 ·')
assert s.splitlines().count(r'\[')==s.splitlines().count(r'\]') and s.count(r'\(')==s.count(r'\)')
blocks=re.findall(r'^```text\n(.*?)^```$',s,re.M|re.S)
keys=['0','A','B','F','C','S','D','R']
assert len(blocks)==len(keys)+1
for k,v in zip(keys,blocks):
    path=root/(k+'.txt')
    assert path.read_bytes()==v.encode(), k
    assert "WHAT WE WANT" in v and "WHY" in v
    if k in ('A','B','F','S','R'):
        assert [r.split(' ')[0] for r in v.splitlines()[:3]]==["G1'","G2","G3"]
    print(k,'verified verbatim',digest(path))
src=(root/'Arithmetic.lean').read_text()
assert not re.search(r'\b(sorry|native_decide|admit)\b',src)
thms=re.findall('^theorem (\\w+)',src,re.M)
assert thms==re.findall('^#print axioms (\\w+)',src,re.M)
assert (root/'Arithmetic1.log').read_text()==blocks[-1]
assert len(thms)==len(blocks[-1].splitlines())
assert not any('sorryAx' in x for x in blocks[-1].splitlines())
assert all(("'Plan2498."+t+"'") in blocks[-1] for t in thms)
assert (root/'arithmetic-run1.log').read_text().endswith('exit 0\n')
print('Kernel log verified',len(thms),'statements',digest(root/'Arithmetic.lean'))
print('Plan',len(s.splitlines()),'lines',digest(p))
