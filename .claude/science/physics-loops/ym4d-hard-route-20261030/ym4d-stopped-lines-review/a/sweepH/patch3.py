def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)

newA='''**a. One inequality on a finite box (entry «oneform», OL97c).** This is the only last step in the thread that is an explicit inequality with a stated first move. Nobody tried it. It is false for photons. So it needs a closer look. I expect that it is false for SU(2) at large beta as well. Then it cannot supply the estimate.

- What it asks. If the inequality holds for all boundary values, then for every local source F the response L^(-1)F of the local Langevin dynamics has a gradient that decays like e^(-h j) in the time direction, on all large tori ((5), F/outside97c.md:60-64). That is more than decay of the correlations.
- Why I expect it to fail at h = g a. The topological charge is almost conserved by this dynamics. It can spread. It disappears only when an instanton shrinks to the lattice size. The usual semiclassical count gives about a^(22/3) such events per site and unit of dynamics time, that is a^(10/3) per physical volume, up to powers of beta. The inequality needs a rate of at least about beta h^2, that is a^2. Since 10/3 > 2, it fails for every g > 0 once beta is large. The largest h it can reach is about a^(5/3).
- In detail: put A = gradient of the slowest mode of L into (4) (F/outside97c.md:48-52). The part without the time tilt is the rate of that mode. The tilt subtracts about beta h^2. The weaker form with the constraints (11) does not take this field, but it still implies (5), and (5) fails for the same reason.
- The thread did not see this. Its control is a Gaussian chain (F/outside97c.md:179), which has no such charge.
- Check on a model that can be computed: a ring of planar rotors with a nearly conserved winding number (`work/sweepH/rotor.py`). At beta = 10 the true decay rate is 0.053, but the inequality can hold only for h below about 0.0006. At beta = 4 there is no conflict yet.
- Status: an argument, not a proof. I took the semiclassical count from memory. The record has the same expectation for single-link updates, marked as a guess (record/library/gap-purity-strategy-mine-fable.md:130).
- The same objection applies to every plan that asks for a spectral gap or exponential decay of a local (single-link) dynamics at rate a^2 on tori. It does not apply directly to the sibling CP57 (3), which only uses time sums of row readings. These are even under time reflection, and the charge is odd. But for CP57 no way to build the field it needs is named: {{F/critic57.md|90|No implication here produces that estimate.}}

'''
rep('rest.md',[
 ("I compared the last named step of every entry with your two conditions: (1) specific, untried, and with a way to do it; (2) an estimate at large physical distance that is true for SU(2) and false for photons. No step meets both. The steps fall into two groups.",
  "I compared the last named step of every entry with your two conditions: (1) specific, untried, and with a way to do it; (2) an estimate at large physical distance that is true for SU(2) and false for photons. No step meets both. One step comes close in form: entry «oneform», an explicit inequality that nobody tested. I expect it to be false for SU(2) at large beta (point a below). The other steps fall into two groups."),
 ("«purity», «bj» (first step), «tp142», «ratios» (bound on A), «doubling» (corrected power), «endpoint».",
  "«purity», «bj» (first step), «tp142», «ratios» (bound on A), «doubling» (corrected power), «endpoint», «terminal» (earlier periods)."),
 ("«stopped», «inverse», «holes», «polar», «cells».\n",
  "«stopped», «inverse», «holes», «polar», «cells», «faces», «noisefield» (fixed noise).\n"),
 ("**a. First heat crossings b_j (entry «bj»).** This is the cleanest formulation in the thread.",
  newA+"**b. First heat crossings b_j (entry «bj»).** This is the cleanest formulation in the thread."),
 ("**b. Doubling with the right power","**c. Doubling with the right power"),
 ("**c. Two raw ratios","**d. Two raw ratios"),
 ("**d. Redrawing one time slab","**e. Redrawing one time slab"),
 ("**e. One band of momentum","**f. One band of momentum"),
 ("**f. Centre twist after","**g. Centre twist after"),
 ("**g. Contraction over one physical block","**h. Contraction over one physical block"),
 ("**h. Two separated cubes","**i. Two separated cubes"),
 ("**i. Zeros with signs","**j. Zeros with signs"),
 ("**j. Shear test","**k. Shear test"),
 ("gap-newmath-astra62-max3-check-fable.md:157","gap-newmath-astra62-max3-check-fable.md:159"),
 ("and the survival of a low level at b_j (point a).","and the survival of a low level at b_j (point b)."),
 ("F/returns172i.md:26-34","F/returns172i.md:28-37"),
 ("F/mixcritic46.md:12-30","F/mixcritic46.md:7-21"),
 ("## 5. Results without hypotheses\n",
  '''**More open items outside these 13.** The companion files have open items of their own. `parts/gap--slow-sectors.md` has 17 (S:772-831). The small part files of rounds 128-139 have 28 more. Most repeat joint-heat, force-rate or matched-edge. Those in S are the last steps of the entries «seams», «terminal», «faces», «noisefield», «signed» and «oneform». Only one of them, local-Hessian (S:781), offers a concrete test for a clause that carries the gap. That is entry «oneform». `history/gap-through-ar60.md` has 76 open items. It is frozen at round 60, and I did not compare each of them with the later files.

## 5. Results without hypotheses
'''),
 ("- `parts/gap--slow-sectors.md`: lines 390-1070 only by key words and first sentences.",
  "- `parts/gap--slow-sectors.md`: lines 390-835 only the first 500 characters or so of each paragraph; lines 835-1070 (requests to checkers) only first sentences."),
 ("in full; `history/gap-through-ar60.md`.","in full; `history/gap-through-ar60.md` except its open items and lines 940-1000."),
 ("I ran no numerical experiment; the scripts in `work/sweepH/` only search text and compare quotations.",
  "I ran one small calculation (`work/sweepH/rotor.py`, section 3, point a). The other scripts in `work/sweepH/` only search text and compare quotations."),
])
rep('sum12.md',[
 ("- **An obstruction read more widely than proved:** no clear case.","- **An obstruction read more widely than proved:** no clear case in the texts I read."),
 ("- **A failure of one method taken for a failure of the goal:** no case.","- **A failure of one method taken for a failure of the goal:** no case in the texts I read."),
 ("- **No reason given:** entry «bj».","- **No reason given:** entries «bj» and «oneform». Both were simply not taken up again."),
])
rep('data1.py',[("gap-newmath-astra62-max3-check-fable.md:157","gap-newmath-astra62-max3-check-fable.md:159")])
rep('data3.py',[("I expect it to be false at large beta, for a reason the file does not mention. See section 3, point a.","I expect the inequality to be false for SU(2) at large beta, for a reason the file does not mention (the topological charge is almost conserved by the local dynamics). See section 3, point a.")])
