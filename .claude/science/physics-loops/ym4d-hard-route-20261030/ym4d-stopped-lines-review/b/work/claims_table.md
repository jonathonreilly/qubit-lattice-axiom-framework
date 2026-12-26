1. Rows 2417/2420. What: Cancelling the seed against interacting exteriors
   Claimed stop: `cmtev-crux-gpt-6.2-astra.md` L433; check L219
   Claimed reason: (12) is equivalent to SeedSA
   Claimed verdict: Rightly stopped

2. Rows 2299/2306, 2300/2307, 2319. What: Ultraviolet anchor; bounded number of slow levels; removal of nonzero momenta
   Claimed stop: `cmtek-uvanchor.md` L377; `cmtek-checkuvanchor-astra62.md` L177; `cmtem-spatial-trace.md` L234–240, L340
   Claimed reason: Finished (2319 checked in row 2441); the zero-momentum target is equivalent to a cutoff-uniform gap on the fixed cube
   Claimed verdict: Results, not stopped lines. They are the strongest inputs in this part

3. Rows 2203, 2238, 2239, 2245/2260, 2274, 2279/2280, 2289. What: What a seed gives for the continuum theory; neutral purity
   Claimed stop: `cmteg-neutralcoh-opus.md` L395; `cmteg-thermal-opus.md` L472; `cmtej-checkoneneutralphase.md` L242
   Claimed reason: Consumers proved and checked, conditional on the seed; purity bounds from labels alone fail
   Claimed verdict: Consumers finished; the input is the seed

4. Rows 2437/2441 (2440 stopped and replaced by 2441). What: Nonzero momenta excluded on aligned shapes; neutral projected sum plus a twist floor (31)
   Claimed stop: `cmtew-crux-gpt-6.3-astra.md` L684; check L374
   Claimed reason: (31) is equivalent to SeedSA over sides; its twist floor was tried in row 2482 and holds only on weakly coupled cubes (`cmtey-crux-fable.md` L616 on)
   Claimed verdict: Rightly parked: the strongest form of the seed so far, no mechanism for it

5. Rows 1942. What: Certificate tool for one periodic seed box (K3)
   Claimed stop: `gap-k3-tool-fable.md` L454
   Claimed reason: About 2^97 amplitudes for the smallest useful box
   Claimed verdict: Rightly stopped

6. Rows 2301, 2315, 2321. What: Aligned twists: from four neutral bounds to the odd flux sum (FUS)
   Claimed stop: `cmtek-aligned-twists.md` L584; `cmtel-integer-aspects.md` L333; `cmtem-twisted-pair.md` L539
   Claimed reason: Needs the odd short-time weights below K theta_2^0 with K < 2647/35287; proved for beta <= 2^-20
   Claimed verdict: Rightly parked. The one step named in 2315 (trial states from twisted odd eigenvectors, `cmtel-integer-aspects.md` L305) was tried in 2321 and loses its whole norm (`cmtem-twisted-pair.md` L539). It would still need the neutral bounds

7. Rows 1955/1961, 1962/1965, 1963/1966. What: Transported Gaussian domination (GD-T) and the interacting return
   Claimed stop: `gap-gdt-fable.md` L761; `gap-return-fable.md` L306; `gap-return-astra62.md` L778
   Claimed reason: One step proved, many steps not; Theorem BUMP shows the three listed properties cannot give the return; restricted returns live on exponentially rare fields
   Claimed verdict: Rightly stopped

8. Rows 1953/1958, 1959/1960. What: Classes that could carry a weak return
   Claimed stop: `gap-wpar-astra62.md` L391; `gap-wpar-class-astra62.md` L411
   Claimed reason: No class with fixed range and o(y) remainder returns in one step. The check (`gap-wpar-class-astra62-check-opus.md` L135–139) lists what is not excluded: range growing with y, order-y tails, release-only entry, other blocks, continuous families
   Claimed verdict: Rightly stopped for the gap; the stated exceptions remain open for the weak end only

9. Rows 1973. What: Rectangle estimate (P-AR) for the Wilson law
   Claimed stop: `gap-par-wilson-astra62.md` L20, stopped by the lead after about 13 minutes
   Claimed reason: Check 1972, correction 3: the class fails whichever way (P-AR) goes
   Claimed verdict: Rightly stopped: its only consumer is dead

10. Rows 2016–2019. What: Carbon planar covers (fixed-coupling end at 0.492 for the wide family, 1/2 for the 12-square family) and Neon's evaluation
   Claimed stop: `gap-crux-carbon3-check-a-astra62.md` L559; `gap-approach-eval-neon.md` L290
   Claimed reason: Fixed bare coupling; overtaken by 0.816
   Claimed verdict: Rightly stopped

11. Rows 2435, 2438, 2439 (then 2446–2450). What: Slice estimate (T) at b = s = 17/20
   Claimed stop: `cmtex-slab-check.md` L226–230; `cmtex-slice.md` L1068; `cmtex-slice-r2.md` L315; `cmtex-slice-check.md` L366
   Claimed reason: Needs the cumulant bound (E-b), M_E <= 0.01096; no further dispatch in that phase
   Claimed verdict: Unclear, precise, fixed coupling. Its Wilson use also needs a comparison of the two shapes that was not established (`cmtex-slab-check.md` L230). No use for the gap

12. Rows 2121. What: Carbon's decimation on the complementary colour pair
   Claimed stop: `gap-decim-carbon.md` (78 lines, no RESULT line); stopped at the account limit
   Claimed reason: Budget stop. Its own criterion already fails in the written part
   Claimed verdict: Stop improper in form, but nothing to reopen

13. Rows 2247/2265. What: One-link neutral far response (14)
   Claimed stop: `cmteh-nexitc-astra62.md` L647; `cmtei-checkblocktest-opus.md` L167
   Claimed reason: Two-child propagation holds, but (14) is probably false at the calibrated couplings: an odd channel has positive weight
   Claimed verdict: Rightly stopped

14. Rows 1928/1931. What: Transport step for the literal Wilson weight at 0.4838
   Claimed stop: `gap-middle-tr-input-astra62.md` L244
   Claimed reason: Step of width 2^-73 proved; (VIR-band) from 1/25600 to 11/5 open; fixed cube only
   Claimed verdict: Rightly stopped (passed later by the 0.816 endpoint)

15. Rows 2142/2152/2154, 2153. What: No Fisher zeros near [0, beta_0], then the cubic seed at beta_0
   Claimed stop: `panel-fable-2142.md` L216; `gap-fz-astra62.md` L218
   Claimed reason: Zero-free region proved only inside the polymer range (353/500, later 0.816)
   Claimed verdict: Rightly stopped; on the calibrated family it needs a zero-free strip of half-width 11/(6 pi) = 0.584 at every large real part, with no slack (section 2, note N1)

16. Rows 1933–1936, 1938/1939. What: (WRAP), (WRAP-H): wrapping large-field histories in the account
   Claimed stop: `gap-wraph-fable.md` L500; log row 1939 (check: fails as a reduction to Prop. 8.6 alone)
   Claimed reason: Needs an ultraviolet proposition of the account that is itself unproved
   Claimed verdict: Rightly stopped: the checked anchor (2299, 2306) supplies the pressure bound without it

17. Rows 2126. What: Branched-surface repair at 13/20
   Claimed stop: `gap-branch-repair-opus.md` L206
   Claimed reason: Exact odd-cycle quantity 0.402 above its limit 231/1000
   Claimed verdict: Rightly stopped

18. Rows 2349/2351. What: Joining and splitting large-field hulls at the cuts
   Claimed stop: `cmteu-cut-hulls.md` L341; `cmteu-check-cut-hulls.md` L160
   Claimed reason: Claims hold; summability of excursion odds (P) is open because the floor clauses chain_tail and log_powers are not at the needed constant on the fixed table
   Claimed verdict: Small bounded item (section 1.1, S1); pays only the sparse-mark part

19. Rows 2313, 2320/2323, 2324. What: Pressure anchor for the October family
   Claimed stop: `cmten-pinned-cuts.md` L252, L270; stop in `cmteq-owner-decisions-neon.md`, Q2
   Claimed reason: Only the finest step is reduced to a signed slow covariance; later steps and the coarse integral stay open
   Claimed verdict: Rightly parked: the other family already has the anchor

20. Rows 1947/1950, 1948/1952. What: A property of 4D SU(2) Wilson that the gapless or deconfined twins lack
   Claimed stop: `gap-select-fable.md` L628; `gap-select-astra62.md` L970
   Claimed reason: A separating property exists (commutator of loop transports), but a fourth twin family also has it
   Claimed verdict: Rightly stopped: separation alone is not a proof step

21. Rows 2330/2334, 2336. What: High-energy part of the trace and the complement of the slow levels
   Claimed stop: `cmtep-check-crux-carbon.md` L228; `cmteq-low-energy-complement.md` L145
   Claimed reason: High-energy part paid; what remains is the electric half plus the neutral low levels at a physical side past the crossover
   Claimed verdict: Rightly parked: the remainder is the seed

22. Rows 2252/2263, 2261, 2295. What: Neutral event estimate through bare log-affinity; small-ball bound (S1) for one inversion-odd channel
   Claimed stop: `cmteh-nexito-astra62.md` L206; `cmtei-boxgap-astra62.md` L200; `cmtej-odd-susceptibility.md` L255
   Claimed reason: (9) is equivalent to the neutral gap on four boxes; (S1) treats one of many neutral channels
   Claimed verdict: Rightly parked

