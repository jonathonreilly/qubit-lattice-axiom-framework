"""Extract the literal Markdown blockquotes in section 2 and check the packet."""
from pathlib import Path
import hashlib
import re

directory = Path(__file__).resolve().parent
document = directory.parent / "next-plan-2553.md"
source = document.read_text()
assert source.count("RESULT:") == 1 and source.splitlines()[-1].startswith("RESULT:")
assert source.index("## 4.") < source.index("## 5. First run")
assert source.count(r"\[") == source.count(r"\]")
assert source.count(r"\(") == source.count(r"\)")
tags = re.findall(r'\\tag\{([^}]+)\}',source)
assert len(tags) == len(set(tags))
assert set(tags) == {"A","B","T","L"} | {str(i) for i in range(1,25)}, tags
bodies = source.split("\n## 2. Texts ready to send\n")[1].split("\n## 3. Return rule")[0]
parts = bodies.split('\n### ')[1:]
order = ['P','0','A','Ac','B','Bc','R','Rc']
assert [p.split(' ')[0] for p in parts]==order
archive = directory/'briefs'
archive.mkdir(exist_ok=True)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
lines = ['file\tlines\tsha256',f'{document.name}\t{len(source.splitlines())}\t{digest(document)}']
for key,part in zip(order, parts):
    header, body = part.strip('\n').split('\n\n',1)
    rows = body.splitlines()
    assert all(t == '>' or t.startswith('> ') for t in rows)
    plain = '\n'.join(row[2:] for row in rows) + '\n'
    if key in {'P','A','B','R'}:
        assert all(plain.count(word)==1 for word in ('G1′','G2','G3'))
    assert all(t not in plain for t in ('TODO','TBD','PLACEHOLDER'))
    target=archive/f'{key}.txt'
    target.write_text(plain)
    restored='\n'.join('> '+x if x else '>' for x in target.read_text().splitlines())
    assert restored == body
    lines.append(f'briefs/{key}.txt\t{len(rows)}\t{digest(target)}')
assert {p.stem for p in archive.glob("*.txt")}==set(order)
(directory / "manifest.tsv").write_text("\n".join(lines)+"\n")
print('Verified package, ordered bodies, verbatim round trips, equation tags and last line.')
print(' '.join(order))
print(len(source.splitlines()), 'lines in', document.name)
