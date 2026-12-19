# HM86. Growth of remote Fisher information on a heated set of links

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument based on c01ad9d13b. Independent review open. Use the ordinary isotropic SU(2) Wilson action in four dimensions with real plaquette half trace, probability Haar and fixed $0<\beta<\infty$. Constants can depend on $\beta$. Use independent unit three-sphere heat with unscaled generator $\Delta$ on each selected link. This note concerns heat only.

## 1. A quantitative result on the infinite field

Use [BC86](cut86.md) and the stationary entropy and reflection inputs of [two-slab][two] (708), (721)–(724). Heat any $n\ge1$ links $D$ in the whole separating spatial plane $X$, obtaining $Y(t)$ with the rest of the plane exact. Write $B_j$ for the forward half-space beginning at time $j\ge 2$. Put $F_D$ equal to the original full Wilson forces on $D$ in invariant orthonormal frames. Then for $0\le t\le1$,
$$
 \begin{split}
 M_D(t,j)&=\frac1n E\big| E[F_D\mid Y(t),B_j]
                              - E[F_D\mid Y(t)]\big|^2\\
 &\le C_\beta j^{-1/2}
         \exp\{C_\beta(t\sqrt{n\log(2j)}+nt^2)\},\\
 I_D(t,j)&\le I(X_D;B_j\mid Y(t))
                               = n\int_0^t M_D(u,j)\,du .        \tag{1}
 \end{split}
$$
Here $I_D$ is the conditional information between the two remote halves. In particular for every $0<\epsilon<1/2$ there is $c_{\beta,\epsilon}>0$ such that
$$
 nt^2\le c_{\beta,\epsilon}\log(2j)
 \quad\Longrightarrow\quad
 I(X_D;B_j\mid Y(t))\le C_\beta nt\, j^{-1/2+\epsilon}.             \tag{2}
$$
This allows **unbounded** total squared heat time. For example for $0<\gamma<1$, $n\le j^{1-\gamma}$, (2) with $\epsilon=\gamma/4$ gives $o(nt^2)$ when $nt^2$ stays between a fixed positive constant and the logarithmic upper limit in (2). Indeed divide by $nt^2$ and use $1/t\le C\sqrt n$. For the two-half information, (1) of BC86 also covers $nt^2\to0$ with no size restriction relative to $j$.

### The starting estimate

Write $J(j)$ for the information rate per spatial base of two whole rows separated by $j$, and $q_j=J(j-1)-J(j)$. For $j\ge2$ it is the spatial rate of the information of the first forward step $A$ (time links from zero and spatial row one) with $B_j$ given all of $X$. Indeed use the conditional entropy rates with the full conditioning lists in (723). By screening at row one, $I((X,A);B_j)$ in rates equals $J(j-1)$, and by screening at $j$ the remote half can be replaced by that row. Equivalently subtract the entropy rates of $A$ given $X$ and given $X,B_j$ as in [QJ78 §2](join78.md). Thus $q_j$ is nonincreasing by inclusion of the remote halves. Summing and using the one-row finite energy bound gives $0\le q_j\le C_\beta/(j-1)$.

On a spatial cube of $V=L^3$ bases draw $(X,B_j)$, then two iid first steps given this pair. Retain the two steps and central row on the cube. Compare their joint law $\xi$ to $Q$ of [PL75 §1](plane75.md) at half-width one. We have
$$
                         D(\xi\Vert Q)\le 2 V q_j+C_\beta L^2 .
$$
In detail, conditional on the central cube the entropy of the two steps is at least twice the cube entropy of one step given $X,B_j$, hence at least $2V(h_4-q_j)$ by tiling and the preceding rate identity. Here $h_4$ is the four-dimensional entropy per base, also the rate of one step given the whole plane by the Markov property and entropy chain rule. Every term in the log reference uses only one half with the plane, so its expectation is unchanged from the ordinary strip. Now apply PL75 (2), including its bound on the reference mass.

Use the doubly centered generator $K$ under $Q$ of [PR75 §1](predict75.md). Its log moment is at most $C_\beta V\lambda^2$ at all real $\lambda$, by conditional centering, bounded incidence, coloring and Hölder at fixed coupling. Its $\xi$-expectation is twice a sum of squared distances from the $Q$ half-force predictions. Off the rim, projection on $X$ bounds each such mean square below by the mean square change of the true half-force prediction from $X$ to $(X,B_j)$. The other half contributes no change to the full force by (708). Optimize the entropy inequality and let $L$ increase at fixed $j$. This bounds the sum of the three orientation gains per base by $C_\beta\sqrt{q_j}$. Stationarity gives $M_D(0,j)\le C_\beta j^{-1/2}$ for every choice of $D$.

## 2. A moment estimate for the operator norm

The following estimate holds in each of three reference laws.

1. The plane in (1), conditional on all its unchanged links.
2. The two opposite pins of an ordinary spatially periodic Wilson circle of length $2d$, $d\ge2$, even spatial side $s\ge8$, conditional on all unchanged links **of those pins**. Both pins may have heated links.
3. A product of two such short circles with the same conditioning.

Write $x$ for all exact pin coordinates, with fixed coordinates implicit, and $y$ for their displays. The selected set has $n$ links in total. For the clean conditional density $p$ of those links and $p_t=H_t p$, one has for each $q\ge1$
$$
 \boxed{\displaystyle
 \left\|\|\nabla^2\log p_t(y)\|_{\rm op}\right\|_{L^q(p_t)}
                 \le C_\beta(\sqrt{nq}+nt),\qquad 0\le t\le1 .}    \tag{3}
$$
The constants are uniform in the fixed coordinates, almost surely. This is a moment of the largest absolute eigenvalue.

In all three cases the remaining paths form two halves $A,C$ iid given $x$, by (708) or reflection of the bridges, grouping corresponding halves for a product. Conditional on the paths the variable log density is $\ell_A(x)+\ell_C(x)$ up to a constant, using the incident temporal faces on each side and half the spatial faces of the pins. At $d=2$ the two end steps of a bridge share an interior row, which is allowed. Put $a=\nabla\ell_A,c=\nabla\ell_C$ on the selected links in invariant frames, $m(x)=E[a\mid x]$, $\Sigma(x)=\operatorname{Cov}(a\mid x)$. All norms in this section include the conditioning just specified.

For the complete conditional density $p_*$ with paths given, put $S=\Delta p_*/p_*$. Its log moment in the original full law is at most $C_\beta n\lambda^2$ for all real $\lambda$ by the same coloring argument. As in BC86 the double centering yields $2K=2(a-m)\cdot(c-m)$. Thus
$$
             \|K\|_q\le C_\beta\sqrt{nq},\qquad
             \left\|\|\Sigma\|_{\rm HS}\right\|_q
                   \le C_\beta\sqrt{nq},                          \tag{4}
$$
by $E[K^2\mid x]=\operatorname{tr}\Sigma^2$, using exponent two also for $q<2$.

We need the same $K$ evaluated at the **changed** coordinates $y$ and original paths. As in BC86 §4 the changed full likelihood $h$ obeys $\log h\le t S+C_\beta nt^2$ by comparison in the log heat equation. Hence for $1<r\le 2$,
$\log E h^r\le C_\beta r(r-1)nt^2$ by interpolation of the first and second moments. Hölder with $r=1+\min(1,q/(nt^2))$ and (4) yield
$$
 \|K(y,A,C)\|_q\le C_\beta(\sqrt{nq}+nt).                          \tag{5}
$$
Indeed $(E h^r)^{1/(rq)}$ is bounded and the other factor uses clean exponent $qr/(r-1)$. Use (4) directly at zero.

Given $x,y$, the mean of $K(y,A,C)$ is exactly
$|E[a(y,A)\mid x,y]-m(y)|^2$. By bounded derivatives and bounded incidence the error from replacing $a(y,A)$ by $a(x,A)$ in squared distance is controlled, via the squared triangle inequality, by a constant times the sum of squared link displacements. Each squared chord is bounded, has mean $2(1-e^{-3t})$ and the chords are independent since the noise rotations are independent. The sum has $q$-norm at most $C(nt+\sqrt{nq})$ by the bounded independent exponential estimate. We conclude
$$
             \left\||m(x)-m(y)|^2\right\|_q
                    \le C_\beta(\sqrt{nq}+nt).
$$
This uses the clean half-force function at $y$, as in [RF84](refresh84.md).

The log Hessian at the display is the posterior mean of the complete log Hessian plus the posterior covariance of $a+c$. Indeed heat is a mixture of right translations, isometric in the chosen frames, and differentiation of the mixture gives the covariance. The first term has bounded operator norm. The covariance equals
$$
          2 E[\Sigma(x)\mid y]+4\operatorname{Cov}(m(x)\mid y).
$$
For the first term use (4) and Jensen. For the second use its trace, at most $E[|m(x)-m(y)|^2\mid y]$. This proves (3).

## 3. Fisher growth and the two actual wirings

Let $p_t$ be as in §2 and $u_t$ another density on the same coordinates under the same heat, allowing different observed labels held fixed throughout the evolution. Write $v=\nabla\log(u_t/p_t)$, and $M=E_u |v|^2/n$, averaging also over the fixed labels in the experiment. In the uses below $|v|^2/n\le C_\beta$ by bounded local forces and heat commutation. Set $H=\nabla^2\log p_t$. By the relative heat identity [two-slab][two] (896),
$$
 M'\le \frac4n E_u\, v^\top H v,\qquad
 -\partial_t E_{\rm labels} D(u_t\Vert p_t)=nM .
$$
For the first inequality subtract the two log heat equations. Differentiate the difference by invariant derivatives commuting with heat. In the weighted square integral the diffusion and drift give minus twice the squared full matrix of frame derivatives of $v$. The remaining product contributes $4v^\top H v$, since the commutators are skew in the contracted directions. Integration by parts gives the entropy identity. Finite conditional densities have uniformly bounded derivatives and positive lower bounds at fixed size from the finite Gibbs rule, so these computations also commute with the label average.

First take $u_t$ to condition additionally on $B_j$ in (1). Averaging restores the reference density on the displayed links, so (3) controls $H$ under the outer law. More generally suppose we have
$$
             \left\|\|H\|_{\rm op}\right\|_{L^q(u)}
                     \le C_\beta(\sqrt{n(q+b)}+nt)
                               \quad(q\ge2)                       \tag{6}
$$
including the label average, with $b\ge0$. For $r\ge2$ suppose $M(0)\le C_\beta r^{-1/2}$. Choose a constant $C_0$ bounding both $|v|^2/n$ and $M(0)\sqrt r$. For $x=M/C_0$, Hölder gives
$$
               x'\le C_\beta(\sqrt{n(q+b)}+nt)x^{1-1/q}.
$$
Apply the power rule first to $(x+\delta)^{1/q}$ then let $\delta\downarrow0$. With $q=\max(2,\log r)$, $r^{-1/(2q)}\ge e^{-1/2}$, and $1+w\le e^w$, we obtain
$$
 M(t)\le C_\beta r^{-1/2}
       \exp\{C_\beta(t\sqrt{n(\log(2r)+b)}+nt^2)\}.                \tag{7}
$$
Taking $b=0,r=j$ proves the first line of (1). The entropy drop is the conditional information there by the channel chain rule, with $X_{D^c}$ unchanged. The other remote half is conditionally independent of $B_j$ given $X,Y(t)$, so data processing gives the inequality in (1).

Now take precisely the four rows of [CI62](circle62.md) with even spatial side $s\ge8$, $N=3s^3$, $B=2d\ge4$ even. Use the doubled law $U_t$ for $u_t$ and two short laws $P_t$ for the reference. All $n=4N$ links are heated. Here $M=j_{\rm CI}$ and [FL64 (1)](flow64.md) gives the starting bound at $r=d$. With $G_k$ the log trace of the $k$th power of the norm-one Wilson transfer, put
$$
                  b=G_B+G_{3B}-2G_{2B}\ge0.
$$
Then
$$
 \boxed{\displaystyle
    j_{\rm CI}(t)\le C_\beta d^{-1/2}
        \exp\{C_\beta(t\sqrt{N(\log(2d)+b)}+Nt^2)\},
        \qquad 0\le t\le1.}                                      \tag{8}
$$
In particular this includes the short-pair posterior evaluated **at long-law displays**. Indeed the Hessian of the log reference is block diagonal in the two pairs. For either pair separately let $w$ be the likelihood of the long pair marginal relative to the short law. By [CP75 (3)](period75.md), $E_{\rm short} w^2=e^b$ at zero, hence at most $e^b$ after the same display channel. This identity follows by cancelling the pointwise square of the length-$d$ kernel and tracing the square of the length-$3d$ kernel. For $1<a\le2$, interpolation gives $E_{\rm short}w^a\le e^{(a-1)b}$. Use (3) on each block with Hölder conjugate exponent to $a=1+\min(1,q/b)$, using $a=2$ if $b=0$. The factor $e^{(a-1)b/(aq)}$ is bounded and the moment order used in (3) is at most $2q+b$. This proves (6), then (8) by (7).

For example if $N t^2\le c_{\beta,\epsilon}\log(2d)$ and $t\sqrt{Nb}\le c_{\beta,\epsilon}\log(2d)$, the loss $[L(0)-L(t)]/(4N)$ is bounded by $C_\beta t d^{-1/2+\epsilon}$ by integration. The period cost here is $b$, **without** division by volume. Even setting it to zero would still leave $N t^2$ in the growth estimate. Neither (1) nor (8) establishes the spatial-first test at fixed positive duration. The gain over an operator bound proportional to $N$ in the differential inequality comes from the square root in (3) and from charging just one pair for the change of law.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
