# HI125. Rare activation on a local isotropic lattice

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same family, separate context. Working comparison and proof, no independent or formal verification. No empirical or framework input.

## 1. Which information to estimate

Keep [NW124](neutral124.md)'s Wilson law with both flat seam averages, all temporal transports, both spatial half-weights and division by the actual top eigenvalue. For dyadic inverse spacing $m$, $s=m^{12}$, $S=s/m$, $V=s^3$ and even $L\sim C m\log S$ at fixed $C>0$, put $g_L=\log\operatorname{Tr}P_0R^L$. The likelihood bound of [IQ125](tensor125.md) allows a lower tail of the two adjoint records' information density to replace their entire mean at this same period. In particular with reconstruction error $o(m^{-d})$ in total variation, a probability $\ge m^{-d}$ at log likelihood $\le t=o(S)$ against the product of the true marginals suffices for $g_L=o(S)$, for any fixed $d>0$. The probability itself is open.

A useful alternate form takes $P$ the joint record law, $F\ll P$ a proposed tilt, and $K$ the two separate local channels from adjoints to raw walls to middle rows in NW124. For any fixed $a,d>0$, enough padding gives, uniformly for $\|dF/dP\|_{L^2(P)}\le m^d$,
$$
 g_L\le I_F(C_0;C_1)+D(F\Vert P)+O(m^{-a}).                     \tag{1}
$$
Indeed let $Q=KP$ and $\Pi$ be the actual opposite-row law. NW124's successive replacements give $\|Q-\Pi\|_{\rm TV}\le m^{-A}$ for any prescribed $A$ with sufficient padding. They have identical marginals. For either pair of separated records, cutting the two intervening layers of time faces costs oscillation $O(\beta V)$, leaving independent pieces under the cut reference, one seam variable in each or removed at the cuts. Thus each joint density against its own product is bounded between $e^{\pm O(\beta V)}$. For $Q$ use preservation of density bounds by $K$. Hence $u=\log(dQ/d\Pi)$ satisfies
$$
 E_Q u_+\le D(Q\Vert\Pi)+\|Q-\Pi\|_{\rm TV}\le O(1+\beta V)m^{-A},
 \qquad E_Q u_+^2\le O((1+\beta V)^2)m^{-A}.
$$
Use $x\log(1/x)\le1-x$ for $x\le1$ and add reverse entropy. Against the product of the marginals of $KF$, the affinity of $\Pi$ is at most $e^{-g_L/2}$ by the true squared kernel. Jensen on the support of $KF$ gives $g_L\le I_{KF}+D(KF\Vert\Pi)$. Apply data processing to $I_{KF}$ and $D(KF\Vert Q)$, then Cauchy to $E_{KF}u$ using $\|d(KF)/dQ\|_2\le m^d$. Choose $A$ using NW124's polynomial bound on $\beta$. No conditional sufficiency after adding adjoints is assumed. In (1) take $F=P(\cdot\mid E)$ for a polynomial-probability joint wall event. It suffices to bound the information *within* this event.

## 2. A comparison with the same geometric tests

For any $C>0$ and **any preassigned** $a>0$, there is a sequence of nearest-neighbor scalar models, independent of the chosen grids, with strictly positive local factors between inverse and direct fixed powers of $m$, isotropic interactions and positive semidefinite axial transfer. Write $g_j=\log\operatorname{Tr}(T/\lambda)^j$ for this model, with actual one-step Perron value $\lambda$ and trivial sector projection. For every $4\le b\le\sqrt m$ dividing $s$, independently translated spatial grids at the two antipodes, let $W_i$ read the field on grid planes through a band of half-width $w=\lceil K_a b\log m\rceil$. One family of parallel planes per grid, with the same normal for both, suffices. One can also use all three families. Let $X_i$ be the whole middle row, $Y_i$ the full exterior of that band. Then
$$
 \begin{split}
  &g_L\sim 1/s,\qquad g_{L-2}\ge cV/L^4,\qquad
    I(X_i;Y_i\mid W_i)\le m^{-a},\\
  &I(W_0;W_1)\ge c s^2/L^3\gg S.
 \end{split}                                                        \tag{2}
$$
The last bound holds for whole opposite rows too. At $L+2$ the information between even two complete disjoint antipodal bands of the same widths is at most $m^{-a}$. The first positive physical energy of the finite normalized transfer can be bounded below by any prescribed constant by choosing the model parameters. Nevertheless the joint all-inactive wall event has probability $1-O(1/s)$, zero conditional information and pointwise log likelihood $O(1/s)$ against the product of the marginals. The comparison is tuned at the displayed $L$, with all couplings then fixed when changing period. It has no Wilson gauge field, phase crossing or continuum identification.

**Local law.** A site is inactive with mass one or active with measure $e^{-h}\mathbf1_{|x|\le M}d\gamma(x)$, $\gamma$ standard real Gaussian. Set $M=\sqrt{B\log m}$ and $\kappa=(8+L^{-2})^{-1}$. An edge has weight one if both ends are inactive, $m^{-A}$ on a mismatch, $e^{\kappa xy}$ on two active sites. Take fixed $A>a+150$, increased below if needed, then sufficiently large fixed $B$. Rescaling $x/M$ gives fixed compact spin space and polynomial bounds on the densities against atom plus Lebesgue measure. The edge kernel is positive semidefinite. Its constant term on the two activity classes is the matrix with diagonal one and off-diagonal $m^{-A}$, with the higher power-series terms positive rank one supported on the active class. This gives bond reflection positivity on even tori with both spatial halves in the transfer. Site reflections use conditional independence given fixed planes. The same argument gives diagonal coordinate-swap positivity on symmetric **open boxes** since the fixed plane separates the halves and scalar variables there are unchanged. No such diagonal assertion is needed on a rectangular torus.

**Weights.** Write $D_j$ for nearest-neighbor adjacency on the periodic $s^3\times j$ lattice, $F_j=-\tfrac12\log\det(I-\kappa D_j)$ and set
$$
                 h=(F_L+\log s)/(VL).
$$
For a given active set $U$, its untruncated Gaussian integral before the site cost has log
$$
 \frac12\sum_{k\ge1}\frac{\kappa^k}k\operatorname{Tr}D_j[U]^k
 \le |U|F_j/(Vj).
$$
Indeed all eigenvalues of $\kappa D_j$ have modulus below one and each rooted closed walk counted on $U$ occurs on the full transitive lattice. Truncation only lowers the integral. The determinant by temporal Fourier product is
$$
 F_j=j c_s+H_j,\qquad H_j=-\sum_p\log(1-e^{-jE_p}),\qquad
 2\cosh E_p=2+L^{-2}+4\sum_{i=1}^3\sin^2(p_i/2),
$$
where $p\in(2\pi/s)\mathbb Z^3$ modulo $2\pi$ and $c_s=-(V\log\kappa+\sum_p E_p)/2$. Multiply $2\cosh E_p-2\cos(2\pi k/j)$ over $k$ using the roots of unity. In particular $h=O(1)$. The $\asymp V/L^3$ modes with $|p|\le1/L$ have $LE_p\asymp1$, so $2H_L-H_{2L}\ge cV/L^3$ and $H_{L-2}-(1-2/L)H_L\ge cV/L^4$.

For $j=L,L+2,2L$, $F_j/(Vj)\le h$. Every mixed set has weight at most $m^{-A|\partial U|}$, with $\partial U$ the disagreeing edges. A cut set specifies the binary configuration up to complementation on the connected lattice. All mixed weights together are at most $2[(1+m^{-A})^{4Vj}-1]=O(m^{38-A})$. For a fully active set at $j=L-2,L,2L$ the truncation retains at least $1-m^{-A}$ of the Gaussian weight. Each variance is bounded by
$$
 C s^{-3}\sum_{p\in[-\pi,\pi)^3}(L^{-2}+|p|^2)^{-1}=O(1)
$$
on the momentum grid, by dropping the temporal momentum from the denominator and summing spatial shells. Apply Gaussian tails and a union bound. Thus the full-activation weight is $(1+O(m^{-A}))/s$ at $L$ and at most $e^{-cV/L^3}$ at $2L$.

The unnormalized Perron value $\lambda$ is at least one by the inactive row and $\lambda^{2L}\le\operatorname{Tr}T^{2L}\le1+O(m^{38-A})$ by the last estimates. The transfer is compact with strictly positive bounded kernel and hence simple top. Subtracting $j\log\lambda$ gives both heat assertions in (2), using just the fully active term at $L-2$. Each normalized excited value $r$ satisfies $r^{2L}\le O(m^{38-A})$, hence $\liminf(-m\log r)\ge(A-38)/(22C)$ uniformly over excited levels.

## 3. What the walls retain

Conditional on full activation first omit truncation. In spatial Fourier coordinates the variance and opposite-time correlation coefficient of a mode are
$$
 v_p=\frac{\coth(LE_p/2)}{2\kappa\sinh E_p},
 \qquad \rho_p=\operatorname{sech}(LE_p/2).
$$
Indeed periodize $e^{-E_p |t|}/(2\kappa\sinh E_p)$, the inverse of the infinite temporal tridiagonal precision for that mode. On planes $x_1=r_i\bmod b$ compute the Fourier sum with the original spatial phase, multiplying the restriction by $b$. It equals the full mode plus the aliases $p+2\pi k e_1/b$, $1\le k<b$, with phases of modulus one depending on $r_i$. For $|p|\le1/L$ the principal variance is $\asymp L$, and the sum of alias variances is $O(b\log(2b))=o(L)$ by $v_q\le C/|q|$ on the principal cube. This bounds also the absolute alias cross term. Select low modes with $p_2>0$. Their alias classes are disjoint even up to negation for large $m$. The real parts therefore give independent Gaussian pairs, each of correlation bounded below by a positive constant uniformly over both translations. The two signs disagree with probability $\arccos(\rho)/\pi$ for correlation $\rho$, by planar rotational symmetry. The information between the sign lists is at least $cV/L^3$.

Restoring truncation changes the sign law in total variation by at most $m^{-A}$. For each list and the pair, coupling the two versions and specifying the discrepancy flag changes entropy by at most $h_2(m^{-A})+O(m^{-A} V)$, where $h_2$ is binary entropy in nats. Extend each sign test using zero for inactive spins. Conditioning on the full-activation indicator can increase their information by at most its entropy. Its probability is $\sim1/s$, proving (2). Full rows contain these tests.

**Two more steps.** At period $L+2$ the log weight of the fully active set is at most $H_{L+2}-(1+2/L)H_L\le-cV/L^4$. Thus the probability $p_*$ of any active site is $O(m^{38-A})$. The entropy of the activity pattern is at most $h_2(p_*)+p_* V(L+2)\log2$. For each fixed pattern, cutting the time edges on the two sides of one band costs at most $CV\log m$ in log density and leaves independent bands in the cut law. This bounds the conditional information by $CV\log m$, with zero cost on the inactive pattern. The chain rule proves the claimed bound. The two-step change is the smallest possible positive even change.

**Conditional estimate.** Return to $L$. In the untruncated active law condition on the walls in one band. The remaining spatial vertices have Dirichlet boundary on the planes. The spatial Dirichlet Laplacian has lowest eigenvalue at least $c/b^2$ by the one-dimensional sine basis across consecutive planes. Extra plane families only increase this value. Given the two free endpoint rows at times $\pm w$ the middle row is independent of the exterior. For each free spatial eigenmode with eigenvalue $u$, its conditional mean depends on the sum of the two endpoints with coefficient $1/(2\cosh(wE))$, where $2\cosh E=2+L^{-2}+u$. This follows by solving the homogeneous second-order recurrence after subtracting the common wall forcing. The independent Gaussian error has covariance at least $cI$ since even the one-row conditional precision has bounded norm. The endpoint covariance given walls has norm $O(L^2)$ by the full precision lower bound. The Gaussian channel formula $\tfrac12\log\det(I+\text{noise}^{-1/2}\text{signal}\,\text{noise}^{-1/2})$, bounded by half its added trace, gives $CVL^2e^{-cw/b}$ information, as small as $m^{-a-2}$ with suitable $K_a$.

Conditioning additionally on the truncation success event of probability $q$ costs at most $h_2(q)$ in the **weighted** information, by the conditional chain rule. To restore all activity patterns let $p$ be the mixed probability. The entropy of the activity pattern given the wall is at most $h_2(p)+pVL\log2$, since one observed site distinguishes the two pure cases. For any fixed mixed pattern the conditional information costs at most $CV\log m$. Cut across the two temporal ends of the band to separate middle and exterior given the walls. All remaining factors are bounded above and below by fixed powers of $m$ per removed edge, so the conditional joint law has log ratio to this independent law at most $CV\log m$. The inactive case costs zero. The stated choices of $A,B,K_a$ finish the estimate.

## 4. Controls and decision

The untruncated active field alone has normalized log heat $H_j$. The two-step determinant gives a finite squared Hilbert–Schmidt norm, so the logarithmic trace growth is the log Perron value. Take $j\to\infty$ at fixed parameters for this subtraction. Its scaled mass is $m E_0\to0$ and $H_L\gtrsim V/L^3$. Replacing $L^{-2}$ by $(\mu/m)^2$ in that field with $C\mu>3$ gives $H_L=o(1)$. Indeed for any small $\epsilon>0$ the dispersion is at least $(1-\epsilon)\mu/m+c_\epsilon|p|$ for large $m$, by a convex combination of its lower bounds at zero and in momentum. Sum the geometric tail over the grid. The zero-deleted massless field likewise fails the heat test by counting the same low cube away from zero. The hidden comparison instead has small heat and a large Shannon mean on the prescribed period. The inactive atom alone suffices for the low-likelihood test. No conditional reconstruction or mass claim about Wilson follows from this example. Seek a lower tail or a tilt in (1) before requiring a bound on every rare history. A period change as in IQ125 is a different question.

[TC114 §4](tensor114.md) and [CR124 §3](critic124.md) give earlier finite-alphabet separations. Here both the local interaction and the conditional estimate are included. Searches of main and open PRs for Wilson mutual information, Wilson sandwiched Rényi and Wilson entropy Holevo returned no matching transfer estimate. For finite alphabets Amos Lapidoth and Christoph Pfister [Lemmas 6, 8, (122)–(134)](https://www.isiweb.ee.ethz.ch/papers/docu/alap-pfis-2019-2.pdf#page=16) take the nonnegative square-root matrix norm and minimize a sum of divergences by first optimizing the marginals. Equation (1) uses the one-sided Jensen argument on the actual reconstructed law. Compare the test optimization of Bartosz Regula, Ludovico Lami and Nilanjana Datta [Theorem 4, (43)](https://arxiv.org/pdf/2501.12447#page=13) for quantum states and $0\le\epsilon<1$, grouping effects by attained probability above $\epsilon$. No quantum data-processing theorem is needed here. For plane reflection compare Marek Biskup [Lemma 5.2, (5.5) and Corollary 5.4](https://arxiv.org/pdf/math-ph/0610025#page=39), which condition the product prior on a fixed plane and expand positive cross terms. For loop weights compare Federico Camia, Yves Le Jan and Tulasi Ram Reddy [Lemma 1](https://arxiv.org/pdf/2002.00347#page=3), which absorb phases on a finite killed walk into a modified transition and compare determinants. Only ordinary absolutely convergent nonnegative walk sums enter above. [Finite diagnostic](information125.py) tests the tilt cost, induced determinants, Gaussian formulas, shifted grids and pinned bridge. These finite algebra tests use Python 3.12.16 and the standard library.
