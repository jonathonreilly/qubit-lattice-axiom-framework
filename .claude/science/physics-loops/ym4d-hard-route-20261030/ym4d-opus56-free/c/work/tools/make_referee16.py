# builds the self-contained text for referee 16 (Appendix C, version 9, with Sections 0 (setting, Theorem 1) and 1)
import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n):
    with open(os.path.join(base, 'anchor3', n), encoding='utf-8') as f: return f.read()
q0, q1, s1 = rd('q0.md'), rd('q1.md'), rd('s1.md')
def block(start, stop):
    i = q0.index(start); return q0[i:q0.index(stop, i)]
setting = block('**Setting.**', '**The two-dimensional model.**')
th1 = block('**Theorem 1 (box criterion).**', '**Theorem 2 (the face')
sec1 = q1[:q1.index('## 2. The face')] if '## 2. The face' in q1 else q1
# the remark on the formal check is taken out: the referee shall not rely on it
i = s1.index('*Formal check.*'); j = s1.index('*Where the errors come from.*')
s1 = s1[:i] + s1[j:]
# the last paragraph quotes an earlier referee: left out here
i = s1.index('The constants are not optimal. The referee of version 8'); s1 = s1[:i]
t = ("# Text to be refereed: Theorem 6 (Appendix C) and the section it rests on\n\n## 0. Setting\n\n" + setting + th1 +
     "(This file is an extract. Theorem 3 and Section 7, quoted in C.0 (2) only, are not in it; take from there that ε(a,a,M,M) satisfies 50 ε <= 2^{-k/10}/20, a² < 4Mβ_L and M < 8k.)\n\n" +
     sec1.rstrip('\n') + '\n' + s1)
os.makedirs(os.path.join(base, 'referee16', 'scratch'), exist_ok=True)
open(os.path.join(base, 'referee16', 'text.md'), 'w', encoding='utf-8').write(t)
print(len(t.encode()), t.count('@@'))
