# Quote and line check of R17.md. usage: python3 -I check_quotes.py <review-b folder>
import sys, re, os, bisect
root = sys.argv[1]
lib = os.path.join(root, 'record/library')
alias = {
 'AS':'gap-crux-sketch-astra62.md','CB':'gap-crux-sketch-carbon.md','NE':'gap-crux-sketch-neon.md',
 'CS':'gap-crux-skeleton-combined.md','SU':'gap-suscept-astra62.md','DV':'gap-driftv-astra62.md',
 'AG':'gap-actionA-guide-astra62.md','DC':'gap-drift-check-opus.md','AA':'gap-actionA-astra62.md',
 'FG':'gap-flux-guide-astra62.md','WC':'gap-weakchain-check-opus.md','PG':'gap-pressure-guide-astra62.md',
 'CK':'gap-skeleton-combined-check-astra62.md'}
paths = {k: os.path.join(lib, v) for k, v in alias.items()}
paths['FINISH.md'] = os.path.join(root, 'record/FINISH.md')
paths['review.md'] = os.path.join(root, 'review.md')
def norm(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    s = s.replace('\u2013', '-').replace('\u2014', '-').replace('\u2212', '-')
    s = s.replace('\\|', '|')
    s = re.sub(r'[*$`\\\s"]+', '', s)
    return s.lower()
cache = {}
def load(p):
    if p in cache: return cache[p]
    raw = open(p, encoding='utf-8', errors='replace').read().split('\n')
    text = []; starts = []; n = 0
    for l in raw:
        starts.append(n)
        t = norm(l); text.append(t); n += len(t)
    cache[p] = (''.join(text), starts, len(raw))
    return cache[p]
def lines_of(p, piece):
    t, starts, _ = load(p)
    out = []; i = t.find(piece)
    while i >= 0 and len(out) < 50:
        a = bisect.bisect_right(starts, i); b = bisect.bisect_right(starts, i + len(piece) - 1)
        out.append((a, b)); i = t.find(piece, i + 1)
    return out
src = open(os.path.join(root, 'work/pass2/R17.md'), encoding='utf-8').read().split('\n')
ref = re.compile(r'(?<![A-Za-z0-9_./-])(' + '|'.join(sorted(map(re.escape, alias), key=len, reverse=True)) +
   r'|FINISH\.md|review\.md|[A-Za-z0-9_./-]+\.(?:md|lean)):(\d+)(?:[\u2013-](\d+))?((?:, \d+(?:[\u2013-]\d+)?)*)')
def resolve(name):
    if name in paths: return paths[name]
    for base in (lib, os.path.join(root, 'record'), root, os.path.join(root, 'work/pass2')):
        p = os.path.join(base, name)
        if os.path.exists(p): return p
    for d, _, fs in os.walk(os.path.join(root, 'record')):
        if os.path.basename(name) in fs: return os.path.join(d, os.path.basename(name))
    return None
ok = bad = 0; nref = 0
for ln, line in enumerate(src, 1):
    refs = []
    for m in ref.finditer(line):
        nref += 1
        p = resolve(m.group(1))
        rng = [(int(m.group(2)), int(m.group(3) or m.group(2)))]
        for x in re.findall(r'(\d+)(?:[\u2013-](\d+))?', m.group(4) or ''):
            rng.append((int(x[0]), int(x[1] or x[0])))
        rng = [(a, b if b >= a else int(str(a)[:len(str(a))-len(str(b))] + str(b))) for a, b in rng]
        if p is None:
            print(f'{ln}: NO FILE {m.group(0)}'); bad += 1; continue
        nl = load(p)[2]
        for a, b in rng:
            if b > nl: print(f'{ln}: LINE OUT OF RANGE {m.group(0)} ({nl})'); bad += 1
        refs.append((m.start(), m.end(), m.group(0), p, rng))
    quotes = [(m.start(), m.end(), m.group(1)) for m in re.finditer(r'"([^"]{12,})"', line)]
    quotes += [(m.start(), m.end(), m.group(1)) for m in re.finditer(r'`([^`]{25,})`', line)
               if '\\' in m.group(1)]
    for qs, qe, q in quotes:
        near = sorted(refs, key=lambda r: min(abs(r[0] - qe), abs(qs - r[1])))
        pieces = [norm(x).strip('.;:,') for x in re.split(r'\u2026|\.\.\.', q)]
        pieces = [x for x in pieces if len(x) >= 8]
        if not pieces: continue
        good = False; found = []
        for r in near:
            allp = True
            for pc in pieces:
                hits = lines_of(r[3], pc)
                if hits: found.append((r[2], hits[:4]))
                if not any(a - 1 <= h1 and h2 <= b + 1 for h1, h2 in hits for a, b in r[4]):
                    allp = False
            if allp: good = True; break
        if good: ok += 1
        else:
            bad += 1
            print(f'{ln}: {q[:110]!r}\n      nearest refs {[r[2] for r in near[:3]]}; found at {found[:4]}')
print('references', nref, 'quotes ok', ok, 'to look at', bad)
