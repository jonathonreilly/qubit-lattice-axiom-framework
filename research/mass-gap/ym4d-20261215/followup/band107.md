# BW107. Many Wilson modes distinguish the physical step from the scan

20 December 2026 UTC. OpenAI Codex. Working argument using [LC66 (5)–(6)](local66.md) and [VC107 (1)](volume107.md). Independent check open.

At each fixed spatial size and coupling take stationary infinite time first as in [CT107](clock107.md). Use that notation. Fix $0<\sigma<1$, a large dyadic $m$, and
$$
 \beta\ge C_0 m^6\log^2(2m),\qquad
 R=2^{\lceil(1+\sigma)\log_2 m\rceil},\qquad n\ge300R\quad\text{even}.
$$
With $C_0,m_0$ sufficiently large for the fixed LC66 profile, the real gauge-invariant, flat-center neutral subspace contains a band $L$ satisfying
$$
 \begin{split}
  L&=1_{[a/m,A/m]}(-\log P)\ \text{in this sector},\qquad
  \dim L\ge c(n/R)^3,\qquad 0<a<A<\infty,\\
  \langle f,(I-P^j)f\rangle&\ge1-e^{-aj/m},\qquad
  D_s(f)\le C\sqrt s\,\log(2+\beta)/m
           \quad(f\in L,\ \|f\|=1).
 \end{split}                                                        \tag{1}
$$
The first line denotes the range of the indicated projection, with the kernel of $P$ omitted. The constants do not depend on spatial size, schedule, $m$ or $\beta$. This is a cutoff result. No scaling hypothesis about a continuum state enters.

## A packing before the transfer to one row

Pack $N\ge c(n/R)^3$ translates of the LC66 §1 marks $F_i$ in the slab $[0,4m]$, on spatial centers of periodic maximum distance at least $100R$. They have modulus at most one. Gauge rotations conjugate the transported curvatures at their common origin and a flat spatial center twist cancels on the faces and in the conjugations along paths. Both symmetries commute with the row transition. Use reflection about row zero with the actual reflected paths.

By LC66, writing $\mu_m,e_m$ as there, for all $i$,
$$
 \begin{split}
 E|E(F_i\mid F_1,\ldots,F_{i-1})-\mu_m|&\le C e_m,\\
 E[(\theta F_i)(\tau_{4m}F_i-\tau_{8m}F_i)]&\ge b>0.
 \end{split}                                                        \tag{2}
$$
Indeed the earlier packets miss the whole exterior exclusion cube of the new packet. First use (5) there on the finite circles of even period exceeding $200R$. To pass the first line to the infinite path, test against continuous functions of the earlier readings bounded by one. Their integrals converge by the Perron limit at this fixed $n,\beta,m$. Take the supremum using regularity on a compact cube. This avoids passing a conditional expectation through a weak limit. The second line passes directly. Its positive constant comes from $c(4)>c(8)>0$ and the strictly increasing hyperbolic sine quotient on the positive half-line. Take $k>2/\sigma$ as in LC66. Increasing $C_0,m_0$ makes $e_m$ arbitrarily small uniformly without decreasing a fixed sufficiently small $b$.

Set $H_i=F_i-E(F_i\mid F_1,\ldots,F_{i-1})$, with the constant predictor first. These are orthogonal on the stationary path with norms at most one. Each differs from $F_i-\mu_m$ by at most $C\sqrt{e_m}$ in second norm by boundedness and (2). Thus the second line of (2) with $H_i$ in both slots is at least $b/2$ by Cauchy and stationarity. Subtracting the constant in both slots costs zero.

Now let $h_i=E(H_i\mid X_0)$. The reversed past and the forward future are conditionally independent given the separating row, and reversal sends the internal temporal links to their inverses. Applying this at zero and the translated starting row gives
$$
        \langle h_i,(P^{4m}-P^{8m})h_i\rangle\ge b/2.                 \tag{3}
$$
Each $h_i$ is centered and in the stated symmetry sector, by invariance of the marks and equivariance of conditioning. For $t=m(-\log\lambda)$ the multiplier $e^{-4t}-e^{-8t}$ is zero at both endpoints $0,\infty$ and at most one. Choose $[a,A]$ so that its supremum outside is at most $b/4$. Then $\|\Pi_L h_i\|^2\ge b/4$. For any unit row vector $v$, Bessel's inequality on the **path** yields $\sum_i|\langle v,h_i\rangle|^2\le1$. Sum this over an orthonormal basis of $L$ to obtain $\dim L\ge Nb/4$. At finite size this band has finite rank by compactness. Pairwise small correlations alone could lose the volume factor. The use of all earlier marks in (2) prevents that loss.

Spectral calculus gives both the physical inequality in (1) and $d(f)\le A/m$. Apply VC107. The conclusions hold also after any number of physical waits followed by normalization inside the band. No bound on the supremum norm of a projected mark is needed.

## Consequence for the proposed budget

Take the largest allowable dyadic $m\asymp\beta^{1/6}\log(2\beta)^{-1/3}$ and let $\beta\to\infty$. The proposed schedule with $s=O(j/\log(2+\beta))$ has vanishing loss **on the whole band** for
$$
                        m\le j=o(m^2/\log(2+\beta)).
$$
At $j=m$ the physical loss is bounded below. For $j/m\to\infty$ it tends uniformly to one on the same band. Thus even modes that the physical transfer has already suppressed obstruct the proposed all-functions margin on these sizes. At much larger candidate physical lengths this particular cutoff band need not obstruct it. The separate [VC107](volume107.md) test then applies to any surviving bounded-energy directions on the proposed scale. Neither result gives the required lower bound on the physical loss of all centered directions.
