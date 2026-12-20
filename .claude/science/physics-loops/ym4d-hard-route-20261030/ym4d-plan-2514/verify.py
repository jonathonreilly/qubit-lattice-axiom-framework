"""Text, source locations, and kernel transcript bookkeeping. No physical estimates."""
from pathlib import Path
import re
from hashlib import sha256
root = Path(__file__).resolve().parent
base = root.parent
lane = base / '.claude/science/physics-loops/ym4d-hard-route-20261030'
nov = base / '_releases/OpenAI-YM-20261104/lean'
build = lane / 'ym4d-fresh-attack-astra63/build.md'
output = base / 'next-plan-2514.md'
text = output.read_text()
assert text.rstrip().splitlines()[-1].startswith('RESULT:')
assert len(re.findall(r'^RESULT:', text, re.M)) == 1
assert '¤' not in text
for a,b in [(r'\(',r'\)'),(r'\[',r'\]')]:
    assert text.count(a)==text.count(b), (a,b,text.count(a),text.count(b))
assert len(re.findall('^~~~text$',text,re.M))==len(re.findall('^~~~$',text,re.M))==9
for n,line in enumerate(text.splitlines(),1):
    assert line.count(chr(96)) % 2 == 0, n
for name, count, digest in [line.split() for line in (root/'packet.log').read_text().splitlines()]:
    f=root/name
    assert sha256(f.read_bytes()).hexdigest() == digest
    assert text.count('~~~text\n'+f.read_text()+'~~~') == 1
    assert int(count) == len(f.read_text().split())
print('6 dispatch bodies identical and hashed. One terminal RESULT. Math and text delimiters balanced.')
for name in ['angular','final','trial1']:
    assert '~~~text\n'+(root/(name+'.log')).read_text()+'~~~' in text
    pre=(root/(name+'.pre')).read_text()
    assert 'Lean 0 Lake 0' in pre and '70%' in pre and '4.36.0' in pre
src=(root/'Factors.lean').read_text()
assert not re.search(r'\b(?:sorry|native_decide|admit|axiom)\b',src)
names=re.findall(r'^theorem (\w+)',src,re.M)
assert len(names)==15 and names==re.findall(r'^#print axioms (\w+)',src,re.M)
assert names==re.findall("^'Probe[.](\\w+)'",(root/'angular.log').read_text(),re.M)
print('15 theorem names match their #print receipts. 3 logs reproduced verbatim and preflights present.')
for p in [build, lane/'library/cmtev-contract-r8.md', root/'clay/yangmills.pdf',root/'anomaly-source/1703.01239.pdf']:
    print(p.name,sha256(p.read_bytes()).hexdigest())
refs = {}
for p,lin in re.findall(r'((?:[\w./+-]+\.(?:md|lean)|BUILD)):([0-9,–-]+)',text):
    if p == 'BUILD': f=build
    elif p.startswith('lean/'): f=nov.parent/p
    elif p.startswith('N/'): f=nov/'YangMills'/p[2:]
    elif p.endswith('.lean'): f=nov/'YangMills'/p
    elif p.startswith('_astra-thread/'): f=base/p
    elif p.startswith('LANE/'): f=lane/p[5:]
    else: f=lane/p
    if f not in refs:
        with f.open() as file: refs[f]=sum(1 for _ in file)
    for index in re.findall(r'\d+',lin):
        assert 1<=int(index)<=refs[f],(p,index,refs[f])
print('File and line ranges exist for',len(refs),'distinct indexed sources. This does not check their mathematical content.')
print('packet',len(text.splitlines()),'lines',len(text.split()),'words', sha256(output.read_bytes()).hexdigest())
