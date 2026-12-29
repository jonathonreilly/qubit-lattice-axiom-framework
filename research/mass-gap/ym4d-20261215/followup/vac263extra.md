# VI263. The same compact test excludes a vacuum carried by rare Wilson events

29 December 2026 UTC. Working argument using [VP263 §§1–4](vac263.md), [MT200 §§1–4](match200.md), the invariant multiplier in [AP233 §1](pins233.md) and [SH229 §3](shell229.md). Same family. [Finite controls](vac263extra.py). Independent verification open.

## 1. Claim in the volume-first order

Use the ordinary isotropic four-dimensional SU(2) Wilson measure of VP263, probability Haar, one face cost $\beta(1-\operatorname{Tr}U_p/2)$, the same coupling at every comparison size, time links integrated, spatial half weights and ordinary Perron divisor included. At each cutoff take stationary time at finite even spatial side, then the unselected local spatial limit $\mu_m$ of MT200. Assume its translation invariance, Wilson Gibbs specifications, axial and coordinate-swap symmetries, reflection positivities and cone estimates as there. Use the **same** coupling sequence for either single auxiliary bound [VP263 (1)](vac263.md). Let $\Pi_m$ be conditional expectation onto the joint translation invariants of the raw law.

For every fixed physical box, with supremum over real gauge-invariant readings there,
$$
 \Delta_m=\sup_{|F|\le1}\|\Pi_m F-E_{\mu_m} F\|_\infty\longrightarrow0,
 \qquad
 \sup_{E_{\mu_m}|f|^2\le1}\|\Pi_m f-E_{\mu_m} f\|_2^2\le 2\Delta_m .     \tag{1}
$$
The essential supremum allows invariant events of arbitrarily small positive probability. Thus the vacuum is simple on the **all-family** positive-buffer completion of SH229, including sequences of unbounded readings with uniformly bounded raw second norm. This order uses exact invariants at each cutoff. No statement about a rare normalized reading on a simultaneous finite box sequence is made.

## 2. A conditional Gibbs law with a common mark

Keep the notation $n,w=n/64,C_m,a,K$ of VP263. Enclose the fixed physical box in an $\ell$-cube for one fixed dyadic multiple $\ell$ of $m$. Put $c=E_{n,\mathrm{st}} F$. We prove $\sup_{|F|\le1}\|\Pi_m F-c\|_\infty\to0$, which implies the first assertion of (1) by taking expectations.

On a violating subsequence, reversing the sign of $F$ if necessary, there is some fixed $\epsilon>0$ with
$$
               D=\{\Pi_m F>c+2\epsilon\},\qquad \mu_m(D)>0 .
$$
Set $\nu=\mu_m(\cdot\mid D)$. This is a translation-invariant Wilson Gibbs law. Every invariant event is measurable modulo null sets outside each finite window, by translating local approximants beyond it. The Gibbs specification is therefore unchanged after conditioning.

The symmetry and positivity inputs for MT200 persist on $\nu$ by the invariant multiplier argument. For each generating axial or swap reflection $J$, MT200 (2),(4) kill the invariant projection of $F-JF$, up to translating the plane to center the box. Since $J$ normalizes translations, $J\Pi_mF=\Pi_m JF=\Pi_mF$. Thus $D$ is fixed, also for translated planes. Translation averages of $F$ approximate $\Pi_mF$ in raw second norm. Continuous bounded approximations of the threshold then give bounded local gauge-invariant approximants of $1_D$, which can be translated into the positive half without changing their error. Apply reflection positivity to the product of a test and such an approximant and pass to the limit to obtain positivity with weight $1_D$. The unit-step and cone arguments of MT200 then apply with the same constants. No bound inverse in $\mu_m(D)$ is needed. The invariant conditional expectation on this law is the restriction of $\Pi_m$ to $D$.

Use the trimmed averages $Y_\sigma$ of VP263 §2. Under $\nu$,
$$
                  E_\nu|Y_{\rm id}-\Pi_m F|^2=O(\ell/w).
$$
Indeed for time translates at stride $\ell$ and index difference $k\ge3$, the raw pairing minus $E_\nu|\Pi_mF|^2$ is $O((1+k)^{-2})$. Reflect one of the two marks in a containing time interval of width $\ell$ to write the pairing as the reflected cross term with gap $(k-1)\ell$. The zero part is the invariant pairing by MT200 §3. On the complement use spectral Cauchy and [MT200 (6a)](match200.md) for the two orientations. The first three lags cost a constant by raw contraction. Summation on the time grid gives $O(\ell/w)$ and spatial averaging only contracts the error. All constants are uniform in the conditioned law, by the geometric proof of (6a).

Consequently the symmetric event
$$
         U=\{\max_\sigma |Y_\sigma-c|>\epsilon\}
$$
satisfies $\nu(U^c)=o(1)$, while $\Pr_{n,\mathrm{st}}(U)=o(1)$ by VP263 §2. Only stationary concentration and the equality up to $o(1)$ of the rotated centers are used from that section. Here the original unselected probability of $U$ could be vanishingly small.

## 3. Opposite penalties on the same grid

First penalize $U^c$ by a factor $\exp(-t1_{U^c})$ in **every** $w$-cell, at fixed $t>0$. Call the bulk log pressure on even cell rectangles $P_\infty^+$, and write $B$ for the one-cell transfer on spatial side $n$ in ordinary $\lambda_n^w$ units and stationary coordinates. As in VP263 §3, even cell counts give positive lists and monotone pressures. At fixed cutoff,
$$
   P_n+\frac{\log\|B\|}{w n^3}\ \ge\ P_\infty^+
          \ \ge\ P_\infty-\frac{t}{w^4}\nu(U^c).                        \tag{2}
$$
For the second inequality restrict $\nu$ to positive links based in $[0,L)^4$ and identify these variables with the ordinary periodic links there, $2w\mid L$. Its relative entropy against the ordinary circle law is $O(\beta_m L^3)$. Indeed in the conditional Gibbs law on these links only faces within one lattice step of the boundary differ from the periodic prescription. There are $O(L^3)$ such terms at cost at most $2\beta_m$ each. Comparing both numerators and normalizers gives the stated bound on the log density ratio uniformly in the exterior, hence after mixing. The cell readings are strictly internal, so the expected total penalty under the restriction is $t(L/w)^4\nu(U^c)$. Jensen after this change of measure gives the lower bound on log pressure with an additional $O(\beta_m/L)$ loss. Take $L\to\infty$ at fixed cutoff before any other limit. The cube limit equals the pressure infimum by monotonicity.

Keep just one specified spatial cell in this penalized slab. In the pointwise kernel order,
$$
     0\le B\le K_U+e^{-t} R_n^w,\qquad
     \|K_U\|\ge \exp\{-C_m/64-64^3 t\,\nu(U^c)\}-e^{-t},                \tag{3}
$$
where $R_n$ is in the same stationary coordinates. Apply the kernels to absolute values, use contraction and (2). Along $C_m\to C$ take the cutoff limit first and $t\to\infty$ last. This gives $\liminf_m\|K_U\|\ge e^{-C/64}$.

Now penalize $U$ itself on the same grid. Its ordinary stationary probability is $o(1)$, so the new top in ordinary units tends to one. The column lower (3) supplies exactly the other premise of [VP263 §§3–4](vac263.md), contradicting either compact threshold there. This proves the first part of (1). The two penalties are separate comparisons with the original law.

For the second part, take a local simple function $f=\sum_i f_i1_{A_i}$ on a finite gauge-invariant partition. Put $d_i=\Pi_m1_{A_i}-\mu_m(A_i)$. Testing the finitely many choices of signs gives $\sum_i|d_i|\le\Delta_m$ almost surely. Thus
$$
 |\Pi_m f-E_{\mu_m}f|^2\le\Delta_m\sum_i|d_i||f_i|^2
     \le\Delta_m\big(\Pi_m |f|^2+E_{\mu_m}|f|^2\big).
$$
Integrate and approximate in second norm. By MT200 (6a), the squared kernel projection of any centered buffered family is the limit of the squared raw invariant projection, also for the free ultralimit of SH229. Equation (1) kills it. Density with constants proves simplicity. This conclusion needs no separability or identification of interacting continuum observables.

## 4. Discrimination and inputs

A frozen Bernoulli label of mass $p_m\downarrow0$ has vanishing centered second norm for every uniformly bounded reading, but $\Delta_m=2(1-p_m)$ on its full local record when $p_m\le1/2$. Its normalized centered indicator has invariant squared norm one. The trace is two. A reset bit of any strictly positive rate at each cutoff has trivial exact invariants. If its physical rate tends to zero, its buffered limit can nevertheless acquire a static mode, which violates the uniform positive-band decay in MT200 (6a). Neither comparison realizes the Wilson geometric premises. A simple vacuum alone leaves a gapless positive spectrum possible, as in the faster massless comparison of VP263.

**Decision.** For the unselected volume-first law test the same compact estimate against rare and ordinary states together. The early subcubic bound for bounded readings does not by itself give relative loss on all normalized rare readings. The Wilson compact upper, the full positive-energy estimate and interacting identification remain open.

**Comparison.** [CR240 §2](crit240.md) uses local approximations of rare invariants and a separate input for positive-energy activity. Here the two pressure comparisons apply directly to exact conditional Gibbs laws. Compared Marek Biskup and Roman Kotecký, [pp. 11–12, (3.21)–(3.24)](https://arxiv.org/pdf/math-ph/0505011#page=11) on bounding the effect of exterior conditions with summable interactions. Equation (2) uses the finite-range Wilson count above. See VP263 for the related search. No empirical input or independent check.
