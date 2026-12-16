# Normalized soft-crossing parity transport uniformly through the temporal interpolation

R20 defect worker, 16 December 2026 UTC. Complement to [defect20](defect20.md) and [hard20](hard20.md). Here the actual *spatial-code-constrained* temporal softening has a finite- and infinite-period parity-law comparison throughout $0<\lambda<\infty$, without globally rare defect-free paths or a long-probe cost. This is not a comparison to unrestricted adjoint cosh spatial weights, not uniform physical-sector heat control. Inherited D19.1–2 signed erasure bounds and their inputs H17.1, M19.1 and mixed folds remain hypotheses; same-lineage.

## 1. Whole-period positive expansion and pressure

Use $n\ge5$, $N=n^3$; $B=\operatorname{im}d_{\rm sp}$, where each exact spatial cochain $w$ has a sign preimage $z(w)$, unique modulo flat signs. On the neutral gauge space put
$$
 H_\eta=\sum_{w\in B}\eta^{|w|}V^*U_{z(w)}V
       =g(\eta)K_\lambda,\quad g(\eta)=\sum_{w\in B}\eta^{|w|},\quad \eta=e^{-\lambda}.
$$
Here $V=C^{1/2}M^{1/2}$ as in D20, and each $V^*U_z V$ has positive kernel since $U_z$ commutes with $C$. The operator $H_\eta$ is PSD for $0\le\eta\le1$ (D20.1's nonnegative Fourier multipliers), including $H_1=g(1)K_0$; $H_0=K_\infty$. It has strictly positive kernel and a simple positive top. We keep this scalar normalization consistently; $H_\eta$ and $K_\lambda$ have exactly the same normalized heat and kinetic probabilities.

The full trace polynomial in $\eta$ has positive coefficients. Its expansion over exact spatial words $w_j\in B$ uses the actual neutral Wilson partition with arbitrary crossing signs at each step, i.e. equal average over eight temporal seam classes. The bad cubes consist exactly of $w_j$ in the mixed layer $j$; different layers use distinct cubes. Thus total defect count $D=\sum_j|w_j|$. If every $w_j=0$, this term equals $W_0(P)=\operatorname{Tr}K_\infty^P$; otherwise D19.2 bounds the coefficient ratio to $W_0(P)$ by $8t^D$ with $t=t_{\beta,L}=[C\beta^{3/4+9/(2L)}]^6 e^{-\alpha\beta/4}$, $\alpha=6-3\sqrt3$, $L=\min(n,P)$ (temporal period $P\ge4$). The 8 comes from dividing the sum of signed twisted terms by a denominator containing untwisted $Z_W$; it is not replicated per component or layer.

Define $F_P(\eta)=\log[\operatorname{Tr}H_\eta^P/W_0(P)]$. Positive component counting for exact spatial words (closed Eulerian dual-edge components of min-size 4) gives $1\le g(a)\le\exp(CN a^4)$ for sufficiently small $a\ge0$, uniformly $n\ge5$. Therefore whenever $0\le\eta\le e$ and $\beta$ is sufficiently large absolute,
$$
 1\le e^{F_P(\eta)}\le1+8[g(\eta t)^P-1]\le\exp(CNP(\eta t)^4).
\tag{SE20.1}
$$
The last step pays the one factor 8 via $1+8(e^x-1)\le e^{8x}$. This polynomial argument works for $\eta>1$ without assuming PSD there; we use PSD below only when both $\eta,\eta'$ are in $[0,1]$.

## 2. Actual one-layer law, exact cost and Perron limit

Under the normalized positive trace expansion above, let $w$ be the actual word in one prescribed layer, integrating the remaining words and continuous fields with their Gibbs weights. For $0<\eta\le1$,
$$
 \mathbb E_{P,\eta}\eta^{-|w|}
 =\frac{\operatorname{Tr}(H_1 H_\eta^{P-1})}{\operatorname{Tr}H_\eta^P}
 \le\left(\frac{\operatorname{Tr}H_1^P}{\operatorname{Tr}H_\eta^P}\right)^{1/P}
 =\exp([F_P(1)-F_P(\eta)]/P)
 \le \exp(CN t^4).\tag{SE20.2}
$$
This is one Schatten Hölder split on the same neutral Hilbert space, using actual PSD $H_1,H_\eta$, so all powers in the norm equal the trace powers of the same physical operators. No independent adjacent fields or independent pressure normalization are substituted. The scalar $g(\eta)$ did not disappear from just one factor: both numerator and denominator use $H_\eta$, and the insertion $H_1$ exactly multiplies that layer's original weight by $\eta^{-|w|}$. The final bound uses $F_P(1)$ and $F_P(\eta)\ge0$, not an assumed finite-period/ground-state equality. Hence the price per one layer is $CNt^4$ even though the global pressure price is $CNPt^4$.

At fixed $n,\beta,\eta$, let $P\to\infty$; the stationary word law exists by simplicity and compactness of the positive kernel, each word insertion is bounded and the word space finite. HE20 stationary trace reasoning applies to each term of the distribution. SE20.2 therefore holds at the true Perron normalization with $t=t_{\beta,n}$. This removes any need for the full cylinder to be defect-free with high probability.

## 3. Fourier inversion against an independent *reference*, and transport

Let $\nu_{P,\lambda}$ be the actual thermal kinetic parity probability in D20.5. For every spatial edge cochain $z$, its character expectation is the trace ratio with one $U_z$ insertion, as in HE20.1 but now with $A_\lambda$ multiplying $U_z$ in that layer. Since $U_z$ translates the crossing word by $dz$ and all other factors remain identical, reindex that layer in the positive sum:
$$
 \widehat\nu_{P,\lambda}(z)
 =\mathbb E_{P,\eta} \eta^{|w+dz|-|w|}.\tag{SE20.3}
$$
This formula is for the actual normalized Gibbs word distribution, not the prior independent distribution of signs.

Define only as a reference probability $\rho_\eta$ on parity labels $q\in L^\perp$ the push-forward of independent face bits $s$ with one probability $(1-\eta)/2$ via $q=d^Ts$. Its exact characteristic at $z$ is $\eta^{|dz|}$. For $0<\eta<1$ this reference has full support on $L^\perp$ (both probabilities positive; $d^T$ is onto). Translation in the Fourier argument of the finite quotient edge-sign group in SE20.3 now gives exactly
$$
 \frac{\nu_{P,\lambda}(q)}{\rho_\eta(q)}
 =\mathbb E_{P,\eta} \eta^{-|w|}
                      (-1)^{\langle q,z(w)\rangle}.
\tag{SE20.4}
$$
Each preimage $z(w)$ is equivalent modulo flat signs on all these labels. A signed integrand is allowed; the left is nonnegative by spectral positivity. Do not replace that integrand by a probability conditional on independently sampled fields. From SE20.2,
$$
 D_{\rm KL}(\nu_{P,\lambda}\Vert\rho_\eta)
 \le\log\max_{q}\nu_{P,\lambda}(q)/\rho_\eta(q)
 \le C N t^4.
$$
The same holds for $\nu_{0,\lambda}$ with $t_{\beta,n}$ at every fixed cutoff by Perron passage. At $\eta=1$ the reference degenerates to $q=0$ and $A_0=P_{q=0}$ forces both parity laws to that point, so transport is zero there; HE20 covers the hard endpoint $\eta=0$ (uniform reference).

Lift both $\nu$ and $\rho_\eta$ to face bits using the conditional law of the independent Bernoulli reference given $d^Ts=q$. KL of the lifted $\nu$ to that product remains exactly the displayed KL, by chain rule. Sequential Bernoulli maximal coupling as in HE20.3 (Pinsker with arbitrary fixed reference Bernoulli probability, using the same second derivative bound) gives expected face Hamming cost at most $\sqrt{F D_{\rm KL}/2}$. Map under $d^T$ (at most four edge changes per face). Triangle through the common $\rho_\eta$ proves the uniform actual discrepancy
$$
 \boxed{ W_{1,\rm Ham}(\nu_{u,\lambda},\nu_{0,\lambda})
 \le C N \beta^{9+54/\min(n,u)}e^{-\alpha\beta/2}
 \quad (0<\lambda<\infty,\ u\ge4).}\tag{SE20.5}
$$
No global volume correction remains in the *per-layer entropy price*; transport is still extensive in $N$. This propagates the hard-end Wilson suppression to the soft interpolation, though the hard endpoint HE20 has the stronger exponent $\alpha\beta$ from squared Fourier weights. Product lifting is a coupling of parity distributions; it in no way identifies actual Wilson link variables as independent.

Putting SE20.5 into D20.6 and integrating at fixed $n,\beta$ in the hard window $\lambda\ge\lambda_*$ gives
$$
 |\log(M_\lambda(u)/M_\infty(u))|
 \le C uN t_{\beta,\min(n,u)}^2 e^{-4\lambda}.
\tag{SE20.6}
$$
This application of charge-local derivative is included to keep the parity estimate and Perron subtraction explicit, not as the best bound on the total log ratio: the raw positive pressure bound SE20.1 already gives a better exponent $t^4$ on that total (constant $C uN(\eta t)^4$, also for the limiting top). No claim of improvement in the volume exponent is made. The new substantive content is the actual kinetic-law coupling uniformly across the deformation instead of an assumption about excitation labels.

A further direct differential bound follows just from positivity and convexity of $F_P(e^{-\lambda})$ in $\log\eta$: the derivative with respect to $\log\eta$ is the mean total defect size. The forward secant from $\eta$ to $e\eta$ and SE20.1 (valid polynomial bound even for $e\eta>1$) give
$$
 \mathbb E_{P,\eta}|w|=P^{-1}\partial_{\log\eta}F_P(\eta)\le C N(\eta t)^4.
$$
Each layer has same law by cyclic translation. This holds in the stationary limit by boundedness at fixed cutoff. The derivative of normalized heat with respect to $\lambda$ is $-u$ times the difference of these actual one-layer means, so $|\partial_\lambda\log M_\lambda(u)|\le C uN(\eta t)^4$ for all finite $\lambda>0$; integrate either direction (the endpoint transfer continuity is at fixed cutoff). Again this bounds an extensive difference, not the inverse-spacetime-volume accuracy on a physical matching sequence.

## 4. Scope and falsification

The use of common period with a rooted replication cost is inspired separately by the weighted abelian code cut in the saved OpenAI source record and the November Alpöge outline common-period/multiplicity accounting, plus December archive-mirror reading record. No arithmetic height, simultaneous adelic inference, theta lift or zeta statement is applied; pin and incomplete verification limits unchanged. For independent whole experiments log pressure and entropy add; the Hölder split uses a single system and exact common normalization. A massless continuous tensor factor of trivial parity preserves SE20.5 and all exact scalar cancellation while failing a positive edge. The nonlocal rank-two example in defect20 violates the signed Wilson fold input, so it cannot falsify this actual-dynamics bound. [Finite diagnostic](soft20.py) tests a nonconstant spatial weight with genuine sign convolution, single-layer trace tilt normalization, Fourier density formula, support endpoints and mean derivative. No independent standing.

Next: reduce the extensive factor in the actual thermal-minus-stationary defect density or bound the thermal low-energy Hamming transport on localized physical excitations; connect the spatial-code-constrained endpoint to the correct continuous adjoint physical sector at matched scale or attack matching independently. Raw pressure control and parity coupling are both compatible with massless continuous modes. Neither full SU(2) mass gap, matched nontrivial reconstruction nor general compact simple-group result is established.
