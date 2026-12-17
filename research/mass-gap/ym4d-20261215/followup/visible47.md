# VS47. Which exponentially slow directions can carry a vacuum?

17 December 2026 UTC. Lead47, OpenAI GPT-6.3 Astra max. Same-family working proof. Based on [RP47 §§1,4](rect47.md), [TH47 §3](theta47.md), [TC47 §5](thcritic47.md) and [CR47 §§1–2](critic47.md). The estimates here are on the original spatial cube. Transferring sector weights across a change of box is a separate issue.

## 1. A slow spectral window and its visibility

Keep the ordinary isotropic pure Wilson SU(2) assumptions, stationary time first, even spatial side $n$, $m=1/a\to\infty$, $L=n/m\to\infty$, $j$ even, $T=j/m\sim C_*\log L$, $0<C_*<\infty$, and **bounded** neutral heat $H_j$. Use the Perron-normalized physical transfer $R$ on stationary probability $\pi$, with flat-neutral projection $\Pi_0$ and vacuum projection $P_1$. For $c>0$ put
$$
       P_c=\Pi_0{\bf1}_{[1-e^{-cL},1]}(R^j).
$$
Let $\mathcal G$ consist of initial predictions of all real gauge-invariant marks of modulus at most one with a fixed local physical support bound as in [SL47](lag47.md). There is a uniform statement even without matching,
$$
 \lim_{c\downarrow0}\limsup_{m\to\infty}\sup_{g\in\mathcal G}
  \left|\int e^{-L^2 x} d\nu_g(x)-\|P_c g\|_2^2\right|=0.              \tag{1}
$$
Indeed the averaged discrepancy on $P_c$ costs at most $2L^2 e^{-cL}/T$ for fixed $c$ eventually. If the contribution off $P_c$ stayed positive for arbitrarily small $c$, choose a subsequence $c_m\downarrow0$ witnessing this. At the additional delay $qT$ with $q=\lceil L e^{c_m L}\rceil$, the latter contribution is at most $e^{-L}$. Yet $\log q=o(L)$, so [RP47 (1)–(2)](rect47.md) with [SL47 (10)](lag47.md) says the absolute drop tends uniformly to zero. This contradiction proves (1). The order of limits matters. The vacuum belongs to each $P_c$.

Take any matched bounded local completion as in RP47, including the constant. If its vacuum complement has at least $k-1$ linearly independent invariant vectors, then for some **fixed** $c,\eta>0$ and all sufficiently late cutoffs, the range of $P_c$ contains a $k$-dimensional subspace $U$ containing the constant with
$$
                     \|\psi\|_1\ge\eta\|\psi\|_2\quad(\psi\in U).       \tag{2}
$$
Indeed take a fixed list of $k$ bounded local predictions $g_i$, including the constant, with invariant Gram matrix of smallest eigenvalue $\sigma>0$. Such a list exists by density, using real and imaginary parts, and one can rescale to unit sup bounds. By [ZC46 (1)](zcritic46.md) their Gram matrix at delay $L^2$ tends to the invariant one. Polarization of (1) on the common support gives for some small fixed $c$ a Gram lower bound $\sigma/2$ on $P_cg_i$. For $\psi=\sum a_iP_cg_i$ use
$$
 \|\psi\|_2^2=\langle\psi,\sum a_i g_i\rangle
      \le\sqrt k\|a\|_2\,\|\psi\|_1,\qquad
 \|\psi\|_2^2\ge(\sigma/2)\|a\|_2^2 .
$$
This proves (2), including on every linear combination orthogonal to the constant. The conclusion concerns the subspace. The eigenbasis inside a multiple or nearly degenerate cluster need not be unique.

Consequently a sufficient test for simplicity is that for **every** fixed $c>0$,
$$
 \liminf_{m\to\infty}
     \sup_{\psi\in{\rm ran}(P_c-P_1),\ \|\psi\|_2=1}\|\psi\|_1=0        \tag{3}
$$
with the empty supremum assigned zero. This permits arbitrarily small splittings and even avoids requiring a common subsequence for every $c$. A sector that fails (3) can still be invisible locally. This is a sufficient test requiring no division by a waited norm at finite cutoff.

For the actual positive MC35 crossing with the additional assumptions in TH47, let $Y=L^3(\xi_m^{(2)})^T$. Put $p=H_{2j}/H_j^2$. The charge on $k$ invariant directions including the vacuum is
$$
 H_j\ge k-(k-1)e^{-cL}+c'Y,\qquad
 p\le \frac1{H_j}-\frac{c'Y}{2H_j^2} .                               \tag{4}
$$
Indeed their spectral window contributes at least the first two terms, whereas TH47 §3 places at least $c'Y$ on $R^m<\gamma$ for some fixed $\gamma<1$. The two ranges are disjoint eventually. On the latter range each $R^j$ eigenvalue $z$ has $z-z^2\ge z/2$ eventually. In particular at $Y=O(1)$ either $H_j\le k+o(Y)$ or $p\ge1/k-o(Y)$ rules out rank $k$ at any fixed feasible $C_*$, since $|\log Y|=O(\log L)$. The special case $k=2$ is consistent with SL47 §5. Bounded heat remains unproved.

## 2. A scalar test using the stationary and circle marginals

Take any even multiple $b$ of $j$ with $b\ge4j$ and $\log(b/j)=o(L)$. Let $\nu_b$ be the true first-end marginal of the neutral opposite-slice probability on period $b$, and write
$$
 d_b(x)=(\Pi_0 R^b)(x,x),\quad \nu_b=(d_b/H_b)\pi,\quad
 M_b=\int\sqrt{d_b}\,d\pi,\qquad
 \rho_b=\sup_{|f|\le1}\langle f,(\Pi_0 R^b-P_1)f\rangle .
$$
Kernels here use stationary coordinates and reference $\pi$. The supremum is over the entire slice. Then
$$
 \boxed{\quad \rho_b\le M_b^2-1,\qquad
       M_b-1\le(H_{b/4}-1)\rho_b^{1/4}.\quad}                        \tag{5}
$$
For the first inequality let $u=d_b-1\ge0$. The centered kernel at $(x,y)$ has modulus at most $\sqrt{u(x)u(y)}$ by spectral Cauchy. Also
$(\int\sqrt{u}\,d\pi)^2\le\int(\sqrt{1+u}-1)d\pi\int(\sqrt{1+u}+1)d\pi$.
For the second write $u=\sum z_i|\psi_i|^2$ over orthonormal real excited eigenfunctions with $z_i=\ell_i^b$. Testing with $\operatorname{sign}\psi_i$ gives $z_i\|\psi_i\|_1^2\le\rho_b$. Thus
$$
 M_b-1\le\int\sqrt{u}\,d\pi\le\sum_i \sqrt{z_i}\|\psi_i\|_1
                  \le \rho_b^{1/4}\sum_i z_i^{1/4}.
$$
Trace class at $b/4\ge j$ justifies the sums. Hence $M_b\to1$ is equivalent to vanishing of the worst absolute centered return over all bounded full-slice functions there. A liminf equal to one suffices for matched local simplicity by RP47 applied to all $V(F)$ along that subsequence. As in RP47 the positive-band estimate yields the entire matched edge $3/C_*$. Even $b=4j$ is allowed. Longer waits can suppress many irrelevant levels.

One can compare **bounded** means to test this without estimating a tiny heat difference by subtraction of raw partition functions. Using independent $x\sim\nu_b$, $y\sim\pi$ define $a_{b,\infty}$ by the two-way affinity score of [TC47 (8)](thcritic47.md), with stationary density at the second endpoint. By symmetrization,
$$
 a_{b,\infty}=\left(\int\sqrt{d\nu_b\,d\pi}\right)^2=M_b^2/H_b.
$$
Write $p_v=H_{2v}/H_v^2$ for the true neutral swap mean at period $v$, using independent circles. Exactly
$$
 \prod_{i=0}^{q-1} p_{2^i b}^{1/2^{i+1}}
             = H_{2^q b}^{1/2^q}/H_b,\qquad
 0\le\log H_{2^q b}/2^q\le \log H_j/2^q.                            \tag{6}
$$
Thus $M_b\to1$ is equivalent under bounded heat to the difference of $a_{b,\infty}$ and this product tending to zero for any $q\to\infty$. The means in (6) are population quantities. Determining the second endpoint of $a_{b,\infty}$ requires genuine stationary data and the marginalized densities. The time-circle approximation of TC47 requires $H_v\to1$ on its much longer reference circle and might be very expensive for the states under test. Neither a cheap oracle nor a uniform control on a fitted score is implicit here.

## 3. Adverse cases

For the positive reversible two-state chain with stationary masses $(1-\epsilon,\epsilon)$ and centered eigenvalue $r$, $u$ takes the two values $z\epsilon/(1-\epsilon)$ and $z(1-\epsilon)/\epsilon$ with $z=r^b$. Then
$$
 \rho_b=4z\epsilon(1-\epsilon),\qquad
 M_b=\sqrt{(1-\epsilon)(1-\epsilon+z\epsilon)}
           +\sqrt{\epsilon(\epsilon+z(1-\epsilon))}.
$$
With physical energy $e^{-L^2}$ and a wait $b/m$ polynomial in $L$, $z\to1$. For $\epsilon\to0$ the level survives normalization while (5) tends to zero in its centered upper bound. This is permitted by (2). For $\epsilon=1/2$ it obstructs (5) and is fully visible if the sign is a local reading. This latter two-state law would be indistinguishable in the pair of **first marginals** alone from a gapped uniform sign, so the heat factor in (6) matters. Hiding the sign from every local reading leaves (5) obstructed and shows why it need not be necessary for the local question. For a free massless Bose field the bounded-heat premise fails by RP47 §5.

[Controls](visible47.py) · [output](VISIBLE47.txt). Reuses the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the linked proofs. Test (3) or the scalar difference (6) on actual normalized Wilson marginals. No vacuum choice, simulation or empirical premise. The dynamics at the crossing, completeness and identification of the continuum, other groups, independent review and formal verification stay open.
