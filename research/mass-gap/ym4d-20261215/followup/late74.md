# LT74. Slow vectors and the two observed likelihoods at late times

19 December 2026 UTC. Input 712219dd. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent checks open. See [DE64 (6)](detect64.md) for the corresponding raw force calculation, [TT60 §1](tensor60.md) on a different discretization and [Henry W. Lin and Max Tegmark, §II](https://arxiv.org/pdf/1606.06737#page=3) for Markov information decay.

Use [SP74](split74.md) with exactly its time positions, circle, arbitrary allowed link quantizer and independent holes. Work at fixed even $s\ge8$ and $\beta>0$ unless a range is specified. First we quantify how much of **every** slow vector survives in a single strip ending at its row. Then we compute the actual conditional likelihood and the leading coefficients on the circle. We distinguish full records and separate processing throughout.

## 1. Screening in second norm without a bound on the vector

Let $P$ denote the stationary row operator with invariant probability $\pi=\psi^2 dx$ for the unit positive Perron function of the symmetric Wilson transfer $T$. Thus its density relative to $\pi$ is $T(x,y)/(\|T\|\psi(x)\psi(y))$. It is a self-adjoint positive compact contraction. Indeed before gauge averaging the transfer is a product of link kernels $\exp(\beta x\cdot y)$ between the spatial half weights. Positivity follows from the exponential series of tensor powers. Gauge projection commutes by invariance. Integration gives a continuous strictly positive kernel on a compact space. The top eigenvector can be taken positive by replacing a maximizing vector by its absolute value, is then continuous and bounded below by the integral equation, and a sign-changing maximizer is impossible by strict positivity. This also proves simplicity. A stationary segment uses the original conditional temporal links at each step.

Use the **stationary path** to define a record $D^-$ of $[-2h,0]$ with its QS73 observations. For every centered unit vector $f\in L^2(\pi)$ in the spectral band $[\rho,1]$ of $P$,
$$
   \boxed{\quad
    \|E(f(X_0)\mid D^-)\|_2\ge
                      \rho^h-C\sqrt N\,2^{-h/2} .\quad}             \tag{1}
$$
The same bound holds for $D^+$ on $[0,2h]$ and for longer records containing these. The constant is absolute. The loss has no dependence on the maximum of $f$, the frequency of an event it tests or the number of vectors in the band.

Here is the step from variation to second norm. At a fixed mask $b$, [QS73 §2](slabs73.md) bounds the variation of the conditional law of the **whole** middle row $X_{-h}$ as the two exact end rows vary consistently with the reports by a number $a_b\le1$ satisfying
$$
                         E_b a_b\le C N2^{-h}.                     \tag{2}
$$
Indeed, for each link the sum over shortest paths there bounds the variation uniformly over both assignments, all cell values and any common prefix of the middle row. Couple sequentially until the first disagreement, sum these bounds over the $N$ links and cap at one. The disjoint odd plaquettes on each path give (2). Only the conditional bridge is used. The two Perron factors at the ends of the stationary segment cancel given the end rows.

Condition on the reports including $b$. Let $K$ take a function of the middle row to its conditional expectation given the pair of ends. Then the conditional correlation of any functions of the ends and middle is at most $\sqrt{a_b}$. To see this, $K^*K$ selects ends then a fresh middle row. Any two of its transition probabilities have variation at most $a_b$, as mixtures of the conditional middle laws. It contracts essential oscillation by that factor. For bounded centered $v$, $\|(K^*K)^jv\|_2\le a_b^j\operatorname{osc}(v)$. The spectral theorem and density give norm at most $a_b$ on the centered space. This proves the claimed correlation bound, including zero conditional variances by the covariance version.

Apply it to $f$ at times zero and $-h$. At fixed $b$, average the two conditional standard deviations in product by Cauchy–Schwarz. Each second moment before seeing the cells equals one because the mask is independent of the unobserved path. Thus the expected absolute conditional covariance is at most $E_b\sqrt{a_b}$. The unconditional covariance is $\langle f,P^h f\rangle\ge\rho^h$. The covariance of the predictions is at most the left side of (1), proving (1). This proof also works for a test on the other end and does not need a time-reversible partition.

If $\rho>2^{-1/2}$ the lower is positive for all large enough $h$ at fixed $N$. In fact to obtain $(1-\eta)\rho^h$ it suffices that
$$
       h\ge\frac{\log(C^2N/\eta^2)}{\log2+2\log\rho},
                \qquad 0<\eta<1 .                                 \tag{3}
$$
In particular if $N\to\infty$ and $(-\log\rho)\log N\to0$, taking $h=\lceil4\log N\rceil$ gives prediction error tending to zero in squared norm over the entire unit band. This is an estimate on the stationary experiment. It is not a bound uniform in the side for convergence of the circle to that experiment.

## 2. The circle with both arcs retained

Write $r$ for the largest eigenvalue of $P$ below one and assume for now $r>0$. Let $e$ be the column of a real orthonormal basis for this eigenspace of dimension $g$. On a stationary segment of length $2w$ let $F$ be the conditional mean of $e$ at its **right** end given the readings, and $H$ the analogous conditional mean at the **left** end. Put
$$
       A_d=E FF^t,\qquad D_d=E HH^t,\qquad 0\preceq A_d,D_d\preceq I.
$$
Use $F$ for $U$ and $H$ for $V$. They need not have the same distribution. Write $i=m-a$, $j=b-m$ with $a=t+w$, $b=d-w$. Uniformly over allowed channels at fixed $s,\beta$, the actual circle satisfies
$$
 \begin{aligned}
 C_d &=\tfrac12 r^{2(i+j)}\{\operatorname{tr}(A_d D_d)+o(1)\},\\
 L_d &=\tfrac12 r^{2i}\{\operatorname{tr} A_d+o(1)\},\\
 R_d &=\tfrac12 r^{2j}\{\operatorname{tr} D_d+o(1)\},\\
 I(U;V\mid M,O)&=O(r^{2(3d+t-4w)})=O(r^{\,6d+O(1)}).
 \end{aligned}                                                     \tag{4}
$$
For the last line the two gaps next to $O$ have lengths $k=2d-2w$ and $l=d+t-2w$. Their sum is $3d+t-4w$.

For the proof, with densities against $\pi$,
$$
         P^q(x,y)=1+r^q e(x)^t e(y)+O(r_*^{q-2}),\qquad q\ge3,
$$
for any $0<r_*<r$ above the remaining spectrum. Put one bounded kernel on each end of the operator remainder as in DE64. In particular all the basis functions are bounded at this side. For a cyclic list of raw strips, use independent stationary segments with the appropriate lengths as the reference law. For a point use just $\pi$. The Radon–Nikodym derivative is the product of the intervening $P^q$ divided by $\operatorname{Tr} P^{4d}=1+O(r^{4d-2})$. This follows by cancellation of the Perron factors. For records take conditional expectation in this product law. This preserves uniform remainder bounds even on rare words.

For $(U,V,O)$ the gaps are $i+j,k,l$ with $k,l$ much larger than $i+j$. Hence relative to the independent reference the density equals
$$
           1+r^{i+j}F(U)^t H(V)+o(r^{i+j})
$$
uniformly. The displayed perturbation integrates to zero in either record. The marginal on $(U,O)$, that on $(V,O)$ and that on $O$ thus differ from their references by $o(r^{i+j})$ in relative density. This gives the same expansion for the conditional likelihood ratio of the pair against its conditional product. For $(U,M,O)$ and $(M,V,O)$ the short powers are $i,j$ with respectively $F(U)^t e(M)$ and $e(M)^t H(V)$. All other gaps again exceed the short one by a diverging amount. Taylor expand $z\log z-z+1$ at one and use the reference second moments. This proves the first three lines of (4).

For the final line hold $M$ and the readings of $O$ fixed. With $x,y$ the outside ends of the raw $U,V$ strips adjacent to the long arc, the only factor joining the two raw strips is
$$
          E[P^k(y,Z_1)P^l(Z_2,x)\mid O],
$$
where $Z_1,Z_2$ are the two ends of the stationary segment for $O$. Its difference from the product of the two separate expectations is a covariance of size $O(r^{k+l})$, uniformly, by subtracting one in each factor. Each expectation is bounded below by $1/2$ for large $d$. With the two short factors to $M$ retained in the separate laws, the resulting normalized joint density relative to a product is $1+O(r^{k+l})$. Divergence is $O(r^{2(k+l)})$. The product of the true conditional marginals minimizes divergence among products, and processing the strips cannot increase information. This completes (4).

## 3. Multiplicity and a sharp obstruction under separate processing

The condition $r>2^{-1/2}$ used below holds for all sufficiently large $\beta$ and sufficiently large $s$ at that coupling on the earlier [RE71 (2)](rate71.md) estimate. Indeed at fixed $s,\beta$, $G_n-G_{n+2}\le G_n\le r^{n-2}(\operatorname{Tr}P^2-1)$, where $G_n=\log\operatorname{Tr}P^n$. The lower of RE71 for even $n\to\infty$ first excludes a rank-one transfer and then gives $-\log r\le\epsilon/\ell$ in its range. No multiplicity estimate is needed for this deduction.

By (1)–(3), for $r>2^{-1/2}$ there is $b_{s,\beta}>0$ with $A_d,D_d\succeq b_{s,\beta}I$ for all sufficiently large $d$, uniformly over the allowed channels. Use a fixed $h$ in (3) inside the observed window at the appropriate end. Thus
$$
 \frac{N C_d}{L_d R_d}
       =2N\left(\frac{\operatorname{tr}(A_dD_d)}
                         {\operatorname{tr} A_d\operatorname{tr} D_d}
                         +o(1)\right).                              \tag{5}
$$
This holds even with erasures. For one fixed channel the matrices converge by nested projection on each one-sided history. For a partition carried into itself by quaternion inversion up to relabeling, $A_d=D_d$ by reflection of the stationary path. Such a partition can be obtained by intersecting a partition with its inverse. Temporal links must be inverted on reflection. In that case the leading ratio is between $2N/g$ and $2N$, by the second and first moments of the eigenvalues of $A_d$. The raw endpoints give exactly $2N/g$ to leading order since both matrices are identity. In particular an eventual bound (1) of SP74 with coefficient $K_\beta$ independent of side and error $o(C_d/N)$ would require $g\ge 2N/K_\beta$ at **each** sufficiently large side for reflection-compatible readings. We do not prove a subextensive multiplicity here.

There is an unconditional failure of the version **stable under separate processing**. Process the two actual records to separate binary outputs $U',V'$. Keep $M,O$ untouched. For any unit vector $z$ of the eigenspace choose the conditional means of the two signs to be
$$
       \alpha z^t A_d^{-1}F(U),\qquad \alpha z^t D_d^{-1}H(V).
$$
Use independent coins. Take $\alpha>0$ small enough at this fixed side and coupling that both magnitudes are at most one for all large $d$. This is possible by the lower matrix bounds and bounded $e$. Each sign is fair under its own stationary reference. The two end predictions given the respective signs are exactly $\alpha z U'$ and $\alpha z V'$ there. Indeed their means vanish and their correlations with their respective signs are $\alpha z$. Apply the proof of (4) with these local channels appended. With primes indicating substitution of the processed records,
$$
 \boxed{\displaystyle
           \lim_{d\to\infty}\frac{N C'_d}{L'_dR'_d}=2N .}            \tag{6}
$$
The long-arc error in (4) is negligible, as is $E_w$ of SP74 since $2(i+j)=d/2+O(1)$ and $-\log r$ is sufficiently small by RE71 (take $r>2^{-1/4}$). Given any large fixed coupling in this range and any proposed finite $K_\beta$, take $s$ arbitrarily large with $2N>K_\beta$, then $d$ as late as desired at this side. This contradicts the processed version of SP74 (1) even with an additive $O_\beta(E_w/N)$ error. It also gives jointly diverging sequences by diagonal choice. A test selecting the same direction in two ordinary observations pays an inverse volume only once. It uses no restriction on the other transfer modes.

For a control outside Wilson, take $N$ independent coordinates, only $k$ of which have a persistent signal. Use the uniform sign transition $(1+rxy)/2$ on each of those and redraw every other sign independently, on a circle. The full raw formula gives $g=k$ by the product eigenbasis. Entropies add, so going from one transmitting site to $N$ changes the coefficient from $2N$ to $2$. This explains why (6) alone cannot be transferred back to the full readings.

The positive predictions in (1) concern actual slow vectors. They supply no lower bound on their energies. The little-oh terms in (4)–(6) are at fixed spatial side and can depend on the separation of adjacent spectral levels. An unconditional determination of (5) on diverging sides and an exponential upper at physical scale remain open.
