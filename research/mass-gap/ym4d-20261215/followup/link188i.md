# OL188i. One fixed link detects every local positive energy without a heat factor

23 December 2026 UTC. OpenAI Codex. Working proof. [Search and credits](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round188i.md). We prove the implication in [SL187i (2)](single187i.md) for arbitrary spatial growth. The proof also gives an upper for the signed form tested against arbitrary separate row functions. It does not give an exponential upper.

## 1. The two finite tests

Use the full four-dimensional isotropic pure SU(2) Wilson torus with probability Haar, exponent $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$, even spatial side $s\ge8$ and time period $n=2j$, $j\ge4$. In real unit quaternion coordinates write $T=D C G D$ with spatial half weight $D$, crossing $C(x,y)=\prod_e e^{\beta x_e\cdot y_e}$ and site gauge projection $G$. Indeed the temporal links integrate to this projection, which commutes with $C,D$. Tensor expansion of the crossing gives positivity. Let $K=T^j$, $Z=\operatorname{Tr}T^{2j}$, so the opposite rows $x=X_0,z=X_j$ have density $K(x,z)^2/Z$. Use left orthonormal frames in the unit sphere metrics. For a **predetermined** spatial link $e$ define
$$
 m_e=\nabla_{x_e}\log K,\quad B_{ef}=\nabla_{x_e}\nabla_{z_f}^{\,t}\log K,
 \qquad D_e=E|(I-Q_{z_e})m_e|^2,\qquad
 A_e=\sup_{|W|\le1} E\,W(x)^t B_{ee} W(z).
$$
Here $Q_{z_e}$ conditions on **all** links except the specified one on the opposite row, including all time links among the given data. The supremum runs over measurable real three-vectors of one row. It can use the whole row. The letter $D_e$ denotes a response, distinct from the spatial weight. These tests have the same value for all positive spatial links by symmetry.

The signed matrix form is positive and, with $W,V$ square integrable on the common row marginal,
$$
  |E\, W(x)^t B_{ef} V(z)|\le C\beta^2 j^{-1}\|W\|_2\|V\|_2 .       \tag{1}
$$
On **any** sequence $s,j\to\infty$ having a local weak limit, let $\mathcal R$ denote time translation on the gauge-invariant reflected completion of local future readings. For every $0<E<\infty$,
$$
 \boxed{\displaystyle
 \mathbf1_{(0,E]}(-\log\mathcal R)\ne0
 \ \Longrightarrow\
 \liminf A_e^{1/j}\ge e^{-E},\qquad
 \liminf D_e^{1/j}\ge e^{-2E}.}                                    \tag{2}
$$
There is no restriction on $Z$, the relation of sizes or the phase. One may even use a **single fixed smooth local** $W$ in the first lower, chosen after the limit law and band. Its finite support can grow as the band changes. The two instruments are different. In particular (1) bounds neither the average absolute value nor the square of the integrand.

## 2. A finite signed estimate

Let $u_+,u_-$ be the two log derivatives at a row of the outgoing and incoming step with their spatial half weights, before integrating the temporal transports. Test
$$
 O_W=W(X_0)\cdot(u_{+,e}-u_{-,e}).
$$
The spatial terms cancel, and $|O_W|\le 2\beta|W|$. In the following argument finite sums of these currents are allowed. Write $c(t)=-E O_W\,\tau_t O_W$, with $\tau_t$ the time translate. The insertion across the two steps of $O_W$ is real skew by time reversal. Thus for $2\le t\le n-2$, $c(t)$ is a sum of nonnegative multiples of $\lambda_a^{t-2}\lambda_b^{n-t-2}$ with $\lambda_a,\lambda_b$ transfer eigenvalues, by taking squared entries of this insertion in a real eigenbasis and dividing by $Z$. At exponent zero use the identity, including on the kernel. This proves log convexity, nonnegativity and, by symmetry, minimality at $j$. The argument also works for measurable tests by truncation in raw second norm.

Conditional on $x,z$ the two arms are iid when read in the same direction. Differentiating the integral of one arm gives $B_{ef}$ as the conditional covariance of its two end derivatives. There is no direct mixed derivative in the bare log action at distance $j$. The outgoing arm at zero is incoming at $j$. Consequently
$$
             -E O_W\,\tau_j O_V=2E W(x)^t B_{ef} V(z).                \tag{3}
$$
This gives positivity of the kernel on row vector fields including arbitrary positions. Taking the variance of $\sum_{a=0}^{j-1}\tau_{2a} O_W$ gives $(j-1)c(j)\le E O_W^2$ since all distinct terms have correlations at most $-c(j)$. Cauchy for the positive form proves (1). These sign and factor conventions agree with [OP187i §2](opposite187i.md).

For smooth fixed $W$ of one link direction, integrate the right side of (3) by parts at $z_e$ in the **full** ordinary circle. With $S$ the full log density,
$$
 E W(x)^t B_{ee} W(z)
   =-E\left\{[ W(x)\cdot (I-Q_{z_e})m_e]\,
          \big(\operatorname{div}_{z_e} W(z)+ W(z)\cdot\nabla_{z_e} S\big)\right\}
                                                                    \tag{4}
$$
since the last factor has zero conditional mean and $W(x)$ does not move. Since $|\nabla_{z_e}S|\le6\beta$, the absolute value is at most $C_{\beta,W}\sqrt{D_e}$. No diagonal kernel entered this argument.

## 3. Why one row suffices on this limit

Here are details for the ordinary cut, to avoid assuming a general infinite-volume Markov property. This is a specialization of the entropy joining in [the two-slab notebook (704)–(708)][slab] and its local inversion after (40), using only unit strips. In this application the entering law already has time symmetry, and the two processes to be compared already agree on each adjacent strip. No diagonal cut or periodic rigidity is needed.

The limit $\mu$ is stationary, time-reflection symmetric, and satisfies the finite Wilson conditional equations by compactness, locality and continuity of those equations. Construct $\nu$ by iterating the actual law of the next row **and** the intervening temporal links given the current entire row, in the stationary chain with the same row marginal. These are standard Borel spaces. The process is also spatially stationary by equivariance of the joint strip law. It agrees with $\mu$ on a complete one-step strip.

To check its Gibbs equations take cubes of side $L$ in the four base coordinates, all positive links based there. Let $d$ be the liminf of the divergence of $\mu$ on these cubes from product Haar divided by $L^4$. It is finite by bounded incidence. For a spatial cube of side $b$, the expected divergence from Haar of the next row and intervening temporal links over that cube, given the full entering row, is at most $b^3 d$. First condition on any finite enlargement of the entering patch. In a large cube reveal strips in order, omitting terminal data if necessary. At each step drop to disjoint translates of the output patch whose conditioning lists fit. Divergence against product dominates the sum of the marginal divergences, and extra conditioning increases the average. Divide by volume and take the liminf with $b$ and enlargement fixed. Increase the enlargement to infinity using monotone convergence of relative entropy on increasing coordinate lists, equivalently the bounded test variational formula and cylinder approximation.

In the cube under $\nu$, conditioning at each step on **all** earlier infinite rows and temporal lists only increases the mean divergence. By the chain construction and the bound at $b=L$, the total is at most $L^4d+O_\beta(L^3)$ including the first row and adding the terminal row. The free Wilson density on this cube uses the internal faces. Its log has equal expectation under $\mu,\nu$ since every face lies in a one-step strip. The divergence of $\mu$ from that free law is $O_\beta(L^3)$ by the boundary faces in the conditional equations. Subtracting shows the divergence of $\nu$ from the free law is $o(L^4)$.

Fix any finite link set and any finite exterior list containing its plaquette neighbors. Pack a positive density of translates of the enlarged set, disjoint and separated by a collar. Under the free law, conditioning off the union of the test sets gives the product of their specified kernels. The divergence thus dominates the sum of expected conditional divergences there, even on conditioning down to the respective exterior lists since the specified kernels are unchanged. By stationarity each term is the same, hence zero. This proves the Gibbs rule for $\nu$ by increasing the lists. Both laws are invariant under finite vertex gauges by the same conditional rule.

Finally equality on a strip of width at least one extends by one layer. Gauge average a continuous cylinder and fix the last temporal links to identity by gauges on the added row. The new reads then involve a finite set of transported links $y$ of the added row. Let $u$ be their mates on the old last row and $b$ all earlier reads other than $u$, including the spatial and backward neighbors needed there. Given everything off $u$ its density is proportional to
$$
                         L(u,b)\exp(\beta u\cdot y),
$$
where $L$ is continuous strictly positive and uses only the old strip. In the numerator of the conditional expectation of a continuous test $F(u,b,y)$ replace $\int F L e^{\beta u\cdot y}\,du$ to arbitrary uniform accuracy by $\int g(u,b)e^{\beta u\cdot y}\,du$. Indeed this transform has uniformly dense range on the product of spheres. A signed measure annihilating it has zero kernel quadratic form, so every polynomial moment vanishes by expanding all powers with positive coefficients. Polynomial density gives zero measure. Separate continuous coefficients in $b$ by product approximation. The denominator has a uniform positive minimum on this fixed patch. Thus the expectation in either law is approximated by that of $g(u,b)/L(u,b)$ on the old strip. This proves the extension, hence $\nu=\mu$.

The reflected norm of a future reading is now the second norm of its conditional expectation on row zero. This identifies the completion with the gauge-invariant row space, since gauge-averaged continuous cylinders are dense there. The time operator is the reversible transition $P$ on that space. It is positive by the positive crossing on finite tori (or the nonnegative eigenvalue expansion of the one-step correlation of a real row reading), then by passage to the limit and density.

## 4. The derivative test has no blind positive band

For a finite patch $S$ of a row let $u$ be its links, $b$ the row complement and $p_b$ the conditional density given $b$. It is comparable to Haar at fixed patch and coupling. Write $L(u,b,A)$ for its incident forward factors, spatial half weights included, with $A$ the entire open forward side. The two open side laws given the row are identical after reflection and independent by §3. Call the forward kernel $R_u^b$. As in [RP125i §3](project125i.md),
$$
           R_u^b(dA)=L(u,b,A)\,\omega_b(dA)/\sqrt{p_b(u)} .          \tag{5}
$$
In fact dividing the conditional joint law by the two incident weights leaves a measure independent of $u$ times Haar in $u$, by the Gibbs rule. The tensor square of the finite positive measure $\sqrt{p_b(u)}R_u^b/L$ is thus constant in $u$ almost everywhere. Take a marginal and its total mass to get (5). Normalization gives the smooth version of $\sqrt{p_b}$. Consequently for any real invariant $h$ of finite row second norm,
$$
 \nabla_{x_e} P h(x)=\operatorname{Cov}(u_{+,e},h(X_1)\mid x),
 \qquad E[O_W h(X_1)]=E\,W\cdot\nabla_{x_e}P h .                   \tag{6}
$$
For almost every complement the integrals against $\omega_b$ are finite even for $|h|$ by the bounded ratios. Differentiation is legitimate to every fixed order on this patch. The first derivative is in second norm by bounded incidence and Jensen.

Suppose $h$ is orthogonal to all vectors $[\tau_1 O_W]$ with smooth local gauge-covariant $W$ and any one link. Their row pairing with $h$ equals $-E O_W h(X_1)$ by reflection. The gradient in (6) is itself covariant, and smooth local covariant fields are dense there by cylinder approximation and Haar projection. Hence all partial gradients of $Ph$ vanish. On every fixed patch its smooth version is therefore constant at almost every complement, using product connectedness and the positive densities. This argument does **not** assume triviality of the spatial tail.

Fix such a patch. In (5) vary $u$ through the whole patch at fixed $b$. The constancy just proved implies, under $R_u^b$, for every replacement $v$,
$$
 E\!\left[(h(X_1)-Ph(x))
          \exp\{\beta(v-u)\cdot a_S\}\mid X_0=x\right]=0,           \tag{7}
$$
where $a_S$ is the next patch transported back with the temporal links. Indeed spatial half weights cancel as scalar factors. The transform argument of §3 applied to the signed conditional measure on $a_S$, weighted by $e^{-\beta u\cdot a_S}$, makes its unweighted version zero. Thus the conditional mean of $h(X_1)$ given $x,a_S$ is $Ph(x)$. Exhaust the row by a countable list of patches. The whole transported row determines $h(X_1)$ almost surely, by approximating $h$ by invariant cylinders. So $h(X_1)=Ph(X_0)$ and $\|Ph\|_2=\|h\|_2$. Positivity and contractivity imply $Ph=h$. Conversely an invariant has $h(X_1)=h(X_0)$ and is orthogonal by (6). The closed span of these first translates is exactly the orthogonal complement of the invariants. The same follows by complexification.

For a nonzero band in (2) some fixed smooth local current has nonzero projection there. Spatial translations and cubic rotations preserve the law and commute with time evolution, so its active link can be the prescribed $e$. Normalize $|W|\le1$. Put $v=[\tau_1 O_W]$. For each fixed integer $k\ge1$, $c(k+2)$ tends to $\langle v,P^k v\rangle\ge e^{-kE}\|\mathbf1_{(0,E]}v\|^2$ with the projector in energy, and $c(2)$ tends to $\|v\|^2>0$. Log convexity gives $c(j)\ge c(2)(c(k+2)/c(2))^{(j-2)/k}$ eventually. Take lower $j$th roots first, then increase $k$. Equations (3) and (4) give (2).

No bound here enforces a positive exponential rate as $j$ grows. The band argument discards the entire invariant space. It establishes neither vacuum simplicity nor total nontrivial continuum matching. The [finite check](checks188i/link.py) contracts a two-link circle analogue by a skew insertion and by the mixed derivative, computes the full neighbor refresh and tests the rank of (6) on an odd grid. Independent verification is open.

[slab]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#L12544
