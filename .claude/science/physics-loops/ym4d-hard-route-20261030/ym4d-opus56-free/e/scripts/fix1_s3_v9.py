import io
p='work/section3-v9.md'
s=io.open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:80])
    s=s.replace(o,n)
rep('''All of them are about the continuum theories constructed in November, all have thresholds that exist but are not computed, and all are, up to constants, equivalent to a gap. "Run 2453, 2456,
2467" are''','''All of them are about the continuum theories constructed in November. All have thresholds that exist but are not computed. Each of them holds at large scales if the vacuum sectors have a common gap, so none is a
reduction in the sense of making the gap a consequence of something known. "Run 2453, 2456, 2467" are''')
rep('''| Run 2456, (2460) and (2462) (lines 43843, 43907) | the distance of a moment A of the trace of the stress tensor from its ultraviolet value 31 dim G/(12960 pi^5) | gap if and only if equality | none | nobody |''',
'''| Run 2456, (2460) and (2462) (lines 43843, 43907) | the distance of a moment A of the trace of the stress tensor from its ultraviolet value 31 dim G/(12960 pi^5) | gap if and only if A reaches this value; and the strength of the spin-two part at scale R is comparable to 1/(1 + (gap x R)^2), with common constants | none | nobody |''')
# rename Theorem P in 3.6 to avoid a clash with Lemma P of 2.2
import re
s=s.replace('**Theorem P (PROVED from (C) and (AW.1)).**','**Theorem TP (PROVED from (C) and (AW.1)).**')
s=s.replace('| Theorem P in 3.6 |','| Theorem TP in 3.6 |')
s=s.replace('Theorem P) stop short','Theorem TP) stop short')
assert 'Theorem P ' not in s.replace('Theorem PO','') , [m.start() for m in re.finditer('Theorem P ',s)]
io.open(p,'w',encoding='utf-8').write(s)
print(len(s)); print([l for l in s.split('\n') if 'Theorem P' in l][:5])
