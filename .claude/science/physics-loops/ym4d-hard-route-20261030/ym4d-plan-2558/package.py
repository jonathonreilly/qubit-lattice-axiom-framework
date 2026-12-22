from pathlib import Path
import re
from hashlib import sha256

work = Path(__file__).resolve().parent
root = work.parent
packet = root / 'next-plan-2558.md'
text = packet.read_text()
assert text.startswith('> **Expert prompt')
assert text.splitlines()[-1].startswith('RESULT:') and text.count('\nRESULT:') == 1
assert text.count(r'\[')==text.count(r'\]')
assert text.count(r'\(')==text.count(r'\)')
assert text.count('~~~')==6
bodies = text.split('## 2. Literal run bodies\n')[1].split('## 3. What to do with returns')[0]
directory = work/'briefs'
directory.mkdir(exist_ok=True)
names = []
for section in bodies.split('\n### ')[1:]:
    heading, body = section.split('\n',1)
    name = heading.split(' · ')[0]
    assert name in ('P','0','I','Ic','J','Jc','R','Rc')
    names.append(name)
    lines = body.strip().splitlines()
    assert all(line.startswith('> ') or line == '>' for line in lines)
    cleaned = '\n'.join(line[2:] for line in lines) + '\n'
    f = directory/(name+'.md')
    f.write_text(cleaned)
    copied = '\n'.join(('> '+line if line else '>') for line in f.read_text().splitlines())
    assert copied == body.strip()
    if name in ['P','I','J','R']:
        assert all(cleaned.count(label)==1 for label in ['G1′','G2','G3'])
    print('Verbatim',name,'words',len(cleaned.split()))
assert names == ['P','0','I','Ic','J','Jc','R','Rc']
for job in ['01','02','03']:
    log = (work/('lean-'+job+'.log')).read_text()
    assertions = '\n'.join(x for x in log.splitlines() if x.startswith("'"))
    assert assertions and '\n'+assertions+'\n~~~' in text
    if job=='01':
        assert 'error:' in log and 'sorryAx' in log
    else:
        assert not re.search(r'(error:|warning:|sorryAx|native_decide)',log)
        name = {'02':'Prepared','03':'Horizon'}[job]
        src = (work/(name+'.lean')).read_text()
        assert not re.search(r'\b(sorry|native_decide|admit|axiom)\b',src)
        decls = re.findall(r'^theorem (\w+)',src,re.M)
        assert decls==re.findall(r'^#print axioms (\w+)',src,re.M)
        assert decls==re.findall("^'"+name+r"\.(\w+)'",log,re.M)
        print(name,len(decls),'declarations with matching receipts')
print('Failed build distinguished from both successful builds')
assert all(('\\tag{'+str(i)+'}') in text for i in range(1,23))
print('Structure and body extraction passed, equations 1–22 present')
sources = root/'.claude/science/physics-loops/ym4d-hard-route-20261030'
library = sources/'library'
for fn in set(re.findall(r'(?<![/\w-])([a-zA-Z0-9][a-zA-Z0-9-]+\.md)\b', text)):
    if fn != packet.name:
        assert (library/fn).is_file() or (sources/fn).is_file() or (root/'_astra-thread/research/mass-gap/ym4d-20261215/followup'/fn).is_file(), fn
print('Bare record filenames located')
print(len(text.splitlines()),'lines',len(text.split()),'words')
print('SHA-256',sha256(packet.read_bytes()).hexdigest(),packet.name)
