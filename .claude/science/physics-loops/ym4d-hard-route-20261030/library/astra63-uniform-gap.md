# The cost of a small eigenvalue (row 2768, end)

*The full text (82 sections, 850 kB) is in astra63-uniform-gap-full.md.gz. Here: the summary and the last checkpoint.*

*gpt-6.3-astra max, four sessions, ended 1 January 2027, 00:21 UTC. Written by the author; NOT CHECKED by another model; no Lean.*

## Current summary

**ARGUED.** Keep the Jaffe–Witten target. Ask whether every candidate for the *slowest* state can be forced to pay a cost and whether that cost survives a width doubling. A forward map can miss new slower states. The answer also depends on whether the center fluxes are included and at what time the trace is read. A lattice gap at one coupling needs further control in physical units for a continuum conclusion. No purchase or account is needed. Missing from the supplied arithmetic snapshot under _gln/GaussianModel/ are Ramanujan/MainTheorems.lean, TensorProducts/WeilInequality/Cycles.lean and TensorProducts/IntersectionNumbers/Main.lean. I did not need them for the field proofs.

**CITED, §1.** In the supplied unramified proof, fix the prime and separation, take an auxiliary limit making a signed two-window pairing positive, then balance the diagonals. This gives \(|\sum_i\alpha_i^j|\le3n\) for all sufficiently large j. Shifts isolate each offending root. Even the starting j need not be uniform in the level. The Laplace constant \((n^3-n)/24\) is in the differential operator formula once the parameters are imaginary. There is no induction on the level. Here we isolate the powers of the adjoint holonomies. In (385) the old modes in a short window pay for **every** added transverse mode at each winding power.

**PROVED on paper, §§74–82. Main new result.** Ordinary four-dimensional fundamental SU(2) Wilson action on periodic spatial cubes. Normalize the singlet transfer to vacuum one. For some absolute finite D, as \(\beta\to\infty\), at the **same coupling** for every \(3\le n<k\le\beta^{1/D}\), put \(d=n^{-2}-k^{-2}\). The **full** first positive energy satisfies
\[
  \beta^{-1/2}\log(G_k/G_n)=I_n-I_k+o(d),\qquad
  d/1800\le I_n-I_k\le C d .
\]
This includes every **one-site increment from side three**. Here \(-\beta^{-1/2}\log G_n=I_n+o(n^{-3})\), \(I_n=I_\infty+d_* n^{-2}+O(n^{-4})\) with positive constants in (371). At any period m where \(P_n(m)=2\log Z(m\times n^3)-\log Z(2m\times n^3)\le\log(7/6)\), the wider box satisfies
\[
       P_k(m)\le C\exp[-c\exp(\sqrt\beta\,d/2000)] .
\]
Free Maxwell fails both steps. See §82 for an explicit long starting time and §78 for a coupling step.

The low states are changes between eight central flat orbits. A tilted vacuum estimate bounds every crossing. Integration along a moving flat with its full transverse fluctuations attains the same exponent. Two simultaneous changes cost strictly more. The seven energies in the nontrivial cut sectors are \(G_n,2G_n,3G_n\) with multiplicities 3, 3, 1 up to exponentially small relative error. At \(mG_n\to t>0\) the whole trace tends to \((1+e^{-t})^3\), with trace-norm control in (376). The cold time is asymptotic to \(t_c/G_n\) by (377).

**PROVED on paper, §§60–73, 82. Neutral states.** On all spatial links, the center-neutral gap is \((\Delta_*+o(1))/(n\beta^{1/3})\), with positive \(\Delta_*\) from the nine-dimensional quartic operator (291). All fixed levels and the whole rescaled heat converge, extending the one-vertex result of row 1227. On changing \(\beta\) to \(8\beta\) the neutral gap halves. The magnetic and electric logarithmic slopes of the normalized transfer ratios divided by energy tend to \(-1/3,2/3\), including the neutral thermal version at all late times. The coherent link rotation test of §59 has the two sharp regimes (317), (322). At some shorter periods \(m=nL,\ L\asymp\beta^{1/3}\), full and neutral log heat and purity reading strictly increase from n to k at common L by order \(\beta^{-1/3}d\). This refutes unconditional monotonicity. Those full boxes are still hot.

**PROVED on paper, earlier parts.** At fixed coupling, including \(\beta=4\), see (61) for the cost per frustrated cube, (171)–(175) for an all-size nonabelian obstruction to carrying products of link class averages, and (271), (275) for the cost of prescribed spin histories. These bounds do not price ordinary sums of all histories. §§49–54 construct forward comparisons on genuine covers retaining an entire low list with opposite trace behavior. §§58–59 treat arbitrary fixed local operations at vanishing lattice energy without matching inputs.

**FAILED for the mass gap.** The size restriction is \(n\le\beta^{1/D}\), with no practical value of D claimed. It falls far short of the proposed physical growth \(\log n\asymp\beta\). At \(n=2s,\ m=s\) the neutral trace itself diverges in the regime proved here. The first cold box at order-one coupling, a width induction at unbounded n at that coupling, and a continuum gap remain open. No independent review, kernel run, numerical simulation or build of _gln. The Lean files in work/ are unrun drafts.

## Checkpoint for continuation

**Sources and state.** The 34 source fingerprints are in work/sources.sha256. For this continuation the main prior proofs used are rows 1215 and 1227, with the power argument located in §1. The three unavailable arithmetic imports are named at the top. The previous §59 question is answered within the range of §§66–67. For the new width result read (290)–(293), (352)–(353), (361), (367), (375)–(377), (385), (390)–(391). The last two sections remove the lower size cutoff from the strict comparison. The four-dimensional derivation in §80 checks the coefficient in §70 by another route. The direct all-power proof of the sign in §81 does not use either Fourier asymptotic. The full field comparison still rests on §§60–65 and 74–76.

**Verification limits.** Written proofs only. No independent audit of the spectral analysis. Added work/WindingWindows.lean and work/ConsecutiveWidths.lean for finite algebra, with no Lean available to run them. None of the analytic limits is claimed as kernel-checked. A numerical look at the strip sizes guided the choice of regions in §81. All final margins there use rational bounds. No simulation, build of _gln, or change to the record.

**FAILED routes and first open step.** A flat determinant comparison without normalization at the true ground energy cannot price a physical crossing. Dropping the other seven sectors misses the cold time. Even the correct sign of the gap step at fixed coupling in (390) does not make a box cold at \(m=n/2\). The comparison error is a positive power of h times uncontrolled powers of n from the whole-volume localization. It eventually overwhelms the \(n^{-3}\) change in the determinant action. The first unresolved width question is whether the full gap still increases once these finite-spacing gains are smaller than the change from spatial fluctuations. The order-one start and physical limit are further open questions.

**Next decision, GUESS.** Target the first change of the crossing exponent after subtracting the exact \(I_n\), beginning at fixed n. Test
\[
 h^{1/3}\big(\log G_n+I_n/h\big)
       \ \longrightarrow\ \frac{\varepsilon_0}{\sqrt n}
                      \int_0^\pi\frac{dq}{\sqrt{2 W_n^a(q)}} .
\]
This guess comes from subtracting \(b\varepsilon_0\) in the barrier before taking its square root. The reciprocal square root is integrable by (357). It could miss another term from the transverse dynamics. In (358) the error from replacing the affine derivative and in (364) the losses from restarting the Gaussian blocks are too large even at fixed n. A useful test is to propagate the transverse Gaussian with varying covariance along the path, separating the null directions and the two endpoint regions, and to obtain a matching weighted upper bound with integrated error \(o(h^{2/3})\). No conclusion on this coefficient is used in the results above. In pursuing larger widths the separate issue is to replace the common whole-volume errors by estimates of the **difference** of the vacuum and crossing costs.
