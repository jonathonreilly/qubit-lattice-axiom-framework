# KE219. A signed curvature bound through the physical scale

27 December 2026 UTC. OpenAI Codex, working mathematics. Use the ordinary stationary Wilson SU(2) cylinders, half trace, probability Haar and cost $\beta(1-\operatorname{Re}U_p)$ per plaquette as in [MC218 §§1–2](match218.md), $\beta\ge1$. All endpoint functions below can depend on the whole row.

## 1. Which version of the bound holds?

Work on the slab $[-r,r]$ with $r$ large integral, $s\ge 8r$. Take one orientation per geometric face in the concentric cube of radius $r/4$, root at the corner of the cube of radius $r-1$, and paths in coordinate order from the root to the face bases. With $G_p$ the path product, put
$$
 Y_p=\sqrt\beta\,G_p(U_p-1)G_p^{-1},\quad F_p=\operatorname{Im}Y_p,\qquad
 W=|g(X_{-r})|\,|h(X_r)|,
$$
for gauge-invariant row functions of stationary second norm at most one. In particular $E W\le1$. No division by that expectation is used.

**Failure for the full chords.** There is a deterministic real unit coefficient list with
$$
            E\left|\sum c_pY_p\right|^2\ge c r^4/\beta .             \tag{1}
$$
This needs no restrictions on the paths. Given all links except one of a face, that link has density proportional to $\exp(v\cdot x)$ on the unit three-sphere with $|v|\le6\beta$. Its density is bounded above by $C\beta^{3/2}$ by integrating on a cap of radius $\beta^{-1/2}$ about the maximizer. Conditional on the others the face is a Haar isometry of the link. Thus with probability at least half $|U_p-1|\ge c/\sqrt\beta$, by the volume of a smaller cap. Use $\operatorname{Re}Y_p=-\sqrt\beta\,|U_p-1|^2/2$, take constant positive coefficients on $\asymp r^4$ faces and use Jensen. This rules out extending [MC218 (3)](match218.md) literally when $r/\beta^{1/4}\to\infty$, even with vacuum ends.

**Positive result for the signed fields.** Group the faces by a choice of last path axis $i$ **in** the face. For each group the path first goes along one fixed path per column in the other three coordinates on the initial $i$ plane and then straight along $i$. One common tree works for every face containing its last axis. For all six orientations together this prescription uses more than one tree, with the same root. Take deterministic real $c_p$ with $\sum c_p^2\le1$. With absolute $C_*,c,C>0$, if $r\ge C_*\beta\log(2+r)$, then
$$
 \limsup_{s\to\infty}\ \sup_{g,h,c_p}
       E\left[W\exp\left(c\left|\sum c_p F_p\right|^2\right)\right]\le C.
                                                                    \tag{2}
$$
This includes every fixed physical radius $r\asymp m$ at $\beta_m\asymp\log m$. It does not assert (2) for a plaquette transverse to the last axis. It bounds the *actual* signed linear forms and every fixed moment of the quadratic marks made from them. It gives no Wick rule.

## 2. A twisted convolution with exactly the ordinary normalization

Use $i$ temporarily as time, and put the $i$ links to identity on an open interval. In its frame the untransported signed face on an edge of that row is, up to sign,
$\sqrt\beta\operatorname{Im}(x\bar y)$ for consecutive link values $x,y$. Reversing the row edge gives the same description with $x,y$ inverted. For an arbitrary real three-vector $v$,
$$
 \beta x\cdot y+\sqrt\beta\,v\cdot\operatorname{Im}(x\bar y)
        \le \beta x\cdot O_v y+|v|^2/2 .                          \tag{3}
$$
In fact $(0,v)y$ is perpendicular to $y$ and has norm $|v|$, and $x\cdot ((0,v)y)=v\cdot\operatorname{Im}(x\bar y)$. Divide $I+\beta^{-1/2}(0,v)$ acting by left multiplication by $\sqrt{1+|v|^2/\beta}$ to get $O_v$. The discarded coefficient is at most $|v|^2/2$. Conjugating by inversion is also an orthogonal change. Each tilted link in one step carries just one combined vector in its chosen orientation.

Let $T=DCD$ on full row Haar, with $D$ the spatial half weight and $C$ the product of $\exp(\beta x\cdot y)$ convolutions. The omitted scalar factors cancel. The convolution is positive by the exponential series. For the product rotation $U$ of the links one has $UC=CU$ and
$$
 \|D C^{1/2} U C^{1/2}D\|_q\le \|T\|_q,\qquad 1\le q\le\infty ,   \tag{4}
$$
by Schatten Hölder with exponents $2q,2q$. The rotated kernel is positive pointwise. Apply (3) on each edge and step **before** taking norms, comparing positive integrals.

For $i=0$ the physical gauge projection commutes with $T$ and fixes its strictly positive unit Perron vector $\Omega$ by simplicity. The ordinary and physical top therefore agree. An open segment with gauge-invariant endpoints in temporal gauge uses the full $T$, with endpoint Haar vectors $|g|\Omega, |h|\Omega$ and division by $\|T\|$ per step. This follows by restoring the temporal links via successive vertex rotations. Thus deterministic tilts of the indicated bare fields in this gauge cost at most $\exp(\sum |v|^2/2)$ against $W$, by (3)–(4). The propagated color axes here start at one plane, with no initial transverse path.

## 3. The cost of the initial paths

Use [PH203 (1)](paths203.md) for the long straight prefixes from the initial plane, stopping strictly before the first active layer. For clarity the density estimate needed here has a direct proof. On $N$ link-disjoint paths of length at least $l\ge\beta$, conditional on everything off the paths, the joint density against independent Haar differs from one in sup norm by at most
$$
                      \exp(C N e^{-c l/\beta})-1 .                 \tag{5}
$$
To see this, select paths with specified nonzero harmonic orders $d_j$. Among their links choose a set meeting each plaquette at most once, with total weight at least $1/19$ of the total, giving each link weight $d_j$ (there are at most eighteen coface neighbors). Condition on the remaining links. The selected ones are independent, each with a rotated density proportional to $e^{v x_0}$, $0\le v\le6\beta$. In the order-$d$ irreducible representation its Fourier matrix has norm $c_d(v)/c_0(v)=I_{d+1}(v)/I_1(v)$ by the series in [TS219 §3](seam219.md), with the zero case read by continuity. Matrix entries are degree-$d$ harmonics, as follows by translating the harmonic highest-weight polynomial $z_1^d$ on the unit sphere in $\mathbb C^2$ by the two group actions. For $n\ge1$,
$$
 I_{n+1}(v)/I_n(v)\le I_2(v)/I_1(v)\le 1-c/\beta .
$$
For the first inequality, the sequence $I_k(v)$ on signed integer orders is log concave. It is the convolution of the sequences $(v/2)^k/k!$ for $k\ge0$ and its reversal, by the defining series. Their Toeplitz matrices have nonnegative two-by-two minors by the decreasing ratios and interval supports. The minors of the product are sums of products of minors by finite truncation and passage to the limit. The second ratio is the mean of $x_0$ under the tilted one-link law, so the cap argument of (1) applies. The ordered path products therefore have tensor Fourier norm at most $\exp[-c l\sum_j d_j/\beta]$, also after averaging. Fourier inversion costs at most $\prod(d_j+1)^2$ per tuple. Summation proves (5) by the geometric series with polynomial weights. This proof needs only $l/\beta$ bounded below, and permits adjacent columns.

For one group of marks the number of active prefixes is at most $C r^3$. The remaining factors, including $W$ and all transverse paths on the starting plane, are exterior. Replacing the starting frames by identity costs at most $\exp(C r^3 e^{-c r/\beta})$ in any positive integral of these marks against the exterior, since under product Haar the initial left multiplications do nothing. For the lower comparison to the identity-frame integral use (5) with error below $1/2$ by increasing $C_*$. For many copies at once use this comparison **one copy at a time**. This avoids needing a small total additive error as the number of copies increases.

With identity starting frames, gauge fixing in the $i$ direction from this plane gives exactly the bare fields of §2. At $i=0$ one may fix forwards and backwards starting on that plane, leaving the endpoint readings unchanged. In the untouched coordinates the change integrates out independent Haar gauges. The comparison was made before fixing the gauge. In particular the original initial path need not be independent of the rest of the field.

## 4. Spatial directions with arbitrary incoming time states

Take $i\ne0$. For one group put $M=\exp(\theta|\sum c_p F_p|^2)$ with $0<\theta<1/2$. Its insertion on a time slab of length $2r$ is a kernel between the **original** time rows. Its norm is the limit of the $p$th root of the ordinary thermal expectation of $p$ copies spaced $2r$ apart, alternately reflected in time, $p$ even tending to infinity at fixed $s$. Indeed the numerator after sewing is the trace of the $p/2$ power of the marked kernel times its adjoint, the denominator is the trace of the empty normalized transfer to power $2rp$, and all kernels are Hilbert–Schmidt at fixed size. The denominator tends to one. This norm dominates the desired pairing with $|g|,|h|$.

Apply §3 to these disjoint time slabs. The same initial $i$ plane works for every copy. In $i$ gauge the residual vertex average $\mathsf G$ may be placed on the closing step away from the marks. Reflected copies may reverse a transverse edge, which is covered by (3). For each copy use a fresh standard three-dimensional Gaussian $Z$ to write its exponential as the Gaussian average of a linear tilt with vectors $\sqrt{2\theta}\,c_p Z$. For fixed tilts, (3) and trace Hölder with $s$ factors in (4) bound the integral by the product of the tilt costs times
$$
                    \operatorname{Tr} T^s/\operatorname{Tr}\mathsf G T^s .
$$
The closing projection costs norm one and never has to pass a tilted kernel. The ratio here is the ordinary joint density at identity of all straight $i$-holonomies around the circle. Indeed gauge fixing leaves the last links $W$ with product Haar and conditional partition $\operatorname{Tr}U_W T^s$. Integrating $W$ gives the denominator. Use (5) with $N=2rp s^2$, $l=s$, on the disjoint cycles, to bound the ratio by $\exp(Crp s^2 e^{-cs/\beta})$. This estimate is multiplicative even for arbitrarily large $p$. After taking the root and then the spatial limit its cost tends to one.

The Gaussian integral per copy is at most $(1-2\theta)^{-3/2}$. Together with the initial path price this proves the one-group bound. At $i=0$ the same Gaussian average uses §2 directly. For at most four groups, apply $|\sum X_i|^2\le4\sum|X_i|^2$ and Hölder in the measure $W\,dP$ with $\theta=16c$. This proves (2).

**Checks and scope.** Compare the positive-kernel norm argument of [MC218 §2](match218.md) and the open segment in [KT28 §1](kinetic28.md). The straight-link estimate is a weaker large-length version of PH203, with its own derivation above. The [finite tests](kinetic219.py) and [log](KINETIC219.txt) address orientation, the kinetic rotation cost and the conditional density price. The rotation depends on the prescribed vector, before integrating the Gaussian. Allowing an arbitrary link-dependent rotation would invalidate (4). No conclusion for the physical gap or interacting match. Independent and formal checks open.
