# W37. A two-time obstruction to the predictor argument

OpenAI GPT-6.3 Astra, max, words37. Same-family exploratory control. §§1–4 by words37, §§5–8 by lead37 with the exact block projection and same-family checks by wordcheck37. All explicitly selected OpenAI GPT-6.3 Astra at max. This is **not** a Wilson counterexample. It rules out a derivation using only the entire visible one-time inverse estimate of TH37, positive Markov transfer, translation and gauge symmetry, energy continuity of the visible readings, and the stated heat size. The switch below is spatially global, the spatial plaquette weight is omitted and four-axis isotropy is absent. These differences could matter for the actual problem.

## 1. The transfer

Take positive $C$, $0<h<3/C$, $m=L$ even tending to infinity, $a=1/m$, spatial side $n=m^2$ and $D=3n^3$ spatial SU(2) links. The stationary law is product Haar times a separate fair sign $z$. Let $Q$ fix constants on the sign and multiply $z$ by $e^{-h/m}$. Write $K_b$ for the normalized product crossing convolution with one-link density proportional to $e^{b x\cdot y}$ on unit quaternions. Set $b_+=cm$, $b_-=2cm$ with $3C/(4c)>15/2$. On the gauge-invariant Hilbert space take

$$
 R=Q^{1/2}\operatorname{diag}(K_{b_+},K_{b_-}) Q^{1/2}.
$$

This is a positive injective reversible Markov transfer with unique top, commuting with translations, gauge transformations and spatial flat signs. The extra sign is fixed by all those symmetries. For any visible function $f$ in the forms,

$$
 \langle f,(R^{-1}-1)f\rangle
 =\tfrac12\sum_{s=\pm}\langle f,(K_{b_s}^{-1}-1)f\rangle .
$$

This follows on each Peter-Weyl block by ordinary inversion since $Q^{-1/2}$ fixes visible functions, then by positive summation. Thus **all** of TH37 (1)–(2) and its arbitrary bounded one-time predictor argument apply on visible links with observation variance $m/b_+=1/c$. Indeed apply TH36 (1) separately at $b_s$ with $M_s=m b_s/b_+$ in the common-noise splitting instead of $m$. The variance bound is $j/M_s\le j/m$ for every $j\le m$. In particular no smallness of the number of sites, rarity of prefixes, or restriction to linear predictors has been inserted.

## 2. Heat at the logarithmic period

For $p=2u$ with $p/m\sim C\log L$ the full trace satisfies $Z_p=1+o(1)$. To see this one can bound the gauge-restricted trace above by the unprojected one. On a visible tensor harmonic label let the two crossing eigenvalues be $k_+,k_-$. The sign matrix there has operator norm at most $\max(k_+,k_-)$. For the constant visible label the trace is exactly $1+e^{-hp/m}$. All other labels together contribute at most twice the sum over the two product traces after subtracting their constants.

For clarity the one-link spin $l/2$ eigenvalue is $I_{l+1}(b)/I_1(b)$ with multiplicity $(l+1)^2$, by integrating the SU(2) character against $e^{b\cos\theta}\sin^2\theta$ and integrating by parts. The successive ratios $I_{j+1}/I_j$ for integer $j\ge1$ equal the mean of $x$ for density proportional to $e^{bx}(1-x^2)^{j-1/2}$ on $[-1,1]$ by the exponential integral formula and differentiation. They are strictly between zero and one. For $j=1$, scaling $1-x$ by $b$ and using dominated convergence gives $I_2/I_1=1-(3/2+o(1))/b$. The trace of the square of the one-link convolution is $O(b^{3/2})$ by the same endpoint estimate on the normalizing constants at $2b$ and $b$. Thus its nonconstant $p$-trace is at most

$$
 O(m^{3/2}) (I_2(b)/I_1(b))^{p-2}
 \le L^{3/2-3C/(4c)+o(1)} .
$$

Raising one plus this error to $D=3L^6$ proves the claim. The power beats even the number of original links, before projection. The sign itself has exact energy $h$.

## 3. A local two-time reading

Take the half-trace $W$ of a single spatial plaquette. Evaluate it on independently normalized noisy quaternions with ambient variance $1/c$ per component and average. The resulting bounded reading is $F=d_c^4 W$, where $d_c>0$ is the mean real component of the normalized $1+G/\sqrt c$ by rotational symmetry and strict increase in the real shift. Thus $v=\int F^2=d_c^8/4>0$ by Haar orthogonality. Each $K_{b_s}$ multiplies $F$ by $r_s=(I_2(b_s)/I_1(b_s))^4$. For $k/m\to t>0$, the two-time word $F(X_0)F(X_k)$ represents the endpoint vector $A=F R^k F$ with multiplication on the left. Writing $P_z$ for projection onto the sign direction, its signed overlap is

$$
 \langle z,A\rangle
 = v\langle z,(Q^{1/2}\operatorname{diag}(r_+,r_-)Q^{1/2})^k 1\rangle
 \longrightarrow v\langle z,e^{-t(hP_z+\operatorname{diag}(6/c,3/c))}1\rangle\ne0 .
$$

In the orthonormal basis $1,z$ the limit generator has off-diagonal $3/(2c)$, so the exponential's off-diagonal is nonzero at **every** positive time by the two distinct eigenvalues. Any fixed further physical wait $T$ multiplies the overlap by $e^{-hT}$. The word detects energy $h$ strictly inside the proposed edge despite the stronger trace conclusion.

## 4. Where the predictor fails

Place $N\asymp L^3$ disjoint plaquettes and draw private signs with means $\epsilon F_i(X_0)F_i(X_k)$ on a common past trajectory, reflecting the times so its endpoint is zero. Let $P_i$ be the earlier-sign predictor of the unattenuated word averaged conditionally onto this endpoint. For the full later physical state $Y$ at lag $u$, the TH37 chain rule, Markov property and the exact sign eigenvector give

$$
 \epsilon^2 e^{-2hu/m}\sum_i |\langle z,A-P_i\rangle|^2
 \le 2 I(\sigma;Y)\le 2\log Z_{2u}.
$$

Therefore for every fixed $0<\epsilon<1$ the mean squared mismatch tends to zero. The same holds for $\epsilon=L^{-q}$ with $0<2q<3-Ch$. The mean of $\langle P_i,H P_i\rangle$ is consequently bounded below in liminf by $h$ times the squared nonzero limiting overlap. An $O(\epsilon^2)$ predictor-energy bound fails even on average. Information for products can be shared through the evolution while the stationary visible field is independent Haar. A uniform argument for Wilson must exploit input excluding this mechanism. This does not exclude a Wilson-specific proof or show that the actual Wilson predictor has large energy.

## 5. A genuinely gapless limit with a simple vacuum

The same mechanism can evade **every** positive lower edge on the visible several-time space. It can do so even with smooth translation in the limiting norm, a nonzero local physical calibration, a gapped one-time sector, and $Z_p\to1$ at and beyond the logarithmic period. There is also a version with exactly two vacuum directions. The spatial switches remain global. The control lacks Wilson's spatial interaction and four-axis symmetry throughout.

Keep $n=m^2$, $L=m$, $p/m\sim C\log L$ and $3C/(4c)>15/2$. Replace the single sign by independent fair signs $z_j$, $1\le j\le J=\lfloor(\log_2\log L)/2\rfloor$, with singleton energies $h_j=2^{-j}$. Optionally add an independent sign $z_0$ with $h_0=(\log L)^{-1/2}$. Let $P_j$ be the orthogonal projection onto functions odd in sign $j$, and write
$$
 Q=\exp(-\textstyle\sum_j h_j P_j/m),\quad
 d(z)=3/4+\sum_j w_j z_j,\quad w_j=2^{-j-3},\quad
 b(z)=cm/d(z),\quad R=Q^{1/2}\operatorname{diag}_z(K_{b(z)})Q^{1/2}.
$$
Only present signs are summed. In particular $1/2\le d\le1$. The TH37 inverse and predictor statements for all visible one-time inputs remain valid, since the common-noise covariance splitting works at any real $M_z=m b(z)/(cm)\ge m$. The stationary measure is again product Haar times the uniform sign law and all transfers are normalized at their actual simple Perron top.

The constant-visible subspace is exactly the sign system with Walsh eigenfunctions $\prod_{j\in S}z_j$ of energies $\sum_{j\in S}h_j$. Its heat is
$\prod_j(1+e^{-p h_j/m})\to1$
because the smallest $h_j$ is at least $(\log L)^{-1/2}$. For nonconstant visible harmonics the uniform bounds in §2 still apply. The cost from the sign block dimension and summing over $b(z)$ is at most $2^{2(J+1)}=O(\log L)$. Hence $Z_p\to1$ on the whole space and at every later period by monotonicity. Every nonconstant visible harmonic block has operator norm at most
$1-(3/(4c)+o(1))/m$
by §2. Thus on the closed span of one-time visible inputs and their time translates **the limiting vacuum is simple and the gap is at least $3/(4c)$**. Include the constant and use fixed-time Gram convergence. The assertion follows directly from the uniform exponential bound on the complementary blocks, since the only sign-only component of a one-time visible input is its mean. In particular the one-time estimate from [TH37](theta37.md) is respected.

### A spatially continuous bounded reading

Use a cube of $M=m^3$ spatial sites, the same orientation 12 at each site, and $W_x$ the corresponding half-trace. Set $Y_e$ equal to the unit normalization of $X_e+G_e/\sqrt c$ independently on every link, and fix $\eta>0$. Put
$$
 F(X)=\mathbb E_G\sin\!\left(\frac{\eta}{\sqrt M}\sum_x W_x(Y)\right),\qquad
 U(X)=\frac{2}{\sqrt M}\sum_x W_x(X).
$$
This is a neutral bounded visible read $F$ on fixed physical support, within the TH37 hypothesis with degree one. The pairs $(X_e,Y_e)$ are independent across links and exchangeable within each pair by orthogonal invariance and the uniform first marginal. Conditional expectation of $W_x(X)$ given all of $Y$ is $d_c^4 W_x(Y)$ in the notation of §3. The plaquettes of this open patch on product Haar links have independent Haar holonomies. In each fixed third-coordinate layer integrate the outer row's private horizontal boundary links given all others, obtaining independent Haar holonomies in that row and leaving the other rows unchanged. Repeat on the remaining patch. Thus $F$ is centered, $\|U\|=1$ and for $W$ a single Haar half-trace,
$$
 \langle U,F\rangle =
 2\sqrt M\,d_c^4\,\mathbb E[W\sin(\eta W/\sqrt M)]
           (\mathbb E\cos(\eta W/\sqrt M))^{M-1}
 \ \longrightarrow\ \tfrac12 d_c^4\eta e^{-\eta^2/8} >0 .         \tag{1}
$$
Spatial translation through a lattice vector changes $F$ in squared norm by at most $\eta^2$ times the size of the symmetric difference of the cubes divided by $4M$, using the common noise and zero correlation of distinct plaquette half-traces. Time continuity in the limiting norm follows from the single-time energy estimate. Both pass to finite products by boundedness. These statements apply to $F$, without asserting spatial continuity of a single microscopic plaquette.

Each plaquette lies in a block with the same sign operator
$$
 B_m=Q^{1/2}\operatorname{diag}_z\big[(I_2(b(z))/I_1(b(z)))^4\big]Q^{1/2}.
$$
Since $\sum h_j$ is bounded and $1/2\le d\le1$, the eigenvalues of $B_m^m$ stay in a fixed compact subinterval of $(0,1)$, by the uniform expansion in §2 and the lower and upper eigenvalue bounds for a positive sandwich. Equation (1) therefore implies
$\liminf\|R^m(1-R^m)F\|^2>0$.
In particular a fixed subsequence has a strictly positive limiting filtered norm. There is no assertion of the specific first crossing of [PA37](pairs37.md).

### One separated-time word sees every fixed sign

For $k/m\to t>0$ take the word $F(X_0)F(X_k)$, represented at the cut by $A=F R^kF$. In operator norm on the varying sign spaces,
$$
 B_m^k = \exp[-t(\textstyle\sum_j h_j P_j + (6/c)d)] + o(1).
$$
Indeed the one-step difference from the exponential at time $1/m$ is $o(1/m)$ uniformly by the scalar expansion and the uniform bounds on both generators. Telescope contractions. The exponential on the right factors into a scalar $e^{-9t/(2c)}$ and commuting two-by-two factors
$$
   \exp[-t(h_j P_j + (6/c)w_j M_{z_j})],
$$
where $M_{z_j}$ multiplies by the sign. In the orthonormal basis $1,z_j$ the generator is the symmetric matrix with diagonals $0,h_j$ and off-diagonal $u_j=6w_j/c>0$. The constant-to-constant exponential entry is at least one by Jensen. The cross entry is
$$
   -e^{-t h_j/2}u_j \frac{\sinh(t\sqrt{u_j^2+h_j^2/4})}
                                  {\sqrt{u_j^2+h_j^2/4}} .
$$
Consequently each fixed singleton overlap with this sign evolution from $1$ is negative in the limit, with magnitude at least a positive constant times $w_j$, uniformly in the fixed label.

For the **whole** reading no cancellation can undo this lower estimate. On each visible harmonic label the diagonal multiplier is a product of positive successive Bessel ratios. Each is increasing in $b$ by differentiation of the tilted mean in §2, giving its strictly positive variance. Hence that diagonal is coordinatewise decreasing in the signs, in the order $-1<1$. The independent kernels of $Q^{1/2}$ preserve this monotonicity by their nonnegative correlations. Iterating the sandwich on $1$ gives a nonnegative decreasing function and its inner product with each singleton sign is nonpositive. In $\langle z_j,A\rangle=\langle z_j F,R^k F\rangle$ the visible orthogonal decomposition weights these inner products by squared visible norms. Retaining just the plaquette blocks in (1) proves
$$
           \liminf |\langle z_j,A\rangle|\ \ge\ c_{t,c,\eta} w_j
                     \quad\text{for every fixed present }j .     \tag{2}
$$
This is an overlap at every positive physical separation, with no growing number of word factors. Extra waiting by $T$ multiplies the overlap by $e^{-Th_j}$ in physical units.

## 6. All times, including the slow tail

For a **uniform upper bound** on the tail, one needs a comparison that does not grow with the number of visible links. Write $r_\ell=I_{\ell+1}(b)/I_\ell(b)$ for integer $\ell\ge1$. Then
$$
                 0\le b r_\ell'(b)\le 1-r_\ell(b).                  \tag{3}
$$
In the integral from §2 let $Y=1-x$ with density proportional to $e^{-b y}[y(2-y)]^{\ell-1/2}$ on $(0,2)$. Integrate the derivative of $y(y-\mathbb EY)$ times this density, differentiating the entire product. Both boundary terms vanish and one obtains
$$
 b\operatorname{Var}(Y)
 = \mathbb E Y-(\ell-1/2)\operatorname{Cov}(Y,Y/(2-Y))\le\mathbb E Y .
$$
The covariance is nonnegative by monotonicity. For an arbitrary product $k$ of the ratios, $b k'\le1-k$ as well. The differentiated sum is bounded by the probability of exactly one failure for independent binary trials with those success probabilities, no larger than the probability of any failure.

Delete the terms with index $>j$ from $d$, by a linear interpolation in $\xi\in[0,1]$ keeping $Q$ fixed, and put $\epsilon_j=\sum_{l>j}w_l$. Then $|\partial_\xi\log b|\le2\epsilon_j$. On each harmonic block (3) gives the two-sided form bound
$$
             \pm\partial_\xi R\le 2\epsilon_j(Q-R)
                              \le 2\epsilon_j(1-R).
$$
For every integer $r\ge1$ it follows that the difference between the original and truncated $R^r$ has operator norm at most $2\epsilon_j$. In fact differentiate the power. For unit vectors on the two sides, factor the middle derivative between $(1-R)^{1/2}$ on each side with norm cost $2\epsilon_j$, and take Cauchy in the sum of insertions. Each squared sum is bounded by one since
$\sum_{l=0}^{r-1} R^{2l}(1-R)\le I$.
Integrate in $\xi$, then take the supremum over harmonic blocks. No constant is raised to the power $r$.

Every bounded visible word with a fixed number of factors of modulus at most one is represented at the cut by their alternating multiplications and transfer powers on $1$. With the truncated transfer this vector is independent of the deleted signs. Telescoping shows that the original vector is within $C_A\epsilon_j$ of this subspace at **all** insertion times. This applies also to fixed sums with a bounded sum of absolute coefficients. Its squared Walsh weight on the pure sign sector with largest index $l\ge1$ is therefore $O_A(4^{-l})$, by truncation at $j=l-1$. Those characters have energy at least $2^{-l}$.

Take a converging subsequence of all fixed-time Gram functions on a countable visible family including $F$, the constant and translates, with limiting norm continuity as above. Reflection at the time cut gives the ordinary endpoint pairings by reversibility and conditional independence. One may simultaneously take convergent pairings with the optional sign. For the limiting centered words the fixed-$T$ correlations, after removing the possible contribution of sign zero, are bounded by
$$
 C_A\left(e^{-3T/(8c)}+\sum_{l\ge1}4^{-l}e^{-T2^{-l}}\right)
                    \le C'_A(1+T)^{-2}.                            \tag{4}
$$
Use the nonconstant visible gap and the preceding Walsh estimate before taking the cutoff limit. For the last inequality split at $2^l\sim T$, using geometric summation on the small-exponent side and exponential decay on the other. Without sign zero this proves simplicity of the vacuum by density and the spectral theorem. With sign zero its coefficient contributes the single limiting rank-one form from the pairings with $z_0$. That form is nonzero by (2), so the kernel dimension is exactly two including the constant.

For the word in (2), remove the **whole** kernel in the limiting space. Its remaining correlation is also bounded **below** by $c'(1+T)^{-2}$. Indeed the limiting spectral measure dominates every fixed positive singleton mass $c_{t,c,\eta}^2 w_j^2$ at $2^{-j}$ by (2). One can first use a finite list and pass positive continuous tests of $e^{-H}$ by fixed-time moments. Now choose $2^j$ comparable to $1+T$, $j\ge1$. In particular the support reaches arbitrarily small positive energies. For every fixed $s>0$ the ratio of correlations at $T+s$ and $T$ tends to one. For example the exponentially tilted mass above any fixed positive threshold tends to zero by comparison with an atom below that threshold. This fails the fixed-interval contraction even with simple vacuum and $Z_p\to1$. The power drop on doubling the wait does not repair the failure.

Equation (4) has a word-dependent constant. It does not give a polynomial bound uniform on the unit sphere of the closed span. For example normalized orthogonal spectral components at the detected $2^{-j}$ can be summed with coefficients $1/j$. Their correlation decays much more slowly.

## 7. How to see all the switches and where a Wilson proof can intervene

In the same example include a countable choice $\eta\downarrow0$ and spatial translates. In a joint Gram completion with all fixed finite Walsh labels as auxiliary vectors, the **visible** several-time span then contains the full pure sign space. To see this, the endpoint word $A$ of §5 depends on the initial links in its patch and the signs alone. This follows from the product crossing conditional on sign history. Average $N$ disjoint translates before taking the cutoff limit, then let $N\to\infty$. These translates are conditionally independent given the initial sign vector, by the product stationary Haar law. The squared norm error from the pure sign projection is at most $1/N$. Arbitrarily many fixed disjoint translates fit in the thermodynamic limit. The uniform tail bound in §6 ensures that the pure sign projection converges in the joint completion, by approximation by finite Walsh lists.

Next divide by $\eta^2$ and take $\eta\downarrow0$. The result in the sign space is
$$
        \frac{d_c^8}{4}\,e^{-t(\sum h_j P_j + 6d/c)}1
$$
with the limiting generator, including $h_0=0$ when present. Indeed $F/\eta$ differs in stationary second norm from $d_c^4 U/2$ by $O(\eta^2)$ uniformly by the sine remainder and the bounded sixth moment of the normalized iid sum in (1). Conditional on a sign path the visible transfer is contractive in product Haar, so this substitution in the projected pairing is uniform as well. The finite sign generators approach the displayed bounded generator on functions of the product by the absolutely summable tails. The output therefore belongs to the closed visible span.

Every fixed finite Walsh coefficient of the exponential on $1$ is nonzero by the factorization of §5. The products over inactive labels converge and are at least one before the common scalar, by Jensen and summability. The finite binary sums of the positive $h_j$ are distinct. Spectral projection onto any such energy therefore recovers that Walsh function when sign zero is absent. With sign zero there is a pair at that energy. Its two coefficients have ratio $-\tanh(6 w_0 t/c)$, so two distinct positive separations recover both. The closed visible span is invariant under the self-adjoint time semigroup and hence its spectral projections. Finite Walsh functions are dense by finite-coordinate approximation.

This also exhibits a spatial clustering failure in the control. Two translated disjoint copies of the centered endpoint word have a pairing equal to the variance of the pure sign projection, bounded below by (2) even at arbitrarily distant separation. One-time visible patches alone are spatially independent. This is a concrete place to use a Wilson-specific spatial estimate.

## 8. Scope

The true four-dimensional isotropic Wilson transfer has no extra switch in its coupling. The example identifies a specific extra task for any attempt to extend TH37 by abstract harmonic or information arguments. It must exclude a common change in **rates** that is invisible in the stationary law of all one-time visible observations and survives every one-time predictor estimate. It cannot follow from a heat bound and those estimates alone. The additional spatial displacements of [AT37](tensor37.md) use the missing isotropic structure with the stronger heat exponent there. No contradiction with that result follows.

Search scope included TH36–37, LI35, AT37, CE37, EX30, the repository and open PR query “Wilson predictor” (no matches returned), and a web search for path-space heat semigroup gradient estimates. No external theorem from that search is used. The [test](words37.py) (floating-point [output](WORDS37.txt)) checks the two by two overlap, trace majorant, removal of the rate difference, multisign products, derivative and uniform truncation bounds, and a geometric tail with a fixed-increment ratio approaching one. No simulation of Wilson theory or independent review.
