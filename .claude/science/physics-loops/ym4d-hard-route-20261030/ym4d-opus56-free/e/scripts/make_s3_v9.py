# builds work/section3-v9.md from work/section3-v7.md (credits corrected, map of criteria added)
import io,sys
src=io.open('work/section3-v7.md',encoding='utf-8').read()

def cut(s,start,end):
    i=s.index(start); j=s.index(end,i); return s[:i],s[i:j],s[j:]

# ---------- 3.0 ----------
new30='''### 3.0 Who did what

**As a kind of statement, almost nothing here is new. The record has criteria of this kind several times, partly in stronger forms, and I found most of them only after my proof was
written. Two earlier versions of this file claimed too much.** Section 3.7 lists them side by side.

- *The idea* is Section 7 and Appendix E of Kai Xu, arXiv:2612.20720, written for N = 1 super Yang-Mills: apply the local generator of
  a symmetry to its own density, let the energy band shrink to a positive limit, and turn "small" into "zero". The last step, from "the density vanishes below e" to "no
  spectrum below e" on the whole Hilbert space, is also in his Section 7.
- *The version without supersymmetry* is in the record three times: Theorem J (record/ym4d-fresh-attack-b-astra63/build.md, lines 795-908), Theorem 1019
  (record/ym4d-fresh-attack-astra63/build.md, section 576) and part CXXVII of record/ym4d-method-transfer-astra63/transfer.md (from line 15759). They do not come from Xu: the first run says that it
  found his paper later (its line 4623), and the other two files do not cite it.
- *The step from operator norms to one vacuum two-point function* (Theorem VT below) is in the record twice: Theorem AQ of run 2467 (first of these files, lines 3427-4026) and parts CCXLI to CCXLIII of run
  2456 (transfer.md, lines 29437-29700). The second uses the spin-two part alone and gives a gap 1/(4R) from one window of distances up to R. Neither was refereed. The proof below follows AQ.
- *One distance or one temperature* is also on record: (2411) and (2410) in run 2456, and Theorems 1022, 1662 and 1731 in run 2453. The last two have been checked by a second model (row 2480 of FINISH.md). The
  plans of 18 to 23 December (rows 2498 to 2585) use criteria of this kind as their targets.
- *Mine:* the check of the chain AL-AQ, by me and by a referee (section 11); a shorter proof in one piece, from hypotheses that are listed in 3.1; the stability statement (Corollary 4), which I did not
  find in the record; the variant with one temperature in 3.6; the table in 3.7; the version of section 10. The interval (0, 1/(2R)), where AQ has (0, 1/(4R)), comes from
  Xu's last step with the momentum in place of the energy. It has a price: (N) is needed for p_j on the whole Hilbert space and (G) for all fields, while the record needs them only
  on the closed span of the polynomials in the p_j applied to Omega. (With that weaker input the factor 2 cannot be avoided: for a free scalar field of mass m this span contains only even
  numbers of particles, so it starts at 2m.)

'''
a,old,b=cut(src,'### 3.0 Who did what','### 3.1 Setting')
src=a+new30+b

# ---------- Corollary 2 note ----------
o='''**Corollary 3 (a power law decides; the record's (AQ.1)).**'''
assert src.count(o)==1
n='''(The power t_0^{-8a} instead of t_0^{-8} is a real loss of this proof. It comes from distances shorter than t_0, where t^8 S(t) might be large. The record's (2411) claims the statement without any loss; see 3.7.)

'''+o
src=src.replace(o,n)

# ---------- crux paragraph ----------
o='''Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. It has three
costs. It needs the two-point function for all large volumes, where Phi needs one box. It needs the continuum theory as input. And the threshold is absurdly small.'''
assert src.count(o)==1
n='''Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. (The record's sharpest
forms, with the same threshold at every distance and without any loss, are in 3.7. They would replace the right side by a constant times t_0^{-8}.) It has three
costs. It needs the two-point function for all large volumes, where Phi needs one box. It needs the continuum theory as input. And the threshold is absurdly small.'''
src=src.replace(o,n)

# ---------- remarks 5 and 6 ----------
a,old,b=cut(src,'5. The record continues from AQ to GD','### 3.6 One temperature is enough')
new56='''5. Run 2467 continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AY, BC, BD, BN to BR, the end of GC and GD, parts of BS to CF, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look
   like on long windows of scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either. Runs 2453 and 2456 come to
   the same end by other ways.

'''
src=a+new56+b

# ---------- 3.6 ----------
a,old,b=cut(src,'### 3.6 One temperature is enough','*Definitions.* Take the Wilson lattices')
new36='''### 3.6 One low temperature: a variant with fewer inputs

This puts the crux into the language of the brief, the partition functions of the original Wilson lattices. A bound that grows like the volume of the box is good enough, if its coefficient is small at one low temperature.

*Credit.* That is on record. Theorem 1731 of run 2453 derives a gap in every vacuum sector from Pi(t) <= eps at one t together with a condition on the pressure at shorter times; row 2480 reports a second-provider check of it, conditional on
the package of averaged null energy inequalities in sections 859-908 of that run, and also the statement that this hypothesis is strictly weaker than Phi <= 1/100. (Pi(t) = t^4 p_1(t) there is t^3 f(t) here.) The unreviewed (2410) of run 2456 needs no condition
on shorter times. An earlier version of this file presented "one temperature is enough" as new. That was wrong. What this section has to offer is a shorter way to a weaker statement: from a power saving at one temperature, by
sections AT to AW and BN to BR of run 2467 (lines 4119-4470 and 6006-6333 of its build file) and without null energy inequalities. I found no such statement in the parts of the record that I read. Nobody has refereed those sections. I re-derived AV (an exact inequality on the
lattice) and AW (a local test for a gapless sector), and I read AT, AU and BN to BR.

'''
src=a+new36+b

# ---------- end of 3.6 ----------
a,old,b=cut(src,'and the right side grows like the volume.','*What it does not do.*')
new36e='''and the right side grows like the volume. So (P) is a weaker input than the inequality in the brief, and it still gives a gap if the construction and the cited sections are right. (Row 2480 of the record makes the same comparison for Theorem 1731.) The second test in the brief ("a bound that
grows with the box does not count, however slowly it grows") is right for Phi. For a criterion on the density it is too strict: the total number of excitations in the box may be large, only their density must be small. *U(1) test:* photons have
F(t;P^3) >= (pi^2/45)(P/t)^3 at every t, so (P) fails there. The step that uses this is (C), the lower bound for the pressure of a gapless sector.

'''
src=a+new36e+b

# ---------- 3.7 ----------
new37='''
### 3.7 Map of the one-scale criteria, and which one to use

I found no file of the record that puts these criteria side by side, and FINISH.md names only some of them. All of them are about the continuum theories constructed in November, all have thresholds that exist but are not computed, and all are, up to constants, equivalent to a gap. "Run 2453, 2456,
2467" are the files record/ym4d-fresh-attack-astra63/build.md, record/ym4d-method-transfer-astra63/transfer.md and record/ym4d-fresh-attack-b-astra63/build.md.

| Where | What has to be small | Conclusion | Loss | Checked by |
|---|---|---|---|---|
| Run 2467, AQ (lines 3427-4026); Theorem VT | the two-point function S of the momentum density at all distances, with weight, at one scale R | gap 1/(4R); 1/(2R) here | none | me, referee C: no failing step |
| Corollary 2 above | S at **one** distance t_0, by a power | gap of order t_0^{-a} | a power | me |
| Run 2456, (1698) to (1704) (lines 29437-29650) | the mean R^{-2} int_0^R t^9 Z(t) dt of the shear two-point function Z, at one R; also for the mixture of sectors | gap 1/(4R) | none | nobody. I read it and found no failing step, but did not check what it imports |
| Run 2456, (940) and (953) (lines 17216, 17382) | the operator norm t^4 ||e^{-tH} T_01 e^{-tH}|| at one t | gap 1/(8t) | none | nobody |
| Row 2576, (8.1) to (8.8) | y(t) = t^5 (two-point function of the curl at distance 2t)^{1/2} at one late t | gap | exp(-C (log t)^{1/2}) | Carbon, row 2578 |
| Run 2453, Theorem 1731 (line 55128) | the pressure Pi(t) at one t, plus a condition on the shorter times | gap of order 1/t in **every** sector | the condition on the past | Carbon, row 2480, conditional on sections 859-908 |
| Theorem P in 3.6 | the pressure at one t, by a power | gap in more than half of the sectors | a power | me |
| Run 2456, (2411), (2412) (lines 42934, 42944) | t^8 X(t) <= c_2 at **one** t, X the shear or spin-two two-point function; or liminf k^8 r_k = 0 for ratios r_k of ordinary plaquette correlations | gap c_1/t; almost surely for r_k | none | nobody; needs (2397) and (2400) |
| Run 2456, (2410) (line 42925) | t^3 times the free-energy density at **one** inverse temperature t | common gap of order 1/t | none | nobody; needs (2397), (2400) and the thermal input (1881), SU(2) |
| Run 2456, (2460) and (2462) (lines 43843, 43907) | the distance of a moment A of the trace of the stress tensor from its ultraviolet value 31 dim G/(12960 pi^5) | gap if and only if equality | none | nobody |

*What I checked of the last three rows.* (2405) to (2411) follow from (2397), (2400), (1698), (1796), (1881) and (2212); I re-derived those steps and found no failing one. I did not check (2397) and (2400) themselves, nor the null-plane calculus from line 23,000 on that they
rest on. One consistency check of the numbers, by my own calculation: the three probabilities 31/36, 11/36, 1/6 in (2424) are half of a/c = 31/18, 11/18, 1/3, the known values for a free vector, a Dirac fermion and a scalar, that is, the limits of the collider bounds.

*Why a loss appears, and why null energy removes it (ARGUED).* Between the ultraviolet scale and t the strength of the stress tensor, t^8 S(t), could in principle rise to a large number M^2 before it falls. Divide p_j by M. Then the rotation identity reads [B, p] = p/M: the rescaled field
almost commutes with its own charges, as in a large-N theory, where the stress tensor divided by N becomes a generalized free field. No local argument excludes such a regime, because it exists. What excludes it in an asymptotically free theory with few fields is a
monotonicity theorem: the number of degrees of freedom cannot grow towards the infrared. So a criterion without loss needs an a-theorem at finite scales together with the positivity of null energy, and that is what (2397) to (2462) set out to prove. The elementary proofs (Corollary 2, row 2576,
Theorem P) stop short of it for this reason.

*Which one to use.* If (2397) and (2400) hold, the crux takes its simplest form so far: **one number at one physical scale, in the vacuum or in the thermal state, below a fixed constant.** FINISH.md works with the weaker (8.2) of row 2576, and I found no file outside run 2456 that cites (2405) to (2412). So
a referee for (2366) to (2400) would pay off more than another sharpening of the elementary proofs. None of this touches the real difficulty. Every row of the table fails for a photon and for a Banks-Zaks theory at every scale, and no row says why pure SU(2) is different.
'''
src=src.rstrip('\n')+'\n'+new37
io.open('work/section3-v9.md','w',encoding='utf-8').write(src)
print(len(src))
