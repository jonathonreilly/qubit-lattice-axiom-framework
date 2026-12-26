"""Local delivery checks, no field theory assertions."""
from pathlib import Path
import re, hashlib, os, resource
assert os.getpriority(os.PRIO_PROCESS,0)>0 and os.environ["OPENBLAS_NUM_THREADS"]==os.environ["OMP_NUM_THREADS"]=="1"
p=Path('../plan-2533-J.md')
text=p.read_text()
assert text.startswith('> **Expert prompt')
assert text.count('RESULT:')==1 and text.strip().splitlines()[-1].startswith('RESULT:')
for pair in [('\\[','\\]'),('\\(','\\)'),('\\begin{','\\end{')]:
    hits=[len(re.findall(r'(?<!\\)'+re.escape(k),text)) for k in pair]
    print(pair,*hits)
    assert hits[0]==hits[1]
for link in re.findall(r'\]\((ym4d-J-2539/[^)]*)\)',text):
    assert (p.parent/link).exists(),link
for name,job in [('Tensor','tensor'),('Residue','res2')]:
    f=Path(name+'.lean')
    src=f.read_text()
    digest=hashlib.sha256(f.read_bytes()).hexdigest()
    assert digest in Path(job+'.pre').read_text() and digest in text
    assert not re.search(r'\b(sorry|native_decide|axiom|admit)\b',src)
    statements=re.findall('^theorem (\\w+)',src,re.M)
    assert statements==re.findall('^#print axioms (\\w+)',src,re.M)
    out=Path(job+'.log').read_text()
    assert out in text and len(out.splitlines())==len(statements)
    for line,stmt in zip(out.splitlines(),statements):
        assert '.'+stmt+"'" in line and 'axioms' in line
    print('Kernel sources and logs match',name,len(statements),digest)
for job in ['test1','res1','tensor','res2','version']:
    assert int(re.search(r'(\d+)%',Path(job+'.pre').read_text())[1])>=40
    if job!='version':assert Path(job+'.log').read_text() in text
print('Memory gates and local links present')
print('Niceness',os.getpriority(os.PRIO_PROCESS,0),'peak RSS bytes',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
print('Answer lines',len(text.splitlines()),'bytes',p.stat().st_size)
print('SHA256',hashlib.sha256(p.read_bytes()).hexdigest())

