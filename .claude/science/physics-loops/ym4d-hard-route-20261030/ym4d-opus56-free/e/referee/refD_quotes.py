# Referee D: checks that every quotation of the form  REF: "text"  in refD.md stands at the line given.
# REF = L12, L12-14 (the text under review), T:12, A:12, B:12 (the three runs), or name.md:12.
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = lambda *p: os.path.join(ROOT, *p)
FILES = {
 'L': R('work','referee','section3-v9-as-refereed.md'),
 'T': R('record','ym4d-method-transfer-astra63','transfer.md'),
 'A': R('record','ym4d-fresh-attack-astra63','build.md'),
 'B': R('record','ym4d-fresh-attack-b-astra63','build.md'),
 'FINISH.md': R('record','FINISH.md'),
 'README.md': R('_releases','OpenAI-YM-20261104','README.md'),
}
cache = {}
def lines(k):
    if k not in cache:
        with open(FILES.get(k, R('record','library',k)), encoding='utf-8') as f:
            cache[k] = f.read().split('\n')
    return cache[k]
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
rep = open(R('work','referee','refD.md'), encoding='utf-8').read()
pat = re.compile(r'(?:\bL(\d+)(?:-(\d+))?|\b([TAB]):(\d+)|\b([\w\-]+\.md):(\d+)): "([^"]+)"')
n = bad = 0
for m in pat.finditer(rep):
    if m.group(1): k, a, b = 'L', int(m.group(1)), int(m.group(2) or m.group(1))
    elif m.group(3): k, a, b = m.group(3), int(m.group(4)), int(m.group(4))
    else: k, a, b = m.group(5), int(m.group(6)), int(m.group(6))
    text = norm(' '.join(lines(k)[a-1:b])); q = norm(m.group(7)); n += 1
    if q not in text:
        bad += 1
        where = [i+1 for i, l in enumerate(lines(k)) if q in norm(l)][:4]
        print('NOT FOUND  %s:%d-%d  %r   found at %s' % (k, a, b, q[:90], where))
print('quotations checked: %d, not found at the line given: %d' % (n, bad))
