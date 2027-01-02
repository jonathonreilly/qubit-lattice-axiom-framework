
## Table check

Checked against `review.md` as it stood on 23 December at 20:16. I kept a copy, `work/pass2/R36/review-snapshot2.md`, because the file was being edited while I read. "S L…" is a line of that copy.
Read there: L1-300 (sections 1 to 1.4, and 1.5 up to the start of check B), L600-665, tests T2 and T8, and the table rows of my 15 notes. The other tests and table rows I did not read.
B53, T56 and T63 are the short names of `review.md`. "Author only" means that no other model has checked the claim.

**No correction below changes a verdict.** Five statements are wrong, seven are too strong or too weak, and ten entries miss something.

### Wrong

1. **Section 3, row 2309 (S L792): "what they leave is again the seed".** The note asks for its bound "at one fixed aspect" m, and m is free (`cmtel-cylinder-splitting.md` L229). By its L25-30 this is equivalent to a first level of the D^3 box that stays away from zero along the cutoffs. A free massless field passes it for large m (L32). So it is weaker than the seed.
   It has been claimed done since: T56 (172) L3733-3737 and (548) L10283-10286; B53 Theorem 349 L13020-13023 and Theorem 475 L16541-16543 (author only). T56 L9963 draws the same conclusion for row 2319 and adds "This says nothing comparable about \(m=1\)". Only aspect one with a small constant is the seed. "Rightly parked" stands.
   In the same row, "The part seen by the grid is bounded uniformly" is too weak: by (3), L88-93, it is smaller than every power of 1/D.

2. **Section 3, row 2271, 2287, 2291 (S L788): "or need beta <= 1/(96 D^4)".** That range belongs to another statement, the volume doubling of row 2291 (`cmtej-neutral-volume.md` L5, L220). For the loss inside the bins, row 2287 has fixed 0 < beta < 1/18 and large even D (`cmtej-neutral-resolution.md` L150-159, L228). The factor 32*7689 and the statement on free photons are right.

3. **Section 1.1, new table, third row (S L171): "The conclusion is the neutral half in a weak form".** The conclusion is (9) of row 2252 with a free constant h. Row 2262 says of exactly this: "With h and r' free, this statement is scale-blind. It does not carry the gap." (`cmtei-boxgap-fable.md` L124-125, see also L132-140). Section 1.2 (S L193) and Item 3, reason (1), have it right: (9) has been claimed since without any stiffness, and it is not enough for the seed. That is the reason the step is no candidate, not that it contains a half of the seed.

4. **Section 3, row 2259, 2262/2284 and others (S L787): "No upper bound on W".** Out of date. The anchor gives a finite bound at every fixed physical size: theta(D) <= C = exp(S_0 r^4/8) - 1 on the full spatial cube (`cmtel-cylinder-splitting.md` L15). The step "p_0 >= e^{-a}" in the proof of Lemma E (`cmtei-boxgap-fable.md` L97) gives the same for all four terms from any bound on Phi_2 (this last step is mine). What is missing is a bound as small as 1/200.

5. **Item 1, reason (3) (S L74): on file as "the sign of one integral".** These words are not in the source. It says "The remaining unit-coefficient claim is the single integrated sign" (`cmtei-su2fluxorder-astra62.md` L185). The content is right.

### Too strong or too weak

6. **Item 3, the open step (S L124): "It is stronger than what row 2298 asks for".** This repeats L186 of the note, and the check corrected it. Only (9) => (14) is proved, and a later text "should say "sufficient for"" (`cmtel-checkwallrunning-opus.md` L237-239). Also "Strictness of that implication is unknown" (`ym4d-exercise-1208/committee-snapshot/codex-M/report.md` L31).

7. **Item 1, Proved (S L62): "For Z_2 and U(1) at every coupling and size (row 2257, Theorem A)".** The proof in row 2257 is right for m = 1. For m >= 2 its pins leave the relative centre signs of the marked slices free. Row 2264 found this and repaired the theorem with link pins (`cmtei-su2fluxorder-astra62.md` L166-172). Both rows should be cited.

8. **Item 1 (S L64-65): "The termwise version and the pointwise version are false".** They are false as statements about every coupling. The counterexamples need a fixed P and a beta above a threshold that grows with P: beta >= L^(32L) with L = 100 P^4 for the termwise version (`cmtei-su2fluxorder-astra62.md` L19-23), and a high power of P for the pointwise one (`cmtei-periodicflux-astra62.md` L94-101, L120-125). At a fixed physical size P is exponential in beta, so nothing on file decides these two versions at beta_K.

9. **Section 1.2, row 2322, 2216 (S L196): "The estimate itself is where row 2322 left it" and "It is one more form of the seed".**
   - Row 2516 took the retained-link form up again (`plan-2514-R-astra63.md`; checked in row 2517, "HOLD 34, FAIL 0", `FINISH.md` L2625). With spatial boxes of growing width w the conditional part is smaller than every power of the mesh ((10), L175-181). The retained links are a fraction O(1/w) of all links (L173), and they still carry the whole reflected response ((21), L372-376): "Thus spatial sparsity and disjointness cannot give any strict contraction of all such overlaps in the norm that enters R" (L388). `review.md` names neither row.
   - T56 makes the moment equivalent to the gap of the phase (L29512), not to the seed. It lives in infinite volume. The note that parked the line counts this in its favour: it "could bypass finite-volume dark states" (`cmteq-owner-decisions-neon.md` L29).
   - Two more runs have the same consumer: `ym4d-fresh-attack-b-astra63/build.md` (AQ.1) L4002-4004 and (AU.3) L4249-4251, and B53 Theorem 1049, L34656-34670.

10. **Section 1.4, row 2216, 2322 (S L242): "One reason stands: the covariance of the retained links is unpaid"; the same in section 3 (S L773).** After row 2516 this is not a separate reason. Up to errors smaller than every power, that covariance is the whole response, so the sentence only says that the decay is open.

11. **Section 3, row 2337, 2340 (S L804): "The reasons given are mathematical and hold as far as they go".** Section 1.4 says otherwise for two of them, and rightly. "no gap consumer" (`cmteq-owner-decisions-neon.md` L26) "no longer applies" (`next-plan-2569-astra63-check.md` L151), and the test for reopening N(r) is the wrong one (S L243).

12. **Section 1, warning about the log (S L41): "Two steps that look open".** Too few. Section 1.2 lists 18 groups, and my 15 notes alone hold six such steps (second table under Candidates).

### Missing

13. **Section 1.2 (S L193) and section 1, point 1 (S L25).** Row 2309 belongs next to 2252 and 2319, see 1. The first proofs are not cited: T56 (172) L3733-3737, for every fixed side r = 2m L^-d, and B53 Theorem 349 L13020-13023. For row 2261: the bound (7) was wanted so that the sign of its word crosses. That follows from T56 (173) L3738-3742 or B53 (790) L12983-12988, with a constant that nobody controls (author only).

14. **Section 1.2 "lists every such case I found" (S L43), but has no row for 2271 and 2287.** The claimed closing of the loss inside the bins is only in section 1.5. Sources: T56 (183) L3947-3951 and (214) L4437-4440; B53 Theorem 461 L16185-16188. They retain coarse links in a time band or a neighbourhood, not on one slice as (8.1) of the note does (`cmtei-neutralslice-opus.md` L438-442).

15. **Section 1.1, new table: two steps of my notes fit its description.**
    - Row 2271: "the coarse-matrix bound" V_pi(B_*) <= 1/(4*7689) at beta_K (`cmtei-neutralslice-opus.md` L444). Not tried anywhere. It is the neutral half of the seed, read on finitely many coarse links.
    - Row 2281: the held text `ym4d-exercise-1208/committee-snapshot/codex-K/brief-neutral-seed.txt`, L10-11, asks for 1 - Tr M and Tr M - lambda_max(M) with a sum of at most 1/3. Never run. It is the neutral half again.

16. **Section 1.2, row 2279, 2280, 2281, 2297 (S L195): right, but it does not say which questions are answered.** They are (EV-STEP) (`cmtej-neutralprop.md` L232) and the selected phase (`cmtej-checkneutralprop-astra62.md` L86). `cmtev-skeleton-r1.md` L105 still has the second as open. Two sources are missing: T63 Theorem 49, L6446-6457 (every finite centre, no choice of branch), and Theorem N of `opus56-free-b.md` L152-155 (row 2570, not checked). The constant 50/9801 of row 2281 stays open: "I did **not** get this particular constant" (T63 L7903).

17. **Section 1.4 (S L243) and section 3 (S L789), row 2281/2297: right, with two gaps.**
    - The clause for reopening has a second half: "or if a new-model crux builds a neutral-only route needing follow-up" (`cmteq-owner-decisions-neon.md` L16). T63 Theorems 47 to 49 are arguably such a route, by a model that arrived after the decision (gpt-6.3-astra, `FINISH.md` L2571). It changes nothing, because that route starts from N(r).
    - The branch condition, row 1161 (13), holds for compact U(1) at every beta (`cmtew-crux-carbon.md` L386-388, checked in row 2433). So a proof of it for SU(2) would say nothing about a gap.

18. **Item 3.** The same bound up to exponential height was proposed on file, as Carbon's Route II (`ym4d-exercise-1208/committee-snapshot/carbon2/B-carbon.md` L186-191). The lines R-opus L232-241, which Item 3 cites, are the refusal of that proposal: "it stops at the top of the band" (L236). Reason (4) already answers it.

19. **Section 3, row 2259 (S L787).** The row does not say what 2259 proved: Lemmas A and B and Theorem GEN, a filter against two-phase countermodels, which weakly coupled U(1) also passes (`cmteh-opencrux-fable.md` L61-62, L163-168). Its remark "There is no slack" (L190) is too strong. Theorem T (rows 1332, 1335) allows every rate below 4.04, against 2.69 (`ym4d-exercise-1208/fable/EXERCISE.md` L477-482, L670). Rule R11 of the campaign quotes the remark uncorrected (`cmteu-campaign.md` L65).

20. **Section 3, row with 2293 (S L738).** Two things are missing. One is the note's own next step: integrate or recode the surviving rungs and bound the boundary law uniformly in the cutoff (`cmtej-compact-block.md` L240). The other is the one concrete case of the "joint reference" that the row calls untried: "A different correlated reference on the surviving rectangular holonomies" (L164). Nobody took up either. Both are ultraviolet, so the verdict stands.

21. **Section 3, row with 2288 (S L779).** The positivity lemma was never checked, though the note asks for a check "before any use" (`cmtej-replica-response.md` L209). Nothing rests on it.

22. **Item 1, what a proof would give (S L82).** The small constant is on file: H <= 1/18003 on one cube is enough (`cmtei-periodicflux-astra62.md` L248).

### Right as they stand

- Item 1: the statement, the stop, reasons (1) and (2), the weaker form and the verdict. I also followed the "second use": (10) of row 2264 with b = P and area P^2 gives pi^2 beta P/2, and (6) of row 1175 allows anything of smaller order than P^2/log P. I found no trace of it on file.
- Item 3: the verdict, all five reasons, the heights and the quotations, apart from 6 and 18.
- Section 1.2, the row with 2275 and 2294, and section 3, the row 2198 to 2317. Note that the target of row 2294 itself (`cmtej-signed-stiffness.md` L15) is among the steps settled later.
- Section 3, the rows for 2257 to 2292, for 2261 and for 2281/2297.
- Tests T2 and T8. T2's "no four-dimensional number in between" is right for measured numbers. For beta = 1 there is a strong-coupling estimate in row 2292 (`cmtej-flux-average.md` L214, marked GUESSED).

## What I did not read

- My 15 notes: read whole, except that I skimmed the guide paragraphs L15, L23, L27 and L31 of 2261, the Lean logs in 2271 (L500-525) and 2297 (L165-217), and the tables in section 10 of 2294.
- The large run files (T56, B53, T63, `ym4d-fresh-attack-b-astra63/build.md`) and `opus56-free-b.md`: headings, searches and the passages I cite, not whole. For every later theorem named here I read the statement and its stated inputs. I did not check the proofs.
- `FINISH.md`: the rows I cite and search results, not whole.
- `review.md`: see the top of the table check.
- I ran no calculation, no Lean and no web search. "Not found" means that searches of all .md and .txt files under `record/` gave nothing. A step taken up under words I did not think of could have escaped me.
