# SEAM50. A uniform price per spatial site at weak coupling

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead50 with gap-20261215-seamcheck50 on [HAT50](hat50.md). Same-family working proof. The spatial-volume price in [RQ26](reverse26.md) loses its $\exp(C\sqrt{\log\beta})$ factor for $n\gtrsim\sqrt\beta$. We treat the true stationary law, including exact spatial averaging, as well as the original thermal comparison. This price is still much too high for [PER50](per50.md) or [CR50](crit50.md). No empirical premise.

Use the four-dimensional isotropic pure Wilson SU(2) action $\beta H$, $H=\sum_p h(U_p)$ with $h(q)=1-\operatorname{Re}q=|1-q|^2/2$, real part half trace, quaternion chord, one term per unoriented square, probability Haar. Put $\lambda=\sqrt\beta\ge\sqrt2$, even spatial side $n\ge4$, $V=n^3$. Finite temporal periods first, then stationary time at fixed $n,\beta$ unless explicitly thermal. No crossing or growth of $\beta$ assumed.

## 1. A small perimeter bound without a logarithm

In the **ordinary** periodic law, for $a,b\le s$, all four periods larger than $C_0(1+s)^4$, and $1\le s\le\lambda^{1/64}$, any planar coordinate rectangle satisfies
$$
               E|1-U_{a,b}|^2\le Cs/\beta .                       \tag{1}
$$
Here and below integer sides are positive. Constants are absolute. This short range is deliberate. We use [H17.3](heat17.md) for the single-plaquette fourth moment and the positive colored-transfer proof of [W10.6](ward10.md) for each direction separately. In particular ordinary normalized rectangular expectations $W$ are log convex in each side, with value one when that side is zero. The trace argument takes the actual length along the chosen axis, even for different periods. This gives $W(a,b)\ge W(1,1)^{ab}$ at large $\lambda$. Bounded $\lambda$ in (1) can be absorbed using the diameter.

Take $R=C_2(1+s)^4$, with $C_2$ a large fixed integer. Center a box of radius $3R$ at a rectangle vertex. For every vertex $x$ use the axial product $G_x$ from the lower corner, in the **two plane directions first**, then the two other directions. Write
$$
 V_e=G_x U_eG_{x+\hat i}^{-1},\qquad A_e=\lambda\operatorname{Im}V_e
$$
for a positive edge $e=(x,i)$. Inserting the appended step in the ordered path costs at most three swaps past straight runs. Each swap is a conjugated $1$ by $O(R)$ rectangle or its inverse. By the ordinary rectangle estimate, and separately by opening into $O(R)$ elementary squares for the fourth moment,
$$
     \|1-V_e\|_{L^2}\le C\sqrt R/\lambda,\qquad
     \|1-V_e\|_{L^4}\le C R/\lambda .                              \tag{2}
$$
No independence of the swaps is used.

Use forward coboundary $d$, counting adjoint $d^*$ and positive componentwise $\Delta=d^*d+dd^*$ on $\mathbb Z^4$. Let $f$ be the oriented indicator of the rectangle's faces, $b_0=d^* f$ its signed boundary and $h_0=\Delta^{-1}b_0$. Write $u=\chi_R h_0$, multiplying by a smooth cutoff equal to one through radius $R$ and zero past $2R$ with differences of orders one and two bounded by $C/R$ and $C/R^2$. It suffices to use fixed rescaled smooth cutoffs in max-norm cubes. Only the two plane components of $u$ are present. Then
$$
 \|u\|_\infty\le C,\quad \|du\|_2^2\le Cs,\quad
 \|b_0-d^*du\|_1\le Cs^2/R .                                    \tag{3}
$$
These are counting norms. Indeed the Green differences of order $l$ are $O_l((1+|x|)^{-2-l})$ by the dyadic Fourier argument of W10. Sum the undifferentiated bound on each of four lines for the supremum. Since $d^*h_0=0$, $d^*dh_0=b_0$ and $\|dh_0\|_2^2=\langle b_0,h_0\rangle\le Cs$ by Fourier transformation. Moving $d^*$ onto the Green kernel gives $|\nabla^l h_0|\le C_l s^2 R^{-3-l}$ on the transition annulus with a fixed buffer. The squared cutoff-gradient cost is $O(s^4/R^4)$, and the residual $b_0-d^*du$ is supported on this buffered annulus with size $O(s^2/R^5)$ per edge. In particular (2) gives $\|\langle b_0-d^*du,A\rangle\|_{L^2}\le Cs^2/\sqrt R$.

Fix an imaginary unit $E$ and use the vector field $D$ multiplying each $U_e$ on the left by $G_x^{-1}\exp(tu_e E)G_x$. Every plane edge used in **any** path $G$ has both transverse coordinates at the lower corner. Every other path edge has a direction absent from $u$. Thus no path changes under this variation, the generators are frozen and the flow preserves Haar. In the common frame this is just $V_e\mapsto\exp(tu_e E)V_e$. Integration by parts gives
$$
       E_{\rm law}|\lambda D H|^2=E_{\rm law}D^2 H .                \tag{4}
$$
For a face, the first derivative of $h$ differs from $(du)_p\,(d(A\cdot E))_p/\lambda$ by at most $C\sum_{e\in p}|1-V_e|^2$. To see this, expand each quaternion product with an insertion at identity. The constant term is zero, and the mixed second term is the scalar product of the two signed edge sums, since the chord action is half the squared norm of the holonomy minus identity. Replacing $V_e-1$ by its imaginary part only costs a squared chord. All remaining terms contain at least two deviations on a face and are bounded by the displayed error using (3). Likewise $D^2 h$ differs from $|(du)_p|^2$ by at most $C\sum_{e\in p}|1-V_e|$. Only $O(R^4)$ faces occur. Hence
$$
 \|\lambda D H-\langle d^*du,A\cdot E\rangle\|_{L^2}\le C R^6/\lambda,\qquad
 E_{\rm law}D^2 H\le Cs+C R^{9/2}/\lambda .
$$
Finally telescope around the boundary in this frame. Subtracting the linear sum from the product minus identity costs at most the squared sum of the chords, by telescoping the prefixes too. The real parts cost squared chords separately. Thus $\lambda(G U_{a,b} G^{-1}-1)$ at its starting vertex differs from $\langle b_0,A\rangle$ by $O(s^2R^2/\lambda)$ in $L^2$. Using three units in (4), all these errors give (1). This proof uses no local chart or gauge-fixed density.

Set $\lambda'=\min(\lambda,n/8)$ when $n\ge8$, $s_0=\max(1,\lfloor(\lambda')^{1/64}\rfloor)$. Take temporal period $u_{\rm time}\ge C_0(1+s_0)^4$ or the stationary limit. For large $\lambda'$ the spatial margins above are automatic. With $q=\min(a,b,s_0)$, log convexity in each spatial direction now gives
$$
 W(a,b)\ge W(q,q)^{ab/q^2}\ge \exp[-C ab/(\beta q)]\quad
 (a,b<n/2).
$$
If $q$ is the shorter side, $ab/q$ equals the longer side $t$. Otherwise it is $ab/s_0$. This proves HAT50 (1) with $\lambda'$ in place of $\lambda$, including bounded $\lambda'$ by enlarging the absolute constant. Also $(1+\log\lambda')/\sqrt{s_0}$ is bounded. For the flat-neutral **thermal slice** the same chord upper holds with factor eight by the one-slice domination of RQ26.1. No projected reflection argument is invoked.

## 2. Actual stationary and thermal comparisons

For $x$ a spatial configuration let
$$
 H_{\min}(x)=\min_g\sum_{e=(v,w)}h(g_v x_e g_w^{-1}).
$$
By [HAT50 (2)](hat50.md), with bounded chords at $n<8$, either eligible slice law above has
$$
                  E H_{\min}\le C(V/\beta+n).                       \tag{5}
$$
Dropping the $n$ term cannot follow just from the rectangle input. For $x_1=\exp(\pi E/n)$ on every edge in direction one and identity on all others, every contractible rectangle is trivial. Each first-coordinate circle has product $-1$ in any gauge, so the sum of its chords is at least two. Cauchy gives $H_{\min}\ge 2n$ by summing over the $n^2$ circles. This deterministic example is a test of the lemma, not a claim about frequency under Wilson.

Take the ordinary gauge-integrated transfer $T(x,y)=M(x)K(x,y)M(y)$ with $M$ the half-spatial weight and
$$
 K(x,y)=\int\prod_{e=(v,w)} e^{-\beta h(x_e^{-1}a_v y_e a_w^{-1})}\prod_v da_v .
$$
For arbitrary endpoints,
$$
 -CV-C\beta(H_{\min}(x)+H_{\min}(y))
 \le\log K(x,y)+\tfrac32(V-1)\log\beta\le CV .                     \tag{6}
$$
Indeed the upper integral drops all but tree edges, then integrates leaves for a factor $\le C\beta^{-3/2}$ each. For the lower use separate gauge invariance to choose minimizers and integrate the root $a$ unrestricted, all other $a_v$ within $1/\lambda$ of $a$. Each such ball has measure $\ge c\beta^{-3/2}$, and the edge chord is bounded by the two gauged endpoint chords plus $2/\lambda$. This is the root correction of [RQ26 supplement](reverse26-bridge.md). No change of field measure by the minimizers occurs. Averaging over flat signs on $y$ preserves the upper and loses at most $\log 8$ below.

Let $\psi$ be the unit Perron function, $\Lambda$ its eigenvalue, $\pi(dx)=\psi(x)^2 dx$. Use any of the following stationary densities $K_j$ relative to $\pi$, at **any** integer $j\ge1$. Take $R^j$ for the ordinary normalized gauge-invariant transfer, $\Pi_0R^j$ for its flat-neutral part, or $P\Pi_0R^j$ also averaging spatial translations. Define
$$
 I_j^+=D(K_j\,\pi^2\Vert\pi^2),\qquad I_j^-=D(\pi^2\Vert K_j\,\pi^2).
$$
Then
$$
                         I_j^++I_j^-\le C(V+\beta n).                 \tag{7}
$$
For ordinary $j=1$ the density is $M(x)K(x,y)M(y)/(\Lambda\psi(x)\psi(y))$. The two one-end factors and normalization cancel in the difference of expected logs under the joint and independent laws. Apply (5)–(6). To obtain any stated pair, take $j-1$ further ordinary stationary steps at the second endpoint then the specified independent symmetry randomizations there. These also preserve the independent law. Both divergences contract.

For the true thermal antipodal joint of [RQ26.4](reverse26.md) with $u_{\rm time}=2s$ as above, ordinary or flat-neutral, define $I^\pm$ using its own one-slice marginal in both slots. Again $I^++I^-\le C(V+\beta n)$. Interchange one of the two marked slices between two independent circles. In the full path divergence only four adjacent log crossing comparisons remain. Their one-slice marginals are the specified thermal law, so each costs at most (5)–(6) in expectation. The projected divergence on the two pairs of marks is exactly $2(I^++I^-)$ by expanding the four logs. This argument does not cover exact spatial averaging on a **thermal** circle by a uniform factor.

## 3. What is still too large

For two independent stationary segments of arbitrary lengths $a,b$ with the same projection, [PER50 (1)](per50.md) gives $E[-\log W_{ab}]=I_a^++I_a^-+I_b^++I_b^-$. The positive part costs at most one more because $E W_{ab}=1$. Subscripts here count individual lattice steps. Independent copies add the log costs. Reusing a path does not give new independent observations. Exact integrated crossings were used throughout. Nothing supplies an efficient exact bridge sampler.

For $K_j=P\Pi_0R^j$, $B_j=\operatorname{Tr}K_j$, Jensen gives $I_j^+\le\log B_{2j}$. For the normalized overlap $h_j$ in [CR50](crit50.md),
$$
 E_{\pi^2}[-\log h_j]= I_j^-+E_\pi\log K_j(x,x)
                  \le I_j^-+\log B_j .
$$
On its trajectory $L=n/m$, $j/m\sim C_*\log L$, $\log B_j=O(\log L)$, an $o(L^2/\log^2 L)$ reverse upper would suffice by Markov. Even with $n\ge8\lambda$, (7) gives only $O(n^3)$. The latter size condition should be checked on a chosen trajectory, not inferred solely from $n/m^2\to\infty$ and the crude polynomial bound for $\beta$. A stationary reversible two-state sign with eigenvalue $\exp(-e^{-L^2}/m)$ has reverse information $-\frac12\log(1-e^{-2je^{-L^2}/m})$ of order $L^2$ at that period. It fits the volume budget and violates the overlap test. A sign with fixed positive physical energy fits the same budget and passes it. Thus (7) distinguishes neither case.

The price of the crossing at one slice has to be replaced by an estimate that uses the length of the bridge. [The free bridge calculation](reverse26-bridge.md) accomplishes this by shifting conditional means. It assumes a field-independent conditional covariance and exact superposition, neither available here. See [diagnostic](seam50.py) and [output](SEAM50.txt) for finite checks of the frozen frame, expansion and comparison controls. The matching, uniqueness and physical spectral edge remain open.
