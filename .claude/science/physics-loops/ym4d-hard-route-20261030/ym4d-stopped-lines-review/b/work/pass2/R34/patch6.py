import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''A later no-go for prices per directed incidence is
  `ym4d-method-transfer-astra63/transfer.md:24118`. A sum over neighbouring sites jointly, in this site representation, at beta = 1: not found.''',
'''Row 2456 then
  strengthened the kill: with two intersecting cycles as completions no scalar prices exist for beta >= 4/5, even if they vary from corner to corner
  (`ym4d-method-transfer-astra63/transfer.md:24126-24133`; author only, arithmetic checked in Lean). So the 0.998 of this note is only the bound from one necessary
  test. A sum over neighbouring sites jointly, in this site representation: not found.''')
r('''- 2122: closed on a necessary test missed by 0.4 percent; the repair the log calls eligible was never run in the site representation (rows 2127 and
  2135 to 2139 took other representations).''',
'''- 2122: closed on a necessary test missed by 0.4 percent, but a stronger necessary test fails from 4/5 on (row 2456, see the entry), so the small margin is
  no reason to come back. The repair the log calls eligible was never run in the site representation (rows 2127 and 2135 to 2139 took others).''')
t=t.rstrip('\n')+'\n\n'+r'''## Table check
(`review.md` as it stood on 23 December 2026, 793 lines and more; opened only after everything above was written, except that the row 2133 and row 2456 references
in the entries for 2120 to 2122 were added after I had seen its headings and log line 75. T56 = `record/ym4d-method-transfer-astra63/transfer.md`.)

No verdict of section 3 on my rows changes: all of them are rightly stopped or finished. Corrections to the descriptions, most important first:

1. **Rows 2105/2109/2111 (`review.md` L714): the last sentence is in the wrong row.** "Row 2456 later proved that this kind of price, one number per corner,
   cannot work from beta = 4/5 on (T56 L24128-24136)". That result is about the even-site tensor queue of row 2122, not about sheets: T56 L24118 names
   `gap-seed1d-astra62.md` as the test it strengthens and says "It concerns this particular comparison." The inequality (1381) uses the squared site norms J(B) of
   row 2122. Move the sentence to L715. "The same day" is loose too: 2111 ended 2 December 20:05Z, 2116 on 3 December 02:26Z (`FINISH.md` L2196, L2201).
2. **Rows 2108, 2110, 2112, 2114, 2120, 2122 (L715): "Exterior-uniform tests fail at beta = 1 (they pass below 0.78 to 0.998 depending on the test)" fits only
   three of the six.** It is right for 2108 (0.773), 2112 (0.8446) and 2110 (0.861).
   - 2114 is a pointwise curvature test and passes only below 1/8 (`gap-curv1-astra62.md` L24).
   - 2120 is not uniform in the exterior. It averages the other links with Haar measure and still finds growth 5 (`gap-seed1c-astra62.md` L39-53, L77). It is a
     walk series, not a contraction, and ends at 0.8222 (L69-75).
   - 2122 has no exterior. It is one scalar price per arrived face after all links are integrated (`gap-seed1d-astra62.md` L43-55, L131). The 0.998 comes from one
     necessary test; by T56 L24126-24133 such prices fail from 4/5 on.
   - The file of row 2112 is missing from the list: `gap-seed1b-astra62.md` L133.
   - Left open by the notes and worth a word: 2108 L350-351 and 2120 L77 name cancellation between the two volumes, which holds for every beta. It is leaf M3-C1 (test
     T6) again. 2120's other option, exact weights at repeated visits, was done in rows 2133/2134 and fails from 0.931 on
     (`gap-nodeweights-fable-2133.md` L14, `gap-nodeweights-check-astra62.md` L104).
3. **Row 2106 (L713) is listed but not described, and the heading does not fit it.** Its couplings are 1/4, 2/5 and 1/2 (`gap-shen-aniso-astra62.md` L13), not
   "4/5 and 1". Missing reason: one mark already has probability above 3/5 at 1/2, and a sum over prescribed chains needs less than 1/3 (L69, L148); the isotropic
   reach is about 1.2e-4 (L107-116). Missing scope: Shen's theorem allows any coupling in two disjoint planes (L26), so the note touches row 2080's (9).
4. **Rows 2092/2107/2115 (L712): "so even a repaired expansion would not have met the consumer" is too strong.** The same note replaces the vanishing quantity
   (6.3) by the untwisted Phi (`gap-cells-repair-astra62.md` L96) and shows that "With a valid contraction uniformly through θβ" the consumer is met: "A
   verified (6.5) margin would therefore imply Φ ≤ 3/5000 and S ≤ 3/4997 < 1/1650" (L98). What is missing is the contraction only: "The uncovered polymer prevents
   the needed contraction." Two more independent errors are not mentioned: the two-root count (L70-74) and the padded tail (L82-84).
5. **Row 2126 (L719): too short.** (a) 0.402 is a lower bound ("> 0.402", `gap-branch-repair-opus.md` L159-166), not the exact quantity. (b) The note proves a
   KP bound at every beta up to 13/20 on tori with periods at least 10, odd ones included, for all supports with even winding in the odd directions (L66-117; author
   only). (c) The author puts the loss in the contact count and gives a recount that passes the same necessary test, 0.2107 < 0.231, left out as "outside the
   briefed repair" (L173-175). So this one variant was stopped by the brief, not by mathematics. (d) It does not matter: the seed on odd cubes follows
   from even ones by monotonicity in the side (`cmtei-signedseams-astra62.md` L148-154, row 2272; I re-derived it). That line could go into section 1.2 for 2117, 2119, 2126.
6. **Row 2121 (L716, and L203 in section 1.4): right, with two omissions.** The lesson recorded with the closing (`FINISH.md` L2206: a decimation that reaches beta = 1
   "cannot require the stage-1 expansion over the selected pair to converge uniformly in the complementary links") stands at beta = 1. Its form for all beta
   above 0.8222, as quoted in the next brief (`FINISH.md` L2207), was withdrawn as too strong (`gap-exercise-fable-2128.md` L57). And tests F1 to F3 (L66-70) were
   never run, although their code is on file. The note has 77 lines, not 78.
7. **Row 2113 (L693): fine as "not a line of attack".** One addition: its verdict (L118; log row 2113 "every rigorous method located keeps a worst-case condition")
   was found incomplete in `gap-exercise-fable-2128.md` L58, and the missing texts were read in row 2131.
8. **Rows 2116 to 2119 (L717): right.**
9. **Section 1.4, L224: "Three stops began with runs by Gemini models: 2105, 2110 and 2121".** Row 2092 is a fourth (Carbon, `FINISH.md` L2177). Its follow-ups 2107 and 2115
   were done by another model, so nothing changes.
10. **Section N2, L593 (row 2080, lemma (9)): "Not tried after row 2080".** True for (9) itself. A close relative was tried in row 2481: raise the spatial coupling from 0
   to the temporal one. It stopped on a wrong sign of the integrand (Monte Carlo guide, `cmtey-crux-neon.md` L246), and the check refuted its solvable corner
   (`cmtey-crux-neon-check.md` L454).
11. **Section 1.3: "Beyond 17/20 one direction is named and untried".** The batch names two more, both at fixed coupling: 2122 L131 (a sum that keeps correlations
   between neighbouring sites) and, below 17/20, the recount of 2126 L173-175.
'''
io.open(p,'w',encoding='utf-8').write(t)
print(len(t))
