# WR105. How rare can a persistent Wilson event be?

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument on the supplied isotropic four-dimensional SU(2) Wilson law. No empirical input, independent check or formal verification. This uses the bulk, path and normalization inputs of [TL104](theta104.md), [TP104](theta104power.md) and [TW97b](improved97b.md) on the branch at 99401bc4b. It gives a restriction on rare signals, leaving the full physical contraction open.

## 1. The bound

Take infinite time first at each finite spatial side $s$, coupling $\beta$, probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Write $A$ for the symmetric temporal-gauge kernel, $T$ for its gauge projection, $\lambda=\|T\|=\|A\|$, $\psi$ for the positive unit vacuum and $\pi=\psi^2 dx$. Put $Pf=\psi^{-1}T(\psi f)/\lambda$. This stationary row transition is self-adjoint with $0\le P\le I$. Define
$$
 V=s^3,\quad b=\beta^{1/3},\quad q=\max\{b^{-1/11},(b/s)^8\},
 \qquad M=Vq^{3/20},\qquad d_0=V/\beta .
$$
For sufficiently small $q$, some absolute $C$, every integer $k\ge1$ and every $f\in L^2(\pi)$,
$$
 0\le \langle f,P^k f\rangle_\pi
 \le \max\{e^{-kd_0}\|f\|_2^2,\ e^{CM}\|f\|_1^2\}.                 \tag{1}
$$
In particular take the independently randomized reflected records $A_-,A_+$ of [OS104](offset104.md), with $k=j-2L$. The same result holds for any pair of reflected private displays of the two exteriors, independent given the inner rows, whose conditional laws depend only on the adjoining rows. For an event $D$ of marginal probability $p>0$,
$$
  \Pr(A_+\in D\mid A_-\in D)
       \le \min\{1,\max(e^{-kd_0},p e^{CM})\}.                      \tag{2}
$$
No quantization, minimum atom, flag count, coordinate visibility or independence of spatial regions is required. The estimate includes success selected using the entire first display. Sharing a private random seed between the ends would violate the conditioning hypothesis.

## 2. A fourth-moment estimate for a much larger class of row laws

Let $h$ be a bounded nonnegative invariant Haar-unit vector with
$c_h=\langle h,Ah\rangle=\lambda e^{-d}$, $0\le d\le d_0$. In TW97b §1 use consecutive law $h(x)A(x,y)h(y)\,dx\,dy/c_h$ and its reversible chain, with marginal $\mu_h=h Ah\,dx/c_h$. Conditional entropy minus action per step equals $\log c_h+D_h$, where $D_h=D(\mu_h\Vert h^2 dx)\le d$ by comparison to the vacuum chain. The eigenfunction equation for $h$ is unnecessary.

The individual fourth-moment proof with the factor $e^d$ can lose $d^2$ per face. Pay this change of measure only once. For the spatial faces in the first row and the temporal faces crossing the step put $Z_i=\beta\,\mathrm{chord}_i^2/8$, with temporal chord $|x_e-y_e|$. For **every** subset $J$ of these $6V$ entries,
$$
 E\exp(\textstyle\sum_{i\in J}Z_i)\le e^{d+C|J|}.                   \tag{3}
$$
Weaken each indicated coupling to $\beta/2$, spatially on both endpoint halves. The new positive kernel dominates the insertion and commutes with gauges. In the periodic trace fold of TW97b §§1,7, a period $u$ now has $u|J|$ marks. Each final nonempty marking has at least $uV$ marks, so its weight is at most $|J|/V$ in total by preservation of mean count. The full ratio costs at most $CVu+CV\log(2\beta)$ in logarithm as there. Take the $u$th root and $u\to\infty$ at fixed geometry for the norm ratio, then divide the quadratic form by $c_h$. This proves (3) for overlapping faces too.

Since $0\le Z_i\le\beta/2$, Jensen and expansion of $\prod_i(1+e^{Z_i-t})$ give
$$
 E\sum_i(Z_i-t)_+\le d+6V\log(1+e^{C-t}),\qquad
 E\sum_i Z_i^2\le\beta d+C'V\le C''V.                             \tag{4}
$$
The second estimate integrates twice the first over $[0,\beta/2]$. TW97b (4)'s forward and backward martingale calculation applies separately at each link with that link's own fourth norm. Summing its fourth powers gives
$$
 E\sum_e |X_{n,e}-X_{0,e}|^4\le C V n^2/\beta^2 .
$$
Thus on any length $K$ the scaled logs $z_n$, their conditional means $m_n$ and centered differences $y_n$ of TL104 have summed fourth moments at most $CVn^2$ on row $n$ by Jensen. The scaled spatial curvature has summed fourth moments at most $CV$ on every row. These are spatial sums under the possibly biased law.

## 3. Keeping a variable endpoint in the exchange

Here are details transferring TP104's estimates to §2. Use its moving cutoff $c$, path length $K=\lfloor cb\rfloor$ and both choices $c=q,q^{1/10}$. The preliminary fixed-small-multiple path of TW97b §8.3 also costs $O(V)$ since $(K+1)d_0\le C V/b^2$ for $K=O(b)$. All changes from $\log 2$ in the chain entropy, including the endpoint divergences and TL104 (20), cost at most $C(K+1)d_0$, absorbed even by $Vq^{3/2}$. In particular TW97b §8.3's absorption still gives TL104 (3).

* For TW97b §§4–5 and TL104 (8), (16)–(19), each local polynomial of total degree four in displacements is bounded by a constant times the sum of fourth powers of its incident coordinates. Bounded incidence and §2 give $CVK^3$ summed in space and time, also with the independent Gaussian columns, whose variances remain at most $K$. The rotation bounds use the sum of squared bilinear terms and the unchanged Gaussian covariance. The linear absolute sum of means costs at most $CVK^{3/2}$ by Hölder. In (18) a fixed anchor repeated $K$ times costs $K\cdot CVK^2$ before rescaling. The seed average in (19) is still taken before Cauchy.
* For TP104 (P2) one needs a nonlocal check. Let $a'$ be the scaled terminal curvature, $B_X=I-LL^*/C_0$ the finite-range contraction of TP104, and $B'$ its terminal version. For either $B$,
$$
 E\sum_i|(B^n a')_i|^4\le C V(1+n)^6 .
$$
Indeed a row has Euclidean length at most one on at most $C(1+n)^3$ nearby entries. Square the local sum of squares and count each input in at most that many rows. Further, $E\sum_{ij}|(B_X-B')_{ij}|^2\le CVK/\beta$ by bounded incidence and §2. On the bounded-degree pattern of this difference apply Hölder with exponents $4,2,4$ jointly in the entry and the path in each telescoping summand. The power-$n$ difference paired with $a'$ costs $CV(1+n)^4\sqrt{K/\beta}$ including the $n$ terms. This is exactly the bound used in (P2).

The Gaussian precision, gauge paths and deterministic singular-value counts are unchanged. Thus (P2)–(P3) and TL104's two trial laws through (20) apply to $h$ and $g=\psi$, with an error $CM$ in each final lower bound. This step reads the path estimates, not merely the numerical conclusion (P1).

For any bounded real invariant $F$ multiply **only the integrand** at the $h$ end by $e^F$, keeping the original trial laws, anchors and seeds. In one order the $h$ end is the initial row of law $\mu_h$. In the opposite order it is a gauge transform of a terminal row of that same law by stationarity. Both variational lower bounds therefore gain $\mu_h F$. Symmetry identifies the two integrals and $A\psi=\lambda\psi$ removes the chosen time. Averaging cancels the signed row entropies and mean actions as in TL104 (20), giving
$$
 \log\int e^F h\psi\,dx\ \ge\ \mu_h F-CM,\qquad
 D(\mu_h\Vert\pi)+D_h\le 2CM.                                      \tag{5}
$$
For the second inequality insert $F=\log[(Ah)/(c_h\psi)]$, bounded and invariant at fixed geometry by strict positivity and compactness. Its exponential integrates to one against $h\psi\,dx$, and its mean is half the sum displayed. The case $F=0$ gives $\int h\psi\,dx\ge e^{-CM}$.

## 4. Amplification at every lag

For any nonnegative unit $v\in L^2(\pi)$ with $\langle v,Pv\rangle>e^{-d_0}$, the gauge average of $\psi v$ has squared Haar norm $z^2\ge\langle v,Pv\rangle$. After division by $z$ its normalized Rayleigh quotient is at least the original one. The vacuum pairing before division is $\|v\|_1$. Apply (5) with $F=0$ after normalization, first for bounded functions and then by truncation and the strict inequality. Since $d_0\le M$,
$$
                         \|v\|_1^2\ge e^{-CM}                       \tag{6}
$$
after enlarging $C$. This projection step also covers events invisible to some gauge averages.

Take $u=|f|/\|f\|_2$ for $f\ne0$ and $a_i=\langle u,P^i u\rangle$. Positivity of the kernel reduces the upper bound to $u$. The $a_i$ are positive, nonincreasing and log convex by the spectral theorem. If $a_k>e^{-kd_0}$, put $l=\lfloor k/2\rfloor$. Then $a_{2l+1}/a_{2l}\ge a_k^{1/k}>e^{-d_0}$ since $2l\ge k-1$. Use (6) on $P^l u/\sqrt{a_{2l}}$ and stationarity of its unnormalized first moment. This gives $a_k\le a_{2l}\le e^{CM}\|u\|_1^2$, proving (1).

For a display function $H$ put $f=E[H(A_-)\mid X_L]$. The reflected pairing equals $\langle f,P^k f\rangle$ by Markov separation. Both norms in (1) can only decrease under conditioning. Taking $H=\mathbf1_D$ and dividing by $p$ gives (2), also valid for unit functions supported on $D$ in the sense of the same upper bound on their raw return. For the centered unit indicator the return is at most $(\min\{1,\max(e^{-kd_0},p e^{CM})\}-p)/(1-p)$ if $p<1$. At a row (1) applies after any prior wait to the normalized survivor. Its first norm must be evaluated **after** that wait.

## 5. Discrimination and limits

For $\beta\to\infty$, $s/b\to\infty$, $M=o(V)$ and $d_0\to\infty$. At $aj\to D_0>0$, $L=o(j)$, $a\downarrow0$, $as\to\infty$ with these joint conditions, any sequence with $\log(1/p)/M\to\infty$ has vanishing conditional success. In particular $p\le e^{-\epsilon V}$ gives exponential decay in $V$ if also $\beta=O(j)$ and $\epsilon>0$ is fixed. A near-perfect success requires $p\ge (1-o(1))e^{-CM}$. This is a relative constraint even on a redundantly encoded signal. It gives no margin for all larger probabilities.

For a reversible comparison bit of probability $p$ with transfer $\Pi+e^{-ag}(I-\Pi)$, $\Pi$ the stationary projection, the exact conditional success is $p+(1-p)e^{-akg}$. At fixed physical duration both fixed positive $g$ and $g\downarrow0$ violate (2) for $p=e^{-V}$ eventually. Thus that scale tests more than a physical gap. Conversely at $p=e^{-\sqrt M}$ both models obey (1) for every lag eventually, since $\|f\|_1^2\ge p\|f\|_2^2$ on the two states. They give different physical answers. The estimate still allows arbitrarily rare slow signals on this latter scale. It proves neither full contraction, nontrivial matching nor vacuum simplicity in a limit.

The next test is to replace the global $CM$ in (5) by a cost for the region supporting the endpoint change. Dropping it because the signed means cancel fails to account for the remaining fluctuation and entropy errors. A single marked-face estimate paid separately for each coordinate also loses (4).

**Search and verification.** Searched the default branch for killed transfer and open PRs for Wilson small sets, with no matching bound used. The finite-chain comparison in Sharad Goel, Ravi Montenegro and Prasad Tetali, [Mixing Time Bounds via the Spectral Profile, definitions 1.4–1.5](https://tetali.math.gatech.edu/PUBLIS/GMT.pdf#page=3), minimizes the Dirichlet ratio on small supports. Here (6) uses the full first norm, and §4 derives the discrete-time step directly. [Finite checks](wilson105.py) exercise (3)–(6), the even and odd lag argument, the bias of a shared coin and the two controls. They do not check the Wilson path inputs.
