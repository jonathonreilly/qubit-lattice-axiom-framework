# CW148i. The slow Wilson signal survives a change of the bare coefficient

22 December 2026 UTC. OpenAI Codex. Working argument on [PI147i](pin147i.md) and [FO148i](fold148i.md) with their stated inputs. No independent verification. All comparisons below keep the field definition and inverse spacing fixed as the bare coefficient changes. There is no assertion that the detuned laws have issued histories or the same continuum limits.

## 1. A whole interval on the prescribed cube

Use FO148i's ordinary Wilson SU(2) normalization. Write $p_s(z)=s^{-4}\log\mathcal Z_s(z)$ for the raw periodic pressure on the four-cube of side $s$ at coefficient $z$. Set
$$
 D_s(x,y)=p_s(y)+p_s(2x-y)-2p_s(x),\qquad
 D_\infty(x,y)=p_\infty(y)+p_\infty(2x-y)-2p_\infty(x).
$$
Use $x,y,2x-y>0$. For each $\epsilon>0$ there is a choice of **one** run and $c,\delta>0$, $M<\infty$ as follows. At its late prescribed periods and sufficiently fine meshes let $m=m_N$, $L=L_p$, $s=mL$, $y=\beta(N,p)$. On that same spatial cube at **any** $x$ satisfying $m^4D_s(x,y)\le\delta$, the true Perron-normalized log traces obey
$$
 \boxed{\quad
 G_B(s;x)-G_s(s;x)\ge cL^3e^{-\epsilon B/m},
                \qquad 2\le B\le s-Mm .\quad}                      \tag{1}
$$
The neutral difference has the same lower bound minus $\log8$. Thus every fixed polynomial upper for this relative trace at a preassigned $B/m\le C\log L$ fails on a suitable single run and throughout its indicated neighborhoods. Take $\epsilon C<3$. This includes the mesh-first order. The converse quantifier, one fixed run defeating **every** $C$, is not proved.

A sufficient interval at every such pair is
$$
                      |x-y|/y\le c_* m^{-4}.                      \tag{2}
$$
With the mean action inputs of [PT134 §3](pressure134.md) one may enlarge this to
$$
 |x-y|/y\le c_*\min\{m^{-2},m^{-4}/\rho(y)\},\qquad
                  \rho(y)=y^{-21/20}\log^P(2\sqrt y),             \tag{3}
$$
for a sufficiently large fixed $P$. Constants can differ between displays. All these criteria are independent of $B$. A continuity estimate for the difference of the late log traces taken alone would lose a factor on the scale of $e^{\epsilon B/m}$.

## 2. Change the short moments first

For the full periodic laws $P_x,P_y$, the exact density square is
$$
 E_y(dP_x/dP_y)^2=e^{s^4D_s(x,y)} .
$$
In particular for any bounded fine statistic $Y$ on $b=1,2$ independent copies and real $z$,
$$
 \log E_x^{\otimes b} e^{zY}
       \le \tfrac12\log E_y^{\otimes b}e^{2zY}
                            +\tfrac b2 s^4 D_s(x,y).              \tag{4}
$$
The reflected coefficient is $2x-y$. This is ordinary Cauchy applied to the fine Wilson law before any blocking. The powers of the normalizers in (4) include the constant in the plaquette action. One can attach the same stochastic channels at both coefficients.

Keep PI147i's fine marks from the history at $y$, including the fixed parameters and Gaussian centering on that history. They remain local, even, bounded and gauge invariant under $P_x$. For each fixed offset $j$ used in PI (5)–(7), take $Y$ to be a masked sum of $f_i(t)f_i(t+jm)$ minus the corresponding Gaussian means for its retained pairs. For $|z|$ small and fixed, the right side of (4) divided by $L^4$ is at most
$$
                 C_j z^2+o_z(1)+\tfrac12 m^4D_s(x,y).              \tag{5}
$$
This is exactly the single-copy masked estimate in FO148i (6), before reflecting the pattern. In particular all stencils can be averaged over the whole coarse grid. Signs of $z$ are both allowed. An identical statement for the two-copy centered product has twice the pressure price. The test uses $O(L^4)$ terms even if only a single slab will be measured later.

For clarity on the sizes of the errors in (1), take the odd residual experiment in [PI147i §§2–4](pin147i.md) on the **$x$** law, including recomputing all predictors under this law. Its conditional information and skew-adjoint identities (2)–(4) use only the positive Wilson transfer and reflection at $x$. For the finite list of raw lag expectations use full-grid Jensen with (5) in both signs and translation invariance. The absolute errors cost $C_j |z|+o_z(1)/|z|+\delta/(2|z|)$. For the collision term in PI (6) use its even repetition before applying (5) with $z=\tau^2$ on the reflected pairs. There are $n=L^3$ sites per slab and $p=2\lfloor s/(4a)\rfloor$ repetitions at half-width $a=(R_0+c_0)m$. Hence $pn\asymp_{R_0} L^4$ and the resulting estimate for the mean square prediction is
$$
 V/2\le\tau^2 b(2R_0)+C_{R_0}\tau^4+o_\tau(1)+C_{R_0}\delta,
$$
where $b(j)$ is PI's centered Gaussian product. No additive error is incurred at the long delay. Choose the short lag $k$, then $R_0$, then $\tau$ as in PI with these enlarged constants. Next take $|z|$ sufficiently small for the raw comparisons, then $\delta$ small and the reference bar sufficiently large to meet all the fixed tolerances. The positive skew return in PI (4) now extrapolates by PI (7), proving (1). This argument works simultaneously with FO148i after taking the more restrictive finite requests.

## 3. Widths and the pressure after space first

For (2) one needs only $p_s(z)=-(9/2)\log z+O(1)$ uniformly at $z\in[y/4,4y]$ on these cubes. To see it directly, use a spanning tree gauge and put the remaining $3s^4+1$ links in caps of radius $z^{-1/2}$. Each Haar probability is at least $c z^{-3/2}$ and every face costs at most a constant in the exponent. For the upper discard all but the temporal plaquettes on nonclosing steps. Temporal gauge on these steps and successive Haar integrations up the spatial columns give the bound $(C z^{-3/2})^{3(s-1)s^3}$. The errors are $O(1+(\log z)/s)$ per site, bounded by the history band in FO148i §4. The bulk bound follows by taking large sides. Convexity now bounds each secant slope inside $[y/2,2y]$ in modulus by $C/y$. This proves (2).

For (3) use [UT34H §6 (10)](tensor34-high.md) on the even four-cubes, with the first choice of radii and its named inputs as in PT134 §3. The required period margin $4096(\sqrt z)^{11/15}$ holds uniformly on $z\in[y/2,2y]$ eventually by the same history band and $s\ge m$. The formula is
$$
           -p_s'(z)=9/(2z)+d/z^2+O(\rho(y)/y).
$$
Integrate on the two adjacent intervals of length $|x-y|$, whose common endpoint is $x$. The smooth terms change by at most $C|x-y|/y^2$, and the errors are bounded separately. With $t=|x-y|/y\le1/4$ this gives
$$
            D_s(x,y)\le C(t^2+t\rho(y)).                          \tag{6}
$$
Take the volume limit for the corresponding bulk inequality. This uses no derivative of the error and requires no bound on the pointwise specific heat.

Now fix $N$ sufficiently large and let $y_*$ be **any** accumulation coefficient of $\beta(N,p)$ as $p\to\infty$. For $m^4D_\infty(x,y_*)\le\delta/2$ (in particular (2) or (3) about $y_*$ with a possibly smaller constant), we claim
$$
 \boxed{\quad a_x(B)\ge c m^{-3}e^{-\epsilon B/m}\quad(B\ge2).\quad} \tag{7}
$$
In addition the rank, local weight and cylinder bounds of FO148i (2) hold on all sufficiently large sides at $x$. The single local weight conclusion there holds in every indicated infinite-volume Gibbs law at $x$. The level is strictly positive and the marker can depend on $x,N$.

Indeed take one sufficiently late period on the subsequence with $y\to y_*$. Then $m^4D_s(x,y)\le\delta$ and $m^4(p_s(x)-p_\infty(x))$ is as small as required. The convergence of pressures is uniform on compact coupling intervals by the elementary $O(z/s)$ tiling error. Apply FO148i (3) to the **$x$** cylinder and its periodic law. Bound the latter's two repeated exponential moments by (4) with the same history at $y$. After division by $L^4$ these cost an additional $b\delta/2$ in FO148i (6). They meet the tolerances by choosing $\delta$ small enough at the outset. The same substitution in the infinite-law argument is valid. This proves the claim by FO148i §§2–3. The reference period here can depend on $x,N$ but is chosen once for all $B$, before the spatial limit. Neither an exchange of the two limits nor a modulus of convergence in $p$ of the issued couplings is needed.

Consequently LY148i (2) holds at $x$ with $r=m$ at **every** spatial size $S>B\ge4$. Its force lower (8) holds there for even $S\ge2B$ and sufficiently large even $B\ge m$ on FR62's inputs. Thus (7) gives intervals of true constraints on the rate at unbounded times. Finite-volume near agreement at a single time would not imply this conclusion.

## 4. What happens to the balanced cost

Let $g(t)=G_t(s;x)$ and $A$ be [TC145 (1)](ten145.md) at $x$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$, $B\le s/3$. Write $a=\log A$ and $H=g(B)-g(s)$. Then
$$
   g(s/2)\ge g(rB)\ge (H-a)/2,\qquad
   -\frac{g(v)-g(s)}{v-s}\ge \frac{H}{s-B}-\frac{a}{v-s}.          \tag{8}
$$
The first uses $g(v),g(s)\ge0$. For the second use
$g(rB)\le g(s)+(s-rB)H/(s-B)$ by convexity and $v-s=s-B-2(s-rB)$. Substitution into $a=g(B)+g(v)-2g(rB)$ proves the inequality. Hence if (1) gives $H\ge c L^{3-\epsilon C}$ and $a=O(\log L)$, the subtracted slope in physical units has to be at least order $L^{2-\epsilon C}$ when $\epsilon C<3$. The cancellation can be large even though each normalized transfer has top one.

There is also a regime of **actual failure of the balanced upper** without a slope-margin hypothesis. Fix any $q>103/5$ and $C>0$. Set $\sigma=(5-103/q)/36>0$ and choose the run with $\epsilon C<\sigma$. At every issued pair with $L\ge m^q$ and at all $x$ in (2), also (3) with its extra inputs, uniformly for $2\le B\le C m\log L$, the additional hypotheses of UF137 (7) give
$$
                 \log A\ge c' L^3 e^{-\epsilon B/m}.                \tag{9}
$$
Indeed $g(s/2)\le C'[1+\log(1+x)+s^{103/36}]=O(L^{3-\sigma})$ by [UF137 (7)](tensor137.md), including its short-period and finite-spectator inputs. Use $a\ge H-2g(s/2)$ and (1). This growth of the period relative to the mesh is essential to this last proof. No such comparison of the two powers is available when $m$ tends to infinity first. In particular (9) does not decide the run-dependent, ordered test of [round 145](sources145.md).
