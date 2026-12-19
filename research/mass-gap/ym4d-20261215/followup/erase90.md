# EH90. The first-order cost of independent holes in the Wilson pins

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round90.md) at 319254f2f. Working proof using the indicated prior estimates. Independent verification open.

Use the [OP86](opposite86.md) Wilson circle with coupling $0<\beta<\infty$ fixed, probability Haar and log weight $\beta$ times the sum of plaquette half traces. Take even $s\ge8$, period $4d$, $d\ge2$. Regard the opposite pair $J=(X,Z)$ as $2s^3$ sites, one site per **triple** of outgoing spatial links on each row. Write $L=(Y,W)$ for the middle rows. A site $i$ is always omitted. Independently hide each other site with probability $q$. Let $O$ consist of the mask and the remaining triples. Use nats and conditional entropy relative to probability Haar. Write
$$
 h_i(q)=H(J_i\mid O),\qquad
 c_{ij}=I(J_i;J_j\mid J_{\{i,j\}^c}),\qquad
 g_i(q)=I(J_i;L\mid O).
$$
Here and below $J_i$ denotes a triple, $J_E$ a list. Use $l(x)=\log(\mathrm e+x)$ and $\alpha=\alpha_\beta>0$ from [IT89](iterate89.md). Uniformly in both sizes, for $0<q\le1/2$,
$$
 \boxed{\begin{split}
  \left|h_i(q)-h_i(0)-q\sum_{j\ne i} c_{ij}\right|
     &\le C_\beta q\,l(1/q)^{-\alpha},\\
  g_i(q)&\le C_\beta\{ f(0)+q\,l(1/q)^{-\alpha}\},
  \qquad f(0)\le C_\beta d^{-1/2}l(d)^{-\alpha/2}.
 \end{split}}                                                       \tag{1}
$$
In particular the derivative of the remote information loss per site has no surviving term of order $q$ in the spatial-first, long-period limit. We do not average $g_i$ over a range of $q$ to obtain this. The leading coefficient in the first line is an absolutely summable pair sum with a uniform spatial tail. It includes the other pin. The argument works also with unequal independent missing probabilities $0\le q_j\le q$, replacing the linear term by $\sum_{j\ne i}q_j c_{ij}$.

## 1. Giving back a neighborhood after heat

Let $b_i=E[F_i\mid J]$ be the clean full score in invariant orthonormal frames, with $F_i$ the actual incident Wilson force. For the infinite-plane version use the single time-zero plane $J=X$, with a stationary infinite Wilson Gibbs law satisfying the hypotheses of [TZ88 (1)](tangent88.md). The score there is the conditional log derivative at each individual link given all others in the plane. The finite Gibbs rule and conditioning give the stated projection in both cases. All fixed orders of derivatives in specified directions of $b_i$ are bounded by constants depending only on order and coupling. Indeed tilt by the changed incident plaquettes on those finitely many links, with the conditional normalizer included. The one-triple conditional densities given any sublist of the other links are between $e^{-36\beta}$ and $e^{36\beta}$.

Use $U$ for heat at time $t$ on all links of $J$ and let
$$
 A_i=E\|D b_i\|_{\rm HS}^2,\qquad Z_i(t)=E|b_i-E[b_i\mid U]|^2.
$$
The only nonlocal bounds used in this step are
$$
 A_i\le C_\beta,\quad
 \sum_{\operatorname{dist}(i,j)>R} E\|D_j b_i\|_{\rm HS}^2\le C_\beta a(R),
 \qquad Z_i(t)\le 2t(A_i+C_\beta a(1/t)),                         \tag{2}
$$
where $a(r)=l(r)^{-\alpha}$ on the circle. Distance is spatial maximum distance, ignoring row. Indeed $b=2m$ and $Dm=E[Da_{\rm half}\mid J]+\Sigma$ with the direct derivative of the half force of bounded range. Use IT89 (1) and its bound on [HS89 (1)](join89.md), first part. In passing from joint norms per **link** to an individual triple, translation and exchange of the two ends multiply squared norms by three. In the single-plane case [EX86 (1)](excess86.md) and TZ88 (1) give (2) with a bounded decreasing $a(r)\to0$ depending on the state. Only upper bounds are used.

Let $S$ be any set of $m$ sites returned **exactly**, in addition to $U$. For $0<t\le1$,
$$
 E|b_i-E[b_i\mid U,J_S]|^2
 \le Z_i(t)-2t\sum_{j\in S}E\|D_j b_i\|_{\rm HS}^2+
                              C_\beta(1+m)^2 t^{3/2}.              \tag{3}
$$
This subtraction is important. Using $Z_i(t)$ alone leaves the entire nearest-neighbor response.

To prove it, write $\xi_j$ for the imaginary parts of the three rotations $U_e J_e^{-1}$ at site $j$, and $M_j=E[D_j b_i\mid U]$. With scalar coordinates indexed by $k$, conditional Taylor expansion gives
$$
 \begin{split}
 E[(b_i-E[b_i\mid U])\,\xi_k\mid U]
   &=-2t\{E[D_k b_i\mid U]+\operatorname{Cov}(b_i,b_k^{\rm sc}\mid U)\}
                                      +O_{L^1,\beta}(t^{3/2}),\\
 E[\xi_k\xi_{k'}\mid U]&=2t\,{\bf1}_{k=k'}+O_\beta(t^{3/2}).
 \end{split}                                                       \tag{4}
$$
Here $b_k^{\rm sc}$ is the scalar clean score in that direction. Indeed given the other original links and all displays, tilt the inverse heat rotation on the link or pair by its clean conditional density at the inverse rotations applied to the displays. Taylor expand this density, and for the first mean also its product with $b_i$. At the identity the derivative has the negative sign. The unweighted covariance per scalar is $(1-e^{-8t})/4$ and the absolute third chord moment is $O(t^{3/2})$ by the first two sphere harmonics and Cauchy–Schwarz. The positive lower bound and bounded derivatives on one or two links permit division. Returning the leading coefficient to the actual clean argument costs $O_\beta(\sqrt t)$ in first norm before multiplication by $2t$. Subtract the formula for the constant test times $E[b_i\mid U]$. This proves (4), as in [QR88 §2](rate88.md). The conditional covariance costs $O_\beta(\sqrt t)$ in first norm by (2).

For each specified $j$, the squared error of $M_j$ is at most $C_\beta\sqrt t$. Here is one justification valid also on the whole plane. Predict $b_i$ by its conditional mean $p$ from a large **finite** set of displays containing the link. Differentiate $p$ in the display at that link by shifting the clean link as well, keeping its right heat rotation fixed. The first two such frame derivatives are uniformly bounded. This follows by differentiating numerator and denominator with the same conditional density tilt as above, using bounded derivatives of $b_i$. Integration by parts in the clean link, keeping all right rotations fixed, gives
$$
 E|D_k b_i-D_k p|^2
 \le C_\beta (E|b_i-p|^2)^{1/2}.
$$
Indeed the differentiated difference is multiplied, after integration by parts, by the bounded second derivative difference plus the first difference times the clean score. The invariant derivative acts on the display by the same left rotation. Thus $D_k p$ is a display estimator. Increase the finite sets and use (2) and optimality. No derivative through an infinite conditioning operation is required.

Now $T=-\sum_{j\in S}M_j\xi_j$ is available with the extra clean sites. The improvement in mean square is at least $2E[(b_i-E[b_i\mid U])\cdot T]-E|T|^2$. Equations (4) give $2t\sum_{j\in S} E\|M_j\|_{\rm HS}^2$ up to $C_\beta(1+m)^2t^{3/2}$. Restore $D_j b_i$ by the preceding squared-error bound. This proves (3).

## 2. Erasure instead of heat

We use a conditional comparison in the spirit of [Polyanskiy and Wu, Remark 3](https://arxiv.org/pdf/1806.04195#page=6). At a single site let $\mu$ be its input law given all **other** readings in a mixed experiment. Write $c\le d\mu/dx\le C$ relative to product Haar. These constants can be taken as above, since the other channels never use this site. For any vector target $T$ on the clean field, let $u(x)$ be its conditional mean given also the site. Heating that site costs at least
$$
 \inf_v E_\mu |u(X)-v(U)|^2
 \ \ge\ c(\|u\|_{2,dx}^2-\|P_t u\|_{2,dx}^2)
 \ \ge\ (c/C)(1-e^{-6t})\,\operatorname{Var}_\mu u                \tag{5}
$$
in prediction error compared with retaining it. The first infimum with Haar input is computed by the self-adjoint heat kernel $P_t$. The first nonconstant eigenvalue of minus the product sphere Laplacian is three, by spherical harmonics with degrees $r$ and eigenvalues $r(r+2)$ on one sphere. For the variance comparison minimize the square against a constant. A disclosed independent erasure costs exactly $q_j\operatorname{Var}_\mu u$. Thus for all sufficiently small $q$ one can take $t=C'_\beta q\le1$ and change any set of these heat readings to independent erasures with probabilities at most $q$ without increasing prediction error. Change one channel at a time, conditioning on the other outputs in the current experiment. For countably many readings compare finite windows first, then use increasing projections on both sides. The comparison does not require uniform contraction for singular input priors.

In particular, if all sites within radius $R$ of $i$ are kept exactly and arbitrary independent holes of probabilities at most $q$ are allowed elsewhere, the mean squared error for $b_i$ is at most
$$
       C_\beta q\{a(R)+a(1/(C'_\beta q))+(1+R)^6\sqrt q\}.          \tag{6}
$$
Use (3) with both rows inside the ball, then (2). Extra heat readings on exact sites can be generated independently. Without the ball the bound is $C_\beta q$ by (2) and (5).

## 3. From scores to the actual conditional entropies

Fix a group $K$ of one or two sites, and let $D$ be any set of hidden sites off $K$, with $G=(K\cup D)^c$. For each fixed mask,
$$
 I(J_K;J_D\mid J_G)
 \le C_\beta\sum_{i\in K} E|b_i-E[b_i\mid J_K,J_G]|^2 .            \tag{7}
$$
Indeed compare the conditional densities of $J_K$ given $(J_D,J_G)$ and $J_G$. Their log derivatives are $b_K$ and $E[b_K\mid J_K,J_G]$ by differentiation of a marginal, also with infinite conditioning lists by the finite tilt formula. At fixed conditioning values the densities have ratio to Haar bounded in both directions by constants depending only on $\beta$. Bound divergence by chi-square and then use the Haar Poincaré inequality on the density ratio, transferring its variance and derivative integral through these bounds. This is (7). With $L$ also in the second slot the same proof uses $b_i'=E[F_i\mid J,L]$ in place of $b_i$ in the first term of the difference. The right side then has the additional cost $C_\beta \sum_{i\in K}E|b_i'-b_i|^2$ by orthogonality. Each square is $3 f(0)$ by [OP86](opposite86.md) and symmetry. With all other sites except $j$ exact, (7) and conditional Poincaré on $J_j$ give
$$
             c_{ij}\le C_\beta E\|D_j b_i\|_{\rm HS}^2 .           \tag{8}
$$

Choose $R=\lfloor q^{-1/24}\rfloor$. Let $B$ be the sites in this ball except $i$. Fix the holes in $B$ and let $K$ be those holes together with $i$. The cost in $h_i(q)-h_i(0)$ splits by first giving back the far holes and then the holes in $B$. For the second part, zero or one nearby hole gives exactly zero or $c_{ij}$, respectively. Two or more cost at most $C_\beta$ and have probability at most $C |B|^2 q^2$. Replacing the probability of each lone hole by $q_j$ costs in total at most $C_\beta |B|^2q^2$. The omitted pair sum costs $C_\beta q a(R)$ by (8).

For the first part enlarge the target to $J_K$ and apply (7) with just the far holes as $D$. With no nearby hole use (6). With one, the crude bound $C_\beta q$ on each score error suffices, since this case has probability at most $|B|q$. With two or more use the original one-site entropy bound. For $g_i$ adjoin the far holes to $L$ for an upper bound and use the labelled (7) for the first two cases. This proves (1), since $|B|\le C(1+R)^3$. Bounded ranges away from zero are covered by (8) and finite energy.

## 4. The single infinite plane

On the stationary plane define $h_i$ as above, and use in place of $L$ the decreasing intersection of the observations joined with all clean plane readings outside growing cubes. Call the gain $g_*(q)$ as in [AN76 (2)](annulus76.md). For fixed masks this field is contained in the observations joined with just the far holes. No additional score cost enters (7). Thus at **every** sufficiently small $q$,
$$
 \left|h_i(q)-h_i(0)-\sum_{j\ne i}q_j c_{ij}\right| + g_*(q)
 \le C_\beta q\left\{a(\lfloor q^{-1/24}\rfloor)
                   +a(1/(C'_\beta q))+q^{1/4}\right\}=o(q).        \tag{9}
$$
This uses (2) for that law. No assertion of a common modulus over all infinite states is needed. For homogeneous masks, [two-slab (1073)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md) therefore gives $\int_0^\epsilon g_*(q)\,dq=o(\epsilon^2)$, improving the quadratic estimate of [PL75](plane75.md). It leaves the integral on the rest of $[0,1]$ open. In particular this is not a proof of zero residual or an exponential rate.
