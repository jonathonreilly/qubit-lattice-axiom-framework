# FD288. A positive fifth minor and a Wilson lower envelope

30 December 2026 UTC. Working derivation from [CP142 §§2–3,6](period142.md), [FM287 §2](vacuum287.md), [SH287 §§4–5](signed287.md) and [RC287](sources287.md). [Exact tests](fifth288.py). Same-family review of the determinant normalization only. No empirical premise or independent verification.

## 1. Five independent circles

Keep isotropic four-dimensional pure SU(2), probability Haar, Wilson cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial halves, temporal links and gauge projection. Fix $n=4t=2M$, $t$ even and at least four. Use the reference long-axis partition $C_l$ and ordinary cube Perron root $\lambda_n$. Put
$$
 1+x=C_t/\lambda_n^t,\quad S=C_{2t}/C_t^2,\quad z=4x .
$$
Take the direct sum $K$ of the four **raw** kernels $K_b=P_{\mathrm{even},i}T_b^{t/2}$ of CP142 for magnetic labels $b_i=0$. A row carries its label with counting measure. Then $F=\|K\|_{\rm HS}^2=4C_t$. The eigenvalues of $K^2/F$ are $p_j=y_j/(4+z)$ in FM287, with $y_1=1$, $0\le y_j\le1$. There is one common divisor.

Draw five independent pairs $(X_a,Y_a)$ of density $K(X_a,Y_a)^2/F$, including independent backgrounds. Set $B_{ac}=K(X_a,Y_c)$, zero across different backgrounds. Write $v_\pi=\prod_a B_{a,\pi(a)}$, $q_\pi=v_\pi/\sum_\sigma v_\sigma$, $\theta=\sum_\pi\operatorname{sgn}(\pi)q_\pi$, $R=1/\sum_\pi q_\pi^2$. Then
$$
 Z=R\theta^2=\frac{\det(B)^2}{\operatorname{per}(B^{\circ2})},
 \quad 0\le Z\le120,\qquad
 \boxed{\quad D=E Z=120 e_5(p).\quad}                                   \tag{1}
$$
Here $B^{\circ2}$ uses entrywise squares and $e_5$ is elementary symmetric. The diagonal assignment is available almost surely. Cauchy proves the bound. The direct sum of $I+P_{(123)}$ and $I_2$ gives $Z=2$ for a nonnegative matrix, so there is no general pointwise cap one.

Permute all five $Y$ slots, **including** their labels. The score is invariant and the density averages to $\operatorname{per}(B^{\circ2})/(120 F^5)$. At zero permanent the determinant vanishes. On expanding the integral of $\det(B)^2$ and relabeling one permutation, each cycle of length $k$ in the relative permutation gives $\operatorname{Tr}K^{2k}$ and common relabeling contributes 120. Thus $D=\sum_\pi\operatorname{sgn}(\pi)\prod_{c\in\pi}\sum_j p_j^{|c|}$ with $c$ running over cycles. Assign independent indices of law $p$ to five slots. The signed sum over permutations preserving those indices vanishes at a repeated index by a transposition, and is one when all are distinct. This proves (1) with multiplicities, including countable spectra. No sampler of spectral indices is required.

## 2. The gain from the six Wilson sums

Put $z_0=16/25$. Then
$$
 \boxed{\quad D<d_*=\frac{120 z_0(1+z_0)}{(4+z_0)^5}
                 =0.0585619\ldots\quad\Longrightarrow\quad x<4/25 .\quad}        \tag{2}
$$
The single-level cap alone allows four entries one and a single additional $z_0$ in $y$, giving exactly $d_* /(1+z_0)$. These entries violate the cube constraints.

For $z\ge5/4$, every $p_j\le4/21$. Moving mass to the larger of two interior entries until one reaches a boundary decreases $e_5$ weakly, since the varying term is their product times $e_3$ of the rest. For an infinite list first merge a tail of total mass below the cap into one entry, which can only decrease $e_5$. Hence $D\ge270/(21/4)^5>d_*$, using five full entries and one quarter in units of the cap.

For $z_0\le z\le5/4$, use the nonincreasing list of FM287. Write $d=1-y_4$, $a=\sum_{j\le4}(1-y_j)$, $T=\sum_{j>4}y_j=z+a$. The cube gives $4\le\sum y_j^4\le3+y_4^3(1+z)$, so $d<1/4$. By the incidences and sector domination in FM287 (3)–(4),
$$
  2y_5\le T+d,\qquad \sum_{j>4}y_j^2\le(T^2+d^2)/2 .
$$
As $a\le3d$, we have $y_5\le\min(1-d,z/2+2d)\le(4+z)/6\le7/8$. Thus
$$
 a\sum_{j=0}^3(3/4)^j
 \le\sum_{j\le4}(1-y_j^4)\le\sum_{j>4} y_j^4\le (7/8)^3(z+a),
$$
giving $a<1/2$. The product of the first four is at least $1-a$, their third elementary sum at least four times that product, and the second elementary sum of the tail at least $(T^2-d^2)/4$. Keep just the terms with one or two tail entries to get
$$
 e_5(y)\ge (1-a)(T+T^2-d^2)
 \ge (1-a)[z+z^2+(1+2z)a].
$$
Minimize the concave last polynomial at $a=0,1/2$. The values $z+z^2$ and $z^2/2+z+1/4$ both increase after division by $(4+z)^5$ on this interval. The derivative numerators are $4+4z-3z^2$ and $11/4-3z^2/2$. At $z_0$ the first quotient is smaller. This proves (2).

At small excess one has uniformly
$$
        D=(15/32)x+O(x^2),\qquad 1-S=(64/15)D+O(D^2).                    \tag{3}
$$
Indeed $d\le z/3$, $T\le2z$, $a\le T^4$ by the same fourth-power comparison. Thus $e_5(y)=z+O(z^2)$ by bounding the elementary tails by $T^k/k!$. Use $1\le C_{2t}/\lambda_n^{2t}\le1+2x^2$ from FM287. Conversely $D\to0$ forces $x\to0$ by the cap argument with any fixed cap strictly below $1/4$. No small-excess premise enters (2).

## 3. Cost without an oracle for the determinants

The $1/x^2$ trial lower in RC287 is specific to its linear class. For $0<\rho,\eta\le1/4$ the following nonlinear estimate has absolute error at most $\rho(D+\eta)$ with probability at least $9/10$. Writing $J=12\beta t n^3$, it uses
$$
 O(\rho^{-2}\eta^{-1})\text{ independent five-tuples},\qquad
 O\!\left(\frac{e^J}{\rho^2\eta}
       +\frac{e^{J/2}\log^2(2/(\rho\eta))}{\rho^4\eta}\right)
 \text{ expected Haar proposals}.                                    \tag{4}
$$
One accepted root costs at most $e^J$ expected attempts, with a uniform magnetic prior, independent prior flip on each half, and all Wilson factors. Each compatible half entry can be sampled as a Bernoulli mean at least $e^{-J/2}$ by proposing Haar interiors at held rows with one prior flip and both half weights. Use independent proposals, including for entries sharing a root. This counts proposals of the indicated lengths, assuming ideal Haar draws and exact acceptance tests.

Let $a_j=2^{-j}$ for $0\le j\le L$, with $L$ least such that $a_L^2\le\rho\eta/1000$. For analysis, on one tuple form at each level a matrix of fresh binomial means. Keep structural zeros. Require relative errors at most $\rho a_j/1000$ simultaneously except with probability $\rho\eta/2000$. By the multiplicative Chernoff bound and union over $25(L+1)$ entries,
$$
 \left\lceil3\cdot10^6 e^{J/2}\rho^{-2}a_j^{-2}
           \log(10^5(L+1)/(\rho\eta))\right\rceil
$$
trials per compatible entry at level $j$ suffice. On the good event each nonzero product is within $1\pm .006\rho a_j$ of its true value in ratio. Dividing by the sum gives $|\widehat\theta_j-\theta|\le .02\rho a_j$ and $|\widehat R_j/R-1|\le .04\rho a_j$ by squaring the normalized ratios and inverting the sum.

Use the first $j$ with $|\widehat\theta_j|\ge a_j/2$. At this level set $U_j=\min(200a_j^2,\widehat R_j\widehat\theta_j^2)$ and set all other $U_i=0$. Ignore a level with zero observed permanent. On the good event a selected level has $.49a_j\le|\theta|\le1.1a_j$ using the previous level or $|\theta|\le1$. Clipping is then inactive and the relative error is at most $\rho/4$. If no level was selected, $Z\le120(.51a_L)^2$. On the failure event both the sum and $Z$ lie in $[0,120]$. Thus for $\mu=\sum_j E U_j$,
$$
                    |\mu-D|\le\rho D/4+\rho\eta/10.
$$

For actual estimation at level $j$, take $\lceil10^5 a_j^2/(\rho^2\eta)\rceil$ fresh tuples and run only through level $j$, returning zero there if an earlier level fired. Use independent batches across levels. Sum the level means. The variance is at most $200\rho^2\eta\mu/10^5$ by the clips. Chebyshev at $\rho(D+\eta)/2$ proves the assertion. Sum the geometric trial counts through each level and use $a_L^{-2}<4000/(\rho\eta)$ to obtain (4). The common stopping rule before drawing separate batches ensures that different scales charge disjoint parts of the mean. There is no assumption about the distribution of the conditional sign.

At a prescribed scale $\eta\asymp x\downarrow0$ and fixed relative tolerance, (3)–(4) replace quadratically many assignment trials by order $x^{-1}$ times logarithms after factoring out the indicated Haar costs. Equation (3) gives an asymptotic estimate of the original deficit. The exponential proposal costs remain, and the scale is a design input. For **two** rows and one ordinary kernel the same argument gives the purity deficit exactly as a target mean $2 e_2(p)=1-\sum p_j^2$. This includes [AH288 §4](heat288.md) with independent prior shifts on each proposed arc.

## 4. Discrimination and decision

At one fixed physical size $M/m\to A_0>0$ with $m$ inverse spacing, (2) eventually on the same tuning would give SH287's ordinary **neutral** bound on all sides $s\ge2M$, after every wait and relative to the surviving norm. Take stationary time first, spatial limit at each mesh, then the matched limit at fixed positive physical times. Extension to the full centered completion still needs the total local buffered match of SH287, including means, constants and translated Grams. Charged winding states need separate control in the signed case.

* With four identical neutral blocks of levels $1,y$ at period $t$, (1) is $120 e_5(1,1,1,1,y,y,y,y)/(4+4y)^5$. A hidden bit with $y\to1$ gives $120\binom85/8^5>d_*$ even if its stationary weight tends to zero. An exact second vacuum gives the same value. A fixed gapped bit with $y=1/16$ passes, while many independent gapped copies can fail.
* For trivial twists and even occupation of the zero-deleted massless scalar at side $4t$, the six unit momenta give 21 two-quantum levels each at least $e^{-\pi}$. Thus $x>5/16$ and the cap alone gives $D\ge270/(21/4)^5>d_*$. This uses no Wilson dispersion assumption.
* Two independent signs at the same held tuple have product mean $\theta^2$. Averaging their signs separately over independently redrawn tuples with independent uniform terminal relabelings yields zero even when (1) is large. A small signed amplitude without the square is insufficient.

**Decision.** Keep (1) as a positive test that prices all four competing labels without subtracting a background collision term. Prefer the direct two-row version for a single ordinary kernel. Test the conditional sign on the whole arc, retaining all competing assignments before taking an absolute value. The Wilson upper $D<d_*$, nontrivial interacting match, unselected vacuum and physical edge are open. See [the round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round288.md).
