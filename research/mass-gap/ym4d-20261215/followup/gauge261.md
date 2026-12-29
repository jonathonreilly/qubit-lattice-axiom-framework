# SG261. Summable Wilson gauge errors up to square-root scale

29 December 2026 UTC. Use [WS261 §1](sharp261.md)'s ordinary isotropic Wilson SU(2) tori, all sufficiently large $b$, $s=6h$, $8\mid h$, $h\ge b^4$. All expectations in §§1–2 are in an original periodic torus with probability Haar and Wilson weight, before adding a seam. Use [DG98 §§1–3](dyadic98.md) and the three-cut comparison of [WG261](ym261wide.md). For each spatial row $U$, $V=s^3$,
$$
 \frac{cV}{b}\le
 E\min_{g}\sum_{e=x\to y}|g_x U_e-g_y|^2
 \le\frac{CV}{b}.                                                    \tag{1}
$$
Thus $0\le B_s(w)-G_A(w)\le CVw/b$ for **every** $w\ge0$, $A=P,Q$. In particular the actual signed cost is $o(V)$ throughout $0\le w=o(b)$. The upper bound at $w=b$ is still extensive. No lower bound on the difference of the two log deficits follows from the lower in (1).

## 1. Begin with a small power, then double

For a coordinate spatial square of integer side $r\le b^{1/16}$,
$$
                    E|1-U(r,r)|^2\le Cr/b.                         \tag{2}
$$
Here is the uniformity needed beyond the fixed patches of WS261. Root a coordinate tree at one corner. Use the two axes of the square first. For any pair of its similarly oriented faces $p,q$, let $Y_{p,j}$ be the transported components of [WA261 §2](ym261all.md) at this common root. In the ordinary law,
$$
 |E Y_{p,j}Y_{q,j}-P_{pq}|
       \le C[b^{-3/4}+(r^2+\log b)/b] .                            \tag{3}
$$
In the transported variation of [WT261 §3](ym261signed.md) use each of $e_p,e_q,e_p\pm e_q$ with cutoff radius $L=\lceil b^{1/4}\rceil$ at the root. The cutoff squared-curl error is $O(L^{-4})$ since $r\ll L$. The weighted squared lift norm is $O(r^2+\log(2L))$, by measuring distances first from each source and adding its squared offset times the bounded unweighted norm. Each of the four framed links around a differentiated face costs $O((1+r)^2/b)$ in expected squared chord by the coordinate strip. The velocity there is bounded. The transported axis is constant under the flow, so the two equal-color insertion errors remain quadratic. The Hessian error sums to $O((r^2+\log b)/b)$ by the weighted norm. Thus the square lower has this error uniformly. The single upper follows by summing the other color lowers and using the ordinary mean upper in WS261 §1 with $\epsilon=1/4$. Polarize by the two signs. This proves (3) without summing exponential patch constants.

In this frame the loop is an ordered product of its $r^2$ faces with common orientation, by stripping the parallel edges as in WS261 §4. To second order its squared chord is the squared norm of the sum of the imaginary parts. The error is bounded by $C(\sum_p |1-U_p|)^3$. Indeed telescope the product to first order at identities with quadratic error, using interpolation through quaternions of norm at most one, and use $1-\operatorname{Re}U_p=|1-U_p|^2/2$ before squaring. The original product chord and linear sum are each bounded by the sum of chords. The mean error is $O(r^6 b^{-3/2})$ by ST227 (2). With $\chi$ the oriented square of faces, the leading term by (3) is
$$
 \frac3b\langle\chi,P\chi\rangle+
 O\!\left(\frac{r^4}b[b^{-3/4}+(r^2+\log b)/b]\right).
$$
The projection term equals $3\langle d^*\chi,\Delta^{-1}d^*\chi\rangle/b$. Only the four boundary segments remain. The scalar lattice Green function is bounded by $C/(1+|x|)^2$, by the annular proof in WT261 §3 applied to the order $-2$ multiplier itself. The sum along any straight segment is bounded uniformly as viewed from any site, hence this term costs $O(r/b)$. Both errors fit this bound, proving (2).

Let $r_0$ be the largest dyadic at most $b^{1/16}$. For dyadic $u$ between $r_0$ and $\sqrt b$, double from $r_0$ by [WG261 §2](ym261wide.md) in each axis. This costs at most $(u/r_0)^2$ on the second moment. Therefore for every dyadic $1\le u\le\sqrt b$,
$$
 E|1-U(u,u)|^2\le C u^2/[b\min(u,r_0)]\le C u^{2-1/8}/b .         \tag{4}
$$

## 2. A summable stopping rule

Use the lifted dyadic construction of DG98 (3)–(4) with the same top $R$ comparable to $\sqrt b$. Change the threshold for a bad square of side $u=2^j$ to $\epsilon_0/[2(1+j)^2]$, where $\epsilon_0$ is the constant in DG98 (4). The sum of the thresholds is below $\epsilon_0$, so the lower bound on the active interpolants remains valid. For $e_u$ the maximum of DG98 §2 over the bounded list of nearby $u$-squares, (4) gives
$$
 E e_u^2\le C u^{2-1/8}/b,\qquad
 \left\|\sum_{u\le R}e_u/u\right\|_2
 \le C b^{-1/2}\sum_{j\ge0}2^{-j/16}.
$$
By Markov and the bounded union, the probability that a stopping angle for this bad scale is supported at either end of a given edge is at most $C(1+j)^4u^{2-1/8}/b$. Its squared variation is $O(u^{-2})$ there. The corresponding coefficient squared divided by the squared starting scale has the same bound on this event. The extra stop at one costs $O(1/b)$ in expectation, and $R^{-2}=O(1/b)$. Thus the expected sum of these charges is at most
$$
 C b^{-1}\left(1+\sum_{j\ge0}(1+j)^4 2^{-j/8}\right).
$$
The angle distance inequality and (3) in DG98 now give $O(1/b)$ for the mean squared discrepancy per edge before projection. Descending with the eight charts costs $O(s^{-2})$. The common Gaussian quaternion projection in DG98 §3 costs only a constant factor. This proves the upper of (1). For the lower sum the squared plaquette chords on this row. In any frame a face costs at most four times the sum of the squared edge chords around it, and each edge is on four faces. The individual ordinary mean lower in WS261 §1 gives the lower of (1).

**Decision.** Use (1) in WG261 §1 to remove the logarithms throughout the real interpolation. A strategy that pays the absolute squared alignment error at $w=b$ is now known to spend order $V$. Retain the common twisted pressure difference before taking absolute values, aiming at [FI261 (4)](fisher261.md) with $t=h$ on [UV235](outside235.md). This remains necessary because even a single nearly static bit can pass the overlap at the terminal coupling. The ordinary Wilson upper, interacting match and physical conclusion are open. Same-family working derivation. [Controls](gauge261.py).
