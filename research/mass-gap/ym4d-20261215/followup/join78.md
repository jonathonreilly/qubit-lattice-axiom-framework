# QJ78. A power bound for the conditional exterior in (824)

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof. Use [PL75 §1](plane75.md) and [two-slab][two] (500)–(506), (512)–(514), (708), (721)–(724). Compare the qualitative joining at (733)–(736), (824), and the exterior inversion at (699)–(701). Independent verification open.

## 1. Estimates

Use **any** stationary infinite Wilson Gibbs law at fixed $0<\beta<\infty$, including mixtures. In fine units write $X=X_0$ for the whole spatial plane and $Y_R$ for all links except those internal to the four-dimensional vertex cube of radius $R$ about zero. Write $P_{b,d}$ for all internal links in $[0,d]\times[-b,b]^3$ **excluding** the links of $X$. Integers $b,d\ge1$ suffice. For each $0<\eta<1$, $M=\log R$, suppose
$$
         d^2(1+b+d^2\log(2+M))^3\le M^{1-\eta}.
$$
Then for some $c_\eta>0$,
$$
 \boxed{\qquad I(P_{b,d};Y_R\mid X)\le C_{\beta,\eta} R^{-c_\eta}.\qquad}       \tag{1}
$$
At depth one we have, for $R\ge 8(b+2)$,
$$
 \boxed{\begin{split}
   I(P_{b,1};Y_R\mid X)&\le C_\beta e^{C_\beta(1+b)^3}R^{-1/40},\\
   I(X_S;Y_R\mid X_{S^c})&\le C_\beta e^{C_\beta(1+b)^3}R^{-1/40}.
 \end{split}}                                                                  \tag{2}
$$
Here $S$ is any sublist of spatial plane links internal to radius $b$, with complement in that plane. In particular (2) bounds $b_0^3(c_{b_0}-c_{b_0,R})$ of (824) by the same expression with $b=b_0+2$ for large $R$ relative to $b_0$. Shift the cube to the origin and enlarge the exterior if necessary. The exponent $1/40$ leaves slack. There is no assumption on a decay rate of $J(j)-s$ or on $s$.

## 2. Cost of sharing a distant record

Take an odd side $L$ comparable with $R/8$, a centered spatial cube $D$ of that side, $V=L^3$ and $Y=Y_{\lfloor R/2\rfloor}$. Put $k=4d+4$ and let $U$ be the positive half of the full strip over $D$ through time $k$, with entering plane omitted. Use base conventions of (724), including outward links. We claim, uniformly in the displayed size range and also for $d=1$,
$$
                   H(U\mid X,Y)\ge k V h_4-C_\beta k L^{5/2}.      \tag{3}
$$
For $m\in[\lceil\sqrt L\rceil,2\lceil\sqrt L\rceil]$ and large $L$ we have $m>k+1$. By conditioning on the full terminal plane $X_m$ and on an outside spatial collar of $O(m L^2)$ links,
$$
 H(U\mid X,Y)\ge H(U\mid X,X_m)-C_\beta m L^2 .
$$
Indeed in the open strip through $m$ the entering and terminal planes and these side links screen the inside from every further variable by the local Gibbs rule, just as in (736). One includes all outside links of incident plaquettes, disjoint from the inside list, and pays the conditional divergence bound per added link. No interior entry of this strip is read in $Y$.

By tiling, the conditional entropy per base with the **same whole planes** $X,X_m$ is bounded below by its spatial rate. That rate is
$$
              k h_4-J(m-k)+J(m).
$$
Use (723)–(724), subtracting the rate of information with the terminal plane before and after adjoining the strip. After adjoining it only the last plane $X_k$ is needed by (708). Since $J$ is nonincreasing and bounded, the sum of $J(m-k)-J(m)$ on the displayed interval is at most $C_\beta k$ by cancellation. Use one $m$ at or below the average. This proves (3).

Make a new raw strip law $\xi$ by drawing $(X,Y)$ and then two independent copies of the positive half conditional on this **same pair**, reflecting one copy to the negative half. Keep just the strip on $D$, with the common $X_D$. Its two half marginals, each including $X_D$, are exactly the original ones. They need not be independent given $X_D$. By (3),
$$
       H(\xi)\ge H(X_D)+2H(U\mid X,Y)
                     \ge H(X_D)+2k V h_4-C_\beta k L^{5/2}.
$$
Use the probability $Q$ of PL75 §1 with side $L$, half-width $k$ and actual square-root end factors. Each term of its log density lies entirely on one half with the common row allowed. Thus its expected log is exactly as on the original strip, including the normalizing constant. PL75 (2), with reference mass at most one, gives
$$
                        D(\xi\Vert Q)\le C_\beta k L^{5/2}.         \tag{4}
$$
This comparison charges no divergence for the auxiliary record itself.

## 3. Resample once and invert across the central plane

Let $w=2d$. Take disjoint internal patches extending in time from $-k+1$ to $k-1$ on spatial cubes of radius $l$, at least three sites apart and that far inside $D$. There are at least $c L^3/(1+l)^3$ such patches for the polylogarithmic $l$ below. Let $G$ be all remaining strip variables. Under $Q$, given $G$ the patch laws factor into the ordinary Wilson conditional probabilities. No end factor or wrap enters an interior conditional. In (4) condition first on $G$, then project the cost against the product conditionals onto the sum of the individual conditional divergences. This is a lower bound on the cost by nonnegativity of conditional total correlation. Some patch $S_*$ therefore satisfies
$$
 E_\xi D(\xi_{S_*\mid G}\Vert Q_{S_*\mid G})
                             \le C_\beta k(1+l)^3 L^{-1/2}.
$$
In the **marginal on this patch and $G$** replace its conditional by $Q_{S_*\mid G}$. Call the result $\widetilde\xi$. Pinsker gives TV error at most
$$
                       \epsilon_L=C_\beta\sqrt{k(1+l)^3}\,L^{-1/4}.           \tag{5}
$$
Resampling conditioned on all other patches as well would require a different estimate. In the law used here the patch, together with its immediate neighbors in $G$, has exact local Gibbs identities in the interior.

Center spatial coordinates on this patch. Compare $\widetilde\xi$ to the original Wilson law in strips starting at time $-d$. Write $D_j(r)$ for the $L^2$ norm of the signed density difference against product Haar on all internal links of the strip of width $j$ and spatial radius $r$. In the original joining $\xi$ the width-one strip, ending at $-d+1\le0$, has precisely the original law. Thus by (5), whenever the needed links and neighbors lie inside the patch,
$$
 D_1(r)\le C e^{C_\beta(1+r)^3}\epsilon_L^{1/2},\qquad
 D_j(r)\le C e^{C_\beta(j+1)(1+r)^3}.
$$
These follow by the finite Gibbs bound for both laws after resampling. The difference satisfies the hypotheses used to derive (501)–(504) and (512) locally. Both densities have the same conditional Wilson factors at the two arrays being eliminated, and both are invariant under independent gauges at the newly reached vertices because all incident links are internal. There is room to read each extra tangential neighbor and the next time step. The signed density may be used directly by linearity of removing the common factors. No translation invariance, conditional independence of the two halves, or gauge action on the passive record is required after resampling.

For (1) choose $l=b+6+\lceil C_1 w^2\log(2+M)\rceil$ with $C_1$ large enough for (514). The norms used have widths at most $2w$ and radii at most $l-3$. The time interval from $-d$ through $-d+2w$ lies strictly inside $[-k+1,k-1]$. The size hypothesis gives $(1+\beta)w^2(1+l)^3\le M^{1-\eta/2}$ eventually, as in (506). In (512)–(514) floor the log at $-M$. The initial width has log norm at most $-M/8+o(M)$, all others at most $o(M)$. The symmetric walk from width $w$ reaches width one with probability at least $1/4$ within its radius budget. Total additive error is $O_\beta(w^2(1+l)^3\log(2+M))=o(M)$. Thus $D_w(b)\le e^{-M/32+o(M)}$.

At $d=1$ one can instead take $l=b+8$ and use (500) directly with $\epsilon=1/2$,
$$
 D_2(b)\le e^{C_\beta(1+b)^3}D_1(b+1)^{1/4}D_3(b+1)^{3/4}
                 \le C_\beta e^{C_\beta(1+b)^3} R^{-1/32}.        \tag{6}
$$
The polynomial in $1+b$ has been absorbed. For this estimate we may suppose $(1+b)^3\le\log R$ since beyond this range (2) follows by the single-link bounds after enlarging the exponential constant. Bounded $R$ in both results is harmless.

Restore the original joining on this central window at TV cost (5). The joint law of the positive local record $P=P_{b,d}$ and the reflected negative record under $\xi$ differs in TV from their ordinary joint law by at most
$$
     \Delta=R^{-1/32+o(1)}\quad\text{in (1)},\qquad
     \Delta=C_\beta e^{C_\beta(1+b)^3}R^{-1/32}\quad\text{in (6)}.  \tag{7}
$$
All comparisons in this paragraph refer to the chosen patch center. In its coordinates the translated original $Y$ contains $Y_R$ since the displacement is less than $R/4$. This inclusion is used **after** estimating the gain from the record shared in the joining.

## 4. What two copies measure

Write $f_{X,Y}$ and $f_X$ for the conditional densities of $P$ against the $N$-fold product Haar measure, where $N\le C d(1+b)^3$ is the number of links. For a real orthonormal finite family $\phi_i$ on that product, the two-copy identity is
$$
 \sum_i E\langle f_{X,Y}-f_X,\phi_i\rangle^2
   = (E_\xi-E_{\rm original})\sum_i\phi_i(P_+)\phi_i(P_-).
                                                                         \tag{8}
$$
Indeed conditional on $(X,Y)$ the two draws under the joining are independent. Under the original law use (708) conditional on $X$. The cross term uses the actual tower property.

Take the subspace of real polynomials in the quaternion coordinates through total degree $4m$. It is invariant under independent link left translations. Thus its projection kernel has constant diagonal equal to its dimension $D_m$, and absolute value at most $D_m$ everywhere by Cauchy. Moreover $D_m\le {4N+4m\choose 4N}$. Both conditional densities are mixtures of normalized exponentials with polynomial exponents of degree at most four bounded by $C_\beta N$, by conditioning on the remaining links. Taylor truncation in the exponent through order $m$ costs at most
$$
               e^{C_\beta N}(C_\beta N/(m+1))^{m+1}
$$
in sup norm. Take $m=\lceil M\rceil$. By (7)–(8) and the lower bound $f_X\ge e^{-C_\beta N}$,
$$
 I(P;Y\mid X)\le e^{C_\beta N} E\|f_{X,Y}-f_X\|_2^2
      \le C e^{C_\beta N}
           \left[D_m\Delta+(C_\beta N/(m+1))^{2(m+1)}\right].      \tag{9}
$$
In (1), $N\log(2+M)=o(M)$, so this proves the power bound. For (2), for every $\delta>0$ we have $D_m\le C_\delta e^{\delta M+C_\delta N}$ by bounding the binomial with the binomial expansion at a sufficiently small fixed argument for the $4N$ term. Also $(C_\beta N/(m+1))^{2(m+1)}\le e^{-M+C_\beta' N}$ by maximizing the ratio after an exponential penalty in $N$. Choose $\delta<1/32-1/40$. Decrease $Y$ to $Y_R$ in (9) and use stationarity of the original law for the translated center. This proves (1) and the first inequality of (2).

## 5. Missing links in the separating plane

Let $W=X_S$, $B=X_{S^c}$. Let $T$ contain all off-plane links in plaquettes incident to $W$. By (708) the two sides of $T$ are independent given $X$, so
$$
 I(T;Y_R\mid X)
    \le I(T_+;Y_R\mid X)+I(T_-;Y_R\mid X)
                         + I(T_+;T_-\mid X,Y_R).
$$
In fact the last term is zero. $Y_R$ consists of a sublist of $X$ and separate sublists in the two open halves, so independence persists. Use the two orientations of (2)'s first line at radius $b+1$. The Gibbs rule makes $W$ conditionally independent of $Y_R$ given $(B,T)$. The conditional channel to $W$ has density at least $\alpha=e^{-C_\beta|S|}$ against probability Haar on $W$. At fixed $B$ it is a mixture with weight $\alpha$ of a fresh Haar draw and with the remaining weight of another channel from $T$. Revealing the independent choice and using data processing gives
$$
       I(W;Y_R\mid B)\le (1-\alpha) I(T;Y_R\mid B).
$$
But $I(T;Y_R\mid B)=I(W;Y_R\mid B)+I(T;Y_R\mid X)$ by the conditional independence just proved. Moving the first term to the left proves the second line of (2). This quantitative removal of a finite part of the plane avoids any claim of uniform equivalence of product measures on infinite sets.

The same bounds hold after projecting the exterior to arbitrary readings. They control the conditional information in (824) at growing radii through a sufficiently small multiple of $(\log R)^{1/3}$ in (2). The cost still grows exponentially in the volume of the protected cube. An exterior at a fixed multiple of the cube size can carry the full residual rate as in (823). No conclusion on $s=0$ or the positive physical edge follows.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
