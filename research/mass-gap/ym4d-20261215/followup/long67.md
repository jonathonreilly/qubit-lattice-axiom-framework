# LT67. The local Ward gain in a bound with no fixed error floor

19 December 2026 UTC. Input c65c0f710. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent check open.

Use [WA67](ward67.md)'s hypotheses and its actual full predictor. Write $\delta=I(A;Y\mid X,Z)/N$ and $\rho=R^{-2}+R\log^{3/2}(2R)/\sqrt\beta$. Then
$$
 \boxed{\displaystyle
           j(0)/\beta\le C\{\rho\sqrt{\delta}+R^3\delta\}.}           \tag{1}
$$
Thus, up to absolute factors for sufficiently large $\beta,d,s$, put
$$
 m=\min(d,s,\beta^{1/6}/\sqrt{\log(2\beta)}).
$$
The two upper estimates together give
$$
       j(0)/\beta\le C\min\{m^{-4},\ \delta^{7/10}+m^{-2}\sqrt\delta\}.
                                                                        \tag{2}
$$
Take a dyadic $R$ comparable up to a sufficiently small fixed factor to $\min(m,\delta^{-1/10})$ in (1), with the bounded-size case covered by FL64 (6), and use WA67 (1) separately. For $\delta=0$ use (1) directly. One may insert the heat **decrease** upper on $\delta$ of [PA66 (3)](pair66.md). In particular for fixed large coupling, $s$ sufficiently large and then $B$ sufficiently large, the square-root upper has a coefficient of order at most $\beta^{-1/3}\log(2\beta)$ instead of an absolute constant. The second bound of (2) becomes a pure $O(\delta^{7/10})$ when $\delta\ge m^{-10}$. This does not change the worst exponent at arbitrarily large time for fixed coupling.

## Proof

The mark $v$ from WA67 (2) uses the forward arc, including all the interior links needed for the variations. It also obeys the **deterministic** bound
$$
                   \|\partial_X v\|_{\rm op}\le C R^3 .             \tag{3}
$$
Indeed each output has derivative row norm at most $C R^{3/2}$. In the exact formulas of WA67 §§2–4 each scaled face or force costs at most $C\sqrt\beta$ pointwise. Its scaled derivative through a bounded number of paths of length $O(R)$ and bounded multiplicity costs $C\sqrt R$ in Euclidean norm by the product rule, and the direct face derivatives cost $C$. This also bounds derivatives of the rotated action derivative and of its divided divergence correction. The $h,l$ coefficients sum absolutely to $O(R)$ and the shell coefficients to $O(1)$. Only starting links in a spatial box of radius $C R$ are used for any one output. Squaring the row Cauchy inequality and summing, any input occurs in at most $C R^3$ boxes. This proves (3), also after grid averaging.

Keep the entire forward arc on the two laws of [FL64 §2](flow64.md). Under $Q$ draw the backward first step $C$ with its true law given $X,Z$. Under $P$ use an independent draw of the forward first step given $X,Y,Z$ in its place. The divergence is $N\delta$. Under $Q$ the starting density given the other retained variables is proportional to $\exp(\ell_A+\ell_C)$. Under both laws the joint distribution of the forward arc with $X,Z$ is the same. In particular the true mean squared costs in WA67 (2) apply under $P$.

At fixed other variables translate the starting links by left multiplication with $\exp(t v_e/\sqrt\beta)$, evaluating all components on the original $X$. For $0<t\le c R^{-3}$ this is a diffeomorphism. In left rotation frames the differential has diagonal orthogonal part given by the adjoint rotations. On factoring it out the remainder has the form $I+t M\partial_X v$, where each block of $M$ is an average of adjoint rotations along the exponential, hence has norm at most one and differs from identity by at most $C t|v_e|/\sqrt\beta$. Thus the map is locally invertible by (3). Compactness and the homotopy to the identity give global degree one and positive orientation. For the Haar Jacobian $J$,
$$
  \log J\ge t\operatorname{tr}\partial_X v
                  -C t^2(\|\partial_X v\|_{\rm HS}^2+|v|^2).
$$
Indeed the linear trace error uses just the diagonal blocks and Cauchy. In the log series every term of degree $j\ge2$ costs at most the squared Hilbert–Schmidt norm of the perturbation times its operator norm to power $j-2$, which is summable.

The change in $\ell_A+\ell_C$ has linear term $t v\cdot(u_A+u_C)/\sqrt\beta$ and absolute remainder at most $9 t^2|v|^2$ by the fixed-speed Hessian bound in VA67. The sum of this change and $\log J$ has exponential mean one under $Q$ by substitution. The entire first variation has zero $Q$ mean, and only the term containing $u_C$ changes mean under $P$. Its coefficient changes by
$$
   E[v\cdot p/\sqrt\beta]=E|p|^2/\beta=N j(0)/(2\beta)
$$
by WA67 (2). Entropy duality under $P$ now yields
$$
            \delta\ge t j(0)/(2\beta)-C t^2\rho^2 .
$$
Take $t$ the smaller of $cR^{-3}$ and $\sqrt\delta/\rho$, or let it decrease to zero if $\delta=0$. This proves (1).

**Unresolved extension.** Taking a step independent of the derivative bound (3) in this proof is unjustified. Making $R$ grow at fixed coupling also loses control of the nonlinear terms in WA67. Neither change would by itself prove an exponential upper on the heat decrease.
