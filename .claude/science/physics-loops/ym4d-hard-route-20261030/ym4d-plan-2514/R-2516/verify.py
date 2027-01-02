"""Bookkeeping only. Check receipts, file names and output structure."""
from pathlib import Path
import hashlib
import re
import sys
root = Path(__file__).resolve().parent
output = root.parent / 'astra-R.md'
report = output.read_text()
evidence = [('Controls','controls'), ('Estimates','powers'), ('Geometry','geometry'), ('Readings','readings')]
count = 0
for src,run in evidence:
    code=(root/(src+'.lean')).read_text()
    receipt=(root/(run+'.log')).read_text()
    pre=(root/(run+'.pre')).read_text()
    ns=re.search(r'^namespace (\w+)',code,re.M).group(1)
    names=re.findall(r'^theorem (\w+)',code,re.M)
    prints=re.findall(r'^#print axioms (\w+)',code,re.M)
    assert names == prints
    assert not re.search(r'\b(native_decide|sorry|admit|axiom)\b',code)
    lines=receipt.splitlines()
    assert len(names)==len(lines)>0
    for n,line in zip(names,lines):
        assert line.startswith("'"+ns+"."+n+"' ")
        assert "does not depend on any axioms" in line or "depends on axioms:" in line
    free=int(re.search(r'free percentage: (\d+)%',pre).group(1))
    assert free>=40 and 'Lean 0 Lake 0' in pre and 'version 4.36.0' in pre
    if 'complete' in sys.argv:
        assert report.count(receipt)==1
    count+=len(names)
    print(src, len(names), 'free',free,hashlib.sha256(code.encode()).hexdigest())
print('Total kernel receipts',count)
eqs=re.findall(r'\\tag\{(\d+)\}',report)
assert eqs==list(map(str,range(1,25))),eqs
for start,finish in [(r'\[',r'\]'),(r'\(',r'\)')]:
    assert report.count(start)==report.count(finish),(start,report.count(start),report.count(finish))
print('Equation numbers and delimiters checked')
if 'complete' in sys.argv:
    assert report.rstrip().splitlines()[-1].startswith('RESULT:')
    assert report.count('RESULT:')==1 and report.count('~~~')==8
    print('Report',len(report.splitlines()), 'lines', hashlib.sha256(report.encode()).hexdigest())
