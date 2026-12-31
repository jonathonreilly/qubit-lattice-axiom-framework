# TA305. Opposite Wilson arms and arbitrary rare signals at short lag

31 December 2026 UTC. Working argument. The two-arm square estimate in §2 came from a same-family adversarial reader. It removes the long time average of [UL304](uniform304.md). [Exact controls](arms305.py). All Wilson applications read the joint upper of [PR176i (1)](perimeter176i.md). No independent verification.

## 1. A weighted local hypothesis

Use pure four-dimensional isotropic Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face, integrated time links and both spatial halves. Take stationary time first at fixed periodic spatial side $s$ with positive unit Perron vector $\Omega$. Let $P=\Omega^{-1}(T/\|T\|)\Omega$, $\pi=\Omega^2dX$. Keep intermediate time links when required. Write $X_t$ for the spatial rows. Let $B=B(X_0)$ be one joint reading and $\mathcal E$ an exterior containing the two full rows $X_{\pm d}$ for an integer $d>0$. Use $\nu=\pi_B$, $\mu=\mathcal L(B\mid\mathcal E)$ and $H^2(\alpha,\gamma)=\int(\sqrt{d\alpha}-\sqrt{d\gamma})^2$ also for finite measures.

Suppose that for **all** nonnegative unit $g,h\in L^2(\pi)$, with subscript denoting time,
$$
        E[g_{-d}h_d H^2(\mu,\nu)]\le\epsilon .                       \tag{1}
$$
This charges the actual **unnormalized** mass of a rare bridge. Equivalently a nonnegative insertion between these rows has operator norm at most $\epsilon$. There is no upper bound claimed after division by $E[g_{-d}h_d]$.

For all real $F(B)$ of stationary mean zero and second norm one,
$$
 \boxed{\quad \|P^d F\|_2^2\le (14+4\sqrt 2)\epsilon .\quad}          \tag{2}
$$
For any row unit $v$, put $D_d(v)=\langle v,(I-P^d)v\rangle$ and let $\lambda_v$ be the path probability with density $|v(X_0)|^2$. Then
$$
 \boxed{\quad
 H^2\big((\lambda_v)_{B,\mathcal E},\ \nu\otimes(\lambda_v)_{\mathcal E}\big)
                 \le C(\epsilon+D_d(v)).
 \quad}                                                          \tag{3}
$$
This includes arbitrary waits and renormalization when the remaining norm is positive. A candidate surviving state of very small $D_d$ can still change the exterior law. Equations (1)–(3) concern a neighborhood with a collar between $B$ and the fixed exterior.

## 2. Why two arms suffice

Take $g\ge0$ of unit second norm. Put
$$
 f=E[g_d\mid B],\quad a=E g_d,\quad b=E[g_{-d}g_d\mid B],
        \quad c=E[g_{-d}g_d].
$$
The opposite arms are independent given the **entire central row** and give equal conditional means by reversibility. Hence $b=E[(P^d g)^2\mid B]\ge f^2$. Both $a,c$ are at most one. For any nonnegative exterior weight $w$, averaging the two measures $w\mu,w\nu$ costs at most $E[wH^2(\mu,\nu)]$ in squared Hellinger distance by Cauchy on square roots. With $w=g_d$ and $w=g_{-d}g_d$, (1) gives
$$
     \|\sqrt f-\sqrt a\|_{L^2(\nu)}^2\le\epsilon,\qquad
     \|\sqrt b-\sqrt c\|_{L^2(\nu)}^2\le\epsilon.
$$
On $f\le2$ use $|f-a|\le(\sqrt2+1)|\sqrt f-\sqrt a|$. On $f>2$ use $|f-a|\le f\le 2(\sqrt b-\sqrt c)$. Adding gives $\|f-a\|^2\le(7+2\sqrt2)\epsilon$. Positive and negative parts of a real unit cost a further factor of at most two in squared norm by homogeneity and Cauchy. Duality gives (2). No second moment of the **squared** end weight is used.

To prove (3) compare the full path weights $p=|v_0|^2$ and $w=|v_{-d}v_d|$. The geometric mean of two nonnegative numbers is between them. Thus
$$
 E(\sqrt p-\sqrt w)^2\le
     E\big[|v_0-v_{-d}|^2+|v_0-v_d|^2\big]=4D_d(v).
$$
Push both measures to $(B,\mathcal E)$ and separately to the exterior followed by adjoining an independent $\nu$. Both operations contract Hellinger distance by Cauchy. For the weight $w$ the two images are within $\sqrt\epsilon$ by (1), because $w$ is exterior measurable. The triangle inequality gives the explicit upper $(4\sqrt{D_d(v)}+\sqrt\epsilon)^2$ in (3).

For a centered $v$, (2) also gives $\|E[v\mid B]\|_2\le\sqrt{(14+4\sqrt2)\epsilon}+\sqrt{D_d(v)}$ since $0\le P\le I$. This tests the slowest direction itself even if its original overlap was tiny.

## 3. A short Wilson lag for sparse traces

Take the $K$ separated spatial plaquettes of [WH304 §§1–5](wilson304.md), any finite $K$ fitting the side, $16\le R\le\beta^{3/20}$, $L=\lceil R^{4/3}\rceil$, $s\ge C_0 L$, $d=\lceil C_0 L\rceil$ for a sufficiently large absolute $C_0$. Use their joint trace reading $B$. Fix all links except those internal to the spacetime cubes of radius $4R$ about the faces as the exterior. We obtain
$$
        \boxed{\qquad\epsilon=C K R^{-8}\quad\text{in (1)}.\qquad}    \tag{4}
$$
In particular arbitrary rare raw units cost $O(K\beta^{-6/5})$ in squared norm already at lag $O(\beta^{1/5})$ on taking the largest integer $R$. There is no growth restriction on $K$ besides the separation and no time dilution. On $\beta\asymp\log m$, $m$ inverse spacing, $M/m\to A>0$ and $s\ge2M$, this applies unchanged at lag $M$ by contraction. For the spectral subspace of $P$ above $e^{-E/m}$ at any fixed $E$, the squared projection costs at most $e^{2Ed/m}$ times (2). Neither limit is required for (4).

Here is the input that makes the short lag possible. In any WH304 chart, with the measure $w\,d\Pr$, $w=g_{-d}h_d$, every single coordinate rectangle chord $D$ of longer side $u$ used there has fixed $q$-norm $O_q(\sqrt{u/\beta})$, $q\ge1$. Indeed let $A$ be the normalized slab kernel with insertion $D^q$ between rows $-d,d$. Then
$$
 \operatorname{Tr}((A^*A)^j)/\operatorname{Tr}(P^{4dj})
                 \le [C_q\sqrt{u/\beta}]^{2qj}.
$$
The numerator glues $2j$ marked slabs alternately reflected on one time circle. The Perron factors telescope. The thickened rectangles are disjoint with the margins of PR176i for sufficiently large $j,C_0$, including for a rectangle spanning time. The unmarked denominator tends to one at fixed side and cutoff. The numerator's $2j$-th root tends to $\|A\|$ by square summability (the insertion is bounded). Pair against the two nonnegative units. This is the alternating trace of [OP265 §2](operator265.md) applied to PR176i. It works regardless of the spatial distribution of the end weights.

For clarity, in WH304 §2 the paths and the two potential cutoffs use only these moments and deterministic Green estimates. In §3 each averaging step has the same fixed weights and uses only moments of individual rectangles by Hölder. Both integrations by parts, including for the larger radius, are supported strictly between the two weighted ends. Derivatives of $w$ never occur. These estimates work on the finite measure of mass at most one without dividing by its mass. The small-box conditional law in §4 is unchanged. Thus the expected squared Hellinger cost for each face against the common gamma reference, including the negative branch in §5, is at most $C R^{-8}$ under $w$ as well as at $w=1$. The $K$ interior kernels given the exterior are independent, though their larger estimation charts may overlap. The squared costs add as uppers by multiplication of affinities. Convexity at $w=1$ compares $\nu$ to the same product reference. The triangle inequality proves (4).

## 4. Two failures of extrapolation

* A single unweighted exterior comparison fails already for a rare bit of stationary mass $p$. Use the reversible refresh transfer $P=rI+(1-r)\Pi$ with averaging projection $\Pi$, $d=1$, and let $B$ be the bit. Take as exterior both adjacent rows. Comparing to the point mass at zero, followed by averaging, gives $E H^2(\mu,\nu)\le8p$. But $\|P F\|=r$ for its centered unit, even at $r=1-p$. In (1) choose $g=h=1_{\{1\}}/\sqrt p$. The weighted mass of the two-up event tends to one and the conditional middle bit tends to one there by the two-step transition formula. Its cost tends to two.
* Take the product with an independent sign at ratio $e^{-E/m}$, invisible to $B$. The insertion in (1) tensors with a contraction of norm one, so the local cost is unchanged. For fixed $E>0$ the sign loses a fixed fraction at $M/m\to A>0$. For $E=2\pi m/s$ it loses a vanishing fraction as $s/m\to\infty$. A static sign leaves an extra vacuum. These are comparisons outside the Wilson class. The full interval target rejects both latter cases.

**Decision.** Keep the two arms for the first simultaneous windows in [RC304](reveal304.md). Extend (4) to all relative orientations on adjacent faces. For subsequent reveals test the same estimate conditionally on the history, retaining the actual squared input cost for exceptional prefixes. Independence of the arms is given the whole middle row, which can fail after pinning additional information across both arms. This does not prove a full interval margin, unselected vacuum uniqueness or nontrivial total matching.
