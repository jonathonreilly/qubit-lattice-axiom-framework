# PO125. Conditional information after rare restrictions on many boxes

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match125. Working consequence of [AC125 (1)–(5)](match125.md) with the same inputs. No independent verification or empirical assumption.

## 1. A coupling with the input fixed

Use the ordinary four-dimensional isotropic Wilson SU(2) law, regions $Q_n,Q_R,Q_{2R}$, constants, $X,A,Y$ and crossing $\mathcal E$ of AC125. Put $\eta=e^{-c\beta R}<1/2$ increasing the fixed thresholds if necessary. Let $P$ denote the law optionally tilted by **any** nonnegative weight on the closed exterior of $Q_{2R}$ with finite positive integral, normalized to probability. In particular all exterior data may be conditioned on there, almost surely. Then for $1\le p<\infty$,
$$
 \|E_P(F(X)\mid A,Y)-E_P(F(X)\mid A)\|_p
                           \le 2\eta^{1/p}\|F(X)\|_p.               \tag{1}
$$
In addition let $\nu$ tilt $P$ by any nonnegative weight on $X$ of finite positive integral, again normalizing. For $h(a)=-a\log a-(1-a)\log(1-a)$ and $b$ the number of links on $\partial Q_n$,
$$
                I_\nu(X;Y\mid A)\le h(\eta)+b\eta\log 2.           \tag{2}
$$
All information is in nats. The tilt may select an arbitrarily rare event. The $L^p$ norms in (1) use $P$ before the input tilt.

**Proof.** AC125's crossing estimate holds for the conditional copies from $P$. In its (5) the one-field comparison uses the face moment of the **original** reference law. Each fixed-size cube to which the pin comparison is applied lies strictly within $Q_{2R}$ and away from $X$. Its conditional specification and the product over separated cubes are unchanged. The exchanges fix the exterior weight and all normalizers. The same proof applies with exterior links prescribed by disintegration.

Under the two-copy law given $A$,
$$
 E_P(F(X)\mid A,Y)-E_P(F(X)\mid A)
 =E[1_{\mathcal E}(F(X(U))-F(X(V)))\mid A,Y(U)] .
$$
Indeed the difference has this representation before inserting the indicator by conditional independence. Off $\mathcal E$ the exact exchange preserves $A,Y(U)$ and swaps the two $X$ records. Jensen, the triangle inequality and AC125's first bound applied to $|F|^p$ on each marginal prove (1).

Now tilt this two-copy law by the input weight on $X(U)$ only. Keep $X=X(U),Y=Y(U)$ and set $Y'=Y(U)$ off $\mathcal E$, $Y'=Y(V)$ on $\mathcal E$. Then
$$
 \mathcal L(X,A,Y')=\nu_{XA}P_{Y\mid A},\qquad
 \Pr(Y\ne Y'\mid X)\le\eta.                                        \tag{3}
$$
Indeed off the crossing compose the exact exchange with interchanging the two whole replicas. This preserves the restricted law and the tilted $X$, while swapping the exterior records. Thus in the law of the displayed triple one can use $Y(V)$ throughout. The crossing probability bound is unchanged given $X(U)$.

Choose a Borel section for the links of $\partial Q_n$ over the adjoints and let $B$ be their $b$ lift signs. Under $\nu$, $X$ and $Y$ are conditionally independent given $A,B$. Those signs complete the inner tangential boundary, which separates the open interior by the Gibbs rule. The weight on $X$ multiplies only the interior law at fixed boundary. Hence $I_\nu(X;Y\mid A)=I_\nu(B;Y\mid A)$. Under (3), $Y'$ is independent of $B$ given $A$, since $B$ is a function of $X,A$. Reveal also $Y'$ and the indicator of $Y\ne Y'$. The indicator costs at most $h(\eta)$ and the remaining information about $B$ is zero on agreement and at most $b\log2$ on disagreement. This proves (2). One cannot replace the lift entropy by the entropy of continuous link data.

## 2. A finite invariant alphabet

Restrict the input now to $X^-$ in $Q_{n-1}$ and the tilt to this input. Let $A_a$ encode $A$ by the invariant orbit cells of [CF124 §2](match124.md) of maximum quotient chord diameter $a$ up to vertex gauges. All lifts are allowed. For $N$ collar links and $\beta N a\le c_0$,
$$
 I_\nu(X^-;A,Y\mid A_a)
     \le h(\eta)+b\eta\log2+C(\beta N a)^2 .                       \tag{4}
$$
The alphabet uses at most $3N\log_2(C/a)$ bits. With the exact $A$ take the last error to be zero.

For any two records in one cell, gauge into matching representatives using vertex changes extended by identity at vertices of $Q_{n-1}$ and far outside. Identify the two lifts by the nearer chord at every collar link. Given the adjoints the remaining integration uses common Haar and counting references with the far exterior law and its fixed pin normalizer. Only faces incident to the changed links alter the exponent, by at most $C\beta N a$ in total. Both weights are unchanged in these variables. The conditional laws of $X^-$ thus compare in both directions within $e^{C\beta Na}$ including normalization, also for unbounded weights by nonnegative integration. The same comparison holds to their cell mixture. The relative entropy to that mixture is at most its chi-square divergence by $\log x\le x-1$, hence at most $(e^{C\beta N a}-1)^2$. Average and add (2) by the information chain rule. This proof uses the strict interior so that the changing adjoints never determine a continuous part of the input.

## 3. A joint statement

Take any finite collection of such boxes with $Q_{2R_i}$ disjoint and separated by at least two steps. The radii and meshes may differ. Take an arbitrary exterior weight outside all enlarged boxes and a product of arbitrary nonnegative weights on the individual $X_i^-$, with finite positive joint integral. Use $\nu$ for the resulting normalized law. Write $Z_i=A_{i,a_i}$, $Z=(Z_i)_i$, $W=((A_i)_i,Y_*)$, with $Y_*$ any record outside all $Q_{R_i}$. For $\mathbf X=(X_i^-)_i$ one has
$$
 \boxed{\quad
 D\left(\nu_{\mathbf X,W}\,\middle\|\,\nu_W\prod_i\nu_{X_i^-\mid Z_i}\right)
 \le\sum_i\left[h(\eta_i)+b_i\eta_i\log2+
                           C(\beta N_i a_i)^2\right].\quad}        \tag{5}
$$
The exact-adjoint option holds box by box. All kernels on the right of the divergence are the actual one-box conditional marginals under $\nu$.

Indeed for box $i$ absorb all other weights into the exterior tilt. The two weight integrals are separately finite and positive. The finite Wilson specification inside $Q_{2R_i}$ has density bounded above and below by positive constants relative to product Haar, uniformly over pins at this fixed cutoff. Thus the conditional integral of the local weight given the full exterior is comparable to its Haar integral. The joint integral condition gives the assertion. The chain rule for relative entropy writes the left side of (5) as
$$
                  \sum_i I_\nu(X_i^-; W,(X_j^-)_{j<i}\mid Z_i)
$$
because $Z_i$ is a function of $W$. Each term is bounded by (4) since the other adjoint records and preceding inputs are exterior to $Q_{R_i}$. This proves (5) without independence of different Wilson boxes. In particular it bounds $I_\nu(\mathbf X;W\mid Z)$, by splitting the divergence through $\nu_W\nu_{\mathbf X\mid Z}$. It also charges dependence between the inputs remaining after conditioning on $Z$.

At inverse spacing $m$, polynomial $\beta\ge\beta_0$, radii $n_i\asymp m$ with common constants and polynomially many boxes, a sufficiently fine fixed inverse-power mesh makes (5) $O(m^{-P_0})$ for any prescribed $P_0>0$. This controls the information **additional to** the adjoint records. Visible separating rows with gapped, gapless or static visible components all pass. A hidden static Bernoulli bit, however rare, can be reweighted to be fair and then costs $\log 2$. A general interaction among the input weights is outside (5). Next estimate the dependence between the adjoint records themselves on the same phase. Neither a time decay rate nor a transfer of the bounded-height heat criterion to all raw units follows.

[Finite checks](posterior125.py) test the coupling under a rare tilt, the projection and entropy inequalities, and conditioning on visible and hidden records. All estimates above use AC125 and elementary disintegration and entropy identities.
