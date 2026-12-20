"""Check citations, standalone kernel logs and the report from this scratch directory."""
import hashlib
import os
from pathlib import Path
import re
import sys
from collections import defaultdict

assert os.environ['OPENBLAS_NUM_THREADS'] == os.environ['OMP_NUM_THREADS'] == '1'
repo = Path('..')
lane = repo / '.claude/science/physics-loops/ym4d-hard-route-20261030/library'
rel = repo / '_releases/OpenAI-YM-20261104'
root = rel / 'lean'
refs = dict(M='YM/MS', N='YangMills', G='YM/MS/Graphical', R0='.')
short = dict(Browse='M/../FVA2/Position/Browse', FreeFields='N/FreeFields',
             DataK='M/Theater/DataK', MSPositionCubic='R0/MSPositionCubic',
             MSPositionLabels='R0/MSPositionLabels', MSOrdinaryOPE='R0/MSOrdinaryOPE')
report = (repo / 'astra-S.md').read_text()
targets = defaultdict(set)
numbers = r'\d+(?:–\d+)?(?:,\d+(?:–\d+)?)*'
name = r'[\w./]+'
def record(path, spans):
    if path.startswith(('S:', 'C:')):
        target = lane / ('plan-S-astra63' + ('-check' if path[0]=='C' else '') + '.md')
    else:
        first, suffix = path.split('/', 1)
        target = root / refs[first] / (suffix+'.lean')
    targets[Path(os.path.normpath(target))].update(spans.split(','))

def unbundle(m):
    section = m[1]
    return ' '.join(section+n for n in re.split(r',(?=[A-Za-z])', m[2]))
flat = re.sub(r'((?:M|N|G|R0)/[\w./]*)\{([^}\n]+:\d[^}\n]*)\}',unbundle,report)
for key, spans in re.findall(r'(?<![\w/])('+name+r'):('+numbers+r')', flat):
    if key in ('S','C'):
        record(key+':', spans)
    else:
        record(short.get(key,key), spans)
# Parenthetical continuation of the Deck citation.
record('M/../FVA2/Press/Deck', '41–48')
expected = {str(t.relative_to(rel)):None for t in targets if t.is_relative_to(rel)}
with (rel/'SOURCES.sha256').open() as f:
    for line in f:
        digest,key = line.rstrip('\n').split(maxsplit=1)
        if key in expected:
            expected[key] = digest
errors = []
for t, spans in sorted(targets.items()):
    if not t.is_file():
        errors.append(f'Missing {t}')
        continue
    data = t.read_bytes()
    count = len(data.decode().splitlines())
    digest = hashlib.sha256(data).hexdigest()
    if t.is_relative_to(rel):
        tag = t.relative_to(rel).as_posix()
        if expected[tag] != digest:
            errors.append('manifest mismatch '+tag)
    else:
        tag='lane/library/'+t.name
    for span in spans:
        seq = [int(i) for i in span.split('–')]
        if not 1 <= seq[0] <= seq[-1] <= count:
            errors.append(f'{tag}: {span} outside 1 to {count}')
    print(digest,tag,count,','.join(sorted(spans)))
for error in errors:
    print('ERROR', error)
print(len(expected), 'November files,', len(targets)-len(expected), 'lane inputs,',len(errors),'issues')
assert not errors
print('November hashes match the staged list. All parsed line spans in bounds.')
for a,b in [(r'\[',r'\]'),(r'\(',r'\)')]:
    assert report.count(a)==report.count(b), (a,report.count(a),report.count(b))
    print(a,b,report.count(a),'pairs')
tags = re.findall(r'\\tag\{([^}]+)\}',report)
assert len(tags)==len(set(tags)), tags
print(len(tags),'distinct equation tags')
for filename,job in [('Probe','probe3'),('Calibration','cal1'),('Cut','cut1')]:
    src = Path(filename+'.lean').read_text()
    log = Path(job+'.log').read_text()
    free = int(Path(job+'.pre').read_text().strip().strip('%'))
    assert free >= 40 and 'version 4.36.0' in log
    assert not re.search(r'\b(sorry|admit|native_decide|axiom)\b',src)
    assert not re.search(r'error|sorryAx|warning',log)
    decls = re.findall(r'^theorem (\w+)',src,re.M)
    printed = re.findall(r'^#print axioms (\w+)',src,re.M)
    assert decls == printed == re.findall(r"^'S2520\.(\w+)'",log,re.M)
    if '--final' in sys.argv:
        assert log in report
    print(filename, hashlib.sha256(src.encode()).hexdigest(), len(decls),'declarations and matching axiom lines',free,'% preflight')
if '--final' in sys.argv:
    assert report.startswith('> **Expert prompt')
    assert report.count('\nRESULT:') == 1 and report.strip().splitlines()[-1].startswith('RESULT:')
    assert report.count(chr(96)*3)%2 == 0
    print('Report boundaries and embedded passing transcripts OK')
print('Completed')
