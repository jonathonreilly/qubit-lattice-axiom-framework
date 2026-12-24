import io
p="work/pass2/R18.md"
s=io.open(p,encoding='utf-8').read()
a="**Errors found in the note by the checks and confirmed by reading:** (2.4) normalisation;"
assert s.count(a)==1
b='''**Items left standing by the checks and used by nobody (4, 6, 9, 14, 15, 16): is any of them worth picking up for the limit? No.**
Item 9: (5.2) and (5.3) are "exact at every coupling" (2017 L107-L108), so they fit any blocking step that must subtract one scalar in all 64 twisted pairs. But they are an identity of the centre and carry no decay; the only decay, (5.4), needs beta <= 0.380.
Item 14: (8.3) bounds the variance of the action GIVEN the other three colours, for every beta and every twist. The fluctuation of the conditional mean is not bounded, so nothing follows for the full variance or for the defect; the same bounds hold for U(1) with one angle per link.
Item 15: a sign at one configuration of one curve. Items 4, 6, 16: fixed bare coupling near 1 or below.

'''
s=s.replace(a,b+a)
s+='''
## Candidates

**None.** I looked at every open item of the 13 notes, at the 64 inventory entries and at the items that the six checks reopened. No item meets all the conditions of the brief. The ones that come closest are below, each with the condition that fails.

## Near misses

**(a) The marked transfer of row 1968 (inventory G9; stopped as row 1974, F:2059).** `gap-direction-astra62.md` L108-L217, checked in 1971 and 1977. PROVED on the calibrated cubes at physical size: the neutral transfer splits into positive outcomes; with probability tending to one every half-side cube contains a complete four-link erasure (L160);
each link column is cut in every time window of n^tau steps, 2 alpha < tau < 1, which is a vanishing physical length (L166-L176); the low-energy band concentrates on one common projection for all small cubes (13b). The marks vanish for U(1). Left open by check 1977 L104: estimates that use the unmarked dynamics, the conditional mean
of the seam ratio R given the readings, bounds in expectation, kernels at crossed end points, the spectrum of T against the projections, ExpClusters. Nobody returned to it.
*Conditions that fail:* precision. No inequality is written for any of these uses. The note itself says "Neither count bounds the total weight of these paths" (L172) and "It places no bound on the dimension inside $H$" (L204); the check adds that the range is infinite-dimensional and that E[R | readings] has mean exactly the purity, so that use is the seed again.
*Kill test:* U(1) fails the hypotheses, which is good. But every step holds in 5D SU(2) at weak coupling (the check, section 6), where no gap is expected. So marks alone cannot give a gap. To revive this line someone must first write one inequality that uses the unmarked law and is false in 5D. I could not find one.

**(b) The rank sign (10) of `redo-2022-8.md` L179-L185 (inventory K8, G1; row 2396, check 2415).** At the split median the averaged joined-minus-split Haar sign must be nonnegative on the calibrated cubes. It is precise, calibrated and at physical size, and nobody tried to decide it. *Condition that fails:* it is one necessary case (the median) of a rank
bound that implies purity >= 3/4; the bound "must hold at every retained rank" (L185). So it is a stronger form of the neutral seed. As a REFUTATION target it is meaningful: a negative average "at one rank would reject (1) for that cube" (L185). That would close the rank line, not open anything.

**(c) The signed two-period term (inventory S10; `open-registry.md` L1020, TWO-PER).** Precise and calibrated. *Condition that fails:* not a renamed seed but more: "strictly stronger than the target".

**(d) The thermal slope bound VIR-DOWN (inventory K5; `open-registry.md` L1028).** Precise, calibrated, false for the free photon by design. *Condition that fails:* it is the order-one coupling step of the seed. The record has moved to other forms of the same missing fact: (ACT), equivalent to a seed at every coupling of a compact range (check 2573, F:2681),
and line R-2583, a bound on the speed of the occupied levels (rows 2583-2586, 2589, running). If anything is done here it belongs to that line, not to a revival of K5.

**(e) The return estimate from SU(N) to SU(2) (inventory N1; `gap-purity-direction2-astra62.md` L31).** |log Z_0(s) - log Z_{N,1/2}(s) - c_K s| <= delta/3 at s = u, 2u. Precise and calibrated. *Condition that fails:* it needs the SU(N) statement as input, and row 2535 finds that the finite-box seed at large N already contains the gap there (by hand, unchecked).

**(f) Locality (2), now (★) of `redo-2022-9.md` L101 (inventory G1; row 2397, check 2416).** PROVED there: the shell responses are square summable, uniformly in the cutoff (L13, L104). Missing: one common exponential rate. *Condition that fails:* that rate is the gap. The proved half holds for U(1) too ("Summability allows algebraic tails", L104).

**(g) A finite certificate with coverage (inventory G8; check 2026 L35).** "F1757 permits symbolic bounds, induction and finite certificates with coverage." The coverage would be a comparison of two cutoffs at one fixed physical size with an explicit rate; then one verified box would do. *Conditions that fail:* the comparison alone is an ultraviolet statement and true for
U(1), and the box is far too large to verify (`gap-constraints-max.md` L107: more than 3 x 10^5 links). Its nearest live form is X-2583 (row 2587, dispatched), which works at growing sides, not at a fixed physical size.

**Killed while reading:** the quarter-star concavity (2016 L578; true for U(1), see above) and the flux test of row 2019, Rank 1b (the Gaussian photon decides it, see above).
'''
io.open(p,'w',encoding='utf-8').write(s)
print("ok",len(s.split('\n')))
