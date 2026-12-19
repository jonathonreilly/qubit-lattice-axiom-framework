# GP88. Smooth local predictions with the exact plane mean

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument from 48a5dad6c6. Independent verification open.

Use a stationary four-dimensional SU(2) Wilson Gibbs law at **any fixed** $0<\beta<\infty$, normalized Haar, log weight $\beta$ times the real half trace per plaquette. Assume that at each time plane $X$ the two open halves $A,C$ are conditionally independent and identically distributed after reflection, as in [two-slab (708)][two]. In particular the whole planes separate past from future, with normal links assigned to their respective strips. Write $a,c$ for the two half forces at $X$, each including half the spatial term. Use the invariant frame of [EX86](excess86.md), with ordinary component derivatives $D$. Let $m=E[a\mid X]$ and $o$ comprise the three spatial links at the origin.

There are smooth cylinder vectors $g_n(X,A)$ such that
$$
 E[g_n\mid X]=m_o,\qquad
 E|g_n-m_o|^2+\sum_j E\|D_j g_n-D_j m_o\|_{\rm HS}^2\longrightarrow0. \tag{1}
$$
Here $j$ runs over the **entire** plane. The constraint is exact for every $n$. In particular this supplies the hidden approximation in [LC87 §3](local87.md) without imposing a bound on the clean covariance in LC87 (1). The extra information used to produce a local function is integrated out before using the function.

## 1. An observation inequality

Let $I$ be any finite set of $N$ tangential links. In this section write $f=a_I$, $m_I=E[f\mid X]$, and $q=(q_i)_{i\in I}$ for the real four-coordinates of the opposite three-link transports across the forward temporal plaquettes. Orient them so that the forward interaction reads $\beta X_i\cdot q_i$ in quaternion coordinates. Thus $q$ does not depend on $X$ and $|q_i|=1$. In a component of the force only the forward temporal term is random given $X$ in the formula for $a$. It is a linear functional of $q_i$ with coefficients depending smoothly on $X_i$. Every component of $D_j f$ is the sum of a function of $X$ and a linear functional of $q_i$, with uniformly bounded coefficients, and vanishes unless $j$ is within a fixed range of $i$.

Let $G$ be a side record in the forward half. Independently add two observations
$$
             Y=\sqrt u\,f+Z,\qquad W=\sqrt v\,q+Z',
$$
with independent standard real Gaussian vectors. Brackets denote conditional expectation given $X,G,Y,W$ and $C_{rs}$ the corresponding conditional covariance of $r,s$. Define
$$
             L(u,v)= E|\langle f\rangle-m_I|^2 .
$$
For $0<\epsilon<1$ suppose
$$
             I(G;Y_{4\epsilon}\mid X)\le C_\beta N\epsilon^2 .     \tag{2}
$$
The subscript is the precision. It suffices to bound information about a noisy signal. This matters for links whose transport meets the exterior.

Then for $0\le u\le 2\epsilon$, $0\le v\le 2\epsilon^2$,
$$
 \begin{split}
          L(u,v)&\le C'_\beta N\epsilon,\\
       \partial_u L&=E\|C_{ff}\|_{\rm HS}^2,\qquad
       \partial_v L=E\|C_{fq}\|_{\rm HS}^2 .                       \tag{3}
 \end{split}
$$
In particular one can choose a common pair of precisions in
$[\epsilon,2\epsilon]\times[\epsilon^2,2\epsilon^2]$ with
$$
 E\big(\|C_{ff}\|_{\rm HS}^2+\epsilon\|C_{fq}\|_{\rm HS}^2\big)
                                                   \le C''_\beta N . \tag{4}
$$
Both squares keep the **same** side record internally.

For the proof, the two actual halves give
$$
 \log E\exp\big\{\lambda(f-m_I)\cdot(c_I-m_I)\big\}
                                  \le C_\beta N\lambda^2 .         \tag{5}
$$
Indeed let $S=\sum_{i\in I}\Delta_i p/p$ for the conditional density of the links given the rest. Each summand is bounded at fixed $\beta$, centered given all other links, and local. Color the links with a bounded number of colors so no two of one color share a plaquette. Conditional on the other links the summands of one color are independent. The bounded centered exponential estimate and Hölder give this log moment bound for $S$, at both signs for all real $\lambda$. Subtract the two conditional projections given $X,A$ and $X,C$ and add that given $X$. By conditional independence only the cross term from $|a+c|^2$ survives, giving twice the inner product in (5), as in [BC86 §1](cut86.md). Jensen and Hölder preserve the bound up to a constant.

Let $K(u)$ be the mean conditional divergence given $X$ of the law of $Y$ from the Gaussian with identity covariance and mean $\sqrt u\,m_I$. Its conditional likelihood has second moment against this reference equal to
$E[\exp\{u(f-m_I)\cdot(c_I-m_I)\}\mid X]$, by Gaussian integration and the conditional copies. Jensen first under the true output and then over $X$ gives $K(u)\le C_\beta Nu^2$ by (5). If conditioning also on $G,W$, keeping this same reference, the mean divergence becomes
$$
 K_v^G(u)=K(u)+I(Y;G,W\mid X)
   \le K(u)+I(Y;G\mid X)+vN/2.
$$
Indeed the added information from $W$ is bounded by the cost of its mean shift against independent standard Gaussian noise, even given $X,G$. At $u=4\epsilon$ the whole expression is $O_\beta(N\epsilon^2)$.

For precision $u$ represent the first observation by $u f+B_u$ with independent Brownian motion, equivalent by rescaling for $u>0$. The endpoint is sufficient for the path since the Brownian bridge is independent. Conditional on $X,G,W$, the likelihood relative to Brownian motion at endpoint $z$ is the prior integral of $\exp(z\cdot f-u|f|^2/2)$. Its gradient divided by the likelihood is $\langle f\rangle$. It satisfies the backward heat equation with generator $\Delta/2$. Along the observed path its log therefore has differential $\langle f\rangle\cdot d(uf+B_u)-|\langle f\rangle|^2du/2$. Subtract the same formula for the reference drift $m_I$ and take expectations. Thus
$$
                 K_v^G(u)=\tfrac12\int_0^u L(w,v)\,dw .
$$
The quotient rule for the posterior expectation of $f$ gives differential $C_{ff}(d(uf+B_u)-\langle f\rangle du)$. The parenthesized increment is a martingale differential in the observation filtration by conditional expectation and has identity quadratic variation per unit time. Taking squared norms gives the first derivative in (3). Run the second channel instead, holding $Y$ fixed, to get the second derivative formula in (3) with $C_{fq}$. All signals are bounded at fixed size, so these integrations and expectations are finite, and continuity follows also by using the scaled standard normals. This is the Gaussian observation calculation of [EL45 §1](external45.md) with two different signals. Monotonicity in $u$ and the bound at $4\epsilon$ prove the first line of (3). Average the nonnegative derivatives over the stated rectangle to obtain (4).

## 2. A local conditional law satisfying (2)

Use the argument at [two-slab (721), (723), (736)][two]. Write $D=[0,l)^3$ in space. Hide in $A$ all the links based in $D$ of the layers $E_0,X_1,E_1,\ldots,X_{k-1},E_{k-1}$, where $E_r$ denotes time links from row $r$ to $r+1$, and $k\ge3$. Take $G$ to be the remaining forward links. Choose $I$ to include all three links at each base of $D$ and a two-base spatial rim outside. Every plane link whose forward plaquette meets a hidden variable belongs to $I$. Let $I_0$ use just the bases at distance at least two from the complement of $D$. Its transports use only the hidden first layer $U_D=(E_{0,D},X_{1,D})$.

With $J(k)$ the spatial information density of $X$ and $X_k$,
$$
 \limsup_{l\to\infty} l^{-3} I(U_D;G\mid X)
                         \le J(k-1)-J(k)\longrightarrow0          \tag{6}
$$
as $k\to\infty$. Here are details to account for the whole exterior. The Gibbs specification uses only $X$, the terminal plane $X_k$ and a side collar of $O(k(l+1)^2)$ links. The collar adds at most $C_\beta$ per link by bounding its conditional divergence to Haar even with all other links known. For the terminal plane, take the difference of the entropy rates of $U_D$ given $X$ and given $X,X_k$. In each rate, conditioning on whole spatial lists has the same limit as conditioning on their restrictions to $D$. Indeed the whole-list conditional entropy per site is bounded above by that for the restrictions. For the reverse limiting inequality tile by fixed smaller cubes, keeping for each just a finite enlargement of the conditioning list inside $D$. Send $l$ to infinity, then increase the enlargement and finally the smaller cubes. Subadditivity, stationarity and convergence of finite conditional entropies give the claim, using the bounded one-link density ratios. By the chain rule this difference is the information rate of $(X,U)$ with $X_k$ minus $J(k)$. The first rate is $J(k-1)$ by screening at $X_1$ and stationarity. The same argument at successive planes gives monotonicity of $J$ by data processing, and the rates are finite and nonnegative. This proves (6) without presuming a zero limiting rate.

Given $X$, the interior observation at $4\epsilon$ therefore costs at most $I(U_D;G\mid X)$ in (2). The remaining observations cost at most $C_\beta\epsilon |I\setminus I_0|$ even conditional on the interior observations, by comparison with independent standard normals. First choose $k$ large at fixed $\epsilon$, then $l$ sufficiently large. This gives (2) with $N=3(l+4)^3$. No information bound for a noiseless copy of a shared continuous boundary coordinate has been used.

## 3. Differentiating after averaging the observation back

At the pair (4) put
$$
 g(X,A)=E_{Z,Z'}\langle f\rangle
    \big|_{Y=\sqrt u\,f(X,A)+Z,\ W=\sqrt v\,q(A)+Z'} .
$$
This is a smooth cylinder vector. The hidden conditional law is an integral over a finite product of groups with the local boundary. The likelihood uses the **uncentered** signals and only the finite lists just specified. Positivity gives smooth posteriors. At fixed size each derivative is bounded by a polynomial in the observations by differentiating normalized integrals of bounded smooth functions. Gaussian averaging permits all differentiations. By the tower property $E[g\mid X]=m_I$, and by Jensen $E|g-m_I|^2\le C_\beta N\epsilon$.

For a scalar plane derivative $\partial$ at link $j$, write $p=\partial f$ and use a star for evaluation on the actual draw before adding noise. Then
$$
 \begin{split}
 \partial g=E_{Z,Z'}\big[&
    \langle p\rangle+C_{f,a_{j,\partial}}\\
   &+u C_{ff}(p^*-\langle p\rangle)
     +u C_{fp}(f^*-\langle f\rangle)\big].                         \tag{7}
 \end{split}
$$
In the first line $a_{j,\partial}$ is the corresponding force component. Its covariance is zero outside $I$ because the pertinent temporal plaquette is then given. The posterior here is always evaluated at the actually generated observations.

For verification, differentiation of the prior at fixed exterior gives the covariance with the half force by the local Gibbs rule. Differentiating the observation argument gives $u C_{ff}p^*$. Differentiating the likelihood at fixed observation gives
$$
      \sqrt u\sum_b Y_b C_{f,p_b}-u\sum_b C_{f,f_b p_b}.
$$
The second channel has no plane derivative. Substitute $Y_b=\sqrt u\, f_b^*+Z_b$. Gaussian integration by parts on $Z_b$ differentiates $C_{f,p_b}$, giving $\sqrt u$ times
$$
             C_{f,f_b p_b}-C_{f,f_b}\langle p_b\rangle
                                    - C_{f,p_b}\langle f_b\rangle .
$$
This cancels the product covariance and proves (7). In particular it is unnecessary to bound a maximum of the Gaussian coordinates.

On summing the squared derivatives over $j$ and its three directions, Jensen and (7) give
$$
 E\|Dg\|_{\rm HS}^2
   \le C_\beta\left(N+(1+u^2)E\|C_{ff}\|_{\rm HS}^2+
                              u^2 E\|C_{fq}\|_{\rm HS}^2\right)
   \le C'_\beta N .                                               \tag{8}
$$
Indeed the direct derivatives have bounded incidence and size. The second term of (7) uses columns of $C_{ff}$. In the third, $p^*-\langle p\rangle$ is supported in a bounded neighborhood of $j$ and bounded there. In the fourth, the only nonzero columns of $C_{fp}$ are linear combinations of the corresponding columns of $C_{fq}$ with bounded coefficients. Each signal column occurs in boundedly many such neighborhoods. This proves the first inequality, including any plane derivatives outside $I$. For the second use $u^2\le4\epsilon^2$ and (4). The small auxiliary measurement pays for changes of the tangent frame that a force-only observation need not control.

## 4. Return to one base

Take $\epsilon\downarrow0$ and for each box translate each of the $l^3$ output triples based in $D$ to $o$, translating its entire input stencil with it. Average these functions. Stationarity, Jensen, (8) and the value estimate give smooth local vectors with exact conditional mean $m_o$, squared error $O_\beta(\epsilon)$ and bounded expected full derivative square. Only the error and the derivative square are averaged over positions. The conditional identity held at every position.

In the Hilbert direct sum of values and plane derivatives take a weakly converging subsequence. Its value component is $m_o$. Test one derivative against a smooth cylinder on $X,A$ and integrate by parts on the original full law, using the bounded local force $a+c$. Strong convergence of the values identifies the weak derivative limit with $D_j m_o$ (also given by EX86 (1)). Finite lists of such tests are dense in the direct sum. Convex combinations of tails converge strongly to that weak limit, since otherwise a separating functional contradicts weak convergence. The combinations preserve the exact conditional mean and remain smooth cylinders. This proves (1).

There is no estimate here on the posterior square at **zero** auxiliary precision for the same boxes. A divergent clean row as in LC87 (1) could be confined to a smaller interval. The construction instead achieves the required local approximation. All constants in (1) can depend on the law and coupling. At $\beta=0$ use zero vectors directly.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
