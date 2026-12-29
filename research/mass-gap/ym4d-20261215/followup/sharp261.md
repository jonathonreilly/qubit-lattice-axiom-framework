# WS261. Closing the entropy estimate for weak Wilson seams

29 December 2026 UTC. Use [WT261](ym261signed.md) and [WA261](ym261all.md) with $s=6h$, $h\in8\mathbb N$, $h\ge b^4$, at all sufficiently large $b$. Use [SQ160i (2)](pressure160i.md) and [ST227 (2)](tilt227.md) in place of DA33.1. All transfers, temporal fields, tilts, factors of $b$ and correct face orientations are those of WT261. For every fixed $0<\epsilon<1/2$ there are $c,C_\epsilon>0$ such that
$$
 \boxed{\quad |G_P(w)-G_Q(w)|\le C_\epsilon V w^3 b^{-2+\epsilon}
                \qquad (0\le w\le c).\quad}                         \tag{1}
$$
The constant $c$ may be decreased from WA261. This is an absolute disk, independent of volume. The bound is still large at fixed $w$ on the logarithmic trajectory.

## 1. The mean input

Write $\ell=b^{-1+\epsilon}$. On all the ordinary tori here, uniformly at couplings $r\in[b/2,b]$, the mean of the action at its own coupling per site is $9/2+O_\epsilon(\ell)$. Indeed [FI261 §1](fisher261.md) gives the finite pressure per site
$$
 p(r)=c_*-\tfrac92\log r+\kappa/r+O_\epsilon(b^{-2+\epsilon}+b/h)
$$
by SQ160i and the boundary tiling, also at $r\pm1$. Convex unit secants bound $-r p'(r)$ as asserted. This avoids differentiating a remainder. Apply the WT261 §3 variation with one trace, no other factors and no tilt, on every orientation. It gives the individual lower $E H_q\ge 3/4-O(\log b/b)$. The per-site sum then gives the matching upper with error $O_\epsilon(\ell)$ on every orientation. Thus WT261 (3) holds with $\delta_b$ replaced by $\ell$. This already improves its cubic error, without the following higher-order argument.

## 2. The tilted layer

Keep WA261's remainder $M$, original law $\nu$, tilt $\mu\propto e^{aM}\nu$, $0\le a\le 2w^4$, and put
$$
 e=V^{-1}\operatorname{Ent}(\mu\mid\nu),\qquad d=\ell+\sqrt e .
$$
Initially $e\le C/b$ by WA261 (2), using only the PW260 layer estimate. That proof's $X^2 M$ estimate is unchanged. In the one-step trace Hölder bound of WA261 §1 use the mean in §1 above and tilt parameter $\theta=d$ for large $b$. The entropy inequality after dividing by $\theta$ costs $e/\theta\le d$, so every time-step sum has mean per site at most $9/2+O_\epsilon(d)$. The one-face lower from the transported variation was uniform under this tilt. Therefore
$$
 E_\mu H_q\le3/4+C_\epsilon d,\qquad E_\mu H_q^2\le C.             \tag{2}
$$
For the second assertion use [ST227 (2)](tilt227.md) in the layer subset expansion of WA261 §1. All periods here are divisible by eight. This gives $E_\mu H_q\mathbf1_{H_q>u}\le C(e+\exp(-u/4))$. Integrate in $u$ from zero to $2b$, using the initial $be\le C$. The step does not require any uniform lower on a rare conditional density.

## 3. Retain the third-order term before averaging

Use WA261 §2 in one patch at order $4\le n\le L/100$. A factor $C_\epsilon C_1^n$ will be allowed in each of the following patch errors. Write $Y_{p,j}$ for its scaled transported imaginary face components and $X_{p,j}$ for the corresponding cutoff dipole variation in color $j$, based at the **common** root. Let $\mathcal S$ be the tilted negative log density relative to Haar, up to a constant. By WT261 §3 and WA261 §2,
$$
 \begin{split}
 E_\mu Y_{p,j}^2&=1/2+O(d),\\
 E_\mu Y_{p,j}Y_{q,j}&=P_{pq}+O(d),\\
 E_\mu(Y_{p,j}-X_{p,j}\mathcal S)^2&=O(d).
 \end{split}                                                       \tag{3}
$$
Indeed the one-face lower in this frame costs $O(C_1^n\log(2b)/b)$. Use (2), $b|\operatorname{Im}U|^2\le2H$ and the other two color lowers for the upper. Apply the two signs of the dipole sum as in WA261 for the second line. The third is the slack in the score square, since $2E_\mu X_{p,j}Y_{p,j}-E_\mu X_{p,j}^2\mathcal S\ge1/2-O(C_1^n\log(2b)/b)$. Different colors have zero second moment against one another by conjugation at the common root.

For any three such components $Y_1,Y_2,Y_3$ in one patch, repetitions allowed, take $X=X_1$. Then
$$
 \left|E_\mu Y_1Y_2Y_3\right|
 \le |E_\mu X(Y_2Y_3)|+O(\sqrt d)=O(\sqrt d+b^{-1/2}).              \tag{4}
$$
Indeed the first error is Cauchy applied to (3), using the bounded fourth moments in (2). For the other term write $XY_i=\gamma_i+R_i$, where $\gamma_i$ is the derivative at flat framed links. Its value is the appropriate curl coefficient times the inner product of the two axes. The framed links in the patch have chord $O(b^{-1/2})$ in second norm by the strip bounds. Thus differentiating the word in the initial frame gives $\|R_i\|_2=O(b^{-1/2})$ with the allowed patch factor. There is also the derivative of the frame itself when the color axes differ. It acts by the commutator of the face vector with an axis of size at most $b^{-1/2}\sum_{\rm path}|v_f|$, costing the same by (2) and the path length. Each $E_\mu Y_i=0$ by conjugation at the root. This symmetry holds because every coefficient of the frozen orbit log is invariant under the correct gauge group after its rotations are integrated. Constant derivative terms thus vanish in the product rule. These arguments involve no independence of neighboring faces.

## 4. Return to the orbit integral

In the tree frame of WA261, each wrong-link input is an ordered product of polynomially many transported face words and inverses from just its own patch. Here one may take an **exact** product using the coordinate tree. For a link in direction $j$, start with its base point's last nonzero coordinate $k>j$. Strip off one unit in that coordinate toward the root. The square relates the link to that at the shorter base point by a framed face or inverse, because both $k$-edges are tree edges there. Repeat until no such $k$ remains, when the $j$-edge is itself a tree edge. The argument uses outward or inward squares as appropriate on the negative half axes. The incoming lower link transported by its temporal edges has one more face multiplying that spatial product. Use temporal faces based at the upper vertex. A signed face based at a different corner can equivalently be kept at its canonical base and conjugated by the intervening edge. In that case use the same spatial strip for the conjugating edge. Alternatively for a negative strip step the two tree transports along that step are identity, so the lower base works directly. Thus all colors can be taken in the common frame of (3).

Expand the coefficient at order $n$ through degree three in the **unscaled** framed imaginary face components. For a unit quaternion $U$, the real deviation equals $-|\operatorname{Im}U|^2/2-|U-1|^4/8$. Taylor in the real and imaginary deviations before this substitution has fourth remainder bounded by $C_2^n$ times the sum of fourth powers of face chords in the patch, including large chords. Indeed along the real segment from flat to actual face values every interpolated quaternion has norm at most one, so product derivatives of order at most four cost only polynomial factors in the word lengths. Apply the coordinate Cauchy bounds of WT261 to the coefficient at these products. This also bounds the total absolute coefficients of the polynomials by $C_2^n$.

Independent conjugation of each incoming pair kills linear terms and forces quadratic and cubic monomials to lie in a single patch after collecting coefficients. A mixed term of total degree at most three has a row of degree one and averaging its rotation annihilates it. This is a statement about the coefficient before taking the field expectation. Its expectation now has a common flat and projected quadratic part in both geometries, as in WA261, with error
$$
 C_\epsilon C_3^n\left(\frac d b+
            \frac{\sqrt d+b^{-1/2}}{b^{3/2}}+\frac1{b^2}\right)
       \le C_\epsilon C_4^n d/b
$$
by (2)–(4). Match the deletion orders after relabeling the three-cycle. Sum with weights $w^{n-4}$ on a smaller fixed disk and use the geometric tail beyond $L/100$. This gives a common scalar $m_s$ with $|E_\mu M-m_s|\le C_\epsilon Vd/b$, including at $a=0$.

The improvement is self-consistent at the same $a$. Jensen gives
$$
 e=(a E_\mu M-\log E_\nu \exp(aM))/V
 \le a (E_\mu M-E_\nu M)/V
 \le C_\epsilon(\ell+\sqrt e)/b .
$$
Absorb half of $e$ by Young's inequality. Thus $e\le C_\epsilon\ell/b$ and $d\le C_\epsilon\ell$. Integrating this mean bound from zero to $2w^4$ in WT261 §4, the common term $w^4m_s$ cancels. The cubic comparison of §1 then proves (1).

**Decision.** On [UV235](outside235.md) take $h/m$ approaching a positive constant. At $w_*=\alpha(b^{2-\epsilon}/V)^{1/3}$ the signed cost is at most $C_\epsilon\alpha^3$. This can be made smaller than any fixed reserved margin. The remaining integral in WT261 §4 must still be estimated, including the same coupling schedule as [FI261 (4)](fisher261.md). The local series cannot be extrapolated to $w=b$. Every independent copy multiplies the log cost, including this error. The static factor, rare bit and massless control in WT261 remain adverse. No global overlap or interacting gap is claimed. Same-family working derivation. [Finite controls](sharp261.py).
