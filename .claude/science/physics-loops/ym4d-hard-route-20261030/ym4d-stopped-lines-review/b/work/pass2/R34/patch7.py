import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''(`review.md` as it stood on 23 December 2026, 793 lines and more; opened only after everything above was written, except that the row 2133 and row 2456 references
in the entries for 2120 to 2122 were added after I had seen its headings and log line 75. T56 = `record/ym4d-method-transfer-astra63/transfer.md`.)''',
'''(`review.md` as it stood on 23 December 2026, 831 lines, opened after the sections above were written. Two things above were added later: the references to rows 2133 to
2139, which I found through line 75 of the log, and the remark on row 2456 in the entry for 2122, which I found through L714 of the review.
T56 = `record/ym4d-method-transfer-astra63/transfer.md`.)''')
r('''(6.3) by the untwisted Phi (`gap-cells-repair-astra62.md` L96) and shows that "With a valid contraction uniformly through θβ" the consumer is met: "A
   verified (6.5) margin would therefore imply Φ ≤ 3/5000 and S ≤ 3/4997 < 1/1650" (L98).''',
'''(6.3) by the untwisted Phi (`gap-cells-repair-astra62.md` L96) and shows that "With a valid contraction uniformly through $\\theta\\beta$" the consumer is met: "A
   verified (6.5) margin would therefore imply $\\Phi\\le3/5000$ and $S\\le3/4997<1/1650$" (L98).''')
r('''the isotropic
   reach is about 1.2e-4 (L107-116).''','''the isotropic
   reach is about 1.2e-4 at Shen's rate and 2.5e-4 for any rate (L107-116).''')
r('''The batch names two more, both at fixed coupling: 2122 L131 (a sum that keeps correlations
   between neighbouring sites) and, below 17/20, the recount of 2126 L173-175.''','''The batch names one more idea aimed at beta = 1, also untried and
   without a stated inequality: 2122 L131, a sum that keeps correlations between neighbouring sites. Fixed coupling, so of no use for the gap.''')
io.open(p,'w',encoding='utf-8').write(t)
