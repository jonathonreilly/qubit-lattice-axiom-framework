# ST32. Finite tensor jets still forget decay, while a simultaneous pencil retains it

16 December 2026 UTC. Same-lineage working research following the OpenAI Euclidean and arithmetic tensor-geometry reading in J31. The separate Alpöge reading motivates keeping all replicas at one common period and paying their norm and averaging costs. No number-theory statement is used. This note gives an exact algebraic boundary for the proposed tensor transfer. It does not prove a Wilson estimate or a mass gap.

## 1. Every finite jet of one invertible Gram tensor is removable

For integers \(q,d\ge1\), let

\[
A_{q,d}=\mathbb C[\epsilon_1,\ldots,\epsilon_d]/
(\hbox{monomials of total degree greater than }q).
\]

Let \(G\) be an \(s\) by \(s\) matrix over \(A_{q,d}\) whose constant coefficient is invertible. Then \(G\) is invertible over \(A_{q,d}\). Under the unrestricted two-leg action
\(G\mapsto LGB^{\mathsf T}\), with
\((L,B)\in GL_s(A_{q,d})\times GL_s(A_{q,d})\), it is equivalent to the identity. Use \(G^{-1}\) on the left and the identity on the right. These local maps may depend on every jet variable. Constant complex maps or maps frozen at one time are a smaller equivalence relation and are outside this obstruction.

For one first-order variable,

\[
(G_0+\epsilon G_1)^{-1}
=G_0^{-1}-\epsilon G_0^{-1}G_1G_0^{-1},
\qquad \epsilon^2=0.
\]

The general statement follows by the finite geometric series in the nilpotent ideal. Every tensor power of \(G\) is likewise equivalent to an identity tensor of the corresponding matrix size.

Consequently an invariant under unrestricted invertible local maps cannot distinguish any finite-order endpoint jet of a positive invertible propagated Gram matrix. If the Gram matrix has a common kernel, first quotient that kernel. A changing kernel is retained algebraic information and the claim does not remove it. This extends the rank observation in J31 from the matrix value to all finite jets. The two-input square-zero construction does not by itself restore time decay when its local changes may depend on the jet variables.

## 2. The smallest useful object is a simultaneous pencil

Let \(Q:\mathbb C^s\to\mathcal H\) synthesize finite-cut packet vectors and let \(\mathcal R\) be the true positive normalized Wilson transfer. Put

\[
G_0=Q^*Q,\qquad G_t=Q^*\mathcal R^{2t}Q.
\]

Assume \(G_0>0\). Apply one pair of local maps simultaneously to both matrices. Strict equivalence of the pencil multiplies
\(\det(G_t-zG_0)\) by a nonzero constant, so its generalized eigenvalues survive. Equivalently normalize the first matrix and use

\[
A_t=G_0^{-1/2}G_tG_0^{-1/2}.
\]

Its largest eigenvalue is exactly

\[
\lambda_{\max}(A_t)
=\sup_{a\ne0}
\frac{\|\mathcal R^tQa\|^2}{\|Qa\|^2}. \tag{ST32.1}
\]

Thus the simultaneous tensor retains exactly the coherent contraction that the single Gram tensor forgot. PW32 is a conditional upper bound on ST32.1 for the sparse Wilson packets in its polynomial-volume window.

## 3. Cyclic replication has a logarithmic multiplicity cost

For any positive semidefinite \(s\) by \(s\) matrix \(A\) and integer \(j\ge1\),

\[
\lambda_{\max}(A)
\le [\operatorname{Tr}A^j]^{1/j}
\le s^{1/j}\lambda_{\max}(A). \tag{ST32.2}
\]

The lower bound keeps the largest summand. The upper bound replaces every eigenvalue by the largest. The factor \(s^{1/j}\) is attained when all eigenvalues are equal. Therefore the uniform one-sided guarantee supplied by this raw trace root,

\[
[\operatorname{Tr}A^j]^{1/j}
\le e^\delta\lambda_{\max}(A)
\]

holds exactly when \(j\ge\log(s)/\delta\), up to integer rounding. This is a sharp statement about that estimator. It is not a lower bound against an algorithm supplied with several exact moments. A symmetrically normalized estimator has a different factor, and all moments through order \(s\) determine the finite spectrum.

The quantity \(\operatorname{Tr}A_t^j\) is a cyclic contraction. Consecutive copies share an intermediate packet index. Taking \(j\) independent physical experiments produces a Kronecker power instead, whose trace is
\((\operatorname{Tr}A_t)^j\). Reusing one observed bit string supplies no independent replicas. A Wilson implementation must construct the cyclic contraction on one correctly normalized common-period law, or pay for fresh normalized fields and for sewing their packet indices.

This is where the Alpöge common-period discipline transfers as a bookkeeping requirement. The iterated theta lifts, multiplicity statements, and arithmetic averaging do not provide the Wilson contraction or its normalization.

## 4. Gapless control and next obligation

Let \(A_n\) have one eigenvalue \(e^{-2t/n^2}\) and all other eigenvalues at most a fixed \(q<1\). For \(t=o(n^2)\), the simultaneous pencil reports a top eigenvalue tending to one. Every finite jet of the single invertible matrix remains in the identity orbit. Trace powers find the survivor only after their cyclic contractions overcome the competing multiplicity.

The CP31 swap chain supplies a local finite-state version. Its coherent magnetization has generalized eigenvalue near one even while every single-site moving width tends to zero. A valid tensor criterion detects that slow mode and therefore does not infer a gap from the small widths.

The unrestricted single-tensor price route is closed for every finite jet of an invertible Gram matrix. A viable tensor route must add one of the following.

1. A simultaneous time-labelled tuple with shared local maps.
2. A normed category that charges the conditioning of every local map.
3. Correctly normalized cyclic moments of order at least comparable to \(\log s\).

For the supplied Wilson family, the next obligation is to bound the near-plane cyclic moments \(\operatorname{Tr}A_t^j\) at \(j\asymp\log s\), or to improve PW32 so ST32.1 is volume-uniform. Per-label KL bounds and independent-copy tensor prices do not control either quantity.

The finite diagnostic checks the dual-number inverse, the pencil determinant factor under strict equivalence, ST32.2, its equality case, and the distinction between matrix and Kronecker powers. A fresh GPT-6.3 Astra persistent context checked the algebraic statement and supplied the kernel and estimator-scope qualifications now included. This remains a same-provider exploratory check. It is not an analytic check of the Wilson inputs.
