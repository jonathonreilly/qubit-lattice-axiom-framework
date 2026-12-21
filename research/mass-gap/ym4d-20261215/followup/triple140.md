# TC140. Finite triple probabilities bound the Perron weight on one Wilson circle

21 December 2026 UTC. Working argument after [MR140](match140m.md), [CL140](collision140m.md) and [OC140](ordinary140.md). Same-family checks only. This bounds the complete normalized trace within a chosen relative factor using probabilities on its **own** period. Independent sampling has a large cost. A physical upper on the trace is open.

## 1. Mark one step with a uniformly bounded overflow

Use a finite spatial rectangle of $V$ sites, four-dimensional pure isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ for $\beta>0$. Let $T$ be the transfer, acting on all spatial rows, with kernel
$$
         T(X,Y)=W(X)K(X,Y)W(Y)/\lambda .
$$
Here $W$ contains half the spatial cost, $K$ integrates the temporal Wilson factors over all time links, implementing vertex projection, and $\lambda$ is the ordinary Perron root of the raw kernel. Let $P$ be either identity or the spatial eight-sign average. In both cases $P$ commutes with $T$ and preserves its positive unit eigenfunction $\phi$. Fix $M=3s$ with integer $s\ge2$, and put $Z=\operatorname{Tr}PT^M$. The vacuum weight is $1/Z$.

Choose $0<\eta<1$, $\delta=\min(1,\eta/(3\beta V))$, $\alpha=e^{-2\eta}$. Partition the unit quaternion sphere into cells of Euclidean diameter at most $\delta$, each of Haar mass at least $c\delta^3$ with an absolute $c>0$. For example use Voronoi cells of a maximal $\delta/2$-separated net. Each contains the open chord ball of radius $\delta/4$, whose area lower follows by projecting a small cap onto its three tangent coordinates. Break ties measurably. Take products on the $3V$ spatial links and select a representative $r_a$ in each row cell $a$. Define
$$
    T_a(X,Y)=1_a(X)W(X)e^{-\eta}K(r_a,Y) W(Y)/\lambda
                =f_a(X)g_a(Y).
$$
At fixed temporal links, changing $X$ to $r_a$ alters the real part of each affected temporal plaquette by at most $\delta$ since left and right quaternion multiplication are isometries. Each of the $3V$ temporal faces uses exactly one such link. Therefore
$$
          \alpha\,1_a(X) T(X,Y)\le T_a(X,Y)\le 1_a(X) T(X,Y).
                                                               \tag{1}
$$
This is a pointwise comparison of kernels. One can mark a sampled step in cell $a$ with probability $e^{-\eta}$ times the ratio of the temporal weights evaluated at $r_a$ and at $X$ with the **same** temporal links, returning overflow otherwise. Integration gives precisely $T_a$. Never mark a changed spatial half weight. Individual marks need no gauge or flat-sign symmetry.

## 2. Exact diagonal conjugation and two-sided control

Put $G=PT^{s-1}$. Use three equally spaced marked steps, the same cells and orientation at every mark, with one independent prior projection in **each** intervening gap. Average the raw weights with these signs before normalizing. Their unmarked total is $Z$ in Perron units. Use fresh mark coins. Denote by $u_{abc}$ the unconditional probability of these three specified marks, treating any overflow as a failure. Write
$$
                 L_{ab}=\langle g_a,G f_b\rangle .
$$
All entries are positive. By the rank-one integral, without a symmetry assumption on the marks,
$$
       u_{abc}=\frac{\operatorname{Tr}(T_aG T_bG T_cG)}{Z}
              =\frac{L_{ab}L_{bc}L_{ca}}{Z}.
$$
With $y_a=\langle g_a,\phi\rangle>0$, (1) gives
$$
        \alpha y_a\le (Ly)_a=\langle g_a,G\sum_b T_b\phi\rangle\le y_a
$$
because $G$ preserves positivity and $G\phi=\phi$. Hence $\alpha\le\rho(L)\le1$, by the row sums after diagonal conjugation.

Fix **one** positive anchor cell $h$. Only probabilities ending in $h$ are needed. Set
$$
 H_{ab}=\frac{u_{abh}}{u_{ahh}},\qquad F=u_{hhh}\,\rho(H)^3.
$$
Indeed $H_{ab}=L_{ab}L_{bh}/(L_{ah}L_{hh})$. Thus
$$
 \boxed{\quad\frac{e^{-6\eta}}{Z}\le F=\frac{\rho(L)^3}{Z}
                                  \le\frac1Z,\qquad
        \frac{e^{-6\eta}}{F}\le Z\le\frac1F.\quad}                   \tag{2}
$$
In particular the finite-table test $F\ge1/(1+z)$ proves $\theta(M)=Z-1\le z$. It suffices to exhibit $v_a>0,t>0$ with
$$
     \sum_b u_{abh}v_b\ge t\,u_{ahh} v_a\quad(\text{all }a),\qquad
                         u_{hhh}t^3\ge 1/(1+z).
$$
Conversely any strict heat margin implies this finite test for sufficiently small **fixed** $\eta$ by (2). No gap or rate of convergence of finite-section eigenvalues enters the approximation. The ratio for $H$ does not create the denominator $u_{hhh}$ from a conditional distribution. That absolute probability under the original circle law is essential.

There is also a purity estimate with no diagonalization. Write $S=\operatorname{Tr} PT^{2M}/Z^2$. Sum all six-step marked cycles to obtain
$$
                e^{-12\eta} S\le u_{hhh}^2\operatorname{Tr}H^6\le S .
                                                                  \tag{3}
$$
Indeed each of the six retained sums costs a factor in $[\alpha,1]$ by (1), and the unmarked product closes with $P^6=P$. This still uses only triples at $M$. A lumped overflow treated as a new rank-one mark would not justify either identity.

## 3. Cost, discrimination and remaining input

For any triple, condition the raw unmarked law on the exterior of its three starting spatial rows, including all temporal links and signs. Place each flip on an unmarked gap by changing the temporal faces of that step. A starting row is incident to at most $9V$ faces, with costs in $[0,2\beta]$. Thus the conditional probability of the three row cells is at least $e^{-54\beta V}$ times their product Haar mass, since the normalizer of the affected weights is at most one. Applying (1) at fixed temporal links gives, with $N$ the number of row cells,
$$
   \min_{abc}u_{abc}\ \ge b_*:=e^{-54\beta V-6\eta}(c\delta^3)^{9V},
                   \qquad N\le(c\delta^3)^{-3V}.
$$
For $0<r<1$, independent marked circles numbering at least $3\log(2N^2/\xi)/(b_*r^2)$ suffice by the multiplicative binomial tail bound and a union bound for relative errors at most $r$ in the anchor table except with probability $\xi$. On this event the measured $F$ divided by the exact $F$ lies in
$$
 \left[(1-r)\left(\frac{1-r}{1+r}\right)^3,
       (1+r)\left(\frac{1+r}{1-r}\right)^3\right]
$$
by monotonicity of the Perron radius on positive matrices. At fixed accuracy the draw bound is $\exp O(V[\beta+\log(2+\beta V/\eta)])$. The raw rejection sampler costs at most $e^{12\beta MV}$ proposals per independent circle in expectation. Different marks on the same circle estimate one joint law. They do not count as independent draws. These crude upper costs are much larger than the [CL140](collision140m.md) collision bound under its coding hypotheses, and statistical evidence alone does not prove (2)'s required threshold.

For ordinary $P=I$ at $M\ge64$ on $(2M)^3$, require $F\ge625/626$ to apply [OC140](ordinary140.md) with no purity loss. At a first finite crossing, with $M/m\to A>0$ and OC140's other inputs, this would give contraction after every wait on the stated completion. In the projected case use (2) on the four [EC140](envelope140.md) shapes or (3) together with the separately weighted orientation ratio of [CP140](common140p.md). Choose multiples of six if all these divisions are needed. The constants do not require altering the coupling. In the ordinary test a single neutral level of energy $E\le4\pi/(2M)$ forces $Z\ge1+e^{-2\pi}$, so (2) fails the test even for a level with negligible stationary mass. A single massive level at $ME\ge\log 1250$ passes for $\eta=10^{-4}$ by the lower side of (2). A surviving charged mode can defeat this ordinary route.

**Decision.** Use (2) for direct finite Wilson inequalities if an anchor comparison becomes available. Try to sum over row cells before estimating the anchored products, preserving the unlike boundary rows and the absolute normalization. A uniform test for that row sum on the calibrated sequence is missing. Small mark error alone permits all the gapless controls. [Rational checks](triple140.py) include nonreversible marks, the anchor conjugation, rare levels and the dependence on absolute probability.
