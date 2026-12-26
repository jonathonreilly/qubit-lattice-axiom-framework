"""Packet inventory and integrity checks. No mathematical verification."""
from pathlib import Path
import re, hashlib
d = Path(__file__).resolve().parent
root = d.parent
p = root/'next-plan-2533.md'
s = p.read_text()
lane = root/'.claude/science/physics-loops/ym4d-hard-route-20261030'
sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
r8 = lane/'library/cmtev-contract-r8.md'
assert sha(r8) in (lane/'GOAL.md').read_text()
print('GOAL pin',sha(r8))
chunks = re.findall(r'^~~~text\n(.*?)^~~~$',s,flags=re.S|re.M)
assert len(chunks)==8
for label,chunk in zip('0JHMCP',chunks):
    assert chunk==(d/(label+'.txt')).read_text()
    assert (label in '0C') or tuple(x.split()[0] for x in chunk.splitlines()[:3])==("G1'",'G2','G3')
    print('body matched',label,len(chunk.encode()))
for k,name in enumerate(('Angles','Free'),1):
    f=d/(name+'.lean')
    assert f.read_bytes()==(d/f'job{k}.source').read_bytes()
    t=f.read_text()
    assert not re.search(r'\b(native_decide|sorry|admit|axiom|unsafe)\b',t)
    names=re.findall(r'^theorem +(\w+)',t,flags=re.M)
    assert names==re.findall(r'^#print axioms +(\w+)',t,flags=re.M)
    log=(d/f'job{k}.log').read_text()
    assert chunks[5+k]==log
    assert len(names)==len(log.splitlines())
    assert all(l.startswith("'"+name+"2533."+n+"' ") for n,l in zip(names, log.splitlines()))
    pre=(d/f'job{k}.pre').read_text()
    assert "Lean 0 Lake 0" in pre and "version 4.36.0" in pre
    assert int(re.search(r'free percentage: (\d+)%',pre)[1])>=40
    print('sources and log matched', name, len(names))
links=re.findall(r'\]\((ym4d-plan-2533/.*?)\)',s)
for link in links:
    assert (root/link).exists(),link
assert s.count(r'\[')==s.count(r'\]') and s.count(r'\(')==s.count(r'\)')
assert s.count(r'\begin{aligned}')==s.count(r'\end{aligned}')
assert s.startswith('> **Expert prompt') and s.splitlines()[-1].startswith('RESULT:')
assert 'ebda75aab` is absent here' not in s and (root/'_astra-thread/research/mass-gap/ym4d-20261215/followup/ten146.md').is_file() and '¤' not in s
print('local links',len(links),'lines',len(s.splitlines()),'word count',len(s.split()))
print('plan SHA-256',sha(p))
for f in sorted((d/'public').iterdir()):
    print('source',f.name,sha(f))
print('PASS')
