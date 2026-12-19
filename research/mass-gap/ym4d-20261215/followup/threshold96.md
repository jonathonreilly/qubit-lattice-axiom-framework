# TH96. Concentration of the forward information at the bond threshold

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

In the joint limit of [PC96](percolation96.md) on the ordinary Wilson torus let $p_c=p_c^{\rm bond}(\mathbb Z^3)$ and take a fixed ambient precision $0\le h<\infty$, with $U_0$ independent noise. Put $c_*=9\pi^2/1024$, $S=s^3/d^3$. The finite positive measures on reveal probability $q$ obey
$$
 \boxed{\quad
 \frac1S\sum_e I(R;y_e\mid U_h,M_q^{(-e)})\,dq
               \ \Longrightarrow\ c_*\,\delta_{p_c} .
 \quad}                                                            \tag{1}
$$
Here convergence is weak against continuous functions on $[0,1]$. The same holds uniformly over bounded $h$ in the sense of testing any such sequence. In particular, in this window the missing integral in RP95 has order $s^3/d^3$ and one can locate the whole leading term. The assertion does not specify the value of the cumulative at $q=p_c$, a critical width or a positive density at fixed $\beta$ as $d\to\infty$.

We prove the subcritical upper. At any fixed $q<p_c$,
$$
                      I(R;U_h,M_q)=o(S).                           \tag{2}
$$
The supercritical side at every fixed $q>p_c$ is (3) of PC96. At $q=0$ (2) also follows from PC96 (4). The derivative of $I(R;M_q\mid U_h)$ is the finite mask sum in (1) by the independent coins. Monotonicity and the two sides now give (1) by enclosing $p_c$ in arbitrarily short intervals.

## 1. The observation at fixed mask

Use the clusters and forest of [CY96](cycles96.md) on the internal edges at time one. For fixed mask the cost of restoring the reported seam links **in addition to** all other data is at most
$$
                   C V (L^{-1}+L/s)\log(2\beta)=o(S) .
$$
Indeed reveal these in any order. The transported link, given $R$ and other readings, has density at most $C(1+\beta)^{3/2}$ relative to Haar. Freeze all links except its underlying time-one spatial link. The frames and other measurements, including $U_h$, are then independent of that link given the fixed fields. Use the six-staple bound of CY96 and average. Comparing with Haar proves the information bound per link.

Write $B$ for the exact forest loop list in CY96, computed in the large-tile gauges of $X_1$. The following operation compares the **joint** observation, including the frame in which the noisy starting data are read. Bring the transported row into those tile gauges by a vertex transformation at time zero, undoing the temporal transport first. Then gauge on each observed component by its forest from the chosen root. Use any extension on the fringe. Call the transformed starting row $X^g$. Observed internal forward tree edges now equal identity and each chord has value $\exp(B_e/\lambda)$. This choice may use unobserved fields. Apply fresh independent Haar gauges at every starting vertex to both rows and then sample the Gaussian readings. The law of the resulting observations jointly with $R$ is the original one. Indeed at every fixed field the fresh Haar product absorbs the chosen transformation, and the original joint law has this gauge invariance. The noises are isotropic.

Thus the internal observations can be generated from $B$ and $\sqrt h X^g+N$ by a channel independent of $R$, rotating the ambient normals too. At fixed mask their information is at most
$$
           I(R;B)+\tfrac h2 E\sum_e |X^g_e-1|^2 ,                 \tag{3}
$$
by comparing to independent normals centered at $\sqrt h$ times the flat field after conditioning on $B$. No free clean frame was supplied to the observer.

The second term averaged over masks is at most
$C_q h V (L/\beta+1/L+L/s)=o(S)$
for bounded $h$. On a seam use the diameter bound. Internally the difference of the starting and transported links is a mixed plaquette chord with squared mean $O(1/\beta)$ by H17.3. For the final transported link the original tile-gauged edge has squared distance $O(L/\beta)$ from identity. The two endpoint gauges are products of tree paths in the observed clusters, with the same per-edge bound by DT96 §3. Triangle inequality at fixed mask and then the uniform cluster moments give the stated cost even on internal edges which were not observed. This step would be invalid if the component sizes had no such control.

## 2. How much of a long transverse mode can be present on small components?

Condition on the mask and the temporal tile roots $H$. For the linear comparison of CY96, the output $\mathcal C a^1$ is equivalent to orthogonal projection of the transverse row onto $\mathcal T$, the span of the signed cycles on the observed graph, with colour. Indeed these fundamental cycles are independent, their number is the cycle rank and they annihilate gradients. Write $P_{\mathcal T}$ for this projection. At fixed roots under $Q$ let $C_1,V_1$ be the full marginal and $R$-conditional transverse covariance matrices of the row at time one. The conditional covariance is independent of the pin values. In the common frequency and colour eigenbasis their eigenvalues are
$$
 c_\phi=\frac{1-e^{-8d\omega}}
        {2\sinh\omega\,|1-e^{-4d\omega+i\phi}|^2},
 \qquad
 v_1=\frac{\sinh((d-1)\omega)\sinh((d+1)\omega)}
                 {\sinh\omega\,\sinh(2d\omega)} .
$$
Use [SI94 §1](signed94.md) at the shifted row, removing transports on the pinned arc of length $2d$. The diagonal of its tridiagonal inverse at distances $d-1,d+1$ from the endpoints follows by the two vanishing hyperbolic sine solutions. In particular $v_1\ge c>0$ by the bounded norm of the precision, and
$$
             0\le c_\phi-v_1\le
     C e^{-c d\omega}\left(\omega^{-1}+(d\omega^2)^{-1}\right) .    \tag{4}
$$
For this use $c_\phi\le\coth(2d\omega)/(2\sinh\omega)$, and write $2\sinh\omega\,v_1$ as
$(1-e^{-2(d-1)\omega})(1-e^{-2(d+1)\omega})/(1-e^{-4d\omega})$.
Split at $d\omega=1$. Accordingly the comparison information $w$ between the projected row and $R$ is at most
$$
             C\operatorname{Tr} P_{\mathcal T}(C_1-V_1)
$$
by the compressed log determinant and $\log(1+x)\le x$.

For each normalized real sine/cosine mode $f$ in one tile, with unit transverse polarization,
$$
                   E_{\rm mask}\|P_{\mathcal T}f\|^2\le C_q\omega^2 . \tag{5}
$$
Each directional component has first differences bounded by $C\omega/L^{3/2}$ from the normalized product basis of TP65 §2. On each component of the graph take a constant vector field using values at a representative point, extending the trigonometric formulas one step at the outer faces if necessary. Its restriction to that component is a gradient of a linear function and so orthogonal to all the cycles there. Subtract those constants. The squared error over observed edges is at most $C\omega^2/L^3$ times the sum over edges of one plus the squared diameter of their component. Now use the mask moments. The estimate is identical for rotated colours or the real and imaginary parts of a complex eigenbasis since the mask acts identically on all colours.

Equations (4) and (5) give, uniformly in the roots,
$$
                 E_{\rm mask} w\le
 C_q\sum_{\rm tiles}\sum_{j\ne0}
              e^{-c d\omega_j}(\omega_j+d^{-1})\le C_q V/d^4 .
                                                                    \tag{6}
$$
Indeed $\omega_j\asymp |j|/L$, summing shells costs $O((L/d)^3/d)$ per tile and the multiplicities are bounded. This estimate uses exact linear observations, with no added measurement noise.

## 3. Transfer to the true measure

To upper-bound $I(R;B\mid\text{mask})$ include $H$ on the observation side. The charge $I(R;H\mid\text{mask})$ is $o(S)$ by [AC66 (3)](arc66.md) as used in SI94. For the conditional experiment on the exact loops use CY96 (1), including the unchanged pins and roots. At each mask and root, the centered comparison log ratio has log moment at argument $1/2$ at most $C w$ by the singular-value formula of [FP94 §3](profiles94.md), using $\rho^2\le-\log(1-\rho^2)$ for every correlation. By the conditional entropy inequality its true expectation before centering is bounded by $C w$ plus twice the conditional divergence. True conditional information is at most that expectation plus one more conditional divergence by dropping the marginal costs. Average under the true roots and mask, which are independent. By (6) and CY96 the resulting bound including the root charge is $O_q(V/d^4+Vd\epsilon_*)=o(S)$. Together with (3) and the seam cost this proves (2).

The input for (1) is a joint growth regime with $d^4\epsilon_*\to0$. In particular the term $Vd\epsilon_*$ cannot be sent to zero after dividing by $S$ and taking $d\to\infty$ at fixed $\beta$. A singular limit in the reveal probability here is compatible with zero residual, positive residual or a later exponential upper at fixed coupling.
