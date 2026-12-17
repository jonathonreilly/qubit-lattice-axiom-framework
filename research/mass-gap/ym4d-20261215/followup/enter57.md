# EN57. The two joins after integration and the initial information cost

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead57 with the affinity observation of critic57. Same-family working arguments. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round57.md). No independent or formal verification, empirical claim or framework axiom.

## 1. The assignment at a fixed duration

Use [BS56 §§1–2](bounded56.md)'s two independent ordinary circles of the isotropic pure Wilson SU(2) action in four dimensions. The link prior is probability Haar. Write $H_p=1-\operatorname{Re}U_p$ using half trace and keep action constants in $Z_M=\operatorname{Tr}T^M$. The two wall records have joint law $P$ and the two possible displayed assignments have densities $P_+,P_-$. Under the equal mixture let $u,v$ denote the two **integrated** seam weights of [SC56 §1](cost56.md). In each assignment independently integrate both open paths in each circle and the four missing seam crossings. Their open normalization products are identical, including any common tree factors. Consequently $u/v=P_+/P_-$ pointwise. Let $p_M=Z_{2M}/Z_M^2$, and use BS56's wall costs $a_*,b_*$. Then
$$
 e^{2a_*}p_M+2b_*\ \ge\ A
   = E_{\rm display}\operatorname{sech}\!\left(\tfrac12\log(u/v)\right)
   \ \ge\ \max\{(1-\delta)\operatorname{sech}(t/2),\ e^{-2I}\}.       \tag{1}
$$
Here $\Pr_{\rm display}(|\log(u/v)|>t)\le\delta$ and $I$ is the mutual information of the two records under **one** thermal circle, in nats. The left inequality is the $r=2$ switch in BS56 (4). The identity is pointwise since $A=\int\sqrt{P_+P_-}$. For the information bound, the pointwise square-root kernel $Q=\sqrt{P}$ has operator norm at least the affinity to the product of its marginals by testing their square roots. This affinity is at least $e^{-I/2}$ by Jensen. Thus $A=\operatorname{Tr}(QQ^*)^2\ge\|Q\|^4\ge e^{-2I}$. Also
$$
     \mathcal D\le 2(1-e^{-2I}),\qquad
     (1+x_M)^{-1}\ge e^{-a_*}(e^{-I}-b_*)                              \tag{2}
$$
by the norm comparison of BS56 §2, where $x_M=\operatorname{Tr}(T/\|T\|)^M-1$.

For spatial side $4M$ put $s=1/\sqrt{44}$ and $c=(1+s^2)/(1+s)^2$. With vanishing wall prices, any **strict** limiting lower on $A$ above $c$ suffices for [FI56 (1)](fixed56.md). For example $t=6/5$ and $\delta=1/16$ suffice. So does $t=4/5$ and $\delta=3/20$. These relax the previous allowance $4/5,1/16$. Equation (2) allows $\limsup I<\log(1+s)$. These are open tests. For a collapsing bit the purity is at most $1/2+o(1)$, even at vanishing stationary mass. A mode of lattice frequency $1/n$ has purity $\tanh(1/8)$ on this shape. Both fail (1)'s required lower. For a fixed positive physical energy bit choose sufficiently long fixed physical time and read the opposite full rows. They give $A=p_M$ as in BS56 §5 and pass. Correction to the first version. Both absolute tails and the hyperbolic secant have the **same** expectations under the straight assignment alone, the crossed one alone and the displayed mixture, since interchanging the second records negates the log odds. Selecting favorable records can change the expectation. See [CP57 §5](critic57.md) for sharper allowances and a rounding counterexample.

## 2. A Wilson upper before propagation

For $\beta\ge2$, $n\ge4$, $M\ge4$, set $V=Mn^3$, $c_V=62+6\log\beta/V$. On the same ordinary circle let $Y$ be a complete spatial row and $X$ the two neighboring **spatial** rows. Then
$$
 I(Y;X)\le B=(2n^3+1)\log(12e^3)+
                 2(n^3-1)\,2c_V+\tfrac92\log\beta .                 \tag{3}
$$
In particular this is $O(n^3+\log\beta)$ without a factor $\log\beta$ in front of the whole area. Temporal links remain integrated. A wall or any subset of the links of a closed time segment $W$ and its two adjacent outer rows $X_1$ satisfy $I(W;X_1)\le 2B$ when the segment has at least one step and the two outer rows are distinct. This estimated area remains far above (1)'s required scale.

To prove (3), keep any rooted spatial spanning tree. The tree values on $Y$ are product Haar even given $X$, by integrating the temporal links and applying vertex gauges on $Y$ alone, with the root gauge fixed. Reveal the remaining $2n^3+1$ links one by one in the original coordinates. Their conditional densities are mixtures of single-link conditionals given the rest, with six staples. Each is at most $12 e^3\beta^{3/2}$ because the maximum tilt magnitude is $6\beta$ and the geodesic ball of radius $\beta^{-1/2}$ about the peak has Haar mass at least $\beta^{-3/2}/12$ and relative density at least $e^{-3}$. Thus the mean divergence of the conditional row from row Haar is at most $(2n^3+1)\log(12e^3\beta^{3/2})$.

For the marginal divergence use [H17's triangular coordinates](heat17.md) in three dimensions. There are $2(n^3-1)$ distinct spatial plaquette actions whose joint Haar reference law is product. In a layered gauge, the nonwrap mixed faces recover successive transverse links, the wrap faces above the base tree recover the wrap links from one root value and the construction recurses at the base. At each step a fresh Haar variable appears once, up to inversion and translations. The three untested windings are why a logarithmic remainder remains. Each face has $E_{\rm thermal}\beta H_p\le 2c_V$ by [RC55 §3](rare55.md) or directly by translation invariance, nonnegativity and $\log[Z(\beta/2)/Z(\beta)]\le c_VV$ followed by Jensen for the *sum*. Also $E_{\rm Haar} e^{-\beta H_p}\le\sqrt{2/\pi}\beta^{-3/2}$ by integration against $2\sqrt{2h-h^2}/\pi$. Test the marginal divergence with $-\beta$ times the sum on those faces. Its lower bound is $2(n^3-1)(\tfrac32\log\beta-2c_V)$. Subtracting proves (3).

For two distinct segment ends the exterior depends on the segment only via its two spatial end rows $Y_1,Y_2$. Their conditional law given the two outer neighbors is separately gauge invariant on each row. The same tree and cap argument bounds their joint conditional divergence and the disjoint Haar plaquette lists add in the marginal lower bound. This proves the stated $2B$ bound, including under restriction of the observations by data processing. Do not condition on missing exterior time links during the tree cancellation.

[Replay](enter57.py) · [output](ENTER57.txt). The next step is to charge transmission from the first to the last pair of enclosing rows. At $M=2r$, $Y$ a full row, and $X_r$ its opposite, the kernel $\sqrt{P(Y,X_r)}=T^r/\sqrt{Z_M}$ gives $\log(1+x_M)\le I(Y;X_r)$ directly. This choice needs no wall errors.
