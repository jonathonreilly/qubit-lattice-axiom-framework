# VP204b. The two-factor blocks force cancellation on the Wilson law

26 December 2026 UTC. Use the ordinary finite isotropic Wilson SU(2) tori of [RJ204b](jets204b.md), probability Haar, all temporal links integrated, both spatial halves and the transfer's own Perron divisor. Keep $V=s^3$, $M_t=Vt$, $r=\sinh(x)/8$, $X=\operatorname{arsinh}(8\beta)$. This is a working obstruction on the stated **Wilson** inputs. It concerns a proposed way to bound a sufficient test. It implies neither a gap nor gaplessness.

The sign control of [OS204b §3](outside204b.md) makes every star depend on the same bit. Here the large term occurs on the actual exterior law, **after centering, summing all positions, retaining the period signs and grouping by the number of nonempty logarithm factors**. It occurs already in a window of large coupling far from the seed at zero.

## 1. Variance retained by the exterior

Use the selected links of [RJ204b (2)](jets204b.md), and let $Y$ be all the other links. Denote
$$
 v_t(x)=\operatorname{Var}_{\nu_{t,x}}(\partial_z U(0,Y))
        =r'(x)^2\operatorname{Var}\big(E[X_t\mid Y]\big),
 \qquad I_\beta=[\beta/2,3\beta/4].
$$
For $t=B,2B,3B$ and all sides sufficiently large at each $\beta$, under the finite pressure estimate of [SQ160i §5](pressure160i.md) and the block score calculation of [HS203 (2)–(4)](outside203.md),
$$
 \frac1{|I_\beta|}\int_{I_\beta}
            \left|\frac{v_t(x(r))}{M_t}-3\right|\,dr=o(1)
                  \qquad(\beta\to\infty).                              \tag{1}
$$
No convergence of derivatives in the thermodynamic limit is required.

**Total variance.** Put $S=r(6M_t-X_t)$, $p(r)=M_t^{-1}\log\int e^{-S}$. Then $r^2p''=\operatorname{Var}(S)/M_t$. The exponential input to the HS203 block calculation holds on these finite tori by [UT188i (2)](uniform188i.md) in each orientation. Tile by disjoint interiors of integer four-cubes of side $l=\lfloor\sqrt{\beta}\rfloor$, leaving strips of width below $l$ in each direction. Take the shortest side at least $\beta^2$. Each block score $D_j$ of HS203 differentiates only links off its boundary faces. Thus $E D_j=0$, $E[D_j S]=E B_j$ in the notation of HS203, and $E[D_jD_i]=0$ for $i\ne j$. Indeed every plaquette used by a score stays in its own block, and no derivative in another score acts on its links. The finite integrations by parts are unchanged. Writing $W=\sum D_j$, use $E(S-ES-W)^2\ge0$ and the two moment inequalities in HS203 (4). The covered fraction is $1-O(l/\beta^2)$, so
$$
                  r^2p''(r)\ge 9/2-O(\beta^{-1/2}\log\beta).
$$
For the upper in mean, SQ160i §5 gives $p(r)=c_0-(9/2)\log r+\kappa/r+O(r^{-2+1/4})$ also at $r\pm1$ for all the lengths used here. By convexity both unit secants give $p'(r)=-(9/2)/r+O(r^{-2+1/4})$. Integrating by parts in $\int_{I_\beta}r^2p''(r)\,dr$ gives $9|I_\beta|/2+o(\beta)$. This proves convergence in mean absolute deviation.

**Conditional variance.** Given $Y$, every selected link has its own tilted sphere distribution. Hence
$$
 E\operatorname{Var}(S\mid Y)=
             \sum_e E\big[(ra_e)^2(\log\phi)''(ra_e)\big].
$$
The summand function of $w=ra_e$ is bounded on $[0,\infty)$ and tends to $3/2$. In fact it is the variance of $u=w(1-U_0)$ under the tilt, with density proportional for $w>0$ to $e^{-u}\sqrt{u(2-u/w)}$ on $0<u<2w$. Use dominated convergence for its first two moments, giving the gamma law of shape $3/2$, and continuity for bounded $w$. If $a_e<3$, the sum of the six incident deficits is greater than three on every completion. The one-face exponential bound makes its probability $O(e^{-r/4})$. Thus the last display is $(3/2+o(1))M_t$ uniformly. Total variance and $r'^2/r^2=1+O(\beta^{-2})$ prove (1). There are $M_t$ selected links, not $4M_t$.

## 2. The surviving positive term

Center the full analytic increment, $Z_t=U(z,Y)-E U(z,Y)$, at each $x$. This preserves every order $q\ge2$ in (3) of RJ204b. Define
$$
 L^{[\ell]}_{t,k}=\frac{(-1)^{\ell-1}}{\ell}
              [z^k]\big(E e^{Z_t}-1\big)^\ell .
$$
For even $k=2\ell$, because $E Z_t=0$ the unique contribution has two factors of first degree per expectation. It is of order $q=k$ and equals
$$
                 L^{[\ell]}_{t,k}=
              \frac{(-1)^{\ell-1}}{\ell}(v_t/2)^\ell.                \tag{2}
$$
In particular it survives the low-order cut in RJ204b at all sufficiently large sizes for fixed $A$. The signed contribution after the two periods are compared is
$$
                P_k(x)=\frac{2L^{[\ell]}_{B,k}-L^{[\ell]}_{2B,k}}
                                 {V A^k}.
$$
Fix $C_*>0$, large $\beta$, $m>1$, $A>0$ with $D=eA$ and $DX\le\log m$. Take $s=mL$ and $B\sim C_*m\log L$ as $L\to\infty$ at this cutoff. On a subset of the $x$-window corresponding to $I_\beta$ of length bounded below independently of $L$,
$$
           k(x)\equiv0\pmod4,\qquad
           P_{k(x)}(x)\ge \exp(c_{m,\beta,A,C_*}B^2).                \tag{3}
$$
To see this, restrict to $k\equiv0$ and $1/4< b(x)-k<3/4$ where $b=4B e^{-Dx}$ as in RJ204b. The selected fraction of any fixed interior interval tends to $1/8$, by the substitution $dx=-db/(Db)$ and grouping adjacent blocks of length four. The $x$-window has length tending to $\log(3/2)$ as $\beta$ grows and $dx/dr\asymp 1/\beta$ there. By (1) one can simultaneously require $2.8< v_t/M_t<3.2$ for all three periods outside a set of length $o_\beta(1)$. Take $\beta$ large first and then the sides sufficiently large. We have $v_{2B}/v_B>1.7$ and $\ell$ even. Thus $P_k\ge(v_{2B}/2)^\ell/(2\ell V A^k)$. Now $k\asymp_{m,\beta,A} B$ and $\log V\sim3B/(C_*m)$. This proves (3). For the symmetric three-period difference take instead $k\equiv2\bmod4$. Then $\ell$ is odd and $v_{3B}/v_{2B}>1.3$, so the last term dominates with positive sign.

Discounting by $e^{-O(B)}$ cannot pay this cost. Even an ordered integral over $k-1$ intermediate points with the decreasing derivative-order cutoff cannot do it. For $x$ as in (3), the interval from $x$ to $x+1/(16D k)$ stays inside $[x,X]$ with order at least $k$, for large $B$. Its ordered simplex alone has volume $(16D k)^{1-k}/(k-1)!$. Multiplying (3) by this volume and $k! A^k$ still leaves $\exp(c' B^2)$. Removing the terms of OS204b (3) in this group costs at most its absolute bound (4), by the same counting proof. Thus even taking positive parts only **after** summing over all positions and both periods, but separately at each $\ell$, fails. For the desired upper on the positive part outside the sum, the remaining groups must cancel this large positive term or have a comparably large negative contribution.

**More groups if one splits by $(q,\ell)$.** Keep the same $k$ and $q=k$, and let $Z$ be the real centered first derivative on one exterior of variance $v=v_t$. The coefficient of a product of $\ell$ centered moment series uses
$
 E e^{w Z}-1=(v/2)w^2 E e^{w U Z^*},\qquad
 dP_{Z^*}(y)=y^2\,dP_Z(y)/v,\qquad dP_U(u)=2(1-u)\,du\quad(0<u<1)
$
with independent variables on the right. This is Taylor's integral remainder. For $h=k/2-\ell\ge0$, the magnitude before the logarithm factor $1/\ell$ is
$
 (v/2)^\ell E\Big(\sum_{i=1}^\ell U_i Z_i^*\Big)^{2h}/(2h)!
$
with independent copies. For $h>0$ the moment is at least $(\ell v/18)^h$ since $\operatorname{Var}(U)=1/18$, $E[(Z^*)^2]\ge v$ and even moments dominate powers of the variance. It is at most $(C_\beta\ell M_t)^{2h}$ from the bounded first derivative. On the set in (3), the ratio of the $2B$ term to the $B$ term is thus at least
$
                    1.7^\ell/(C_\beta\ell M_B)^h .
$
For every even $\ell$ with $0\le h\le c k/\log M_B$ and sufficiently small absolute $c$, this tends to infinity at fixed parameters. The positive lower (3) persists with a smaller constant. Indeed $(2h)!$ costs at most $\exp(O(k\log k))$ and $\ell\asymp k$. This argument takes $q=k$ separately. It would not justify a claim on the sum over $q$ at a smaller $\ell$.

## 3. Exact subtraction and the remaining test

With $W_t(z)=E Z_t^2$ (the analytic square, without conjugation), use
$$
 \log E e^{w Z_t}
       =w^2 W_t/2+\log E\exp(w Z_t-w^2W_t/2).                       \tag{4}
$$
The inner expectation on the right starts with $1+O(w^3 z^3)$ in the sense that all nonconstant terms have degree at least three in each variable. At $q>2$ this exactly removes the groups with more than $\lfloor q/3\rfloor$ **outer** logarithm factors, including the obstruction (2). It does not reduce the count of draws for computing the compensating moments. For example at fourth order the remaining coefficient is $E Z_t^4/24-W_t^2/8$. Replacing $W_t^2$ by the fourth moment would be wrong even for a centered Gaussian. A product of $j$ variances uses $j$ independent second moments if the mean is already known. Unknown centering costs extra draws. Nor may one drop terms of the rearranged series by the old support rule without checking their expansion back into the original terms.

**Decision.** Retire separate positive estimates by number of logarithm factors, including with a signed period subtraction. In the high orders of RJ204b (6) test the sum after (4), especially terms with many widely separated triples and higher blocks. Keep the full weighted sum if its cancellations are stronger than the rearrangement. [Finite checks](variance204b.py) exercise the variance split, the period sign, the loss from early clipping and the exact fourth-order subtraction. The pressure and score inputs remain subject to verification. No empirical or arithmetic premise or result for the full Yang–Mills problem.
