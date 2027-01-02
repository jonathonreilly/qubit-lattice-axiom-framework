from pathlib import Path
import re, hashlib
root = Path(__file__).resolve().parent
packet = (root.parent / 'next-plan-2514.md').read_text()
bodies = re.findall(r"^### (0|R|T|S\+|C|P) · [^\n]+\n\n~~~text\n(.*?)^~~~$", packet, re.S | re.M)
assert [b[0] for b in bodies] == ['0', 'R', 'T', 'S+', 'C', 'P']
for name, body in bodies:
    f = root / (name + '.txt')
    if not f.exists() or f.read_text() != body:
        f.write_text(body)
    assert f.read_text() == body
    assert body.endswith('\n') and 'TODO' not in body
    print(f.name, len(body.split()), hashlib.sha256(f.read_bytes()).hexdigest())
