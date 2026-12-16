# Wilson's decoded magnetic zero block at exponential volumes

16 December 2026 UTC, R20 worker companion to the adjoint decoder [flux20](flux20.md). This uses the same nearest-closed Hamming classifier \(g\) of a spatial adjoint record, but on the **actual SU(2) Wilson** law with its true transfer. Conditional on M19.4 of [map19](map19.md) and the transfer identities in [compress18](compress18.md), it supplies a magnetic-zero selector that is safe on the Wilson side without conditioning on the global absence of small defects. Same-lineage working calculation only. The continuous zero block need not yet agree between the two models.

Spatial side \(n\ge4\), \(N=n^3\), temporal period \(u\ge4\), \(\beta\ge2\). On a true Wilson slice, relative to a measurable lift of its adjoint record, the actual spatial plaquette sign cochain \(c\) is the coboundary of the spatial link sign word, hence is **exact**. The event \(F\) of mismatch between this cochain and preferred face signs \(\hat b\) consists of negative actual plaquette traces (or trace-zero ties, Haar null). This remains true for the time-neutral law: the electric closing twists affect temporal plaquettes only. The sign choices of representative lifts are immaterial to Hamming distance and magnetic class. As in flux20 take \(g=\bot\) for a tie of distinct magnetic classes, with any trace-zero tie assigned \(\bot\) if desired.

For every deterministic spatial face set \(S\), M19.4 and Markov give
\[
 \Pr(S\subset F)\le C_0 q_u^{|S|},\qquad q_u=C\beta^{9/(2u)}e^{-\beta},\qquad
 C_0=1\ (\mathrm{ordinary}),\ 8\ (\mathrm{neutral}). \tag{FW20.1}
\]
This full-tilt estimate is on arbitrary spatial marks, not a product of Bernoulli probabilities. No local defect repair or greedy separation loss is needed on this side, because the actual cochain \(c\) is already spatially closed and magnetically zero.

If any Hamming-minimizing closed cochain has nonzero magnetic class relative to \(c\), their difference has a connected Eulerian dual component \(\gamma\) of nonzero winding, with at least \(n\) edges. As in F20.6, any such component separately toggles in the all-classes closed minimization, and minimality forces \(|\gamma\cap F|\ge|\gamma|/2\). A mixed-class tie necessarily includes a wrong-class minimizer. For a fixed size-\(s\) connected support the probability of the half-error event is bounded by \(C_0 2^s q_u^{\lceil s/2\rceil}\) using the full spatial simultaneous mark bound. Root count at most \(3N\,12^{2(s-1)}\) as in flux20. Thus uniformly over \(n,u\ge4\), for sufficiently large \(\beta\),
\[
 \Pr(g(A_i)\ne0)\le C_0 d_u,\qquad d_u=3N\frac{\vartheta_u^n}{1-\vartheta_u},
 \quad \vartheta_u=288\sqrt{q_u}<1. \tag{FW20.2}
\]
This is an actual Wilson slice bound, including all local sign and continuous fluctuations; the decoder is *not* restricted to the exact code (which would always report zero). It is stronger on the magnetic class than requiring that every spatial actual parity sign coincide with a MAP word.

Let \(T=R\Pi\) be the positive compact, ordinary-Perron-normalized neutral transfer of [compress18](compress18.md), and \(G\) the multiplication projection for \(g=0\) lifted from the adjoint slice. It commutes with the neutral projector by gauge/flat-sign invariance. By time periodicity, actual neutral circle insertion and the union bound, exactly as in C18 and M19.6,
\[
 1-8u d_u\le \frac{\operatorname{Tr}(GTG)^u}{\operatorname{Tr}T^u}\le1.
\]
For the top take the **ordinary** finite-spatial Perron limit first; the discarded probability tends to at most \(d_\infty\), given by FW20.2 with \(q_\infty=C e^{-\beta}\). This uses the stationary pair limit on fixed spatial volume, valid for measurable multipliers by the Hilbert--Schmidt convergence used in flux20. The ordinary Perron vacuum is neutral. Its Rayleigh test, or the nonnegative kernel argument of F20.9, gives \(r_0=\|GTG\|\ge1-d_\infty\). Thus whenever \(d_\infty<1\),
\[
 \max(0,1-8u d_u)\le
 \frac{\operatorname{Tr}(GTG/r_0)^u}{\operatorname{Tr}T^u}
 \le(1-d_\infty)^{-u}. \tag{FW20.3}
\]
In fact for even \(u=2m\), the relative Hilbert--Schmidt power difference from the original normalized neutral transfer is at most
\[
 \sqrt{8u d_u}+[(1-d_\infty)^{-m}-1]
\]
by nonnegative kernel monotonicity exactly as F20.10. The scalar in the new top is retained. No assumption of bounded heat is needed for the relative comparison; it is needed to infer absolute Hilbert--Schmidt convergence.

In particular \(\log\vartheta_u\le-\beta/4\) for all \(u\ge4\) at sufficiently large \(\beta\) because \(9/(2u)\le9/8\). This yields \(d_u\le C N e^{-\beta n/4}\). For any fixed positive exponential spatial and temporal exponents, \(n=e^{a\beta+o(\beta)}\), \(u=e^{b\beta+o(\beta)}\), \(u d_u\to0\); many other scales are allowed by the same explicit bound. Together with flux20 this identifies the common zero-flux block on both sides at these volumes: **the Wilson zero-block compression retains essentially all of the normalized thermal weight**, while for the unrestricted adjoint operator a genuine block diagonal pinching approximates its normalized thermal powers. The relative Perron tops and continued local defect correction of the two zero blocks are not compared here. In particular the small mass of the global closed event in the unconstrained adjoint law is not contradicted by FW20.3. A finite topology classifier cannot remove continuous neutral excitations, and no continuum matching or positive physical spectral edge follows.

The [finite checks](flux20-wilson.py) exercise the half-error bound on a dual cycle, the exact finite normalization and the exponential cost arithmetic. The source principles, actual normalized common-period replication costs and limitations of their arithmetic analogues are as in flux20 and map19; no new primary retrieval in this lane. A gapless sign-trivial Gaussian with identity zero label has deletion cost zero at all volumes, showing that this comparison alone does not impose a mass edge. Genuinely independent entire replicated experiments add their probabilities of discarded cuts; cuts in one thermal circle are not independent. This is auxiliary progress on the zero-flux interface, not a substitute for the needed zero-block heat and matching estimates.
