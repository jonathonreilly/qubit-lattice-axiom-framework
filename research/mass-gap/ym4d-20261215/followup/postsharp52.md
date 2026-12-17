# PO52 addendum. Costs of the two cap restrictions

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, postreview52. Same-family exploratory derivation in the setting of [PO52](posterior52.md), using [CR52 §1](critic52.md), [HS51 §1](static51.md) and [LB51 §2](labels51.md). No independent check. Take $n$ even, $n\ge4$, $j\ge3$ of either parity, $\beta\ge1$. Use the same redrawn target, exterior and fresh noise as in PO52. Put
$$
 f(t)=\tfrac34(\sqrt{1+t^2}-t),\quad
 q=\tfrac34(1-6/\sqrt{37}),\qquad
 d=f(5)+4f(6)-2q^2>0.322 .
$$
For every projection of HS51, for $0<\epsilon<d$, $0<c<d-\epsilon$,
$$
 J_S^B\le (1+4/\epsilon)\mathcal L+C_{\epsilon,c}|S|e^{-c\beta},
 \qquad
 J_S^A\le (1+2/\epsilon)\mathcal L+C_{\epsilon,c}|S|e^{-c\beta}.
$$
For gauge projection alone, the version A statement holds with $d$ replaced by $13/2$. In particular one can take any $0<c<9/2$ at coefficient two. Approaching $13/2$ requires a larger coefficient. There is no such rate asserted here for version B. All constants are independent of the target probabilities, volume and period.

## Actual link on the ordinary Wilson torus

Write $Z_1(u)=\int_{S^3}e^{u x_1}dx$ for Haar probability. Then $Z_1(u)\asymp (1+u)^{-3/2}e^u$ for $u\ge0$ by integrating in polar angle with density proportional to $\sin^2\theta$ and $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$.

Let $D_e$ sum $1-\mathrm{tr}/2$ on the six plaquettes incident on the actual spatial link $e$. In the ordinary thermal law of PO52 the estimate
$$
 E e^{\beta D_e}\le C\beta^9
$$
needs no reflection in time. Work before temporal gauge fixing. In direction $\nu$ of $e$ take its layer from coordinate 0 to 1. Cut the spatial torus between these layers and between $n/2$ and $n/2+1$. Reflection $x_\nu\mapsto1-x_\nu$ pairs the halves. Condition on the crossing links at both cuts. They are vertex-disjoint, so one can set all to identity by gauge changes depending only on them. For the convention $U'=g_{\rm tail} U g_{\rm head}^{-1}$ choose identity at tails and $U$ at heads. The remaining product Haar reference measure is unchanged. A crossing plaquette now has half trace the dot product of reflected tangential links, by the product $U_\mu(z+\nu)U_\mu(z)^{-1}$, with the order interchanged at the other cut. Internal plaquettes have equal weights on reflected configurations. This also holds when six crossing factors at $e$ are deleted.

For unnormalized factors $e^{\beta\,\mathrm{tr}/2}$ the full partition integral is consequently
$$
 \iint w(A)w(B)\prod_{t\in T}K(A_t,B_t)\,dA\,dB,\qquad
 K(x,y)=e^{\beta x\cdot y},
$$
where $w$ contains the internal factors and $T$ indexes all crossing plaquettes. Label the two half configurations in reflected coordinates, inverting links if necessary. $K$ is Gram by the tensor features $\Phi(x)=\bigoplus_{m\ge0}\sqrt{\beta^m/m!}\,x^{\otimes m}$. The Haar mean of $\Phi$ has inner product $Z_1(\beta)$ with every $\Phi(x)$, hence $K-Z_1(\beta)$ is Gram by centering. Expand just the six factors at $e$ as constant plus centered kernel. Products are Gram by tensoring, so each integrated term is a squared norm. The constant choice gives $Z_{\rm full}\ge Z_1(\beta)^6Z_{\rm del}$. Therefore $E e^{\beta D_e}=e^{6\beta}Z_{\rm del}/Z_{\rm full}\le C\beta^9$, with the stated normalization.

Use $V=\sqrt\beta(X_0+X_1)+G^V$ with noise distinct from the observation noise. In (3) of PO52,
$$
 k_e=|b_e|\ge X_{0,e}\cdot b_e=\beta(7-D_e)+\sqrt\beta\,g,
 \qquad g=X_{0,e}\cdot G^V_e .
$$
The six traces are unchanged by temporal gauge fixing with the seam elsewhere. Given the integer path, $g$ is standard normal. Hence $E e^{-k_e}\le C\beta^9 e^{-13\beta/2}$. Splitting at $k_e=10\beta$ in the two-sided bound on $Z_1$ gives
$$
 E[1/Z_1(k_e)]\le C(1+\beta)^{21/2}e^{-13\beta/2}.
$$

## Either link, including the private completion

This argument uses the actual asymmetric lift without exchanging the two entries. For a private $x=\widehat X_e$, append one further Perron neighbor $z'$ to the neighbor $z$ of LB51, so $z$ has its full spatial weight. No change is needed to $Z$ in the information experiment. For the actual $x=X_{0,e}$ use $X_{-1}$ instead of $z$. At each choice take the four links parallel and opposite to $x$ in its spatial faces and the link at $e$ in that preceding slice. These five links share no plaquette with one another. The spatial displacements are the four different signed transverse unit vectors, pairwise nonadjacent for $n\ge4$. The fifth link is in a different layer and displaced in time only. For this marginal estimate use only the seam, integer slices, private slices and $V$, conditioning on all their variables except the six free links. In particular do not condition on $W$, the noise producing $V$, the target or the fresh observation. In the private case use the extended lift. In the actual case the private normalization depends on $V$ only. Each opposite variable enters its interaction with $x$ by an orthogonal transformation of the unit quaternion, which preserves Haar. In these coordinates the joint conditional density of $x,y_1,\ldots,y_5$ is proportional to
$$
 \exp\{\beta(a\cdot x+\textstyle\sum_i (x+b_i)\cdot y_i)\}.
$$
Here $a$ is unrestricted, $|b_5|\le5$, and $|b_i|\le4+|V_i|/\sqrt\beta$ for the four spatial variables. The latter see three remaining spatial staples, one adjacent slice and their own field $V_i$. The fifth sees four spatial staples and one farther neighbor. For $j=3$ the farther actual neighbor is $X_1$, across the fixed symmetry seam. Its link can be permuted and rotated or signed but is still a fixed unit quaternion. The half-step expansion at $V$ removes the direct $X_0,X_1$ interaction.

The field length for $x$ is $k=\beta|a+\sum_i y_i|$. Integrating $x$ first in the numerator, and the five neighbors first in the denominator, gives
$$
 E[1/Z_1(k)\mid\mathrm{rest}]
 =\frac{\prod_i Z_1(\beta|b_i|)}
 {\int e^{\beta a\cdot x}\prod_i Z_1(\beta|b_i+x|)\,dx}
 \le C(1+\beta)^{15/2}\exp\{-\beta\textstyle\sum_i f(|b_i|)\}.
$$
Indeed the two-sided bound on $Z_1$ costs at most $C(1+\beta)^{3/2}$ per ratio since $|b_i+x|\le |b_i|+1$. Apply Jensen to the denominator's remaining exponential under uniform $x$, whose mean is zero. For $t=|b|$ one has $E_x|b+x|-t\ge f(t)$. To see this, average first over signs of $x$ and put $v=(\widehat b\cdot x)^2$ for $t>0$. The sign average is
$$
 \sqrt{(1+t^2+\sqrt{(1+t^2)^2-4t^2v})/2}.
$$
It is concave in $v$ and bounded below by the chord from $\sqrt{1+t^2}$ to $\max(1,t)$. Use $E v=1/4$. The case $t=0$ is immediate.

Finally $f$ decreases and is convex. Thus $f(|b_5|)\ge f(5)$ and for $i\le4$,
$$
 f(|b_i|)\ge f(6)-q\,|G_i^V|/\sqrt\beta .
$$
This last substitution is made **after** averaging over the conditioning variables, evaluating the bound on the original joint lift. The four noise vectors are independent standard four-dimensional normals given the integer path. Their norm has moment $E e^{u|G_i^V|}\le C(1+u)^3 e^{u^2/2}$ for $u\ge0$ by completing the square in the radial integral. Consequently
$$
 E[1/Z_1(k)]\le C(1+\beta)^{27/2}e^{-d\beta}.
$$
No torus law for the private entry has been used.

## Charging the flags

For each free variable with field $b$, mark it bad when $b\cdot x<\epsilon\beta$, including fields of length below $\epsilon\beta$. Its conditional probability given $Z$ is at most $e^{\epsilon\beta}/Z_1(|b|)$. Thus the expected number of bad entries and the entropy of their flags given $Z$ are each at most $C_{\epsilon,c}|S|e^{-c\beta}$ at the stated rates, by subadditivity and Jensen for binary entropy. The strict slack in $c$ absorbs all polynomial factors, including an extra $\beta$ for the noisy readings.

For an edge with any bad entry, supply its whole noisy reading with the flags as $H$. The cost per such reading is at most $4\beta$ nats by comparison to centered noise of covariance $I/2$, since $|W_e|\le2\sqrt\beta$. The flags in B may depend on the hidden decomposition of the sum. Nonetheless $Y$ was redrawn from $W$ independently of the lift and noise, so $Y$ and $H$ are conditionally independent given $W,Z$. The entries on edges with no bad flag retain their product of cap laws given $Z,H$. Drop both entries of every edge with a bad flag from this remaining input. Each good cap has curvature at least $\epsilon\beta$ in the normal coordinates of PO52 §3, since $k\cos\theta\ge\epsilon\beta$. After scaling and summing, the good input log Sobolev constant is at most $m/\epsilon$, where $m=1$ in A and $m=2$ in B. Applying PO52 §2 to the remaining readings gives, with $\rho=2m/(2m+\epsilon)$,
$$
 I(Y;U\mid Z)\le \rho J_S+(1-\rho)I(Y;H\mid Z).
$$
Subtract from $J_S$ and use $\mathcal L\ge I(Y;W\mid U,Z)$ to obtain the displayed claims. These estimates leave the information held by the exterior, physical running and the continuum questions open.

Different cap thresholds are possible. In B on the ordinary torus, use $\epsilon_A$ for actual and $\epsilon_P$ for private. By the product inequality applied to the two gradients of the scaled sum, the constant is at most $1/\epsilon_A+1/\epsilon_P$. Thus the coefficient is $1+2(1/\epsilon_A+1/\epsilon_P)$ for any $0<c<\min(13/2-\epsilon_A,d-\epsilon_P)$. For $j\asymp t/a$ this supplies a local comparison with coefficient $o(j)$ even without any cap deletion if $\beta=o(j)$ by PO52 (1). A sum over colors or a sweep over a lattice does not prove a comparable contraction for a signal already predicted by any of the exteriors. [Controls](posterior52.py) · [output](POSTERIOR52.txt).
