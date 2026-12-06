# Row 2282 · Neutral pin sampling and the full Wilson thermal trace

Source revision `4f6c469b04757eaff3667516622c48425a5472e8`. In this note `LANE` denotes the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030`. The calibrated entrance remains open. Section 1 gives a counterexample and repair for row 2271’s sampling rule. Sections 2–3 bound a part of the actual thermal ledger at physical side $r=8$ and identify the unresolved low-energy count.

## GUIDE criteria recorded before reading computations

**GUESSED mechanism.** Expand a temporal SU(2) Wilson plaquette in nonnegative powers of the shifted fundamental trace. Truncation then cuts off representation spin. Try to use a single such seam to bound how much of the *full* thermal trace, including its summed multiplicities, can escape a finite space. A separate dynamical estimate would have to suppress excitations inside that space.

1. Test the expansion on a single central SU(2) convolution. At the identity and antipode and on a grid of class angles the truncated density must lie between zero and the Wilson density. Its relative loss must be bounded by the upper tail of a Poisson variable of mean twice the coupling. Reject this cutoff if either inequality fails beyond rounding error.
2. Test the trace argument on a positive transfer matrix with a positive finite-rank summand that does not commute with the full matrix. The fraction of the thermal trace in eigenvalues beyond that rank must be at most the fraction lost on replacing *one* time seam. Reject the proposed implication on a violation. Do not infer a trace bound by multiplying a bound for one eigenvalue by an uncontrolled multiplicity.
3. Test the proposed shortcut that suppression of discarded spins also pays the low-spin neutral ledger. Retain an exactly degenerate pair of leading states in a finite transfer model. If its retained neutral excitation stays of order one as the discarded fraction goes to zero, kill that shortcut and require a separate Wilson-specific estimate inside the retained space. This witness tests the inference about retained neutral states.

All numerical tests below are guides. A passing finite example supplies no premise for the proof.

**CHECKED by the author, GUIDE only.** Across 6,425 comparisons the largest violation in test 1 was $5.773\times10^{-15}$, within the declared rounding tolerance of $2\times10^{-13}$ in the script. The test matrix in test 2 had commutator norm 0.30055. At time 3 its escaped fraction was $2.85\times10^{-8}$, against a one-seam loss of 0.12436. In test 3 the discarded fraction reached $5\times10^{-17}$ while the retained excitation still had vacuum weight one. **K3 for the cutoff-only inference.** [Script](../ym4d-cmtej-cruxledger-openai/guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/guide.py") · [Full output](../ym4d-cmtej-cruxledger-openai/guide.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/guide.out")

## Second GUIDE · check the pin sampling in row 2271

**GUESSED failure, criteria fixed before running this test.** In row 2271, (3.2) weights a bin by its marginal probability. In (CS) two independent pins are conditioned to have the same bin. This weights a bin by its squared probability before normalization. Test whether this changes the proposed *sufficient* bound. Use a positive rank-two transfer with a smooth neutral mode and an independent uniform coordinate. Make one small bin near a zero of the mode. Subdivide its complement by the independent coordinate. At fixed time 4, require the true neutral thermal sum to exceed $1/7688$, the observed-bin variation to fall below $1/(4\cdot7689)$, and the collision-conditioned half log ratio to fall below $1/(32\cdot7689)$. Reject the proposed counterexample if any of these three conditions fails to occur together as the small bin shrinks and the number of subdivisions increases. Test also that drawing the bin with its original marginal restores the upper bound on within-bin variation.

**CHECKED by the author, GUIDE only.** At bin width $1/128$ the neutral sum was $0.00390625$. The observed-bin variation was $2.34\times10^{-10}$. The collision-conditioned cost was $1.81\times10^{-6}$, within the proposed allowance. The correctly weighted cost was $0.0039101$ and the actual within-bin variation was $0.0038929$. The counterexample below also gives an explicit fixed partition by analytic bounds. [Script](../ym4d-cmtej-cruxledger-openai/pins_guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/pins_guide.py") · [Full output](../ym4d-cmtej-cruxledger-openai/pins_guide.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/pins_guide.out")

## 1. Which law on two pins pays the neutral ledger?

**PROVED · correction to the independent-pin reading of (CS) and (8.1).** Fix an even time $D=2h$. Write $K_s$ for the kernel of the neutral transfer at time $s$, $Z_0=\operatorname{Tr}K_D$, and $p(dx)=K_D(x,x)\,dx/Z_0$. The unit vectors $v_x=K_h(x,\cdot)/\sqrt{K_D(x,x)}$ have positive inner products $\rho(x,x')$. Sewing gives
$$
L(x,x')=-2\log\rho(x,x')
=\log\frac{K_D(x,x)K_D(x',x')}{K_D(x,x')^2}.
$$
Write $V=E_p\|v_X-E_p v_X\|^2$ for the full neutral variation. For a finite observation $B$, let $p_b=p(B=b)>0$ and let $\pi_{bc}$ be the bin probabilities of the actual pair with density $K_h(x,y)^2/Z_0$. The observed variation of this pair is $V_\pi=1-\sum_c(\sum_b\sqrt{p_b\pi_{bc}})^2$. The within-bin term is $W(B)=E_p\|v_X-E_p(v_X\mid B)\|^2$. Let $E_b$ draw two independent pins from $p(\cdot\mid b)$. Set $w_b=E_b(1-\rho)$ and $l_b=E_b(L/2)$. The variance identity for two iid vectors and $1-z\le-\log z$ give
$$
 W(B)=\sum_b p_b w_b\ \le\ \sum_b p_b l_b.                              \tag{1}
$$
Instead, two independent draws from $p$ conditioned on $B(X)=B(X')$ give $C_{\rm eq}=\sum_b p_b^2 l_b/S$, where $S=\sum_b p_b^2$. The first failure in row 2271 is the passage from its per-bin (3.2) to (CS), if the conditional bar has the independent-pin meaning written there. The path integral for $L$ and the observed-bin comparison (4.2) survive this correction. If a *bin-first* draw was intended, (1) specifies it exactly. [Row 2271, lines 123–139, 155–167, 414–447](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md#L123-L139)

**PROVED · two repairs.** Draw $X\sim p$ and then $X'\sim p(\cdot\mid B(X))$. Alternatively, keep the iid-collision sampler and weight its half log ratio by $S/p_{B(X)}$. Either expectation is the right side of (1). If just the scalar $C_{\rm eq}$ and the bin probabilities are available, then for every $s\ge0$,
$$
 W(B)\le s S C_{\rm eq}+\sum_b(p_b-s p_b^2)_+ .                         \tag{2}
$$
Indeed $0\le w_b\le1$, and $\sum_b p_b^2 w_b\le S C_{\rm eq}$. Split $p_b w_b$ into $s p_b^2w_b+(p_b-s p_b^2)w_b$ and sum. This also yields $W(B)\le\sqrt{N_B S C_{\rm eq}}$ by Cauchy–Schwarz applied to $\sum_b (p_b\sqrt{w_b})\sqrt{w_b}$, where $N_B$ counts positive-mass bins. Equal-mass bins make the two sampling laws identical. Equation (1) prices the within-bin term at every actual Wilson coupling, including for the flowed observation of row 2271. Its numerical value for that observation is open. By row 2271 (4.2), $V_\pi\le1/(4\cdot7689)$ and $\sum_b p_b l_b\le1/(32\cdot7689)$ give $V\le1/7689$ and $\Theta_0\le1/7688$. This is the repaired consumer for one neutral box. [Neutral consumer, lines 164–167, 210–217](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md#L164-L167)

### A smooth model which passes both literal thresholds

**PROVED.** Take $X=\mathbb T^2$ with probability Haar, coordinates $(u,z)$, $f(u)=\cos(2\pi u)$ and one-step kernel
$$
 T(x,y)=1+\tfrac12 f(u)f(u').
$$
All states are neutral. The kernel is symmetric, strictly positive pointwise and positive semidefinite. The constant and $f$ are orthogonal, with $\int f^2=1/2$. Their eigenvalues are $1$ and $1/4$ and the orthogonal complement has eigenvalue zero. At $D=4$ we have
$$
 K_2=1+ff'/8,\qquad K_4=1+ff'/128,\qquad
 \Theta_0=1/256>1/7688,\qquad V:=\operatorname{Var}_p(v_X)\ge1/257.
$$
For the last inequality, with $g(x)=\sqrt{K_4(x,x)}$, sewing gives $1-V=\langle g,K_4g\rangle/Z_0^2\le1/Z_0$ and $Z_0=1+1/256$. All kernels are smooth, so the mixed-derivative double integral along a path equals the displayed $L$ by the fundamental theorem of calculus. Gauge alignment in this model is the identity.

Let $C$ be the interval in $u$ of width $\alpha$ around $1/4$, with all $z$ included. Keep it as one bin. Split its complement into $M=\lceil\alpha^{-4}\rceil$ bins by equal intervals in $z$. The mass $p_C$ of the small bin is comparable to $\alpha$ since the density of $p$ is bounded above and below. The conditional probability of bin $C$ under an iid collision is
$$
 \frac{p_C^2}{p_C^2+(1-p_C)^2/M}\ \longrightarrow\ 1 .
$$
On $C\times C$, $L/2\to0$ uniformly since $f\to0$ there. On the whole space $L/2$ stays bounded. Thus $C_{\rm eq}\to0$. Under the actual opposite-slice law $K_2(x,y)^2\,dx\,dy/Z_0$, the two $z$ values are independent uniforms and are independent of both $u$ values. Splitting the complementary bin by $z$ therefore preserves the observed variation of the binary observation. In (4.1) of row 2271 this is $p_C(1-p_C)$ times the squared distance of two square-root probability vectors, at most $2p_C$. Hence $V_\pi\to0$. The mean vector given any complementary bin equals the mean on $C^c$, so the between-bin part of $V$ is at most $4p_C$. It follows that $W(B)\to V>0$.

For an explicit fixed partition take $\alpha=2^{-20}$ and $M=2^{80}$. Then $\alpha/2\le p_C\le2\alpha$, so $V_\pi\le4\alpha$. On $C$, $|f|\le\pi\alpha<4\alpha$. Thus $L/2\le\log[(1+y)/(1-y)]\le4y$ there for a pair in $C$, with $y=16\alpha^2/128\le1/2$. Globally $L/2\le\log(129/127)<1$. The collision probability of drawing outside $C$ is at most $1/(M p_C^2)\le4\alpha^2$. Hence $C_{\rm eq}\le5\alpha^2$. The two bounds are strictly below $1/(4\cdot7689)$ and $1/(32\cdot7689)$, respectively. Meanwhile $W\ge1/257-8\alpha>1/514$. This disproves the unweighted collision implication in the class of positive transfers, even with a unique vacuum and a smooth log kernel. The example addresses the proposed within-bin reduction. The Wilson pressure-to-gap implication uses a different argument.

### The weighting error also occurs on the actual calibrated Wilson box

**PROVED · finite-volume Wilson lemma.** Fix $r=8$, $D=8L^k$, $\beta=\mathrm{betaAt}(L,M,k,g_0)>0$ on the SA family. On each of the four neutral spatial boxes, for every $\eta>0$ there is a deterministic finite gauge- and centre-invariant observation $B$ with
$$
  V_\pi(B)<\eta,\qquad C_{\rm eq}(B)<\eta,\qquad W(B)>V-\eta,\qquad V>0. \tag{3}
$$
The partition can depend on the box and on $\eta$. This is an obstruction to using (CS) for arbitrary observations on the Wilson measure. It makes no assertion about the value of (8.1) for the *particular* flowed partition $B_\star$.

**Proof.** Work on the compact metric quotient of the slice by vertex gauges and the three centre flips. The positive Wilson half-slab kernel gives continuous $v_x$ in $L^2$ and a continuous strictly positive likelihood
$\ell(x,y)=K_h(x,y)^2/[Z_0 p(x)p(y)]$, where $p(x)$ denotes the slice density before taking the quotient. These functions descend in the pin variables by gauge and centre averaging. The marginal on the quotient has full support and no atoms. For the latter assertion the half-trace of an elementary spatial plaquette is invariant, including under spatial centre flips. It has a continuous law under product Haar since one of its four links can be integrated last. The finite Wilson slice marginal has a bounded positive density relative to that Haar law. Thus each orbit, on which the half-trace is constant, has zero mass.

The neutral transfer has at least two positive eigenvalues. In the convolution before the spatial half-weights, each one-link Wilson kernel has strictly positive quadratic form on every finite coordinate-polynomial degree occurring on the group. Indeed every power of the quaternion dot product is a Gram kernel, with a strictly positive coefficient in the exponential for $\beta>0$. A function in the null space is orthogonal to all coordinate monomials, and polynomials are dense by Stone–Weierstrass. The same proof with products works on the slice. The vertex and centre invariant space contains the constant and the nonconstant plaquette trace. The convolution preserves this space, and the spatial half-weight is invariant, strictly positive and invertible at fixed volume. Hence the transfer restricted to it is injective. Positivity, compactness and the positive top eigenfunction now give $\lambda_0^D<Z_0$. The Rayleigh calculation above gives $V\ge1-\lambda_0^D/Z_0>0$. The Wilson representation underlying this argument is also given in [row 2272, lines 48–54](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-signedseams-astra62.md#L48-L54).

Choose a small positive-mass ball $C$ around a support point so that its mass $p_C$ and $\sup_{C\times C} L/2$ are small. This is possible by continuity, $L(x,x)=0$, and absence of atoms. Partition $C^c$ into finitely many strata so that within each stratum $v_x$ varies by at most $\delta$ in norm and $\ell(x,y)$ varies by at most $\delta$ uniformly in $y$. Compactness gives such strata. Split each positive-mass stratum into $M$ equal-mass pieces. This is possible, for example by quantiles of the same atomless plaquette reading restricted to that stratum. Take the union of the first pieces over all strata as one bin $O_1$, and likewise for $O_2,\ldots,O_M$. The bins $O_i$ have mass $(1-p_C)/M$. Each has exactly the stratum proportions of $C^c$.

Consequently each mean $E(v_X\mid O_i)$ differs from $E(v_X\mid C^c)$ by at most $\delta$. The between-bin variance is at most $4p_C+\delta^2$ by first separating $C$ from $C^c$. Likewise the densities of the full opposite slice given any two $O_i,O_j$ differ by at most $2\delta$ relative to $p(dy)$, by integration of $\ell$. Binning $y$ cannot increase their $L^1$ distance. The squared distance of the square roots of two probability vectors is at most their $L^1$ distance. In (4.1) this bounds $V_\pi$ by $\delta+2p_C$, including pairs that meet $C$. Finally the collision mass of $C$ tends to one as $M\to\infty$ with $C$ fixed. The global bound on $L/2$ at this fixed cutoff is finite by strict positivity and compactness. Choose $C$, then $\delta$, then $M$ to obtain (3). In particular choosing $\eta<V/2$ makes the literal bound $W(B)\le C_{\rm eq}(B)$ false at this coupling. No calibrated lower bound uniform in $k$ on $V$ was used.


## 2. A one-seam bound for the collective Wilson trace

**PROVED · finite-volume lemma.** Use the full untwisted transfer, with all multiplicities. On the spatial box $\Sigma_j$ with $j$ sides of length $2D$ and $3-j$ sides of length $D$, let $m=3|\Sigma_j|$ count its positive spatial links. For an integer $q\ge0$ set
$$
 p_q=\Pr\{\operatorname{Pois}(2\beta)>q\},\qquad
 b_q=(1-p_q)^m,\qquad R_q=(q+1)^{4m}.
$$
For every $\beta\ge0$, the Wilson transfer $T$ has a positive semidefinite approximation $S_q$ of rank at most $R_q$. For each integer $t\ge1$, order the eigenvalues of $T$ from $\lambda_0$ downwards, counting multiplicities. Then
$$
 \sum_{a\ge R_q}\lambda_a^t\le(1-b_q)\operatorname{Tr}T^t,\qquad
 \lambda_{R_q}\le(1-b_q)\lambda_0.                                      \tag{4}
$$
More precisely, the finite matrix on $\operatorname{ran}S_q$ given by
$H_{q,t}=S_q^{1/2}T^{t-1}S_q^{1/2}$ satisfies the following error bound for the **whole** one-axis doubling defect.
$$
 \left|\,2\log\operatorname{Tr}T^t-\log\operatorname{Tr}T^{2t}
       -\big(2\log\operatorname{Tr}H_{q,t}
                         -\log\operatorname{Tr}H_{q,t}^2\big)\,\right|
 \le -2\log b_q .                                                       \tag{5}
$$
Only one seam per length-$t$ slab is changed. The rank is a bound on the number of thermal eigenvalues. The exact eigenvectors can mix many link spins.

**Proof.** Write unit quaternions as four real coordinates. On a temporal plaquette the Wilson weight is $w(x)=\exp[-\beta(1-x)]$ with $x$ the half-trace. Replace it by
$$
 s_q(x)=e^{-2\beta}\sum_{n=0}^q\frac{\beta^n(1+x)^n}{n!}.
$$
The quotient $s_q/w$ is the probability that a Poisson variable of mean $\beta(1+x)$ is at most $q$. Adding an independent Poisson variable increases the mean to $2\beta$, proving $1-p_q\le s_q/w\le1$ even at $x=-1$ and $\beta=0$. Before integration of the temporal gauge links, the electric kernel on a bond is $w(u\cdot v)$. Every $(1+u\cdot v)^n$ is a Gram kernel of tensor powers of $(1,u)$. Thus keeping $n\le q$ on each of the $m$ bonds gives a positive semidefinite product. The discarded multidegrees also sum to a positive semidefinite kernel. The finite kernel has a feature space contained in the coordinate polynomials of degree at most $q$ per quaternion. There are at most $(q+1)^4$ monomials per link. Spin $j>q/2$ cannot occur before the spatial weight since each coordinate belongs to the fundamental representation and $n$ tensor factors have maximal spin $n/2$.

Let $P$ average the spatial vertex gauges and let $A$ multiply by the exact positive spatial half-weight. Integration of one layer of temporal links gives $T=APKPA$ for the product electric convolution $K$. The same expression with the truncated convolution gives $S_q$. Indeed the local gauge average supplies exactly the relative vertex rotations across that time step. Sewing the layers pairs the spatial half-weights and gives the periodic Wilson integral. The Gram series has finite integrated diagonal (all unprojected diagonal factors are one), so its feature operator is Hilbert–Schmidt and the transfer is trace class. The same argument works after either projection or bounded multiplication. We have both
$$
 0\le S_q\le T\quad\hbox{in quadratic forms},\qquad
 b_q T(x,y)\le S_q(x,y)\le T(x,y)\quad\hbox{pointwise}.                 \tag{6}
$$
The pointwise assertion follows by the positive gauge integral. It supplies a scalar lower bound for path integrals without any lower bound $S_q\ge b_qT$ in quadratic forms. This distinction matters for spin cuts. [Earlier relative-order obstruction, lines 196–253](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-expose-astra.md#L196-L253)

Set $C=T^{(t-1)/2}S_qT^{(t-1)/2}$. Then $0\le C\le T^t$ and $C$ has rank at most $R_q$. Its trace is $\operatorname{Tr}S_qT^{t-1}\ge b_q\operatorname{Tr}T^t$ by (6) around the closed path. At $t=1$ this uses just the diagonal integral. If $P_C$ projects on its range, then $\operatorname{Tr}C\le\operatorname{Tr}(P_C T^t)\le\sum_{a<R_q}\lambda_a^t$. In the eigenbasis of $T$ the diagonal entries of $P_C$ each lie in $[0,1]$ and their sum is at most $R_q$. This proves the first part of (4). Also $|(T-S_q)f|\le(1-b_q)T|f|$, so $\|T-S_q\|\le(1-b_q)\lambda_0$. Min–max on the orthogonal complement of the range of $S_q$ gives the second part. Finally $H_{q,t}$ has the nonzero spectrum of $C$ by the two products of an operator and its adjoint. In its squared trace moment, two insertions replace two seams of the $2t$ circle. Each lost factor is pointwise between $b_q$ and $1$. Thus both $(\operatorname{Tr}H_{q,t}/\operatorname{Tr}T^t)^2$ and $\operatorname{Tr}(H_{q,t}^2)/\operatorname{Tr}T^{2t}$ lie in $[b_q^2,1]$. Taking logarithms proves (5).

**PROVED · absolute thermal weight at a named physical side.** At $r=8$, $D=8L^k$, $\beta=\beta_k$ as in (3), there are $c>0,k_0$ such that for $k\ge k_0$ on all four shapes,
$$
 \sum_{a\ge R_{D^2}}\left(\frac{\lambda_a}{\lambda_0}\right)^D
 \le \exp[-cD^3\log D].                                                 \tag{7}
$$
In particular this part of the actual thermal ledger is paid in **vacuum units**, with no cold-box hypothesis. Separately, (5) at $q_0=\lceil\log^2(D+1)\rceil$ has error $o(D^{-A_0})$ for every fixed $A_0>0$. The two degrees answer different questions.

To prove this, only $\beta_k=O(\log D)$ is needed. The SA extraction gives convergence to $11/(3\pi^2)$ on a subsequence of *any* infinite set of admitted depths, so a sequence violating that upper growth bound is impossible. For $q+1>2\beta>0$, exponential Markov applied to the Poisson generating function at $(q+1)/(2\beta)$ gives $p_q\le[2e\beta/(q+1)]^{q+1}$. Since $m=O(D^3)$, $1-b_{q_0}\le m p_{q_0}=o(D^{-A_0})$ for every $A_0$. Equation (4) at $t=1$ gives $\operatorname{Tr}T/\lambda_0\le R_{q_0}/b_{q_0}$, whose logarithm is $O(D^3\log\log D)$. At $q=D^2$ the same Poisson estimate gives $1-b_q\le\exp[-c_1D^2\log D]$. Bound all but one of the $D$ eigenvalue factors beyond $R_q$ by $1-b_q$, using (4), and sum the last one with $\operatorname{Tr}T/\lambda_0$. The negative term of order $D^3\log D$ dominates. This proves (7). The ranks grow rapidly with spatial volume. The bound does not price the first excited level. [SA coupling definition, line 151](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean#L151) · [SA extraction, lines 389–405](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean#L389-L405)

**PROVED · application directly to the signed exterior covariance.** In row 2272 (10) fix the *original* readings $F=\sum_e g_{0,e}$ and $G=\sum_f g_{h,f}$. Both have sup norm at most $4\beta m$. Choose one ordinary time interface on each arc between the two marked interfaces. On both replicas retain degrees at most $q$ on those two ordinary interfaces. Denote the conditional law of the resulting marked ensemble by $\mu^\#_{s,t}$, with the original functions $F,G$ as its test functions. For every $s,t\in[0,1]$,
$$
 \left|\operatorname{Cov}_{\mu_{s,t}}(F,G)
             -\operatorname{Cov}_{\mu^\#_{s,t}}(F,G)\right|
 \le 6(4\beta m)^2(1-b_q^4).                                           \tag{8}
$$
Indeed given the original links, draw independent Poisson marks of means $\beta(1+x_p)$ only on those $4m$ ordinary plaquettes. Keeping all marks at most $q$ has conditional probability at least $b_q^4$ at **every** field. Its conditional law on links is exactly $\mu^\#_{s,t}$. The total variation distance of the two link laws is at most the rejected probability. For bounded $F,G$, changing the expectation of $FG$ costs at most $2\|F\|_\infty\|G\|_\infty$ times that distance. Changing the product of their means costs at most twice as much. Integrating (8) over $s,t$ prices the rejected contribution to the signed, zero-momentum sum itself. At $r=8,\ q=q_0$ the price is smaller than every inverse power of $D$, on the same four boxes. The retained two-replica law still includes the correlated exteriors. No independent coupling of the two marked regions has entered. [Row 2272, lines 13–35, 222–231](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-signedseams-astra62.md#L13-L35)

**PROVED · the fixed flowed observation.** On the same SA boxes let $B$ be any finite neutral slice observation, including the specified $B_\star$ on the cube. Set $h=D/2$, which is even, and set
$$
 K^\#=P_0T^{h/2-1} S_q^2 T^{h/2-1}.
$$
Here $P_0$ averages the centre flips. It commutes with $T,S_q$. This symmetric positive semidefinite kernel has rank at most $R_q$. Two ordinary seam replacements and the positive centre average give $b_q^2 K_h\le K^\#\le K_h$ pointwise. Normalize $(K^\#(x,y))^2\,dx\,dy$ to probability and call its joint bin table $\pi^\#$. Then, independently of the number and smallest probabilities of the bins,
$$
 |V_\pi(B)-V_{\pi^\#}(B)|\le 1-b_q^8.                                    \tag{8a}
$$
In fact the density ratio of the two normalized laws lies in $[b_q^4,b_q^{-4}]$. The same holds for any nonzero joint bin probability and marginal bin probability. With $p_b=\sum_c\pi_{bc}$ one has $1-V_\pi=\sum_c(\sum_b\sqrt{p_b\pi_{bc}})^2$. Both $1-V_\pi$ and $1-V_{\pi^\#}$ lie in $[0,1]$, and their ratio lies in $[b_q^8,b_q^{-8}]$. This proves (8a) in either ordering. Explicitly write $K^\#(x,y)=f(x)^\mathsf{T} f(y)$ and $G_b=\int_{B=b}f(x)f(x)^\mathsf{T}\,dx$. The entries of $\pi^\#$ are $\operatorname{tr}(G_bG_c)$ divided by their total sum. The estimate at $q=q_0$ is $o(D^{-A_0})$ for every $A_0>0$. It applies to the full correlated two-slice table of $B_\star$. The values of its matrices $G_b$ remain to be bounded. [Definition of the flowed observation, lines 375–412](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-neutralslice-opus.md#L375-L412)

**CITED · relation to the earlier spin cutoff.** The earlier neutral-shell calculation locates an electric Casimir shell and compares a compression inserted at every step on the projected cube. Its dimension estimate can be substantially smaller. Equations (4)–(8) give a positive one-seam polynomial comparison, a vacuum-normalized tail for the full untwisted spectrum, and a bound directly on the marked exterior integral on all four shapes. Both calculations leave the thermal weight inside the retained space open. [Earlier shell and trace comparison, lines 566–571, 596–627, 629–688](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-opencrux-astra62.md#L566-L571)


## 3. A finite spectral test and its SA consumer

**PROVED · sufficient test.** Choose a positive integer $r$ divisible by eight and fix admitted SA data. Use $D=rL^k$ and $q=q_0$ above. Replace **every** plaquette factor by $s_q$ and let $\widetilde T$ be the resulting one-step transfer on each of the four shapes. Write its nonzero eigenvalues divided by its largest as $1=u_0\ge u_1\ge\cdots$, with $u_1=0$ at rank one. Define the finite quantity
$$
 \Xi_{j,k}=u_1^{D/2}\sum_{a>0}u_a^{D/2}.                              \tag{9}
$$
If on one common infinite set of $k$ all four $\Xi_{j,k}\le1/6000$, then the SA entrance holds on all sufficiently late members of that set.

There is a finite matrix for (9) with no remaining spatial integral to estimate. Factor the truncated electric kernel into its finite Gram features $f_i$ as in §2. After gauge averaging its features are $P f_i$. The Gram matrix for $\widetilde T$ has entries
$$
 \int (P f_i)(x)(P f_j)(x)\prod_{p\ {\rm spatial}}s_q(x_p)\,dx .
$$
The feature coefficients may contain square roots. The integrands of the spatial and vertex-gauge integrals are polynomials in unit-quaternion coordinates times known scalar factors. Each Haar moment follows from a four-dimensional standard normal written as radius times an independent uniform direction. Odd coordinate powers give zero. For powers $2a_i$ the numerator is $\prod_i(2a_i-1)!!$ and the denominator is $\prod_{s=0}^{\sum a_i-1}(4+2s)$, by the scalar Gaussian moment recurrence and radial integration by parts. Common exponential scalars cancel from the eigenvalue ratios. Thus (9) specifies a finite matrix at the family's *own* $\beta_k$. Its size is the principal practical limitation.

There are $m$ spatial plaquettes per slice as well as $m$ temporal plaquettes per interface. The positive spatial half-weights on the two ends together cost another factor $b_q$. Pointwise,
$d_qT\le\widetilde T\le T$ for $d_q=b_q^2$. The top eigenvalues have the same scalar bounds by the Rayleigh principle on nonnegative functions. The cyclic kernels at time $t$ have trace ratios between $d_q^t$ and one. In particular,
$$
 d_q^t(1+\widetilde\theta(t))\le1+\theta(t)
           \le d_q^{-t}(1+\widetilde\theta(t)),\qquad
 \widetilde\theta(D)=\sum_{a>0}u_a^D\le\Xi_{j,k}.                        \tag{10}
$$
Here $d_q^{-D}\to1$. The strict margin between $1/6000$ and $1/3000$ gives $\theta_j(D)\le1/3000$ eventually on each shape. On one axis, $p_a=\lambda_a^D/\operatorname{Tr}T^D$ gives $-\log\sum p_a^2\le-2\log p_0\le2\theta_j$. Weighted by $8,4,2,1$, these four axis costs telescope to $\Phi_2(D)\le1/100$.

**PROVED · strength of the finite test.** Even at the level of positive spectra, (9) can be much stronger than small $\theta(D)$. Take one excited half-time weight $a$ and $n$ further half-time weights $b/\sqrt n$, with fixed $0<b\le a<1$. Their time-$D$ sum is $a^2+b^2$, as small as desired, while (9) is $a(a+b\sqrt n)$. Thus the extra price of (9) is its shorter-time multiplicity sum. Its sufficiency in (10) uses that price explicitly.

**CITED · downstream scope.** Row 2214 R-E takes one such integer $r$ and infinitely many of these original cutoffs. It gives passing cutoffs at offset side $2^{15}r$ and invokes the release's fixed-observable gap and unique-vacuum theorem. This is the SA consumer used here. No comparison with the October coupling has been made. The finite test remains unproved on each calibrated family. [R-E, lines 111–130](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md#L111-L130) · [Offset theorem, lines 699–711](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean#L699-L711) · [Clay problem statement, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)

### The first unproved step inside (9)

**GUESSED · counting slow levels.** With the matrices above, count excited levels with multiplicity by
$$
 N_{j,k}(E)=\#\{a>0:\ u_a>0,\ -D\log u_a\le E\}.
$$
The first open sublemma is already
$$
 \exists r\in8\mathbb N_{>0},\ C<\infty,\ \mathcal K\subset\mathbb N
 \text{ infinite}:\quad
 N_{0,k}(1)\le C\quad(k\in\mathcal K,\ \beta=\mathrm{betaAt}(L,M,k,g_0)).
                                                                         \tag{11}
$$
Here $(L,M,g_0)$ are fixed admitted data. This asks for a bounded number of slow levels on just the cube, without prescribing a gap or a small thermal weight. Modes of rescaled energy $2$ never appear in (11), regardless of their multiplicity. Even a single level approaching zero energy is allowed. Thus (11) alone gives neither the entrance nor a bound on the signed covariance.

**PROVED · how this route would consume a stronger counting result.** On the same sequence, an envelope $N_{j,k}(E)\le C e^{E/4}$ for every $E\ge0$ and every $j$ gives
$\sum_{a>0}u_a^{D/2}=\tfrac12\int_0^\infty e^{-E/2}N_{j,k}(E)\,dE\le2C$.
If also $u_1^{D/2}\le1/(12000C)$ on those boxes (take $C\ge1$), (9) follows. The second condition has an absolute scale fixed by the multiplicity budget. A crossing bound with a free positive constant supplies neither condition. The count, its envelope and this last low-mode estimate are all open for the calibrated Wilson matrices.

**ARGUED · attempts at (11).** The polynomial rank at $q_0$ bounds the count by a function growing exponentially in spatial volume. At degree zero the rank is one, but the time-seam lower factor is $e^{-2\beta m}$, much smaller than the $1-e^{-1/D}$ needed for the one-step norm comparison. A second attempt compares the electric convolution with and without the spatial weight. On these even slices the flat configuration maximizes that weight. The central field $U_i(x)=(-1)^{\sum_{a<i}x_a}$ makes every spatial plaquette $-I$. Thus the ratio of extreme spatial half-weights is $e^{\beta m}$ and the resulting Rayleigh comparison loses the needed relative precision. Finally, trying to count slow levels from binned opposite-slice data loses arbitrary information within the bins by (3). For example the positive circle heat kernel at time $\varepsilon$ has eigenvalues $e^{-4\pi^2\varepsilon n^2}$ by Fourier transformation of the periodized Gaussian. At fixed $D$, its count below rescaled energy one diverges as $\varepsilon\downarrow0$, while the construction in (3) still makes both literal bin tests arbitrarily small. These failures concern the three estimates tried here. They leave room for a bound using the interacting spatial matrix elements.


## 4. The six controls

**T1 · Strong coupling. PROVED from the cited cluster bound.** At $\beta=0$ the transfer has rank one and $\Xi=0$. For $0\le\beta\le0.816$, apply the marked, connected pressure expansion to the rectangles of time $t=D/2$ and $2t$ on each $\Sigma_j$, with $8\mid D$. On its uniformly larger-than-unit disk the normalized log is bounded by a constant times volume. The per-site coefficients match through orders $4n+4<t$ because each connected support lifts to the same rooted set on both boxes. The one-axis cost is therefore $O(D^4e^{-cD})$, uniformly in the interval. It dominates $\log(1+\theta(t))$ since $\sum_a p_a^2\le p_0$. From (10), $\widetilde\theta(D/2)\to0$, hence (9) passes at sufficiently large strong-coupling sides. The primary yardstick gives the rooted cluster bound on even tori with periods at least 26. The quoted pressure argument deduces the numerical entrance at sufficiently large even sides. The first passing side is unspecified there. [Row 2186, lines 146–176](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-walk85c-repair-astra62.md#L146-L176) · [Row 2252, lines 179–187](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md#L179-L187) · [Yardstick, line 72](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L72)

**T2 · Weak compact $\mathrm U(1)$. CITED obstruction with its periodic Villain input.** The Wilson cosine kernel also admits the positive polynomial approximation. A small truncation error would therefore pass this control incorrectly if used as a proof. The failing step for the full test is (9) on all four shapes. To identify a ledger for the *compact* action, the lane's weak-Wilson comparison gives $Z_{\rm even}(t)>2\lambda_0^t$ at spatial side $512t$ on sufficiently large even tori. Its two additional charge masses are at integer charges $\pm2e_1$, both retained by the order-two centre projections. This uses the stated periodic Villain coset bound and its transfer to the cosine weight. If the four-shape test held on arbitrarily large sides at a fixed sufficiently weak Wilson coupling, (10) would give an entrance. Row 2206 would then give $\Phi_{512}(n)\to0$ along doublings of that side. The last axis of the $512$-fold telescope alone costs at least $511\log[Z(n;(512n)^3)/\lambda_0^n]$, since the excited ratios decrease with time. Its lower bound would exceed $511\log2$, a contradiction. Thus electric flux obstructs the full thermal ledger. The photon calculation in T5 is a separate control. [Compact Wilson comparison, lines 131–150](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-band-neutral-astra62.md#L131-L150) · [Check and dependency, line 110](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-direction7-fable-check-astra62.md#L110) · [Dyadic estimate, lines 87–92](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md#L87-L92)

**T3 · Five-dimensional weak $\mathrm{SU}(2)$. ARGUED for the Wilson theory.** A uniform Cartan link angle $\alpha/D$ on a spatial $D^4$ box has quadratic electric action $\tfrac12\beta D^2(\Delta\alpha)^2$ per time step. The periodized Gaussian rotor of inertia $\beta D^2$ gives the Weyl-even, centre-even mode $\cos(2\alpha)$ a time-$D$ ratio $\exp[-2/(\beta D)]$, by Fourier transformation. This tends to one at fixed weak coupling. One such mode violates (9) by itself in the neutral thermal ledger. Persistence of such low energy in the isotropic interacting theory is the heuristic. The finite-rank operation on a compact group supplies no dimension-sensitive suppression. [Rotor convention, line 200](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md#L200) · [de Forcrand, Kurkela and Panero, §2](https://arxiv.org/pdf/1003.4643)

**T4 · Coexistence twins. CITED and located.** The exact Poisson mean $\beta(1+x)$ in §2 uses the linear logarithm of the single fundamental Wilson plaquette on the *whole* trace interval. Row 1948 adds $J(\psi_p-P_d\psi_p)$ of degree above the prescribed head. Row 1953 uses the sum of two exponentials with different slopes. The second derivative of its logarithm is their strictly positive posterior variance. Both fail the specific Wilson identity. Their actual full thermal sum on $\Sigma_3$ at time $D$ is at least $1/5041$ at the coexistence weights. The spectral expression (9) for the exact transfer dominates that sum. More generally the fixed-action contraction excludes $\Phi_2\le1/100$ at every $D\ge3$ for each twin. Positivity or high-degree truncation of their own weights would preserve their slow modes. [Row 1948, lines 231–273, 400–444](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62.md#L231-L273) · [Row 1953, lines 19–43, 144–171](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md#L19-L43) · [Both every-side exclusions, lines 59–83](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md#L59-L83)

**T5 · Massless Gaussian Maxwell. PROVED in the Gaussian model.** Remove the flat zero modes. One transverse oscillator at spatial momentum $(2\pi/D,0,0)$ already defeats the low-mode test. In units of its scalar kinetic coefficient its one-step kernel is proportional to
$\exp[-A(x^2+y^2)/2+xy]$, $A=1+2\sin^2(\pi/D)$. Gaussian integration on $e^{-s x^2/2}$ and $x e^{-s x^2/2}$ with $s=\sqrt{A^2-1}$ gives eigenvalue ratio $(A+s)^{-1}$. The positive Gaussian is the vacuum. Thus at time $D$ this oscillator contributes at least
$$
 e^{-2D\,\operatorname{arsinh}(\sin(\pi/D))}\ge e^{-2\pi}>1/1568
$$
to the neutral excited sum, already exceeding the necessary cubic allowance. In the last comparison use $\pi<7/2$ (the circumscribed regular hexagon gives $\pi<2\sqrt3$) and $e\le 5/2+2/9<11/4$ by the exponential series. All other oscillator vacua can remain occupied. A static or observed-bin estimate compatible with this model therefore still fails at (9), which includes each excitation with its multiplicity. [Cubic allowance and photon GUIDE, lines 62–68, 83–99](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-boxgap-fable.md#L62-L68)

**T6 · Log-affinity and bulk transitions. PROVED conditional exclusion at a genuine pressure-slope jump.** The real Gram rank in §2 comes from the four real coordinates of a fundamental $\mathrm{SU}(2)$ matrix. The same scalar exponential admits finite positive polynomial truncations on $\mathrm U(1)$ and $\mathrm{SU}(N)$, using the real Hilbert–Schmidt inner product. Changing the rank in (4) supplies no non-Abelian low-energy estimate. There is a direct reason (9) cannot succeed at a first-order transition with a plaquette-energy jump.

Indeed for any such isotropic log-affine Wilson theory with the positive-transfer contraction, write $p_n(\beta)=n^{-4}\log Z_\beta(n^4)$. An entrance at $\beta_*$ gives a strictly subthreshold defect after at most one doubling. Finite-volume continuity puts that defect below a common $s<1/100$ in a closed interval around $\beta_*$. At dyadic multiples $n$ of the enlarged side, iterating $\Phi_2(2n)\le70\Phi_2(n)^2$ gives, uniformly on the interval,
$$
 0\le p_n-p_{2n}=\Phi_2(n)/(16n^4)\le Cn^{-4}e^{-cn}.
$$
The bounded plaquette action gives $|p_n''|\le C'n^4$ by its finite-volume variance. Put $h=n^{-4}e^{-cn/2}$. The forward difference at spacing $h$ and the Taylor remainder give $|(p_n-p_{2n})'|\le C''e^{-cn/2}$ on an interior interval. The derivatives thus converge uniformly by a summable dyadic series. The pressure limit there is differentiable. To identify this limit with the thermodynamic pressure, cut the bounded plaquette interactions along a tiling. This changes the pressure per site by $O(1/n)$ for blocks of side $n$, with a vanishing remainder as the enclosing side grows. A jump in its slope excludes an entrance at *any* starting side. This argument identifies the failure at a transition without assuming such a jump in four-dimensional $\mathrm{SU}(2)$. The primary simulations report evidence for a first-order bulk transition in compact Wilson $\mathrm U(1)$ and a weak first-order bulk transition for $\mathrm{SU}(5)$, stronger for the larger groups studied. [Earlier seed-to-regularity argument, lines 342–358](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/4f6c469b04757eaff3667516622c48425a5472e8/.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-fp.md#L342-L358) · [Arnold, Lippert, Neuhaus and Schilling](https://arxiv.org/abs/hep-lat/0011058) · [Lucini, Teper and Wenger, §10](https://arxiv.org/pdf/hep-lat/0502003#page=27)

**Disposition.** K3 applies to inferring purity from representation-tail suppression and to inferring the within-bin bound from independent-pin collisions. The finite matrix in (9) retains both charged and neutral slow levels. Their required suppression is open. Equations (7), (8) and (8a) bound the indicated spectral tail and the errors in the two collective observables. Neither the zero-flux entrance nor the full thermal, flux or vacuum ledger has been paid at a calibrated side.

## 5. Verification

**CHECKED by the Lean 4.36.0 kernel.** The four theorems below contain just the following cleared natural-number facts.

- `modelDenominators` checks $2^3=8$, $2^7=128$, $2\cdot128=256$, $4^4=256$, $256+1=257$ and $256<7688$.
- `frozenBins` checks $16\cdot7689<2^{20}$, $5\cdot32\cdot7689<2^{40}$, $8\cdot514<2^{20}$ and $514<32\cdot7689$.
- `traceBudgets` checks $2(8+4+2+1)100=3000$, $3000<6000$ and $2\cdot6000=12000$.
- `photonMargin` checks $4\cdot49<11\cdot18$, $11^7<1568\cdot4^7$ and $1568<6000$.

The run used Init, plain `decide`, one job and the 4000 MB Lean cap. The SSH alias was unavailable from this checkout. The session was already on the Mac mini, with the assigned replay volume mounted, so the identical source ran directly in its designated row folder. Free memory at launch was 68%. Each theorem produced the following `#print axioms` line.

```text
'Row2282.modelDenominators' does not depend on any axioms
'Row2282.frozenBins' does not depend on any axioms
'Row2282.traceBudgets' does not depend on any axioms
'Row2282.photonMargin' does not depend on any axioms
```

Scripts and receipts are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/`. The integral, operator, limiting and counterexample arguments are hand proofs by the author. The numerical guides use one BLAS thread and ran with lower scheduling priority. Peak resident memory was below 30 MiB in both runs. The sparse checkout omitted the runtime dependency for lab preflight. Its byte-identical copy at the pinned revision supplied the import. No other provider has checked this note. [Lean source](../ym4d-cmtej-cruxledger-openai/R2282.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/R2282.lean") · [Kernel transcript](../ym4d-cmtej-cruxledger-openai/lean.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-cruxledger-openai/lean.out")

RESULT: PROVED that the literal collision-conditioned reduction in row 2271 can pass both proposed thresholds while a smooth neutral transfer has excited weight 1/256. Equation (1) repairs its sampling law. On the actual SA Wilson boxes at r=8, (3) proves the weighting defect for suitable finite observations and (7) bounds the high-index thermal tail in vacuum units across all flux sectors. Equations (8) and (8a) bound the truncation errors for the signed exterior covariance and the prescribed flowed-bin variation. The thermal weight of the retained low modes, the variation of the specified flowed observation and the calibrated entrance remain open. The first unproved step (11) is to bound the number of excited finite-matrix levels with rescaled energy at most one on the cube along a common infinite SA subsequence at one fixed physical side.
