# LS299. Conditional Wilson loss when the reference second moment diverges

30 December 2026 UTC. Working argument, same lineage, on [BR298 §§1–2](bridge298.md) and [CH298 §§2–3](common298.md). [Exact tests](latent299.py). No independent verification. The observation and number of independent samples are those of BR298, without access to the auxiliary variables below.

## 1. Result

Write $V=s^3$, $\rho=(5/8)^q$, $B=V\rho^4$, $\eta=(\log\beta/\beta)^{1/3}$. Assume $\beta\to\infty$, $\beta=O(\log s)$, $M\ge\lceil\beta\rceil+2$. Then BR298 (1) holds whenever
$$
                          B\eta=o(1).                                  \tag{1}
$$
That is, given **any** starting row $X$, endpoint $Y$ and unordered sublink record $D$ of BR298, uniformly for gauge-invariant $f\in L^2(P^M_X)$,
$$
 \operatorname{Var}_X E[f(Y)\mid D]\le o(1)\operatorname{Var}_X f(Y).
$$
The previous $B=o(\log\beta)$ was limited by the cost of the common plaquette factor under the reference. We compare its logarithm on the actual planted arrays.

## 2. Splitting off independent noise

Fix $X$. The endpoint density $p$ is a mixture of conditionals having products of plaquette Boltzmann factors, with the exterior fixed, by extending the path one step. Take $\Delta$ the nonpositive Laplacian of the unit three-sphere with eigenvalues $-(d^2-1)$ and $\varepsilon=\beta^{-4}$. Let $K=(1-\varepsilon\Delta)^{-4}$, the average of heat evolution through $\varepsilon$ times a gamma variable of shape four and scale one (integrate the exponential eigenvalues). It is a probability convolution with continuous central density $k$, by heat positivity and the summable Fourier bound $\|k\|_\infty\le\sum d^2(1+\varepsilon(d^2-1))^{-4}\le C\varepsilon^{-3/2}=:H_0$.

There is an exact positive mixing density
$$
           p_0=\prod_e(1-\varepsilon\Delta_e)^4 p,\qquad
           Y_e\mid z\ \text{independent with densities }k(Y_e z_e^{-1}),
           \quad z\sim p_0.                                           \tag{2}
$$
Indeed apply the differential product to a fixed exterior conditional $w$. Divide by $w$ and expand with insertions $[(1-\varepsilon\Delta_e)^4-1]$ on link subsets. Insertions factor across components for adjacency by common face. For a specified component of size $j$ the ratio is at most $(C\varepsilon\beta^2)^j$ in modulus. Write each Laplacian as a sum of three squares of invariant derivatives. Each of the bounded number of derivatives at a link can be allocated to at most six incident exponential factors, and each factor receives at most 32 derivatives. Derivatives of the half trace have bounded norms at these orders, so after division each derivative costs at most $C\beta$. Sum the four powers at each inserted link. This gives the asserted bound.

For use twice, the resulting sum over mutually nonadjacent connected subsets of a bounded-degree graph is nonzero if the absolute subset weights are at most $a^j$ for sufficiently small $a$. On any induced subgraph, the ratio to the sum with one vertex removed is one plus the sum over polymers containing that vertex, each multiplied by the ratio after deleting its closed neighborhood from the denominator graph. By induction these ratios of deletion products cost at most $2^{(\Delta_*+1)j}$ if every single ratio is within $1/2$ of one, with $\Delta_*$ maximum degree. There are at most $C_*^j$ connected choices of size $j$ through the vertex. Summing closes the induction. Real sums are positive, and in a complex parameter disk where these bounds hold the logarithm from zero weights has modulus at most $C$ times the vertex count by telescoping. This proves positivity in (2) for large $\beta$. Integration preserves mass, inversion follows by spectral calculus and $p_0$ is gauge invariant by equivariance.

Put $H=\beta V\eta$. By the exponential tail proved in BR298 §2, $P_X(S(Y)>C H)\le e^{-cH}$. Since $E[\|Y_e-z_e\|^2\mid z]=2(1-(1+3\varepsilon)^{-4})=O(\varepsilon)$ in quaternion norm, telescoping each plaquette and squaring gives $S(z)\le 2S(Y)+C\beta\sum_e\|Y_e-z_e\|^2$. For each $z$ with $S(z)>C'H$, Markov conditional on that $z$ gives $\Pr(S(Y)>CH\mid z)\ge1/2$. Hence
$$
       p_0(G^c)\le 2e^{-cH},\qquad G=\{z:S(z)\le C' H\}                  \tag{3}
$$
with a large fixed $C'$. This is an estimate of prior mass, insufficient by itself for rare readings.

## 3. One link on every planted value

Let $A$ be the observation average of CH298, $\sigma=(5/9)^q$. Given any ordered product $y$, denote by $E_y^*$ expectation over planting. Write
$$
 u(D,v)=A[k(\cdot\, v^{-1})](D)-1,\quad U=\sup_v|u(D,v)|.
$$
Write $u_>$ for the part with dimensions $d\ge3$, $U_>$ its supremum. The following bounds are uniform in the planted value, and hold conditionally across independent links:
$$
 \sup_v|E_y^*u(D,v)|\le H_0\rho,\quad E_y^*U^2\le H_0^2\rho .
$$
For $u_>$ replace $\rho$ by $\sigma$. In fact each matrix coefficient uses the product of independent contractions $B_d(C)=(I+D_d(C))/2$ from CH298 §2, followed by a unitary. Each expected contraction and expected squared norm multiplier is $(1+d^{-2})/2$. Bound absolute traces by the sum of the lengths of the contracted columns (or use the Hilbert–Schmidt norm times $\sqrt d$) and sum with the Fourier weights by Minkowski.

There is fixed $\alpha>0$ with $\Pr_y^*(U>V^{-\alpha})\le V^{-4}$. Indeed
$$
 \sup_{d\ge2,\|v\|=1} E\|B_d(C)v\|^{2j}\ \longrightarrow 0 .
$$
For large $d$, split according as $|\langle v,D_d(C)v\rangle|>1/2$. Its probability is $O(d^{-1/2})$ by Schur orthogonality and Cauchy with the square-integrable commutator density of BR298 §4. Off that event the squared norm is at most $3/4$. For bounded $d$ each nonzero vector has proper stabilizer of Haar measure zero, hence compactness and monotone continuous convergence give uniformity. Iterate a fixed sufficiently large $j$, then Minkowski as above and Markov, using $q\ge c_0\log V$ by (1) and $H_0$ polylogarithmic. We may demand any fixed power in place of four by choosing $j$ first and $\alpha$ smaller.

Given $z$, the one-link channel from $Y_e$ to its display has squared centered prediction norm $o(1)$ uniformly. For unit centered $h$ under $k_v=k(\cdot\,v^{-1})$, above $A k_v\ge1/2$ the explained variance is at most $2\|A(k_v h)\|_2^2\le2\rho H_0$ by CH298 (3). Below use conditional Jensen and the preceding uniform planted tail. Independence in (2) tensorizes this bound without a volume factor. Decompose the input into products of the constant and centered spaces, whose images are mutually orthogonal. Thus the residual $f(Y)-E[f(Y)\mid z]$ has projection on $D$ of norm $o(1)\|f\|_2$, even first conditioning on both $D,z$.

## 4. The gauge-averaged likelihood

Under (2), $g(z)=E[f(Y)\mid z]$ is invariant. For predicting $g$ we may independently randomize the gauge frame of $z$. This preserves the joint law of $(g(z),D)$, even though the full $(z,D)$ coupling can change. The resulting likelihood against the independent reference arrays is
$$
 L_z(D)=\int\prod_e[1+u(D_e,z_e^a)]\,da ,
$$
where $a$ denotes independent vertex Haar rotations. Let $b_p=2A^{\otimes4}\chi_2(U_p)$ as in CH298 and $c_p(z)=(1+3\varepsilon)^{-16}\chi_2(z_p)/2$. Uniformly in every **fixed pair** of full arrays of raw link values $y,z$ (no simultaneous supremum inside probability),
$$
 \log L_z=\sum_p c_p(z)b_p-\tfrac12\sum_p c_p(z)^2 b_p^2+o_{P_y^*}(1).
                                                                         \tag{4}
$$
Here $p$ ranges over the $3V$ positive spatial plaquettes. We supply details because absolute errors on the likelihood need not be small.

Insert a complex parameter $t$ multiplying every $u$. Expand before gauge integration. Supports with leaves vanish and vertex-disjoint components factor, since each link insertion has zero Haar mean in its rotated label. Apply the deletion proof of §2 on the line graph. With probability $1-o(1)$ all $U_e\le V^{-\alpha}$, so the logarithm has modulus at most $CV$ for $|t|\le c V^\alpha$. Taylor truncation at a fixed integer $J>\max(8,2/\alpha)$ therefore costs $o(1)$ at $t=1$. The real value there uses the real logarithm.

For clarity, each coefficient up to $J$ is a sum of products of gauge integrals supported on connected unions of at most $J$ links, with each occurrence of a link contributing one $u$. Give each edge its own formal variable. If the union is disconnected, setting the other variables to zero factorizes the expectation, so its log contains no such mixed term. Coefficients for each connected union are bounded sums, depending only on $J$, by the formal log expansion. The union has no leaf, so at size four it is one square, and at every fixed size there are $O_J(V)$ placements with bounded overlap.

For a term with $k\ge5$ distinct edges, both its absolute **mean** and its second moment are bounded by $C_J H_0^{2J}\rho^k$ up to a constant depending on $J$. For the mean, take the signed expectation on each singly occurring edge before the gauge integral, and on repeated edges use the second moment followed by the deterministic $U\le H_0$. For the second moment every edge occurs at least twice. Independence is conditional on the planted $y$. Disjoint terms have zero covariance, hence the sum has vanishing mean and variance since $V\rho^5$ times any polylogarithm tends to zero. This argument never asserts that the sum of absolute terms is small.

On a prescribed four-edge support the log is exactly the formal log of $1+t^4 W_p$ after setting all other variables to zero, with
$$
           W_p=\int\prod_{e\in p}u(D_e,z_e^a)\,da.
$$
Terms of power at least three sum to $o_P(1)$ by $\max U_e\le V^{-\alpha}$ with high probability and $E_y^*\sum_p |W_p|^2\le C V H_0^8\rho^4$. The fundamental part is $c_p(z)b_p$ by the one-dimensional invariant projection onto the unit character on the square, with the four independent convolution multipliers. In the first two powers every term with a higher occurrence costs at most $C H_0^{16}\sqrt{\sigma\rho}\rho^3$ in absolute mean and second moment. For a mixed repeated edge use Cauchy on $U_>$ and $U$, paying $H_0^2\sqrt{\sigma\rho}$. Single higher factors in the mean cost only $H_0\sigma$. Since $(\sigma/\rho)^{1/2}=(8/9)^{q/2}$ decays by a volume power, sum as for $k\ge5$. This proves (4).

## 5. Retaining every late input

Uniformly in the planted $y$, $|E_y^* b_p|\le4\rho^4$ by CH298 (3), $E_y^* b_p^2\le16\rho^4$ by the quaternion product, and disjoint faces are independent. Consequently $\log L_z=O_{P_y^*}(1+B)$ uniformly in $y,z$. For any $z,z'\in G$,
$$
 \sum_p |c_p(z)-c_p(z')|\le C V\eta,\qquad
                  \log L_z-\log L_{z'}=o_{P_y^*}(1)                     \tag{5}
$$
uniformly in $y,z,z'$. Indeed the mean and variance of the linear difference and the expected absolute quadratic difference are $O(B\eta)$ by bounded overlap and bounded coefficients. Integrate the planted estimate under $Y$ generated by the randomized $z$ to deduce $\sup_{z,z'\in G}\|L_z-L_{z'}\|_{\rm TV}=o(1)$ for the corresponding probability measures. Use $E_{L_z}(1-L_{z'}/L_z)_+$, a bounded expectation.

Let $\bar L=\int L_z\,dp_0(z)$ and $Q$ be the transition $z\to D\to z'$ using these likelihoods and the true posterior. By the uniform planted bound and Fubini, $\bar L\ge \frac12 e^{-cH/2}$ with probability $1-o(1)$ under every planted $y$: the expected $p_0$-mass violating the bound $L_z\ge e^{-cH/2}$ tends to zero, then apply Markov. Here $c$ is from (3). But $\int_{G^c}L_z\,dp_0(z)\le 2e^{-cH} H_0^{3V}$ pointwise, and $V\log H_0=o(H)$. Hence $\sup_z Q(z,G^c)=o(1)$. For $z,z'\in G$ the rows of $Q$ are within $o(1)$ in TV by posterior postprocessing of (5). Thus all rows of $Q^2$ are within $o(1)$ of $p_0$ by averaging and stationarity.

The kernel $Q$ is self-adjoint and positive on $L^2(p_0)$. Schur's bound applied to $Q^2-\Pi$ with $\Pi$ stationary averaging gives $o(1)$ in operator norm by the absolute row sums and symmetry. Thus on centered $g$ the prediction variance $\langle g,Qg\rangle$ is $o(1)\|g\|_2^2$. Combining with the residual bound of §3 proves (1).

## 6. Scope and decision

Take for example $q=\lceil\log(V/\beta^{1/4})/(4\log(8/5))\rceil$. Then $B\asymp\beta^{1/4}$ and (1) holds, though the reference likelihood squared norm grows without bound already by the single-square projections, as in CH298 §3 using BR298 (2). The gapped nonlocal sign comparison in BR298 §6 fails at this same order with $n\asymp V$, $u=e^{-1/m}$, $M/m\to A_*>0$, $\beta\asymp\log m$ and $s\ge2M$, since its display distinguishes the two different plaquette means. Its true loss tends to $1-e^{-2A_*}$. With $u=e^{-2\pi/s}$ and $M/s\to0$ the true loss instead tends to zero. The sign comparison is not a Wilson measure.

One stationary path and $6qV$ independent auxiliary Haar draws suffice to form this final display. Evaluating the posterior still involves the true endpoint law and up to $2^{3qV}$ joint bit assignments. The latent decomposition is an identity in the proof and supplies no independent replicas for free. Averaging in $X$ preserves the true loss $\|f\|_\pi^2-\|P^M f\|_\pi^2$ to relative $o(1)$ for every nonzero centered normalized $f=P^w h/\|P^w h\|$, with no bound on the wait. No absolute bound follows. The forward question is a uniform strictly positive lower on that posterior spread at a common physical aspect, or the signed ordinary heat estimate of OR263 (1) with fixed slack. Even the weaker GA30.5 requires its matching, density and reconstruction hypotheses and leaves zero energy open. No interacting total construction, uniqueness, physical gap or independent verification.
