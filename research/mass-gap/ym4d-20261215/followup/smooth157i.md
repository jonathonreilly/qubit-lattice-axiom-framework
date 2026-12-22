# SC157i. A power saving for coherent Wilson curvature under distant pins

22 December 2026 UTC. OpenAI Codex. Working argument. The earlier $O(1)$ action in a box of radius $\beta^{1/4}$ allows a systematic curvature of order $\beta^{-1/2}$ throughout it. We get a strict gain after transport and averaging. The inputs are the ordinary single-face case of [HP155i (1)](power155i.md) and the two deterministic fillings in [BG107 §§2–3](bulk107.md). No assumed running, translation invariance of the state, or lower bound on the probability of the pins.

## 1. Claim

Use the isotropic four-dimensional Wilson SU(2) law, probability Haar per link, quaternions and unscaled action $H_r=\frac12\sum_{p\subset Q_r}|1-U_p|^2$ for the closed vertex cube $Q_r=[-r,r]^4$. Write $Y_r$ for its tangential surface part. The exponent is $-\beta$ times the action. Suppose the ordinary specification holds in an embedded $Q_{4T}$, with arbitrary exterior data, where
$$
 T=\lfloor\beta^{.251}\rfloor,\quad b=\lfloor\beta^{.01}\rfloor,\quad
 L=\lfloor\beta^{.04}\rfloor .
$$
Use increasing coordinate order for the path from $x$ to $x+z$, with product $P_x(z)$. For each positive link $e=xy$ put
$$
 W_e(z)=P_x(z)U_{e+z}P_y(z)^{-1},\qquad
 V_e=\frac{\operatorname{av}_z W_e(z)}{|\operatorname{av}_z W_e(z)|},
 \quad z\in\{0,\ldots,b-1\}^4 .
$$
Use $U_e$ for a vanishing denominator and invert on reversal. For some absolute $0<\tau\le .005$, put $a=\tau/16$, $\epsilon=a/10$, $\eta=\beta^{-1/2+\epsilon}$ and $N=\lfloor\beta^{1/4-a}\rfloor$. Uniformly in the data, for sufficiently large $\beta$,
$$
 \Pr\left\{H_N(V)> C\beta^{-\tau}\ \text{or}\
        \max_{p\subset Q_{2T}}|1-U_p|>\eta\right\}
       \le C e^{-c\beta^\epsilon}.                                 \tag{1}
$$
In particular the root mean square chord of $V$ on $Q_N$ in units of $\beta^{-1/2}$ is $O(\beta^{-6a})$ off this exception. We derive $\tau$ with constants uniform for $0<\epsilon\le .0001$ in the deterministic inequalities. Constants in the exceptional probability can depend on the final choice.

Call the chord cutoff on $Q_{2T}$ good. Its failure has the stated bound by HP at $p=4-4\epsilon$, $l=1$, $x=\beta^\epsilon$, and a polynomial union bound. Indeed $12\lceil8\beta^{1/4}\rceil<T$ eventually. Sliding a link across the successive coordinate segments costs at most $4b$ plaquettes. Thus $|W_e(z)-U_e|\le Cb\eta$ on the good set. The mean has length $1-O(b^2\eta^2)$ by the variance identity. Multilinearity in the four quaternion factors, including conjugation on inverses, gives
$$
 V_p-1=\operatorname{av}_z P_x(z)(U_{p+z}-1)P_x(z)^{-1}
                    +O(b^2\eta^2) ,                               \tag{2}
$$
for a face based at $x$, since the shifted paths telescope for a common $z$. In particular $|V_p-1|\le C\eta$. These statements apply whenever the stencils fit.

## 2. Cancel the tile integrals before estimating the remaining action

For $\beta^{.249}\le r\le T$ condition on the whole exterior of $Q_r$ including the surface links. Write $M_r$ for the minimum of $H_r$ with that surface. We prove, with absolute constants,
$$
 \Pr\{\text{good},\ H_{r-b}(V)>C(M_r+r^4\beta^{-1-.02}+x/\beta)
                     \mid\text{exterior}\}\le e^{-x},\quad x\ge0 . \tag{3}
$$
The surface cost may be retained in numerator and denominator. Tile the strictly interior vertices by disjoint boxes of $L$ sites per side, leaving strips of width $<L$. In each of the $m$ tiles set to identity the coordinate tree from its least corner, paths in increasing order. This is exact in product Haar. Condition on tree values and transform the remaining links including crossing links with the corresponding vertex gauges. All remaining links still have product Haar as reference. Tree integrals have mass one. No boundary vertex of $Q_r$ moves. A deterministic trial can be put in this gauge too.

On one tile let $A$ be three real coordinates per non-tree edge with tree entries zero, and $d$ the ordinary signed curl. The tree loop of any one edge sweeps at most $4L$ squares by sliding across the later coordinates. They can be taken distinct. Thus $|A_e|\le C L\|dA\|_2$ (a deliberately loose bound), $\|A\|_2\le C L^3\|dA\|_2$, and $\|d\|\le C$. The corresponding group chord bound for one link is $CL\sqrt{H_{\rm tile}}$. Use
$$
 I=\int \exp[-\beta\|dA\|_2^2/2]\prod_e j_0\,d^3 A_e,
 \qquad j_0=1/(2\pi^2).
$$
Here and below counting norms include colors. The exponential map has probability Haar density $j_0(\sin |A|/|A|)^2$ near zero.

**Upper with a reward.** For an absolute $\lambda>0$ sufficiently small,
$$
 \int_{\rm good} e^{-\beta H_r+\lambda\beta H_{r-b}(V)}
             \le I^m \exp(C r^4\beta^{-.02}).                       \tag{4}
$$
Integrals use the conditional product Haar reference. Drop the negative costs outside whole tile faces. At most $C r^4(b/L+L/r)$ rewarded faces have a stencil outside a single tile. Charge $C\beta\eta^2$ each by (2). Within a tile the principal logs have size $CL\eta$ by the loop bound with the maximum chord. Taylor gives
$U_p-1=(dA)_p+O(L^2\eta^2)$, hence $|dA|_\infty\le C\eta$. In (2) each conjugator differs from identity by $O(bL\eta)$ in this frame. Thus the corresponding linear term for $V_p-1$ is the ordinary translate average $(B dA)_p$, with the same $O(L^2\eta^2)$ remainder. Errors in both exponents cost at most $C\beta L^2\eta^3$ per face.

Bound the log-coordinate density by $j_0$, extend the integrals to the whole Euclidean spaces and use the Gaussian of $I$. The vector $\sqrt\beta\, dA$ is standard normal on the curl subspace. The average $B$ followed by restriction has norm at most one by Jensen and squared Hilbert–Schmidt norm at most $C L^4/b^4$ by counting the $b^4$ weights per output. If $s_i$ are its singular values on the subspace, the reward costs $\prod_i(1-\lambda s_i^2)^{-1/2}\le\exp(C L^4/b^4)$. This gives (4), since
$$
 \beta\eta^2(b/L+L/r)+\beta L^2\eta^3+b^{-4}\le C\beta^{-.02}.
$$

**Lower with the same $I$.** For any tree-gauged trial $W$ matching the boundary we have
$$
 Z_r=\int e^{-\beta H_r}\ge
 I^m\exp[-C\beta H_r(W)-C r^4\beta^{-.02}].                          \tag{5}
$$
Perturb by right multiplication by exponentials. On all free links outside the tiles and all non-tree links tangential to a tile surface use caps of log radius $\beta^{-2}$. There are at most $C r^4(1/L+L/r)$ of them, so log volume costs at most this count times $C\log\beta$. For remaining non-tree links use log perturbations $\xi$, extended by zero on tree and cap entries. Take the quadratic Gaussian of $I$ on this coordinate subspace. Its integral with the same density factors per remaining entry is at least $I\exp(-C L^3\log\beta)$ per tile. Indeed the removed dimension is $O(L^3)$ and the Schur complement of the precision has eigenvalues between $c\beta L^{-6}$ and $C\beta$ by the loop bound, also after taking a principal block of the inverse and inverting. This accounts for the missing density factors as well.

Restrict each tile Gaussian to $|\xi|_\infty\le L^2/\sqrt\beta$. This retains at least half the mass per tile by the one-edge dual norm bound $CL/\sqrt\beta$ and a union bound. By symmetry its mean is zero and the conditional expectation of $\beta\|d\xi\|_2^2$ is at most $C L^4$. The Haar density correction costs at most $C L^4/\beta$ per entry in log. On tile faces the perturbed word less one is
$$
 W_p-1+(d\xi)_p+E_p,\quad
 |E_p|\le C\left(\beta^{-2}+L^4/\beta+
         (L^2/\sqrt\beta)\sum_{e\subset p}|1-W_e|\right).
$$
This follows by expanding in the perturbations first, replacing trial factors by identity only in the linear term. On other faces only caps can move, so $d\xi=0$ there and $|E_p|\le C\beta^{-2}$. In fact any tile edge incident to a face leaving that tile is tangential to its surface. Summing, using the trial loop bound on the tiles,
$$
 \beta\sum |E_p|^2\le C(r^4 L^8/\beta+L^{10}H_r(W)).
$$
Apply $|v+E|^2\le(1+\beta^{-.02})|v|^2+(1+\beta^{.02})|E|^2$ with $v=W_p-1+(d\xi)_p$. In expectation the linear cross term in $v$ vanishes. Jensen on the exponential after dividing out the quadratic Gaussian now gives (5). In detail the expected excess exponent costs at most
$C[\beta H_r(W)+r^4\beta^{-.02}+\beta^{.02}(r^4L^8/\beta+L^{10}H_r(W))]$.
The last two powers of $L$ are affordable and $(1/L+L/r)\log\beta\le C\beta^{-.02}$. This proves the lower even for a trial with large links. Minimizing in (5) and using (4) proves (3).

## 3. Fill only the smoothed field in the bulk

Apply (3) simultaneously for the integer radii in range with $x=\beta^{.1}$. The additional exceptional probability is at most $T e^{-\beta^{.1}}$. For $N\le n$, $2n\le T$, average over $1.4n<r<1.9n$. Construct a trial for $M_r$ using $U$ down to radius $r-b$ and $V$ on the surface at $s=r-2b$. In between take the unit normalization of $(1-t_e)U_e+t_e V_e$, where $t_e$ is the minimum endpoint depth from the outer surface minus $b$, divided by $b$ and clipped to $[0,1]$. The weights on a face differ by $O(1/b)$. With one common weight the face word differs from the linear interpolation of the two face words by $O(b^2\eta^2)$ as in (2). Varying the weights costs $O(\eta)$. This bounds the shell cost by $Cbn^3\eta^2$, including the transition faces. Every face straddling the interface from the outside uses at most surface edges of the inner cube there.

Fill $Q_s$ using BG (4) or its thin version below BG (6). Hence
$$
 M_r\le Cbn^3\eta^2+
 \begin{cases}
   C sY_s(V),\\
   C\delta sY_s(V)+C\delta^{-3},\quad 0<\delta\le1/100,\ s\ge2/\delta .
 \end{cases}
$$
The comparison (3) holds with the minimum, so there is no measurability or independence requirement on this trial. The surfaces are disjoint in faces and strictly outside $Q_n$. The three additive errors from shell, tile comparison and tail sum to $O(\beta^{-.01})$ even at $n=T$. With $B_n=H_n(V)$ the first choice gives $B_n\le C_1(B_{2n}-B_n)+C\beta^{-.01}$. Thus both bounds hold,
$$
 B_n\le\theta B_{2n}+C\beta^{-.01},\quad \theta=C_1/(1+C_1)<1,\qquad
 B_n\le 2^{-20} B_{2n}+C_\delta ,                                 \tag{6}
$$
choosing a sufficiently small fixed $\delta$ for the second.

Use the dyadic multiples of $N$ up to $T$. At the top $B\le C T^4\eta^2\le C\beta^{.004+2\epsilon}$. Down to the first multiple in $[\beta^{.2505},2\beta^{.2505})$, the second recursion gives $O(1)$ since the damping is $O(\beta^{-.01})$. From there to $N$ the first gives (1) with
$\tau=\min(.005,-.00025\log_2\theta)$.
This fixes $a,\epsilon$ consistently. The small gain relies on spare distance beyond $\beta^{1/4}$. It does not estimate the total unsmoothed fluctuation integral on physical distances.
