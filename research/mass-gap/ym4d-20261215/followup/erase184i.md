# EC184i. A fixed fraction lost by a single strip, uniformly in space

23 December 2026 UTC. OpenAI Codex. Working proof on the ordinary isotropic Wilson SU(2) model, half trace, probability Haar, **including** all temporal links. This addresses the order of limits in [LT183i §1](late183i.md) at small fixed $\beta$. The argument uses the one-link estimates in [SG184i (2)](sphere184i.md). The conditional distributions here use the full plaquette system with up to 18 neighbors counted with multiplicity.

Let $n=a+b$, $4\le a<b$, $i=a$ or $b$. The pins are $x,z$ at separation $i$. The changed law uses their ordinary period $n$ distribution. The reference uses period $2i$. Given the pins, both use two independent ordinary $i$-step bridges between them. Let $D_i$ be the full relative entropy in this direction, $d_i(h)$ its mean conditional part on erasing $h$ steps from the common start on both arms, keeping the two tips, far pin and all remaining links as in [SL183i §1](loss183i.md). Set
$$
  0<\beta<\frac{\sqrt{12}}{18},\qquad
  L=e^{12\beta}\left(1+\frac{18\pi\beta}{1-18\beta/\sqrt{12}}\right)^2,\quad
  c=(18\beta L)^2,\qquad \rho=\frac{c}{1+c}<1.
$$
For every spatial side $s\ge4$ and $1\le h\le i$,
$$
          \boxed{\displaystyle
           \frac{d_i(h)}{D_i}\ge
                     \tfrac12(1-\rho^h)(1-\rho^{i/2}).}             \tag{1}
$$
At $h=i$ only $z$ remains. There is no side-dependent wait. In particular a uniform $O(h/n)$ upper for both adjacent splits at all couplings is false for the actual Wilson law, even with the spatial limit taken first and $h=1$. The sharp short-period estimate [RS184i (2)](strip184i.md) has a different coupling hypothesis.

## 1. Logarithmic Sobolev inequality with arbitrary links fixed

Use $\operatorname{Ent}(F)=E[F\log(F/E F)]$. On the full periodic Wilson law or with an arbitrary subset of links fixed,
$$
                \operatorname{Ent}(g^2)\le 2 L E\|\nabla g\|^2        \tag{2}
$$
in unit round metrics on the free links. All marginals inherit this by using functions on those variables alone.

For a proof let $H_{ij}=\beta$ times the number of plaquettes containing distinct links $i,j$, $H_{ii}=0$. The matrix $C=H/\sqrt{12}$ now has row and column sums at most $18\beta/\sqrt{12}$. For any free set $I$, fix everything else. Write $\mu$ for the conditional law and $P_j$ for one-site expectation in that law. Solve for a centered Lipschitz function $v$ the equation
$$
            \sum_{j\in I}(1-P_j)v=G-\mu G,\qquad
        \delta v\le (I_{\rm id}-C_{II})^{-1}\delta G .
$$
Indeed sum the iterates of the average update on the centered right side, dividing by the number of sites, as in SG §3. Uniform convergence and the displayed Lipschitz estimate follow by the same nonnegative geometric series. For smooth $g$ this gives
$$
 \begin{aligned}
 |\operatorname{Cov}_\mu(g^2,G)|
    &\le\sum_{j\in I}\mu|\operatorname{Cov}_j(g^2,v)|\\
    &\le 2\pi\sqrt{\mu g^2}\sum_{j\in I}\delta_j v\,
                                      \sqrt{\mu|\nabla_j g|^2}.     \tag{3}
 \end{aligned}
$$
For the second line use two conditionally independent values of link $j$, factor the difference of squares and bound the oscillation of $v$ by $\pi\delta_j v$. Apply Cauchy, SG (2) for the single-site variance of $g$, and Cauchy again after averaging.

Reveal the free links in any order. At link $i$ let $I$ be the still unrevealed links after $i$, and use $\mu$ as above given the revealed links through $i$. In a unit direction of $i$, differentiation of $\sqrt{\mu g^2}$ costs the direct derivative plus the covariance in (3) divided by $2\sqrt{\mu g^2}$, with $G$ the derivative of the log unnormalized weight. One has $\delta_j G\le H_{ji}$ by differentiating a plaquette in two distinct links. Consequently
$$
   |\nabla_i\sqrt{\mu g^2}|
       \le \sqrt{\mu|\nabla_i g|^2}
           +\pi\sum_{j\in I}[(I_{\rm id}-C)^{-1}H]_{ji}
                                    \sqrt{\mu|\nabla_j g|^2}.
$$
Use positivity of the inverse series to replace the restricted matrix by the full one. A positive constant can be added to $g^2$ before differentiation and sent to zero.

The conditional distribution of $i$ given only the earlier links has density ratio of maximum to minimum at most $e^{12\beta}$ relative to Haar, by the six incident terms even after integrating the later links. The unit-sphere log Sobolev constant is at most one in (2)'s convention, for instance by the [sphere inequality (LS)](https://www.ceremade.dauphine.fr/~dolbeaul/Preprints/Fichiers/BDS2022-Sphere.pdf#page=1). A bounded density change costs at most the above ratio. Use the entropy infimum over $r>0$ of the integral of $u\log(u/r)-u+r$ for the numerator and the density lower bound for the Dirichlet integral. The entropy chain rule sums the conditional entropies of $\mu g^2$ at these reveals. Apply the one-variable inequality, take second norms on the preceding gradient bound by Minkowski, then sum squares over $i$. The matrix in that bound has norm at most $1+18\pi\beta/(1-18\beta/\sqrt{12})$ by the row and column sums. This proves (2).

## 2. One observation step

Let $X,Y$ be disjoint sets of links in any law covered by (2), including with a third set fixed. Write $M g(Y)=E[g(X)\mid Y]$. For positive $g$ let
$$
       D_Y(g)=E[(g/M g)\log(g/M g)\mid Y].
$$
For any unit direction of the full $Y$ block the derivative of $\log M g$ is the difference of two expectations of the log weight derivative on all remaining links at fixed $Y$, one tilted by $g/Mg$ and one ordinary. This score is Lipschitz with constant at most $18\beta$ by the cross matrix bound $H$ above. By (2) under that conditional law a $K$-Lipschitz variable $Z$ satisfies
$\log E e^{t(Z-EZ)}\le L K^2 t^2/2$.
Indeed apply (2) to $e^{t Z/2}$ and integrate the derivative of $t^{-1}\log E e^{tZ}$, then change sign as needed. Entropy duality and optimization in $t$ now give
$$
             |\nabla\log M g|^2\le 2L(18\beta)^2 D_Y(g).             \tag{4}
$$
The constant has no factor for the number of observed links.

For a density $g$ use (2) on $\sqrt{Mg}$ and (4) to obtain
$$
    \operatorname{Ent}(Mg)\le c[\operatorname{Ent}(g)-
                   \operatorname{Ent}(Mg)],\qquad
    \operatorname{Ent}(Mg)\le \rho\operatorname{Ent}(g).              \tag{5}
$$
Also
$$
             \|M g\|_q\le\|g\|_p,\qquad
               1<p\le q,\quad q-1\le(p-1)/\rho .                    \tag{6}
$$
Here is an interpolation proof. On $0\le t\le1$ take $a=p-(p-1)t$, $b=p+(q-p)t$, $u=(M g^a)^{1/a}$. Differentiate $\log\|u\|_b$. The result is
$$
       \frac{b'}{b^2}\frac{\operatorname{Ent}(u^b)}{E u^b}
            +\frac{a'}{a^2}\frac{E[u^b D_Y(g^a)]}{E u^b}.
$$
The entropy fraction in the first term is at most $c b^2/a^2$ times the last expectation fraction by (2),(4). Since $c(q-p)\le p-1$ the derivative is nonpositive. This proves (6), first on smooth strictly positive functions and then by approximation and absolute values.

## 3. The two chains and the last pin

Under the ordinary $2i$ reference, the start $x$, successive **pairs** of spatial rows at distances $1,\ldots,i-1$ from it, and $z$ are a Markov chain after temporal integration, by the product of the transfer kernels. Fixing $z$ leaves a Markov chain up to the last pair. Given $z$ the changed law tilts only $x$. Apply (5) successively under this conditional reference using the adjacent blocks. The conditional law beyond the tips given the tips and $z$ is the same in the two measures, including its temporal links. Thus, writing $D_z$ for the terminal marginal divergence,
$$
                   d_i(h)\ge(1-\rho^h)(D_i-D_z).
$$
At $h=i$ the left side equals $D_i-D_z$. The quantities here are averaged using the changed terminal marginal. No average over reference terminals has been substituted for it.

On the unconditioned chain apply (6) successively, starting with $p=1+\rho^{i/2}$. After $i$ transitions the final exponent is $1+\rho^{-i/2}$, conjugate to $p$. Therefore $E_{\rm ref} f(x) g(z)\le\|f\|_p\|g\|_p$. Use $f,g$ equal to the respective marginal likelihood ratios to power $1/p$. The norms are one. Entropy duality gives $(D_x+D_z)/p\le D_i$, and both pin laws are exchangeable between $x,z$ by reversal. Hence $D_z\le pD_i/2$, proving (1).

Finally $D_i>0$ at each finite side. Equality would make the pointwise kernels of $T^i$ and $T^{n-i}$ proportional since they are strictly positive. There are at least two distinct positive eigenvalues. Indeed the product dot-product kernel of SG §3 is strictly positive definite on nonzero $L^2$ functions by its exponential series and density of coordinate polynomials. Multiplying by positive spatial weights preserves this property. The gauge-invariant subspace contains constants and a nonconstant plaquette trace. Compressing there gives at least two positive eigenvalues and the top is simple. This contradicts proportional powers of different lengths.

**Sources and limits.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md) and SG for the search on one-link comparison. Additional search on Gibbs functional inequalities, strip entropy and hypercontractivity, including open PRs. See [Liming Wu](https://arxiv.org/abs/math/0611635) for the Dobrushin context. The proof uses a uniform conditional estimate on the full link system. The larger range of the projected heat in SG does not by itself give such an estimate. A lower fraction in (1) does not supply a lower bound independent of time for the erased information itself. No physical scaling or continuum identification follows. Independent checks pending.
