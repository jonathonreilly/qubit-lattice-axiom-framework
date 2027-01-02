# How much neutral propagation needs the fundamental signs? (row 2762, end)

*gpt-6.3-astra max, eight sessions on the laptop, ended 1 January 2027, 02:33 UTC. Written by the author. Carbon checked five claims, (108), (96), (69), (113) and (114) with what they rest on (carbon-check-order-one.md); everything else is NOT CHECKED by another model; no Lean.*

# How much neutral propagation needs the fundamental signs?

**Expert prompt, my reconstruction for David Brydges.**

> Integrate a block with its boundary dependence intact. Look for contraction when blocks are joined at the same coupling. An isolated identity can miss an added slow field, a short-distance expansion can run out of scale, and a spectral criterion leaves the estimate unpaid. Test the interacting bound at arbitrarily large separations against free gluons and phase coexistence. Say what survives toward a continuum gap.

*The full text (98 sections, 836 kB) is in astra63-order-one-full.md.gz. Here: the summary and the last section.*

## Current summary

**ARGUED.** Keep the [Jaffe–Witten target, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). A difference from free gluons can live just at contact. Ask instead what a signal must reveal to travel arbitrarily far. No owner resource was needed.

**PROVED on paper, §§81–87.** Ordinary isotropic fundamental \(SU(2)\) Wilson theory, \(\beta=4\) (bare \(g=1\)) and all larger \(\beta\), all spatial periods at least four, no short direction. Write \(\mathbb T\) for the physical transfer divided by its top eigenvalue. For a bounded real neutral reading \(F\) on one slice put \(d=r+1\). One bounded function \(A\) of just the adjoint links on times \([-r,r]\) has
\[
 \|\mathbb T^d M_F\mathbb T^d-K_d(A)\|_{\rm neutral}
        \le |P|\|F\|_\infty q^r,\qquad
 q=4\big/\!\int_{SU(2)}e^{\beta\operatorname{Tr}U/2}\,dU<400/487 .
\]
Here \(K_d\) inserts the reading into the true \(2d\)-step transfer. This is operator norm, for **all** preparations. \(P\) can be all spatial faces or a mod-two filling of a loop. For one \(xy\) square the prefactor is one. For embedded boxes with margins \(r\) the rule works across larger volumes and includes charged states. It extends to conditional distributions, (367). Removing the time factors still gives exponential accuracy on bands with \(E_1+E_2<-\log q\). The neutral spectrum below \(-\log q\) is represented by adjoint histories, also for the local infinite-space reflection Hilbert space.

Read the rotations by short Wilson traces using only \(zt\) squares joined by links. For three free colors those same paths miss an independent \(xy\) signal with correlation at least of order \(N^{-8}\) at delay of order \(N\). The interacting proof deletes any specified faces, even with endpoint weights, (355), (364). Two possible lifts exchange a surface. Completing the graph in a four-cell costs four per added face, leaving a strict margin where five fails.

**PROVED counterexample, §88.** The averaged result fails pointwise in the observed rotations. With probability tending to one somewhere on growing cubes, two elementary squares remain conditionally correlated by a fixed amount at a distance tending to infinity. Updating only the signs with rotations frozen has a vanishing gap. This is an auxiliary dynamics.

**PROVED on paper, §§89–96.** Independent fixed noise and a finite alphabet on every observed link suffice. One can use a bounded polynomial of bounded degree on each space-time link, at any rate \(R^{-r},\ 1<R<1/q\). At fixed coupling neither degree nor alphabet grows with distance. The entire neutral strip admits one positive rank-one kernel per report string, with error at most \(24V R^{-s}\) even after adding absolute kernel errors, (389), \(V\) the spatial volume and \(s\) the observed length. The reports estimate the direction of any ensemble of surviving real amplitudes, (408a). The uniform closure-bit error bounds are (404).

For the **ordinary full** cube count on spatial side \(4b\), the same finite nonnegative matrix \(L_g\) works for both lengths, (406). The matrix uses two adjacent blocks of reports and three bits. With \(V=(4b)^3\), set \(E_*=200000\,\beta V^2(40/(11\beta))^{b-2}\). For \(E_*\le1/1000\),
\[
 \left|2\log Z(2b)-\log Z(4b)
       -2\log\operatorname{Tr}L_g^2+\log\operatorname{Tr}L_g^4\right|
                   \le2100 E_* .
\]
The error is below \(1/1000\) for every \(b\ge806,\ \beta\ge4\). **This bounds only the error.** The matrix is exponentially large and uses a variational rule on short strips. It has not been tabulated. Its alphabet can grow polynomially in \(\beta\). At fixed spatial size there are at least \(c_{\Sigma,E}\beta^{3/2}\) neutral levels below each fixed \(E>0\) toward the weak end, (410), precluding a fixed alphabet across couplings in these guarantees.

**Checkpoint.** Resumed from SHA-256 prefix 33c4296586bcdf3d through §80. The earlier two-level gap in §§64–78 needs a short physical circumference. Its expansion fails at equal coefficients. The first unresolved step here is to bound what the finite reports themselves transmit, already in the neutral count. No exclusion of phase coexistence, bulk gap or four-dimensional continuum gap follows. See §98 for the next attack and the [checks and sources](#checks-and-sources) at the end. The finite checks passed. No independent proof review or Lean run of §§81–98.


## 98. Scope and next decision

**PROVED, example of the error, not of the count.** At \(b\ge806\) on the cube in §96 the right hand side of (409) is less than \(1/1000\) simultaneously for all \(\beta\ge4\). At the worst \(\beta=4\) this is the integer comparison
\[
    1000\cdot2100\cdot200000\cdot4\cdot(4\cdot806)^6
                                    \,10^{804}<11^{804}.
\]
For larger \(b\) the successive ratio is bounded by \(10\cdot807^6/(11\cdot806^6)<1\). No matrix at such a size has been tabulated. This comparison says nothing about whether the cube is cold.

**ARGUED, stress tests.** Two distinct errors in interpreting these estimates would affect their relevance to the mass gap.

* A positive bounded-degree description can carry a phase label indefinitely. In the simple comparison where two copies of the same finite transfer never exchange and the copy label is reported, the conditional law at the ends given that label can be a product even when the largest eigenvalue is doubled. The count then gains exactly \(\log 2\). This example is not a Wilson counterexample. It explains why the exponential errors for the *unreported* part are insufficient. An independent *unreported* long signal, in contrast, would remain in the conditional covariance at the two ends, precisely the free failure after (408).
* The proof of (355) used homogeneous restoration with a definite normalization, and the switch used agreement of the local signed actions. The bound is sensitive to their shape and size. In particular an upper bound on the absolute couplings alone cannot give \(q<1\) by this proof. This is no assertion that every action at phase coexistence violates the estimates. The actual-law failure proved here is (374)–(375) for fixed adjoints, not a failure of the averaged bound or of the original physical gap.

**FAILED extension and first open step.** A fixed finite alphabet through the weak limit with the stated rank or count guarantees fails by §97. At fixed \(g=1\) the report law still has correlations between the blocks even after (389). For the ordinary cube the missing estimate is on the size of the surviving term \(2\log\operatorname{Tr}L_g^2-\log\operatorname{Tr}L_g^4\) in (406), in particular on the neutral part already present in (392). No upper bound below a cold-box threshold has been obtained here. Simply increasing the strip length suppresses the conditional error and changes the distribution one needs to estimate.

**GUESS, next attack.** In §91.3 a block couples to its two neighbors through the cross integral of \(\log M_y(X,Z)\) against the two interface probabilities. Terms depending only on \(X\) or only on \(Z\) there leave an interaction of *two* consecutive report blocks and can themselves transmit. Before estimating another conditional error, try to bound that latter transmission in a sum with its sign and normalization. A concrete test is to disintegrate the two-block weight at a spatial subdivision and compare the two sewings with the **same** exterior reports, retaining the variation of the one-end terms. Both a uniform estimate at every frozen rotation (§88) and discarding the center bit without evaluating its probabilities (§93) are dangerous shortcuts. The problem of the continuous base interaction in §80 is separate. There is no claim of exhaustion.

