# LT215. A fixed finite alphabet sees every slow Wilson state

26 December 2026 UTC. Working estimates for the stationary pure isotropic four-dimensional Wilson SU(2) model. At each cutoff **the number of symbols per link is independent of spatial volume, waiting time and target precision**. The exact label law has interactions of unbounded range. The range cost on an ordinary heat circle is treated separately. The surviving finite-label correlation still requires a dynamical upper bound.

## 1. Split plaquettes before changing any link

Use spatial side $s\ge4$, $V=s^3$, probability Haar, and the transfer $P$ with both spatial half weights, time-link integration, true Perron division and ground-state conjugation. Let $\mu$ be its stationary probability. Initially use ordinary periodic time of length $b\ge4$. The action is $\beta\sum_p(1-F_p)$, $F_p=\operatorname{Tr}U_p/2$, $\beta>0$. Include the common factor $e^{-2\beta}$ per plaquette when computing the partition. Inside that factor put
$$
 W_p=e^{\beta(1+F_p)}=L_p+R_p,\qquad
 L_p=\sum_{j=0}^{D}\frac{[\beta(1+F_p)]^j}{j!}.
$$
Fix $a\ge1$ and take $D=\lceil C_0(1+\beta+a)\rceil$ with a sufficiently large absolute constant. Call a face marked with probability $R_p/W_p$, independently over faces **given all true links**. This is a Poisson tail of mean at most $2\beta$, hence
$$
  0\le R_p/W_p\le\delta=(2e\beta/(D+1))^{D+1}\le e^{-C_1-a}.       \tag{1}
$$
Here $C_1$ can be any required absolute constant on increasing $C_0$. The bound follows by exponential Markov at the optimizing positive argument for mean $2\beta$.

For the marked set $A$ use $R_p$ there and $L_p$ everywhere else. Call a link bad when incident to any marked face. Keep a single erasure symbol on each bad link and integrate it by Haar. At every good link use a fixed positive degree-$6D$ Haar cubature $Q$ on the quaternion sphere, recording its node. Record the mark bits too. A rule symmetric under inversion with $O((D+1)^3)$ nodes exists. Restrict polynomials to the unit sphere and eliminate powers above one in the last coordinate using the sphere equation. There are $O((D+1)^3)$ remaining monomials. Express their Haar moment vector as a convex combination of at most one more than this many evaluation vectors on the compact sphere, then average with the inverted rule.

This gives an **exact positive joint label law** $\nu$. Indeed at fixed $A$ the weight in any good link is polynomial of degree at most $6D$ since it enters each of six incident plaquettes linearly before taking powers. Thus changing the integrations simultaneously leaves the mass of each mark pattern unchanged. Erasure does not mean replacing any factor by one. The mark law, including its normalization, is exactly the original one.

Two faces are adjacent if they have links that coincide or lie on one common plaquette. This graph has bounded degree $d_0$. Distinct connected components of $A$ have disjoint bad link sets and no plaquette meets two such sets. Thus for fixed good nodes the continuous integrations factor by components. The number of connected $j$-sets through a specified face is at most $K^j$ for an absolute $K$, by traversing a rooted spanning tree in at most $2j$ steps. Fix $C_1$ so $K\delta\le e^{-a}/4$.

## 2. Reflected slab readings and an inverse

Pass to infinite stationary time **at fixed side**. For clarity here is how all local label laws pass to this limit. On a good link let $K_q(u)$ be the real reproducing kernel for evaluation at node $q$ on degree-$6D$ restricted polynomials in Haar second norm. Sum the products of values at $q,u$ of an orthonormal polynomial basis. This kernel is equivariant under simultaneous inversion. A grid label function $G$ supported on finitely many links and marks can be lifted to a signed function $\widehat G$ of the true links and marks. For each assignment on its good links sum $G$ times
$$
                       \prod_e Q(q_e)K_{q_e}(U_e).
$$
Keep the erasures and mark bits as determined by $A$. This identity for expectations follows at fixed $A$ by restoring Haar at every unobserved good link and then applying the reproducing formula at each observed good link. It holds for products on disjoint link sets, using the **same** marks. The lift is bounded at fixed support. Averaging any required marks given the links uses only the incident faces. This proves convergence from periodic times by the Perron limit of the original transfer. No cubature is applied to a Perron vector. The lift of one is one by exactness of $Q$.

Use $n\ge16$ and the slab $[-n,n]$. Observe the label links with both endpoints in $[-n+2,n-2]$ and all mark bits on faces with vertices in $[-n+1,n-1]$. Thus all decisions about the observed erasures lie strictly inside the slab. Let $\nu_n$ be this finite record law and
$$
                 C G=E[\widehat G\mid X_n]
$$
in the true lifted experiment, where $X_t$ is the full spatial row. Place a **reflected** second observation in $[n+k,3n+k]$, $k\ge0$, using inversion on reversed links. The operator $T_k$ of the pair against its common marginal $\nu_n$ satisfies
$$
           T_k=C^*P^k C,\qquad \|C\|\le1 .                        \tag{2}
$$
The first identity follows by the disjoint lift, Markov property of the original path and reversal. At $k=0$ the observations still have disjoint supports and independent mark draws given the path. Hence $C^*C$ is a genuine pair operator with both marginals $\nu_n$, a contraction by Cauchy. This proves the norm bound despite the signed inverse, so the lift to the boundary descends to marginal almost-everywhere classes. Both $C,C^*$ preserve constants. We need neither a Markov property for the label sequence nor a uniform pointwise bound on the inverse. Use the full row space at $k=0$. At $k>0$ the time links project onto gauge invariants.

## 3. Returning an arbitrary signal to the grid

Start from the full spatial row $S$ at zero. Include in a domain $U$ all its links and all bad links in each marked component whose bad links coincide or share a plaquette with any link of $S$. Stop with failure if a link of the domain has a vertex outside $[-n+4,n-4]$. A successful domain, its failure indicator and the good nodes in every face meeting it can be read from the displayed slab. In fact, to find the next bad links one only looks at plaquettes through the present links, then at marks incident to the links of these plaquettes. If a marked face is found, add all four of its links. This advances time by at most two. The exploration can stop at the first exit. By construction no external bad link shares a plaquette with the successful domain.

Failure needs a connected marked set touching this initial neighborhood with size at least $\lfloor n/4\rfloor$. The graph count and (1) give, **uniformly conditional on the entire true path**,
$$
       \Pr(\text{failure}\mid\text{path})\le
       \epsilon= C_2 V e^{-a\lfloor n/4\rfloor}.                  \tag{3}
$$
One may always cap this bound at one. Counting the possible initial faces costs $O(V)$. This is a bound on the actual marks before discretizing.

For a bounded row function $f$ put $Df=0$ on failure, using $D$ hereafter also for the decoding map when applied to a function. On success take the normalized integral of $f$ over Haar links of $U$, with all incident marked and unmarked factors $R_p,L_p$ respectively and the external good nodes fixed. Set it to zero on null configurations. At fixed marks and exterior grid this denominator is exactly the marginalizing integral in the label law, because every interior good link can be integrated by either rule. After cancellation of the denominator the numerator uses true links on $U$. Every other good link can now be restored to Haar by polynomial exactness since $f$ is supported inside $U$. The same argument with $|f|^2$ and Jensen gives $\|Df\|_{\nu_n}\le\|f\|_\mu$.

In a pair with any bounded true function at row $n$ leave that row in Haar from the outset. It does not touch the successful domain. The signed lift on the observed links gives precisely the required hybrid integral by the same fixed-mark identity. Consequently on passing to stationary time,
$$
      Bf:=CDf=E[f(X_0)1_{\rm success}\mid X_n],\qquad
      0\le P^n-B\le\epsilon P^n                                  \tag{4}
$$
as kernel inequalities against $\mu$, using (3). All the bounded-test identities extend by density. This comparison includes rare row events and uses no unnormalized sampling of conditional fills. The decoder need not preserve the constant.

## 4. Slowest state and absolute heat

Write $\Pi$ for orthogonal removal of the constant in the appropriate space and subscript c for centered restrictions of mean-preserving operators fixing one. For every unit $v$ in the spectral subspace of $P$ on $[e^{-E},1]$, (4) gives
$$
             \|C^*v\|\ge\|B^*v\|\ge e^{-nE}-\epsilon.              \tag{5}
$$
Indeed domination by $\epsilon P^n$ gives the operator bound by testing absolute values. For $E<a/4$ and fixed volume one can take $n$ large enough to make (5) strictly positive for the whole subspace. For the top centered eigenvalue $r>0$ it follows from (2) that
$$
       r^k(r^n-\epsilon)_+^2\le\|T_{k,\rm c}\|\le r^k .
$$
Thus if $r^n>\epsilon$ its full late rate is seen by this one finite slab for arbitrarily long waits at that volume. The bound does not give a volume-independent width at fixed physical time.

For $h_t^2=\operatorname{Tr}_{\rm c} P^t$ and $k\ge2$,
$$
 \boxed{\quad h_{2n+k}\le
       \sqrt{\operatorname{Tr}_{\rm c} T_k}
          +\epsilon\sqrt{1+h_{2n+k}^2},
       \qquad \operatorname{Tr}_{\rm c} T_k\le h_k^2 .\quad}         \tag{6}
$$
Compare $P^{k/2}P^n\Pi$ to $P^{k/2}CD\Pi$ in Hilbert–Schmidt norm, projecting the latter off the output constant first. Its projected norm is at most $\sqrt{\operatorname{Tr}_{\rm c} T_k}$ by (2) and decoder contraction. The squared error is bounded by
$\operatorname{Tr}[(P^n-B)^*P^k(P^n-B)]\le\epsilon^2\operatorname{Tr}P^{2n+k}$
by the nonnegative kernels in (4). This uses integer $k$ and makes no sign assumption on a half-integer power's kernel. The upper on $T_k$ follows by contraction of $C$.

With $L=s/m$, $m$ time steps per physical unit, first let $L$ increase at fixed $m$ then refine along a proposed tuning. For fixed $J>0$ choose $n=O_a((J+4)\log L)$ with $\epsilon\le L^{-J}$ eventually, and $2n+k\sim C_*m\log L$. The width fits with positive $k$ for every sufficiently large $m$. Proving $\operatorname{Tr}_{\rm c} T_k\le L^{-\gamma+o(1)}$ with $0<\gamma<2J$ common to these cutoffs would give the same absolute bound for $h_{2n+k}^2$. Thus $r^{\lceil mt\rceil}$ has iterated upper limit at most $e^{-\gamma t/C_*}$ for each $t>0$, including every unit survivor after any prior wait. Small individual overlaps make no difference. The upper in (6) also shows that a physical heat bound at the shorter time suffices for the label bound. A single hidden two-state factor of energy $L^{-2}$ in physical units contradicts the requested absolute estimate, while a fixed positive energy $u$ contributes $L^{-C_*u+o(1)}$ for that factor. On tensor products multiply **full** heats. The independent massless oscillators in [GA30](activation30.md#limits-and-discrimination) defeat even its weaker log criterion. These controls do not construct Wilson states.


## 5. Recovering the physical interval with the reflected norm

The raw norm in (6) can be replaced by the norm induced by $T_0$. Let $\mathcal U=\operatorname{ran} C$, a finite-dimensional subspace containing one, and $M$ its orthogonal projection. Quotient label functions by the nullspace of $T_0$ and give them squared norm $\langle F,T_0F\rangle$. On this quotient let $S_t$ denote the operator of the form $\langle F,T_t G\rangle$ for integers $t\ge1$. By (2), $F\mapsto CF$ is an isometry onto $\mathcal U$ and $S_t$ is the compression of $P^t$. In particular its top centered value is the supremum of the reflected return divided by the reflected norm squared for centered record functions. It is not in general the $t$th power of $S_1$.

For each $E<a/4$, define $\eta=\epsilon e^{nE}$. For a unit $v$ in the band of (5), $P^{-n}v$ exists in that band and
$$
   \|(I-M)v\|\le\|v-B P^{-n}v\|\le\eta,\qquad
   r^t(1-\eta^2)\le\|S_{t,\rm c}\|\le r^t\quad(r\ge e^{-E}).        \tag{7}
$$
For the lower use the normalized projection of a top centered eigenvector, which has squared overlap at least $1-\eta^2$, and positivity of $P^t$. The case $\eta\ge1$ is trivial. If $r<e^{-E}$ one already has $r^t\le e^{-tE}$. Thus one fixed physical increment $t=\lceil Tm\rceil$ suffices. Take fixed $0<E<a/4$, $n$ a sufficiently large fixed multiple of $\log(2V)$ so $\eta\to0$ at fixed cutoff, and seek a common upper below one for the quotient. Every centered prior survivor is tested. This uses the reflected denominator even if it is very small. Clipping it at a fixed accuracy is unjustified.

There is a same-period gain for heat. For every integer $t\ge2n+2$,
$$
   \boxed{\quad 0\le \operatorname{Tr}_{\rm c}P^t-
     \operatorname{Tr}_{\rm c} S_t\le
                 \epsilon^2\operatorname{Tr}P^t .\quad}            \tag{8}
$$
The difference is $\|(I-M)P^{t/2}\|_{\rm HS}^2$. Use $(I-M)B=0$ and bound by $\|(P^n-B)P^{t/2-n}\|_{\rm HS}^2$. In its squared kernel integral (4) applies on both sides of $P^{t-2n}$, giving (8). Therefore at $t\sim C_*m\log L$ the projected trace keeps the same physical period and an arbitrarily small inverse-power **relative** error on full heat, using the width in §4. This is also a comparison for [GA30](activation30.md#limits-and-discrimination), under that test's additional assumptions. Neither a local list law nor independent sites follow from this result.

**Decision.** [SP192](spectrum192.md) retained one deterministic transfer with accuracy dependent on a growing grid. Here the alphabet stays fixed and all slow states are seen, with a price in range. Test the positive reflected matrix in (2) after averaging marked components, including the erased interiors. Do not treat it as a power of the one-step label correlation. No decorrelation, matched calibration, unique continuum vacuum or physical edge follows from the small mark probability. [Finite tests](letters215.py) exercise signed evaluation, a nonconstant decoder mass and the heat comparison. Independent and formal checks remain open.
