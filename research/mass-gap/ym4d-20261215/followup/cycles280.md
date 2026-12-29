# AC280. Angular cycles recover the full Wilson row, with uniform control on slow states

29 December 2026 UTC. On [OC280 §1](orientation280.md) and the history inputs of [HM273 §1](match273.md). Same-family argument. [Finite checks](cycles280.py). No numerical Wilson data.

## 1. Resolving all signs by one cycle

Use any connected graph in tree gauge with $q\ge3$ chord holonomies $F_i=r_i+v_i$. Haar is product on these coordinates before weighting. Orient quaternion space so $ij=k$. Take the axis $n=v_1/|v_1|$ and let $\theta=\arccos r_1$. Record each $r_i$ and each $v_i\cdot v_1$, $i>1$. This fixes the polar data. In the plane normal to $n$ write $\phi_i$ for the azimuth of $v_i$. All required projections are nonzero almost surely for any absolutely continuous law. Use a positive planar frame with normal $n$, with arbitrary zero of azimuth.

Use the cycle $2,3,\ldots,q,2$. On each ordinary edge record $v_i\cdot v_{i+1}$. For the closing edge record either
$$
      v_q\cdot v_2\qquad\text{or}\qquad
      v_q\cdot\operatorname{Ad}(F_1)v_2.                              \tag{1}
$$
The latter inserts a loop on the connector between two measured vectors. It is still one dot product, now involving the first loop too. Subtract the axial product and divide by the two projected lengths. The results are cosines of successive azimuthal increments $d_i$, with final increment $\phi_2-\phi_q+\psi$, where $\psi=0$ or $2\theta$. Thus the sum is $\psi$ modulo $2\pi$. The record has $3q-2$ scalar entries, allowing a duplicate in the untwisted case $q=3$.

The untwisted record generates (1) of OC280 modulo null sets. The second option generates **the entire gauge orbit** modulo null sets. Indeed any other consistent set of increments picks signs $\sigma_i$ with
$$
                 \sum_i(\sigma_i-1)d_i=0\pmod{2\pi}.                 \tag{2}
$$
Every nonconstant choice has coefficient $\pm2$ on some $\phi_i$. Its exceptional set has Haar measure zero by rotation of that vector alone. The only possible alternatives are the constant choices. The constant minus choice in the second option needs $4\theta=0$ modulo $2\pi$, also Haar-null. In the first option it gives reflection in the axial plane through $v_2$. This leaves exactly the common reflection of OC280. Reconstruction is measurable by testing finitely many sign lists. No assertion for an arbitrary singular output law.

A single long cycle can be poorly conditioned. Among all $2^{q-1}$ sign sums two can be close even if neither is near the required closure. We use short cycles and bound the probability of a spurious near-closure against the true one.

## 2. Finite precision without a vacuum or a heat premise

Use the ordinary isotropic SU(2) Wilson transfer $R$ and spatial side $s\ge4$ of OC280, so $q=2s^3+1$. Partition $3,\ldots,q$ into $b=\lceil(q-2)/k\rceil$ nonempty lists of size at most $k$ with $1\le k\le q-2$. Start each at 2 and close each back to 2 with the second option of (1). The count is $3q-3+b$. Quantize the following **derived angles**, computed before quantization, to intervals of width $h\in(0,1)$:
* $\theta_i=\arccos r_i$ for every $i$, and the polar angle from $n$ for $i>1$,
* $\arccos\cos d_i$ for each cycle edge.

Let $Q$ be Haar conditioning on the joint cells, including every winding coordinate in the construction. For $\beta>0$ there are absolute constants such that with
$$
      p=C(1+\beta)^{3/2} b\,2^{k+1}(k+3)h,\qquad
      u=C\beta q(k+3)h,
$$
we have
$$
      \boxed{\|(1-Q)R\|^2\le (e^u-1)^2+2p.}                           \tag{3}
$$
In particular a vector in $1_{[\rho,1]}(R)$ has relative reconstruction error at most the square root of the right side divided by $\rho$, also after any wait. For $Z_j=\operatorname{Tr}R^j$, integer $j\ge2$,
$$
                 1-j(p+u)\le
            \frac{\operatorname{Tr}(QRQ)^j}{Z_j}\le 1.               \tag{4}
$$
Also $1-(p+u)\le\|QRQ\|\le1$. Thus the relative error after replacing the operator by its own Perron normalization vanishes for $j(p+u)\to0$. At $k=\lfloor\log_2 q\rfloor$, $h=q^{-6}$, $\beta=O(\log q)$ the record uses $3q+O(q/\log q)$ angles and $O(q\log q)$ bits and works in (4) through $j\le q$. [RC270](roots270.md) gives a smaller label budget for a different cubature. Here the cells are actual gauge-invariant row observations and (3) applies on the original Hilbert space.

**Proof.** Call a point bad if in any cycle a sign list other than all plus in (2) lies within $(k+3)h$ of closure. Given all raw links except one specified non-tree link, its law on an ordinary circle of length at least two or in a two-step bridge with the two neighbors fixed and temporal links still exposed is bounded against probability Haar by $C(1+\beta)^{3/2}$. Indeed the six staples give a linear tilt of size at most $6\beta$ and the chord cap of radius $(1+6\beta)^{-1/2}$ at a maximizer has this order of inverse mass and bounded log loss. Tree gauge only left and right translates this link. For a nonconstant sign list expose all but the link with coefficient $\pm2$. Under its Haar reference its azimuth is uniform. For constant minus expose all but link 1. The discrepancy is $-4\theta$, with bounded Haar angular density. A union over lists and cycles gives probability at most $p$ in both settings. Null polar sets can be included. In particular for $B$ the bad set,
$$
               (R1_B R)(x,y)\le p R^2(x,y),\qquad
               \|1_B R\|^2\le p.
$$
The second inequality uses absolute values of the input and the positive kernels. The first integrates the middle spatial row once with its full action. Conditioning the raw temporal links at both steps before using the single-link estimate justifies it for every endpoint.

If $x$ is good and $y$ lies in its cell outside null sets, align the first axis and the azimuth of 2. On each cycle the signed increments of $y$ are within $h$ of some signed choices for $x$. Their target totals differ by at most $2h$, so goodness forces all plus. Thus each azimuth differs by at most $(k+1)h$ modulo a turn. Each link in tree gauge differs by at most $C(k+3)h$ in chord. The pointwise ratio $R(y,z)/R(x,z)$ lies in $[e^{-u},e^u]$ for every other row $z$ by telescoping plaquette products before integrating time links, using separate endpoint gauge invariance. This holds also with $R^j$ by integration. It holds in both directions whenever at least one point is good.

For $f=Rv$, its mean squared deviation from $Qf$ is half the mean of $|f(x)-f(y)|^2$ for two independent Haar points conditional on their common cell. When at least one is good, the difference is at most $(e^u-1)R|v|(x)$. When both are bad use $2(|f(x)|^2+|f(y)|^2)$ and the bridge bound. This proves (3). The cell diagonal formula gives
$$
    \operatorname{Tr}(Q R^j)\ge e^{-u}\int_{B^c}R^j(x,x)\,dx
                               \ge (1-p-u)Z_j .
$$
Set $A=R^{1/2}Q R^{1/2}\le R$. The nonzero eigenvalues equal those of $QRQ$. In the eigenbasis of $R$ apply scalar Jensen to each diagonal entry of $A^j$, then the tangent inequality for $x^j$ at the corresponding eigenvalue of $R$. Summation gives $\operatorname{Tr}A^j\ge Z_j-j\operatorname{Tr}((1-Q)R^j)$. The upper is eigenvalue monotonicity. The Perron estimate follows from $\operatorname{Tr}(QR^j)/Z_j\le\|A\| Z_{j-1}/Z_j$ as $j\to\infty$ at fixed box. No knowledge of the Perron vector enters the record.

## 3. Which physical observables are recovered

For an open rectangular output box in [HM273 §1](match273.md), use a tree of edges in direction $a$ with all coordinates after $a$ zero. The chords can equivalently be replaced by rooted elementary face loops. For each non-tree edge in direction $a$ at $x$, let $l>a$ be the largest index with $x_l>0$. Take the square between this edge and its translate by $-e_l$, oriented to use the original edge positively, transported to the tree root. Its two $l$-edges belong to the tree. In tree gauge this is the new edge times the inverse of the earlier edge, up to cyclic starting convention fixed by starting at the new edge. In increasing order of the later-coordinate sum at each $a$ this is a triangular, Haar-preserving bijection. It is conjugation equivariant. Consequently (1) with the detour recovers every gauge cylinder of this output using only the elementary face reals and transported dot products. For $q<3$ use all reals and dots, since reflection on a proper span extends to a rotation.

At a fixed output level $i$ and box the density relative to raw Haar is bounded by $B_i$ uniformly at sufficiently large depth by HM273. The sign failure bound of §2 then uses $C B_i b 2^{k+1}(k+3)h$ by direct Haar comparison. Outside that event angle cells determine the transported faces to chord error $C(k+3)h$ up to common conjugation. Reconstructing the tree costs at most an additional factor $q$ by telescoping. Thus a continuous gauge test can be approximated in raw second norm to arbitrary accuracy uniformly in depth at fixed box, using one representative per nonempty cell. On the bad part pay twice its supremum times the square root of the bad probability. Angular cell tests can in turn be approximated by continuous functions of the record in Haar second norm and hence under the same density bound. Conditional expectation given the fine field contracts this error. Apply to each independent history, telescope bounded products and pass to reflected norm by raw Cauchy. This uses nonlinear tests **inside** each conditional reading. Marginal means of the individual dots would not recover a joint law.

Hence this family generates the whole HM273 matched space. Any finite list of output links embeds in an open box. If a larger backward neighborhood requires more buffer, translate the whole cylinder forward first. The closed span with all positive translations is reducing for the self-adjoint semigroup. Its orthogonal complement cannot contain a nonzero component killed by a strictly positive translation, since $e^{-tH}$ is injective. This last argument concerns the limiting strongly continuous representation. There is no assertion of vanishing error at a fixed level uniformly in the size of the output box, or of totality of HM273 inside all buffered Wilson families.

**Decision and sources.** The untwisted angles leave a genuine discrete ambiguity, made harmless on the slow space by OC280 for its specified tree. The twisted angles retain the entire sign. Keep the latter for matching and test the former in OC280 (7) at the physical period. A sign tensor that is independently retained multiplies the normalized heat by $1+e^{-M/m^2}$ or $1+e^{-\mu M/m}$ as in OC280. Discarding such a sign is unjustified by the cycle proof. Compare J. Watson [§2 (13)–(18), (21)–(23)](https://arxiv.org/pdf/hep-th/9311126), who keeps the discrete sides of a common reference plane. Generic rigidity searches concerned Euclidean distance frameworks. Here (2) is proved directly on the circle, including the conjugation angle. Prior searches and additional source comparisons in [OC280 §5](orientation280.md). No heat upper, total interacting identification or physical spectrum conclusion.

Read [OpenAI's November Block.lean, lines 35–160](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L35-L160) directly. The likelihood is a probability on the finite tag lists on the stated branch hypotheses. Conditional on a tag choice the density factors over links with positive continuous penalty weights and integrated mass one. Thus at any fixed level with bounded coefficients the local density bound in HM273 applies also to enlarged finite boxes, with no bound uniform over levels presumed. Default code and open PR searches on Wilson angular cycle and Wilson chord orientation returned no matches. Wilson sign reconstruction returned open #10114, whose description distinguishes a scoped two-step chart calculation from the full construction. Its construction is not used. The [checks](cycles280.py) test actual modular sign choices, degenerate closures and a noncommuting compression on which removing the factor $j$ from the trace tangent argument fails.
