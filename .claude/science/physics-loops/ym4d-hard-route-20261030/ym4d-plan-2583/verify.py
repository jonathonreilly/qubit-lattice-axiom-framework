from hashlib import sha256
from pathlib import Path
import re
here = Path(__file__).resolve().parent
plan=here.parent/'next-plan-2583.md'
s=plan.read_text()
assert s.endswith('\n') and s.rstrip().splitlines()[-1].startswith('RESULT:')
assert re.findall(r'^## (\d+)\.',s,re.M)==list('12345')
for op,cl in [('\\[','\\]'),('\\(','\\)')]:
    assert s.count(op)==s.count(cl)
    assert all(i%2==(m[0]==cl) for i,m in enumerate(re.finditer(re.escape(op)+'|'+re.escape(cl),s)))
bodies=re.findall(r'^### (\w+)\n\n~~~text\n(.*?)^~~~$',s.split('## 3. What to do')[0],re.S|re.M)
assert [k for k,_ in bodies]==['W','0','R','X','H','C','Resume','Repair','N']
for k,body in bodies:
    assert body==(here/'briefs'/f'{k}.txt').read_text(), k
    if k in {'W','R','X','H','Repair'}:
        for g,l in zip(['G1′','G2','G3'],body.splitlines()[:3]):
            assert l.startswith(g)
print('9 bodies identical. 5 gate headers. Main sections and formula delimiters in order.')
pf=(here/'preflight.log').read_text()
for j in range(1,6):
    tag=f'W{j:02d}'
    src=(here/f'{tag}.source').read_bytes()
    assert sha256(src).hexdigest()+'  '+tag+'.source' in pf
    memory=re.search(rf' {tag} free=(\d+)% lsof=(\d+) lean=0 lake=0',pf)
    assert memory and int(memory[1])>=40 and int(memory[2])>=2
    assert not (here/f'{tag}-inventory.log').read_text()
    assert int((here/f'{tag}.exit').read_text())==int(j==4)
logs=''
for f,k in [('Window','W01'),('Crossing','W03'),('Local','W05')]:
    path=here/(f+'.lean')
    assert path.read_bytes()==(here/(k+'.source')).read_bytes()
    content=path.read_text()
    thms=re.findall(r'^theorem (\w+)',content,re.M)
    assert thms==re.findall(r'^#print axioms (\w+)',content,re.M)
    assert not re.search(r'\b(sorry|native_decide|axiom|admit)\b',content)
    log=(here/(k+'.log')).read_text()
    assert 'sorryAx' not in log and 'warning:' not in log
    assert [f+'.'+nm for nm in thms]==re.findall(r"^'([^']+)'",log,re.M)
    logs+=log
    print(k, f, len(thms),'theorem(s). Saved source, exit and axiom reports agree.')
assert '~~~text\n'+logs+'~~~' in s
print('All preflights and verbatim final logs agree. W04 failed as recorded.')
print('File structure and provenance only. No mathematical verdict.')
paths=[plan]+[p for p in here.rglob('*') if p.is_file() and p.name not in {'manifest.tsv','verify.log','CHECKPOINT.md'}]
with (here/'manifest.tsv').open('w') as out:
    for p in sorted(paths):
        print(sha256(p.read_bytes()).hexdigest(),p.relative_to(here.parent),sep='\t',file=out)
print(len(paths),'hashes in manifest.tsv')
