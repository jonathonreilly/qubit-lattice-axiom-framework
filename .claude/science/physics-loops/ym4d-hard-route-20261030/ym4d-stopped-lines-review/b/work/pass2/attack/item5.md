# Sheet 5: a power rate for the limiting pressure curve

Output folder: `work/pass2/attack/item5/`

The line. Rows 2061, 2065, 2070, 2075, 2079, 2081, 2193, 2220, 2233 looked for a comparison of two cutoffs at a fixed physical box size, with an error that
falls like a power of the lattice spacing. It is leaf M2b (UV-RATE) of the skeleton in row 2048 (`record/library/gap-crux-skeleton-combined.md` L729-739, use in L760-766). The line was
stopped by a process rule (log row 2081: "no further reformulation rows"). Later row 2456 claimed the limit itself, but without a rate:
T56 = `record/ym4d-method-transfer-astra63/transfer.md`, Experiments XLVI to LII, L8619-9300; statement (483) at about L9037, its use (494) at about L9203.
Notation there: Phi_2(D; beta) is the Phi of the common rules, d_A(beta) is the box size at which the subtracted log partition function first falls to A (a fixed physical size), Psi is the
limiting function of the physical box size r.

Proposed statement. There are C, p, delta > 0 with
|Phi_2(r d_A(beta); beta) - Psi(r)| <= C r^p d_A(beta)^(-delta) for all r >= 1 and all large beta.

Proposed first step. (a) Redo the induction (462)-(468) for an insertion with zero curvature form with the envelope exp(-delta j) in place of (1 + j/16)^(-2), and the score weight
(1 + s) exp(delta s) in place of (1 + s)^3. (b) Compare the law of one run after d block steps directly with the law of the next run (one more block step from its bare lattice) after d + 1 steps,
at equal running coupling, instead of going through the cold law of the same depth as (474) does. The difference of the two classical actions is then one more insertion with zero form.
The comparison starts at a depth d of order log(beta), and the bare coupling of one run is adjusted so that the two terminal couplings agree.

Claimed use. The seed would no longer be needed at infinitely many cutoffs in boxes of one fixed physical size. One single late cutoff would do, with Phi_2 <= 1/200 in some box of side at most
d_A(beta)^(1 + epsilon). That weakens what an infrared argument must deliver (compare Theorem T of row 1332, `record/library/gap-shrink-box-fable.md` L152-175, and (3) of row 2079, `record/library/gap-uvfix-astra62.md` L50-70).
Claimed also: nobody in the record tried this step, and nothing on file has such a rate.

Questions beside those of the common rules.
1. Does the induction close with exponential weights? Look at the cutoff H and the constant C_H in XLVI.2, at the label recursion (468), and at the moment bound (418), T56 about L7828-7850.
2. Does the statement hold with a power r^p, or only with constants that grow much faster with the box? What does the claimed use then become?
3. The comparison needs both laws in the same class of expansions. Are they (see (477) and the remark after (478))? What about the coupling, which is marginal: does anything other than a power survive?
4. The live line of rows 2583 to 2589 has a run called X on two resolutions (`record/library/next-plan-2583-astra63.md`, log row 2587). Is that the same question?
5. Is the onset (how large beta must be) explicit? If not, what is "one late cutoff" worth?
