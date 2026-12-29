# SV276. Uniform survival under local updates on the actual Wilson display pair

29 December 2026 UTC. Working finite estimate on [AR276 §1](anchor276.md) and [LM276 §6](local276.md). [Rational checks](survival276.py) and [source notes](sources276.md). This addresses the last limitation of LM276 §6, the projection from two conditionally sampled paths back to the displayed data. No UV235 comparison on a compact cube is assumed.

## 1. A lower bound independent of the probability of a direction

Keep AR276's ordinary isotropic Wilson SU(2) action, normalization and full Gaussian displays. On a circle of period $8\mid j$ let $p$ be the marginal and let $C$ on $L^2(p)$ have kernel $h^2$, the relative joint density of opposite displays. This is a positive semidefinite Markov contraction. Indeed the positive kernel in the operator sense for $h$ is a Gram kernel by the half power of $Q^{j/2}$ in AR276 with the same marginal conjugation. Its entrywise square has the tensor-square Gram representation. At each fixed cutoff the bounded-density argument of [MD275 §4](motion275.md) makes $C$ Hilbert–Schmidt. In particular it is compact. Write $C_0$ for its restriction to constants' orthogonal complement.

On a single sheet let $Jf=f(z)$ and take a positive semidefinite self-adjoint Markov operator $K$ that is a field-independent mixture of lists of at most $n$ local Gibbs layers of propagation width $b\ge1$ as in LM276 §1. The primitive variables are all Wilson links, including temporal links, and independent noise coordinates placed at the marked edge. Thus disjoint independent blocks may update noise as well. The support of the displayed row consists of links based at the two adjacent times and the noise. The independent noises do not enlarge the face interaction. Use for example a palindromic list avoiding the spatial row required by AR276. Do not condition a local layer on an entire observed display.

Let $S=J^*KJ$. Use two sheets initially distributed with density $h^2$ relative to the product of sheets, then update independently given a common clock as in AR276, allowing $K$ to depend on that clock. Use the same bounds $n,b$ throughout. The final joint density on displays is the kernel of
$$
                       C' = E[S C S].
$$
Indeed integrate out the sheets at fixed starting displays separately. Their conditional means of the final readings are given by $S$. For $d=j/2-1$, $k=\min(2n,\lceil d/b\rceil-1)$ put
$$
 R_*=\prod_{i=0}^k\frac{2n-i}{2n+i+1},\qquad
 \epsilon=\sqrt{R_*/(1-R_*)}.
$$
At every clock value and for all $0<\lambda\le1$,
$$
 \boxed{\quad S\ \ge\ C-\epsilon I,\qquad
 P_\lambda C' P_\lambda\ \ge\
 \lambda(\lambda-\epsilon)_+^2 P_\lambda,\qquad
 P_\lambda=\mathbf1_{[\lambda,1]}(C).\quad}                        \tag{1}
$$
In particular the error is zero when $2nb<d$, and exponentially small in $d^2/(nb^2)$ when that ratio diverges for $n>0$. The full spectral subspace survives, including directions of arbitrarily small support. Its identification here is for the **Markov operator of the displays**. It is not a claim that its eigenvalues are those of $R$.

**Proof.** Use an auxiliary calculation on **one** ordinary circle with two independent noise marks. Extend $K$ by identity on the other noise, and translate it by half the period to $\widehat K$, with $\widehat J f=f(w)$ at that crossing. The two supports of the original readings have distance at least $d$. Apply LM276 (5) to $\widehat K K$, including when the lists overlap, with time-translation invariance on the same circle. It gives
$$
 \langle f,Cf\rangle-\epsilon\|f\|^2
 \le \operatorname{Re}\langle KJf,\widehat K\widehat Jf\rangle
 \le\|KJf\|^2\le\langle f,Sf\rangle .
$$
The middle inequality uses equality of the two norms. The last uses $K^2\le K$. This calculation is solely a quadratic-form bound. Replacing the final two-sheet experiment by this one-circle coupling is unjustified. For $v=P_\lambda v$ use $C\ge\lambda P_\lambda$ and
$\|P_\lambda S v\|\ge(\lambda-\epsilon)_+\|v\|$ by the first bound. Integrate over the clock. Neither simultaneous diagonalization nor an operator inequality $SCS\ge C^3$ was used.

For a real centered $|f|\le1$ put $\gamma=\langle f,C f\rangle$ and $g=C f$. Then
$$
 \langle g,C'g\rangle\ge\gamma^3(\gamma-\epsilon)_+^2,\qquad
 1-A\ge\gamma^6(\gamma-\epsilon)_+^4/8,                            \tag{2}
$$
where $A$ is the final affinity against $p\otimes p$. To see this take $\gamma>\epsilon$ and $E=\langle f,C^3f\rangle\ge\gamma^3$ by Jensen, adding missing spectral mass at zero. Then $\|Cf\|^2\le\sqrt{\gamma E}$ and
$\langle g,Sg\rangle\ge E-\epsilon\sqrt{\gamma E}\ge\gamma^2(\gamma-\epsilon)$. Cauchy on $C^{1/2} f,C^{1/2}Sg$ gives the first bound after squaring and dividing by $\gamma$. The second uses $|g|\le1$, its zero mean and Cauchy on $(\sqrt{k'}-1)(\sqrt{k'}+1)$ for the output density $k'$. Thus a sufficiently strong **original** bounded reading can already disprove the updated affinity. Small overlap can defeat the power in (2).

## 2. A trace consequence and a sharp loss

Write $\lambda_i,\nu_i$ for descending positive eigenvalues on the respective constant complements of $C,C'$, padded by zeros. The clock may use the finite range of AR276. More generally the averaged operator is compact by Hilbert–Schmidt integration for strongly measurable transitions. Min-max in (1) gives $\nu_i\ge\lambda_i(\lambda_i-\epsilon)_+^2$. At zero error this implies
$$
              e^{G_j}-1\le\sum_i\lambda_i^2
                         \le\sum_i\nu_i^{2/3}.                      \tag{3}
$$
Indeed $1=\int h^2\le(\int h)^{2/3}(\int h^4)^{1/3}$ and $\int h\le e^{-G_j/2}$, while $\operatorname{Tr} C^2=\int h^4$. At positive error, for any $L>1$ keep $\lambda_i>L\epsilon$ in the second bound at cost $(1-1/L)^{-4/3}$. The remaining sum of $\lambda_i^2$ must be paid separately. Exponential smallness of the threshold does not bound its total mass uniformly. The right side of (3) can be infinite.

To challenge improvement using only (1) and the original normalized kernel, take $N$ independent symmetric signs with transfer eigenratio $t_N=N^{-1/j}$. At period $j$, one copy has $h=(1+q zw)/\sqrt{1+q^2}$, $q=N^{-1/2}$, and nonconstant eigenvalue $\lambda=2q/(1+q^2)$ of $C$. Take $S=C$ on the product as an abstract channel. It obeys the first inequality with zero error. Then $C'=C^3$ and for any $p'>2/3$,
$$
 G_j=N\log(1+1/N)\to1,\qquad
 \sum_i\nu_i^{p'}=(1+\lambda^{3p'})^N-1\to0 .
$$
The affinity tends to one by the case $p'=2$. At $p'=2/3$ the sum tends to $e^4-1$. This falsifies a replacement of (3) by any larger exponent on those inputs alone. No claim is made that $S=C$ arises from short local Wilson layers. A separate sign with ratio $e^{-1/m^2}$ at $j\asymp m$ instead has $\lambda\to1$ and cannot be erased under (1) with vanishing error. A massive sign of ratio $e^{-\alpha/m}$ retains a strictly positive $\lambda$ at any finite physical aspect, but can have arbitrarily small $\lambda$ by increasing that aspect.

**Decision.** For the one-block [AR276](anchor276.md) test first analyze exact nonlocal conditional projections. Short local substitutes are constrained by (1) even after the independent lifts and final compression. To use (3) with $j=M$ seek a normalized Wilson upper of $1/9$ on the final sum on the same $s=2M$ cube as [OR263](orbit263.md), or exploit the actual frozen-row structure to beat the product control. No such upper, sufficient decay of the weak directions, nontrivial total interacting match, vacuum simplicity or physical edge has been obtained.
