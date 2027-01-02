import re
def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
s=open('data2.py').read()
i=s.index('e("doubling",'); j=s.index('e("fullseed",')
new='''e("doubling",
  "Late doubling inequality",
  "a(2n) <= K n^p a(n)^2 for late n at fixed coupling, after the spatial limit. With one late period n where 2^p K n^p a(n) < 1 it iterates to an exponential (DB130 (6), F/doubling130.md:80-88).",
  "Rounds 129i-138i. Named in F/sources129i.md:28 with 0 < p < 3. Narrowed to p < 1/11 in F/sources132i.md:34 and P:302, because the entry was proved for these p. Shown false for p < 3/2 at small beta in F/dispersion138i.md:3-16 and F/sources138i.md:5-12. See also F/entropy133.md:112 (free massive scalar).",
  q("P",302,"Prove or refute the late inequality $a_\\\\beta(2n)\\\\le K_\\\\beta n^p a_\\\\beta(n)^2$ itself")+"; "+q("G",88,"Retire the 132i continuation with $0<p<1/11$ as a universal test."),
  q("F/sources129i.md",28,"A target is $K_\\\\beta n^p$ with $0<p<3$ and one actual entry period with $2^p K_\\\\beta n^p a_\\\\beta(n)<1$.")+" After the refutation: "+q("L/prior/round138i.md",11,"A test with the wrong power can fail even if an exponential holds."),
  "I found no attempt with 3/2 <= p < 3 at large beta. The thread replaced the test by a delayed doubling on finite cubes (DL133, entry «fullseed»).",
  "With p < 3/2 it is false for every gapped theory with an ordinary particle, since the ratio a(2n)/a(n)^2 then grows like n^(3/2). With 3/2 <= p < 3 it is false for photons (their ratio grows like n^3) and allowed for a gapped theory. So the corrected form carries the gap.",
  "The retirement is sound for the narrowed power: "+q("F/dispersion138i.md",16,"In this regime DB130 (6) works with $r=3/2$, and every smaller power fails.")+" The narrowing itself was the mistake: a wrong power, not a wrong idea. The thread corrected it, but did not go back to the wider range of round 129i. See section 3, point c.")

'''
s=s[:i]+new+s[j:]
open('data2.py','w').write(s)
rep('data2.py',[
 ('"Rounds 154i-157i. OE154i, LD155i, HC155i, HX156i, SD157i."',
  '"First in rounds 107-109: bulk107.md (BG107), hole108.md (RH108), growing108.md (RH108a), array109.md (AD109), exterior109.md (AD109a), bochner109.md (BP109). Again in rounds 154i-157i: OE154i, LD155i, HC155i, HX156i, SD157i."'),
 ('q("G",68,"A free scalar shows why the retained prediction must itself be priced."),',
  'q("S",350,"A slow collective direction can survive deleting every individual cube.")+" "+q("G",68,"A free scalar shows why the retained prediction must itself be priced."),'),
])
rep('data1.py',[
 ('"Rounds 43-54. CE43, QB42, RF42, CR47, SL47, LW47, VS47, CR50, JD50, CW51, TN51, LT52-54."',
  '"Rounds 43-54. CE43, QB42, RF42, CR47, SL47, LW47, VS47, CR50, JD50, CW51, TN51, LT52-54. Taken up again for other phases in rounds 107-112: mixtures107.md (MI107), phase109.md (PV109), neutral110full.md (NS110a), cylinder110.md (CY110), match111.md (RM111), critic111.md (CR111)."'),
 ('"None. The input was supplied by MA63 (F/match63.md:72-76)."',
  '"None for the first version; the input was supplied by MA63 (F/match63.md:72-76). For the phases of rounds 107-112: "+q("S",300,"The ratio $2(1-e^{-d})/g_0$ still needs a strict margin with $md\\\\to0$.")'),
 ('"Yes, by round 63 (MA63), for the selected ergodic law. MA63 repeats a result of the record (OP:331-356)."',
  '"Yes, by round 63 (MA63), for the selected ergodic law. MA63 repeats a result of the record (OP:331-356). The margin of NS110a was not proved."'),
])
v=open('verd.py').read()
v=v.replace('"doubling":("132i-138i","corrected power not tried"','"doubling":("129i-138i","corrected power not tried"')
v=v.replace('"holes":("154i-157i"','"holes":("107-109, 154i-157i"').replace('"vacuum":("43-54"','"vacuum":("43-54, 107-112"')
v=v.replace('"noisefield":(','"twowindow":("110-126","no","early test carries the gap","sound; no method for the two bounds"),\n"digits":("107-121","partly (fine digits)","the rest carries the gap","as strong as the goal, no method"),\n"count":("130-132i","no","carries the gap","as strong as the goal, no method"),\n"noisefield":(')
open('verd.py','w').write(v)
rep('sum12.md',[
 ("- **A wrong constant:** one case, entry «doubling». The test asked for a power that even a gapped theory misses.",
  "- **A wrong constant:** one case, entry «doubling». Round 132i narrowed the test to a power that even a gapped theory misses. The thread noticed this and retired the test. It did not go back to the wider range named in round 129i."),
])
rep('rest.md',[
 ("**c. Doubling with the right power (entry «doubling»).** The test a(2n) <= K n^p a(n)^2 was retired because of a wrong power, p < 1/11.\n\n- The right range is 3/2 <= p < 3. A gapped theory with an ordinary particle has a(2n)/a(n)^2 of order n^(3/2). Photons have n^3. I found no attempt with such a p, in the thread or by search in `record/`.\n- It falls short for two reasons. No way to prove it is named; it is the gap at fixed coupling in other words. And to start the iteration one needs a_beta(n) <= C n^(-q) with q > p. The best proved power is 0.2151 (F/heat170i.md:7-24).",
  "**c. Doubling with the right power (entry «doubling»).** The test is a(2n) <= K n^p a(n)^2 for late n. Round 129i named it with 0 < p < 3 (F/sources129i.md:28). Round 132i narrowed it to p < 1/11. Then it was found false for p < 3/2 and retired (F/entropy133.md:112, F/dispersion138i.md:3-16).\n\n- The right range is 3/2 <= p < 3. A gapped theory with an ordinary particle has a(2n)/a(n)^2 of order n^(3/2). Photons have n^3. I found no attempt with such a p at large beta, in the thread or by search in `record/`.\n- It falls short for two reasons. No way to prove it is named; it is the gap at fixed coupling in other words. And to start the iteration one needs a late period n with 2^p K n^p a_beta(n) < 1. The best proved power is 0.2151 (F/heat170i.md:7-24), so for p >= 3/2 no such period is known."),
 ("then any small gain, x(2n) <= K (n/L)^(-g) x(n)^2 with some g > 0 at one physical length L, would give the gap.",
  "then any small gain would give the gap: x(2n) <= K (n/L)^(-g) x(n)^2 for all n >= L, with some g > 0 and one physical length L."),
 ("«doubling» (corrected power), «endpoint», «terminal» (earlier periods).",
  "«doubling» (corrected power), «endpoint», «terminal» (earlier periods), «twowindow», «digits», «count»."),
 ("The other entries were refuted, replaced, or have no next step.\n",
  "The other entries were refuted, replaced, or have no next step.\n\nAs a cross-check I listed every passage in F/*.md that starts with \"Next\" (about 350 passages, `work/sweepH/nextpass.py`) and read the beginning of each. Apart from entry «oneform», I found none that comes with a method for an estimate that is false for photons.\n"),
 ("Those in S are the last steps of the entries «logheat», «noise», «signed», «seams», «oneform», «terminal», «faces» and «noisefield».",
  "Those in S are the last steps of the entries «logheat», «noise», «signed», «seams», «oneform», «terminal», «faces» and «noisefield»."),
 ("- About 3,850 of the roughly 3,900 argument files. I opened a file only where a decision or an answer above depends on it.",
  "- Most of the roughly 1,900 text files with arguments (F/*.md; the folder has about 3,900 files with scripts and outputs). I opened about 70 of them, where a decision or an answer above depends on them. Of the others I read only the beginning of the passages that start with \"Next\"."),
])
