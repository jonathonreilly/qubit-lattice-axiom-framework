# VE314. Remove the forced level from its own pressure budget

31 December 2026 UTC. Working implication on [TC310 §§2–3](twocut310.md), [VI263 §§2–3](vac263extra.md) and [VG264 §3](vacuum264.md), retaining all their geometry, pressure and conditional Gibbs hypotheses. Same-family exploratory argument with [exact controls](vacuum314.py).

Use the ordinary isotropic four-dimensional Wilson SU(2) transfer $R=T_n/\lambda_n$ at spatial dyadic side $n$ with probability Haar, one cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both half actions, temporal integration and actual Perron divisor. Keep the same finite positive coupling on all volumes compared at one cutoff. Write $z_j=\rho_j^{n/2}$ for the eigenweights with multiplicity, $z_0=1$, and $D_n=Z_{n/2}=\sum_j z_j$. A sufficient test for TC310 (2) along the sequence is
$$
 \sup_n D_n<\infty,\qquad
 \limsup_n\sup_{j>0} z_j(D_n-z_j)^7<1.                 \tag{1}
$$
In particular the unselected total positive-buffer match with bounded raw second norms of VG264 §3 has simple vacuum if $m=o(n)$. Take stationary time and spatial limits as in that result at each fixed cutoff before passing to matched cutoffs. This does not establish the spectral inputs, matching, physical scale or a gap.

## 1. The forced column gives an operator norm

Suppose the bounded-reading bound of VM263 (1) fails along a subsequence. Apply [VM263 (1)](median263.md) as the bounded-reading target in TC310 §2 with $w=n/64$, less probable stationary mark $U$, conditioned infinite-volume law $\nu(U^c)=o(1)$ and one-slab deletion $A$. This construction uses bounded half-period heat. Take subsequential limits
$$
 D_n\to D,\quad C_n=n^4(P_n-P_\infty)\to C,\quad
 \operatorname{Tr}A^{32}\to1+x .
$$
As in TC310 §§2–3, $\|A\|\to1$, $x\ge0$ and the three deletion pressure secants give $0\le C\le14\log(1+x)$. No numerical bound on $x+q$ from the two-cut score is used.

Let $K$ require a mark in one specified spatial cell of the slab. For fixed $t>0$ let $B_t$ penalize every unmarked cell by $e^{-t}$ in that slab. In stationary coordinates the pointwise kernel comparison and VI263 bulk pressure comparison give
$$
 B_t\le K+e^{-t}R^w,\qquad
 \|B_t\|\ge \exp[-C_n/64-t64^3\nu(U^c)] .
$$
Indeed the cylinder pressure dominates the penalized bulk pressure, which at each fixed cutoff is at least $P_\infty-t\nu(U^c)/w^4$. Multiply the pressure difference by $n^3w$. Domination on absolute values, then the cutoff limit followed by $t\to\infty$, give $\liminf\|K\|\ge e^{-C/64}$.

## 2. Locate an actual excited level

Set $L=A^{16}$ and $H=R^{16w}-L$. These are symmetric compact operators with nonnegative kernels. Requiring the fixed column in all sixteen slabs implies $H\ge K^{16}$ pointwise. Reflection symmetry gives self-adjoint $K$, so after extraction
$$
 y=\lim\|H\|^2\in[e^{-C/2},1].
$$
The upper uses domination by $R^{16w}$. The mixed quartic trace estimate of TC310 §3 yields
$$
 \|LH\|_{\rm HS}^2=\operatorname{Tr}(HL^2H)=o(1).
$$
Indeed these four quarters require both mark values, of vanishing torus probability, and the multiplying trace $Z_n$ is bounded. Nonnegative kernel inner products also give
$$
 D_n=\operatorname{Tr}(L+H)^2\ge \operatorname{Tr}L^2+\operatorname{Tr}H^2,
 \qquad D-y\ge1+x.
$$

Choose unit norm eigenvectors $v,u$ of $H,L$ at their positive norms by taking absolute values in the Rayleigh quotient. Then $\|Lv\|,\|Hu\|=o(1)$ by the product estimate and the positive limiting norms. Thus $v$ is an approximate eigenvector of $(L+H)^2=R^{n/2}$ at $y$. For $y<1$ this isolates an excited eigenweight tending to $y$. At $y=1$ the vector $u$ is also an approximate eigenvector there, with $\langle u,v\rangle=o(1)$ since $\|Lv\|=o(1)$. Their span contains a unit vector orthogonal to the Perron vector with vanishing residual. This again gives an excited weight, even for arbitrarily small observable overlap.

Consequently $y(D-y)^7\ge e^{-C/2}(1+x)^7\ge1$, contradicting (1). The raw variance bound follows by VG264 §3 from the resulting uniform bounded-reading estimate. Only the offending copy of the level was removed, including at multiplicities.

## 3. Falsification scope

A single excited weight $4/5$ passes (1) although restoring its own weight in the budget fails. On a diverging physical half-period this can describe energies tending to zero. A fixed positive physical energy gives weight tending to zero and passes too. For a stationary two-state reset with retention tending to one over the half-period, even a vanishing stationary mass of the second state leaves a limiting score of one. The strict test then fails. Many small weights can pass at low purity. These are spectral controls only.

## 4. Restrict the candidate level to the cubic scalar space

With [SM302 (1)](scalar302.md) and [RM302 §1](critic302.md) and all their hypotheses, one may take the supremum in (1) only over excited levels fixed by translations, signed spatial permutations and flat center flips. Keep $D_n$ **full**.

For this version begin with a violating sequence of raw readings for TC310 (2). Center and normalize, split into real parts and project onto gauge invariants as in VG264 §3. Thus $(n/\ell)^2\gamma\to\infty$ with $\gamma=\|\Pi f\|_2^2$ and $\|f\|_2\le1$. The best bounded-reading constant in VM263 (1) must diverge along this same sequence. Otherwise VG264 §3 on a bounded subsequence gives a uniform raw estimate there. Use a bounded witness, possibly on a different cube, for §§1–2 above while retaining the raw witnesses for SM302.

Suppose first that $y<1$. Let $g$ be uniform on the finite spatial symmetry group just specified in stationary coordinates. With $v$ as in §2, define $M=E_g|gv\rangle\langle gv|$ and let $P$ project onto the weights of $R^{n/2}$ in $[y/2,1]$. All translates have the same vanishing residual at $y$ by commutation. Hence $\operatorname{Tr}(PM)=1-o(1)$ and $\operatorname{rank}P\le 2D_n/y$. Nonnegativity of $v$ and positivity preservation of the symmetries imply
$$
 \|E_g gv\|^2=E_g\langle v,gv\rangle
 \ge E_g|\langle v,gv\rangle|^2
 =\operatorname{Tr}M^2\ge(1-o(1))^2y/(2D_n).
$$
After normalization the average still has vanishing residual. It therefore gives a scalar excited weight tending to $y$.

For $y=1$ the average could approach the Perron direction. Apply SM302 (1) with $b=2$ to $1,f$ from the raw violation. Its $W$ is bounded by the full heat and pressure bounds. Thus after extraction the first scalar excited half-period weight tends to $z\ge e^{-C/2}$. Now $D-z\ge D-1\ge1+x$ from §2, giving $z(D-z)^7\ge1$ as required. This endpoint argument avoids assuming two asymptotically orthogonal vectors remain orthogonal after symmetry averaging.

## 5. Just the first two excited weights suffice in either list

Order the chosen excited list $x_1\ge x_2\ge\cdots$ with multiplicity, padding by zeros if necessary. It may be the scalar list on §4's inputs. Keep the full $D=D_n$, so $D\ge1+\sum_i x_i$. For $g(x)=x(D-x)^7$,
$$
  g(x_2)<1\quad\Longrightarrow\quad
    \sup_{i\ge3}g(x_i)\le\max\{g(x_2),\, 92/100\}.                   \tag{2}
$$
Indeed $g$ is nondecreasing up to $D/8$, settling $x_2\le D/8$. Otherwise put $v=x_2>D/8$. Since $D\ge1+2v$, $v>1/6$ and $v(1+v)^7<1$, whence $v<1/4$. Now
$$
       D<v+v^{-1/7}<147/100 .
$$
The last inequality holds at both endpoints of $[1/6,1/4]$ by seventh powers and between them by convexity. Hence $x_i\le D-1-2v<3D/4-1<41/400$ for $i\ge3$. Increasing $D$ up to $147/100$ and then $x_i$ up to $41/400$ bounds $g(x_i)$ by $(41/400)(547/400)^7<92/100$, proving (2).

Thus in (1) it suffices to take $j=1,2$ in the chosen list. Taking only the largest weight with its own subtraction cannot justify this scalar simplification. For weights $2/5,1/10$ and $D=3/2$, $g(2/5)<1<g(1/10)$. These are possible positive transfer eigenratios at one duration. For instance on four equiprobable atoms take
$$
 (1-2/5)\Pi+(2/5-1/10)E+(1/10)F
$$
where $\Pi$ averages everything, $E$ averages on the partition $12|34$ and $F$ averages on $1|2|34$. Taking positive roots replaces the two nontrivial weights by their corresponding roots in the mixture. This is a spectral comparison only, with no claim of a Wilson or symmetry realization. It refutes the shortcut from the first score to the full numerical test, without asserting an extra vacuum in the example.

**Decision.** Try bounded ordinary $D_n$ and a strict limsup margin for the first two scalar scores on $m=o(n)$, retaining the complete heat in both subtractions. The pressure of the forced column does not have to be estimated separately. Reopen the full-list alternative if the symmetry hypotheses fail. A level of weight $4/5$ on the diverging physical period still passes while its physical energy tends to zero. Keep [GR314](gram314.md) and [SD311](drift311.md) at a fixed physical interval for the separate edge question. No interacting total identification, unselected Wilson vacuum or physical gap is established.
