# builds the self-contained text for referee 11 (Theorem 7) from the sources in anchor3
import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n):
    with open(os.path.join(base, 'anchor3', n), encoding='utf-8') as f:
        return f.read()
q0 = rd('q0.md')
lines = q0.split('\n')
# keep: title, setting, gap, two-dimensional model, Theorems 1, 2, 3, Theorem 7
def block(start, stop):
    i = q0.index(start); j = q0.index(stop)
    return q0[i:j]
head = ("# Text to be refereed: Theorem 7 and the sections its proof rests on\n\n"
        "## 0. Setting and statements\n\n")
setting = block('**Setting.**', '**Theorem 1 (box criterion).**')
th123 = block('**Theorem 1 (box criterion).**', '**Corollary (anisotropic Wilson action).**')
th7 = block('**Theorem 7 (a gap on the face extends to finite', 'All statements are unconditional:')
idea = q0[q0.index('**Idea of the proof of Theorem 3.**'):]
note = ("**Theorem A (used in Theorems 2 and 3 only, take it as given).** For every β > 0 there is an even r >= 4 with Δ_β(r) <= 2^{-10}, "
        "and the least such r satisfies 1 + β + log r(β) <= C(1+β)². Theorem 7 does not use it.\n"
        "(References to Section 8, Section 9, Theorem 4, Theorem 6 and to appendices concern parts that are not in this file; nothing in Sections 1 to 7 uses them, except the remark in brackets at the end of the statement in 7.4.)\n\n")
body = '\n\n'.join(rd('q%d.md' % k).rstrip('\n') for k in range(1, 8))
cut = body.index('## 8. Where the group enters')
rem = body[body.index('- *What decides near the face.*'):]
rem = rem[:rem.index('- *Volumes.*')]
body = body[:cut] + '## 7.5 Remark after the proof (to be checked too; Theorem 4 is not part of this file)\n\n' + rem
out = head + setting + th123 + th7 + note + idea.rstrip('\n') + '\n\n' + body + '\n'
p = os.path.join(base, 'referee11', 'text.md')
with open(p, 'w', encoding='utf-8') as f:
    f.write(out)
print(len(out.encode('utf-8')))
