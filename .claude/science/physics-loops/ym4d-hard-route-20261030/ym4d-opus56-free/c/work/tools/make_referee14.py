# builds the self-contained texts for referee 12 (Appendix C, version 7) and referee 13 (Section B.9)
import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n):
    with open(os.path.join(base, 'anchor3', n), encoding='utf-8') as f: return f.read()
q0, q1 = rd('q0.md'), rd('q1.md')
def block(start, stop):
    i = q0.index(start); return q0[i:q0.index(stop, i)]
setting = block('**Setting.**', '**The two-dimensional model.**')
th1 = block('**Theorem 1 (box criterion).**', '**Theorem 2 (the face')
sec1 = q1[:q1.index('## 2. The face')] if '## 2. The face' in q1 else q1
t12 = ("# Text to be refereed: Theorem 6 (Appendix C) and the section it rests on\n\n## 0. Setting\n\n" + setting + th1 +
       "(This file is an extract. Theorem 3 and Section 7, quoted in C.0 (2) only, are not in it; take from there that ε(a,a,M,M) satisfies 50 ε <= 2^{-k/10}/20, a² < 4Mβ_L and M < 8k.)\n\n" +
       sec1.rstrip('\n') + '\n' + rd('s1.md'))
open(os.path.join(base, 'referee14', 'text.md'), 'w', encoding='utf-8').write(t12); print(len(t12.encode())); raise SystemExit
face = block('**Theorem 2 (the face', '**Theorem 3 (large finite')
t13 = ("# Text to be refereed: Section B.9 (Proposition B.5 and its two consequences)\n\n## 0. Setting (extract from the main text)\n\n" + setting + th1 + face + sec1.rstrip('\n') + '\n\n' +
       "(End of the extract from the main text. Appendix B follows completely. References to Appendix A, in particular to Lemma A.4, concern a part that is not in this file; take Lemma A.4 and Proposition B.3 as given.)\n" +
       rd('r1.md').rstrip('\n') + '\n\n' + rd('r2.md').strip('\n') + '\n\n' + rd('r3.md').strip('\n') + '\n')
open(os.path.join(base, 'referee13', 'text.md'), 'w', encoding='utf-8').write(t13)
print(len(t12.encode()), len(t13.encode()))
