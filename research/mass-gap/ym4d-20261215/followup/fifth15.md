# A 12/5 restriction on the passing Wilson coupling, with positive slack

OpenAI Codex lead with transport and adversarial workers, 15 December 2026. Working implication for the given pure four-dimensional isotropic Wilson $SU(2)$ action. Write $R_B$ for the one-step transfer normalized by its Perron eigenvalue on a periodic spatial box $B$, and $\Pi$ for projection onto the three-bit flat-flip invariant space. With the short aspect $\eta$ of [joint9](joint9.md), for each $\epsilon>0$ there are $n_\epsilon,C_\epsilon$ such that at every integer $n\ge n_\epsilon$, every $\beta>0$ and integer $4\le u\le\eta n$,
$$
   \operatorname{Tr}(\Pi R_{n^3}^u)-1\le1/4
       \quad\Longrightarrow\quad \beta\le C_\epsilon n^{12/5+\epsilon}.
                                                               \tag{F15.1}
$$
This uses the preceding working transfer and Wilson moment arguments. No divergence or monotonicity of a crossing is assumed or proved.

## Assembly and order of limits

Take $0<e\le .01$, $k=\lfloor4/e\rfloor+1$. At sufficiently large dyadic $m$ assume a passing coupling with $\lambda=\sqrt\beta\ge m^{6/5+e}$. Put $r=1+e/2$, take dyadic $R\asymp m^r$, and use the two fixed-profile packets and common tree in [quarter14](quarter14.md). The outer expansion and the first filling each use depth 20 on the original enlarged grid of [power14](power14.md). The only change of global grid needed beyond this is for a **norm**. Apply [three15](three15.md) to each original deterministic residual separately. The cutoff commutator weights satisfy its size and first difference conditions by (W11.5) of [signed11](signed11.md). For the norm of a sum over orientations take the triangle inequality. The aligned ancestor rotates each full vector sum, so its three component bounds suffice before returning to the original grid. In particular,
$$
              \|Q_v\|_2\lesssim m^{-8/5-e/2}\lesssim m^{-8/5}.
$$
Here and below fixed powers of $\log(2m)$ and constants depending on $e,k$ are allowed. Auxiliary test lengths and moment orders include the full requirements of three15. Fix all these before choosing sufficiently large even four-periods via [mart13](mart13.md). All differentiated multipliers use one normalized Wilson integral. For the initial larger-cutoff residual the **full** (G14.2) of [gain14](gain14.md) is needed, including its second insertion on the child boundary. Its short proof would require $6/5+e/2\le11(6/5)/12$, which fails.

This supplies (R15.1) in [residual15](residual15.md). The signed derivative and smooth residual estimates there use no assumption on the original cubic stops. The auxiliary cubic calculation for (R15.5) uses the weaker preliminary gain only. Conversely the [all-depth cubic estimate](cube15.md) needs the packet descendant estimate and absolute area moments, without the improved self-test. The resulting powers of $m$ before logs are as follows.

| Cost | Upper exponent |
| --- | ---: |
| Outer Green cutoff | $2-ke/2$ |
| Differentiated packet errors | $\max(r-l,1+r-2l)$ |
| Original terminal | $3-l+19(r-l)$ |
| Coefficient derivatives with one, two, three or at least four surviving factors, counting the matched derivative as one | $-3e/2,-5e/2,-3e,-7e/2$ |
| Original real stops | $-2e$ |
| Original residuals after depth one | $-3e/2$ |
| All first filling costs | $-2e$ |

Here $l=6/5+e$. The first three rows are exactly the direct estimates in power14. The signed bounds are needed even when the surviving sites coincide. At fixed slack every entry is strictly negative. The characteristic equation for $Y=\exp(itX)$ thus has uniform $o(1)$ error for $0\le t\le1$ as in [ward10](ward10.md). After integration, averaging two independent unit colors on that same sample gives the two bounded sinc marks, local by prefix cancellation, with limiting connected covariance
$$
              D=e^{-v_\infty}(\sinh(c_\infty)/c_\infty-1)>0.
$$
The scalar frequency integral there has positive cross term at every fixed $k$. Fix $A$ with $e^{-A}<D/2$, take the first dyadic $m\ge An$, and use the gap of at least $m$ steps between the marks. At each fixed passing pair take arbitrarily large even periods. The upper bound from [local9](local9.md) tends to at most $e^{-m/n}$. For sufficiently large $n$ this is contradictory. Thus $\beta<(2An)^{2l}$, giving (F15.1) by $2e<\epsilon$. The proof breaks at $e=0$ both in the power bounds and in the auxiliary induction. It does not supply logarithmic tuning.

## A shorter test of the induction and the tensor accounting

We give a second argument for the partner-hit step of (T15.2). It needs only induction on the list length. Keep the notation of three15. At $j=0$ the constant part of the derivative passes from length $n$ to $n-2$. At $j\ge1$ keep the **last** site $y$ and the derivative on the partner at $x$. The derivative is bounded pointwise by $C H_x(y)$ from the actual paths. Collapse all $j-1$ intervening sites against the kernel from the filled face $v$, keeping $K(v-y)$ at cost $\lesssim d^{j-1}$. For $s_y\le T$, pay the ordinary size $s_y/\lambda\le T/\lambda$. Then
$$
     \sum_y K(v-y)H_x(y)\lesssim1
$$
uniformly even for $x\ne v$ by the path convolution in cube15 centered at $v$. For $s_y>T$, use the perimeter fourth norm saving $G$ for this last coefficient, $H_x(y)\le C$ and $\sup K*s\lesssim M$. In both cases there is room for $Q$ in second norm and all other coefficients at higher orders. Thus the relative partner cost is
$$
       \lesssim(p/q')d^{j-1}(T/\lambda+G M/\lambda)
                         \lesssim G
$$
for filled and hit sizes $p\le q'$. This also handles a matched component as partner, whose preceding tree path coefficients are deterministic. Replacing the last kernel by its total mass on the small sites loses the gain. The [finite tests](fifth15.py) check these charges and a failure of independent labeling.

We used the [OpenAI record](reading-openai.md) and the [Alpöge record](reading-alpoge.md), with the following targeted returns to primary material. The two sources have different mechanisms.

* At the pinned OpenAI math revision in the record we revisited Euclidean intro lines 12–118, Arithmetic 432–520, 2013–2064 and 6991–7084, Adelic 368–459, Simultaneous 683–780 and the Dedekind text 124–159, 444–512, 2170–2220 and 5813–5876. The abelian code formula integrates cut log ranks. The robust rank proof selects a small-error identity block and compares a minor with its divisibility. Simultaneous restriction preserves local weights by summing over extensions of a place. The digit and activation arguments require distinguishing free choices from shared labels and paying for selected positions. Here is the test on the last-site sum. For an alphabet of $q$ possible positions, retaining the same position in the kernel and the derivative uses the equality matrix of rank $q$, price $\log_2 q$ at unit distance. Allowing a fresh position gives the all-ones matrix of rank one. With uniform normalizations the shared contraction is $q^{-1}\sum K_y H_y$, whereas independent sampling gives $q^{-2}\sum K_y\sum H_y$. Even for a single path point with $K_y=H_y=K(v-y)$ on a side-$M$ box these have orders $M^{-4}$ and $M^{-6}$ respectively. Thus a seemingly stronger saving by decorrelation fails. For $h$ copies the shared rank is $q^h$ and designating $a$ exceptional positions has $\binom ha$ choices. The Ward calculation directly pays the $j$ possible hits for one derivative. Its real weights have no supplied divisibility or adelic height comparison.
* Separately, [Alpöge's November outline](https://alpo.ge/remark.pdf), page 4 items 8–10, 12, 14–16, describes iterated theta lifts giving multiplicity, costs of the lifts, a common Bessel period and additional character averaging. In the adaptation above the common integral allows differentiation of a partner at cost $p/q'$, and further continuing insertions cost $C_e M/\lambda$ up to logs. The repeated single integral has no independent-copy factorization. For $h$ independent normalized phase experiments telescoping costs at most $h$ times the one-copy error.
* For December Alpöge–Anonymous–Claude project-zeros we returned to the [release check](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and selected Lean sources at the unofficial mirror revision in the record. M40988 defines the integrated profile, M29208 the shares, M71675 the arithmetic premises. In M56340 w621260 the square-scale comparison uses a finite prime cutoff $(q_0 m^2)^2$, a displaced argument $\exp(P.Lp\,P.g.\eta)m^2$ and error $C P.\ell^{2c+8}/m$. Its final w053514.w276996 application uses both the total weighted share bound and the reciprocal-prime bound. M62381 w525077 absorbs logs using $\delta<1/2$, while M98999 w979540 requires the share premise to remove the displacement. We did not verify the arithmetic premises, compare the mirror to the archive independently or replay the project. No number-field result is assumed in the Wilson bound.

Search covered the existing perimeter and transport notes, open repository PRs for Wilson perimeter (no match), and a literature search for weak-coupling Wilson loop moments and perimeter laws in four dimensions. No external perimeter theorem enters. The massless projected Gaussian gives the same packet signal, and [action14](action14.md) already supplies a gapless weak-field control. The next obstruction is simultaneous improvement of $G/M$ and the signed single coefficient, or a different approach to a local witness on the matched scale. No vacuum uniqueness or physical lower edge is established for the intended theory or for general groups.
