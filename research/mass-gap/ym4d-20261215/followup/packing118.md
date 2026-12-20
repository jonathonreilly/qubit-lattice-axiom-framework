# AP118. A log-heat test for the entire local second-norm completion

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument. No independent or formal verification. This uses a stronger early input than [CR116 (1)](critic116.md). It handles every uniformly bounded raw second norm without a separate upper bound on the rare shell likelihood of [RS117](surfaces117.md).

## 1. Claim and the cost of a single insertion

Use the four-dimensional pure isotropic SU(2) Wilson action $\beta(1-\operatorname{ReTr}U_p/2)$, Haar probability, both spatial halves and all temporal integrations. Use the full positive transfer $R$ divided by its true Perron value, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$. Keep the calibration of [CQ111 (5)](calibrate111.md) with [RL111 (1)](refine111.md), $m$ dyadic, spacing $1/m$, $s=m^{12}$, $S=s/m$, $T=4\lfloor m^{3/2}/4\rfloor$, $2d/m\sim C\log S$, $C>0$, $\beta_m\le m^{25/4}$. Suppose on that same sequence
$$
 Z_T\le 2-c,\quad c>0,\qquad G_{2d}\le S^{\delta+o(1)},
 \qquad 0\le\delta<\gamma=\frac{21/2-80/21}{11}=\frac{281}{462}.        \tag{1}
$$
Both inputs are open. On the comparison and reflection hypotheses of CR116 §§4–5, [CR113 (1)–(2)](critic113.md) and the local likelihood bound [PX114i (3)](pins114i.md) with [MF114i (2)](minimum114i.md), the matched completion of **all** gauge invariant families of uniformly bounded raw second norm on bounded physical boxes with a fixed positive physical time buffer, together with constants, has simple vacuum and
$$
                   H|_{1^\perp} \ \ge (3-\delta)/C .              \tag{2}
$$
The same conclusion needs no PX114i or MF114i if $\delta<5/44$. The late bound alone supplies the matching and simplicity by CR116. A nonzero complement uses CQ111's separate moving reading. An interacting field identification does not follow.

Here and below the ordinary $s^4$ law is $P$, stationary time at this spatial volume is $\pi$, and $V$ is the stationary reflected map. In every axial direction, with $q=1-c<1$ enlarged into $(0,1)$ if necessary,
$$
       \|R^l-\Pi\|_1=Z_l-1\le q^{l/T},\qquad l\ge T,               \tag{3}
$$
where $\Pi$ projects onto the Perron line and the norm is trace norm. This follows by powering the nonnegative eigenvalues off that line. For a bounded mark in any time slab of width $\le s/4$, comparison between $P$ and $\pi$ costs $O(\theta)$ times the supremum, $\theta=q^{s/(4T)}$. Use the marked kernel bounded in absolute value by that supremum times the unmarked kernel and (3) on the remaining arc.

Fix $a=80/21$ and $K=m^{a+\epsilon}$ with $\epsilon>0$ small enough that $11\delta<21/2-a-\epsilon$. It suffices in reflected norm to consider real $P$-centered marks $F$ of raw $P$ norm at most one and supremum at most $e^K$. Indeed first work on a stationary infinite-volume law as in MF114i. For a unit reading clipped at $e^{K/2}$ the excess has second norm at most one and support of probability at most $e^{-K}$. The upper on its reflected squared norm is
$$
           C\exp(Cm^{80/21}\log^{20/21}(2m)-\sigma K)=o(1).
$$
Use PX114i (3) with moment four at a large fixed physical separation and Hölder at each end. Transfer that whole pair to $\pi$ by CR116 (5), with relative control on the absolute integrand, before using positive transfer interpolation down to the fixed buffer as in MF114i (2). For the interpolation start with the box translated back to zero buffer and use raw contraction there. CR116 (5) likewise compares both endpoint norms and the pair against $P$. Centering the excess costs $o(1)$ by raw Cauchy. Fixed rescalings and the two real parts suffice. Alternatively take $a=37/4$, use the **exact** conditional surface representative of CR116 §4 with supremum $e^{O(m^{37/4})}$ on $\pi$ and raw norm controlled by Jensen and (5). This gives the asserted $5/44$ range. Neither operation is applied to a product of many marks.

## 2. Many translations inside each occupied slab

Use a fixed dyadic integer $w$ larger than every physical width of $F$, stride $l_0=mw$, $J=s/l_0$, with spatial axes $x,y,z$. Put
$$
             U=b_0(F-\tau_{l_0 e_y}F)
$$
for a sufficiently small fixed $b_0>0$. The $P$ raw Gram of **all** $J^3$ simultaneous stride translates has operator norm at most one. Its Fourier eigenvalues are
$$
  4 b_0^2 J^3\sin^2(q_y/2) \sum_{q_0}\mu_F(q_0,q_x,q_y,q_z),
$$
bounded by CR113 (1), since $e^{2K}\theta\le S^{-16}$. The potentially large origin is killed exactly. The same bound holds on any subset of the grid and still holds if a single constant is adjoined, by centering of $U$.

Choose $L$ the first stride multiple above $T K\log m$. Use $N=\lfloor s/(4L)\rfloor$ disjoint slabs along $x$ of width $2L$, separated cyclically by at least $L$. In each slab take $D$ translates of $U$ at all transverse grid locations and consecutive axial grid locations within the slab, leaving a margin for the support. Thus
$$
       N=S^{(21/2-a-\epsilon)/11+o(1)},\qquad ND\asymp_w S^3 .      \tag{4}
$$
Take also the constant option there. A word $f_i$ is the product for one tuple of options in the $N$ slabs. Write $r_i$ for its number of nonconstant factors. There is only **one field sample**.

We claim the raw Gram $(E_\pi f_i f_j)_{ij}$ has norm $\le1+o(1)$. First use $P$ and rotate time to $x$. At a slab, each entry is a marked transfer for the product of the two chosen options, of norm $\le e^{3K}$ by the kernel majorant. Expand every empty intervening power as $\Pi+Q$, with $\|Q\|_1\le\exp(-c_1 K\log m)$ by (3). If at least one $\Pi$ occurs, the unnormalized trace (with Perron powers removed) splits as a tensor product of matrices on the runs between successive $\Pi$'s. A singleton matrix has norm
$$
  \le 1+C(D+1)e^{3K}\theta
$$
by the raw Gram bound and (3) comparing that ground entry to $P$. A run of $j\ge2$ slabs has matrix norm at most
$$
        [(D+1)e^{3K}]^j \exp[-c_1(j-1)K\log m].
$$
Indeed bound each entry by the product of operator norms, then pay the matrix dimension. With every gap a $Q$, use trace norm on one such gap and the same bound with $j=N$ and $N$ decays. Thus the contributions with $k\ge1$ non-Perron gaps are bounded in total norm by
$$
 (1+C(D+1)e^{3K}\theta)^N
 \binom Nk \exp(-c_1 k K\log m/2)
$$
eventually, since nontrivial runs use at most $2k$ slabs. The sum tends to zero. Divide by $Z_s=1+O(\theta)$. Returning the whole matrix to $\pi$ costs $O(\theta)[(D+1)e^{3K}]^N=o(1)$ since $NK=O(s/(T\log m))$ and $\log D=O(\log m)$. The original time width remains bounded in physical units. This proves the claim. By raw contraction the vectors $v_i=V(f_i)$ therefore satisfy
$$
                      \sum_i |v_i\rangle\langle v_i|\le(1+o(1))I.    \tag{5}
$$

## 3. Keep the return of the same word

Write $c_d=\langle V(U),R^{2d} V(U)\rangle$. For any fixed $A$, on cutoffs with $c_d\ge S^{-A}$,
$$
     \langle v_i,R^{2d}v_i\rangle=(1+o(1))c_d^{r_i}
                                  \quad\text{uniformly in }i .        \tag{6}
$$
To see this, at each occupied slab insert the product of its time-reflected mark and its copy across gap $2d$, **divided by** $c_d$. This has stationary time mean one. Its supremum is at most $e^{3K}$ eventually, including the division. The time width is $O(m\log S)<s/4$ in links. Apply the scalar version of the preceding expansion. Every singleton ground entry is $1+O(\theta e^{3K})$, by two comparisons with $P$ in the two different directions. All terms with a $Q$ are $o(1)$ in absolute sum even after the division, and the final stationary comparison also tends to zero. This proves (6) without an independence assertion.

By the true heat trace and (5)–(6),
$$
       Z_{2d}\ge(1-o(1))\sum_i c_d^{r_i}
                    =(1-o(1))(1+D c_d)^N .                       \tag{7}
$$
In particular if (1) holds, $G_{2d}/N=o(1)$, so $c_d\le S^{\delta-3+o(1)}$ by (4), taking $A=4$ to cover smaller returns too. The same argument works whenever $G_{2d}=O(N)$ using the corresponding parameters.

For $H_m=-m\log R$ on its positive spectral subspace, the squared weight of $V(U)$ through fixed energy $E$ is at most $e^{2dE/m}c_d$, tending to zero if $CE<3-\delta$. The spatial stride commutes with $R$. Off $|q_y|\le\eta$, divide by the fixed lower bound on the difference multiplier. On that strip the original reflected squared weight is bounded by the raw $P$ mass plus $o(1)$ by raw contraction and the stationary comparison (a stride projection costs at most $J$ in coefficient sum). Now use CR113 (2) and send $\eta$ down to zero. This includes momentum zero. Transfer back from the clipped or surface representative by contraction.

Take the common matched limit on fixed physical windows as in CR116, before unbounded waits. Fixed-time Gram convergence and the buffer give convergence against continuous functions of $e^{-H_m}$ by polynomial approximation. The spectral exclusion therefore passes at every strictly lower energy, and then to the closed centered span. Equation (2) bounds the norm ratio on **every** nonzero survivor over each fixed additional time $t>0$ by $e^{-(3-\delta)t/C}$, even after an arbitrarily long wait.

## 4. Scope and adverse checks

A product of rare independent stationary bits of parameter $p$ and physical rate $h$ has raw contrast amplitude of order $p^{-1/2}$. The words are orthogonal and their heat sum is exactly $(1+e^{-2dh/m})^{ND}$ when all $ND$ sites may be used independently. Restricting to one site per slab gives precisely the smaller binomial in (7). Early capped information can instead vanish at exponentially small $p$ as in [PA116](poly116.md). Thus (1) cannot simply be read from the two capped tests. For free massive bosons of mass $>3/C$ the elementary momentum sums in [BD117 §3](band117.md) give vanishing early log heat and late excess. Removing zero from a free massless gas still leaves order $(S/\log S)^3$ modes of bounded exponent at the early period, violating (1). A single collapsing fair sign of energy $S^{-2}$ violates the strict late margin. None supplies the Wilson bounds.

The multiplicative price in (6) is paid **per occupied slab**, not per possible location. Replacing $TK\log m$ by just $T\log m$ would leave an uncontrolled exponential for an arbitrary rare mark. Even for two stationary binary variables with correlation $q^l$, the standardized upper-event indicators $1_A/p$ have product mean $1+(p^{-1}-1)q^l$. See the [finite check](packing118.py). Search on main for Wilson product activation heat rare found no code match. The earlier work is [GA30](activation30.md), [FA112](activate112.md), CR113 and CR116. The targeted literature search returned the Osterwalder–Seiler [lattice paper](https://doi.org/10.1016/0003-4916(78)90039-8) abstract on transfer positivity and strong coupling. No external estimate enters here.

**Next test.** Use the ordinary circle of period $2d$ with opposite rows to target the actual early log heat directly. The larger $T$ circle remains the late test. Keep the two periods on one coupling. A proof of the original capped tests alone would still require a rare-sector argument.
