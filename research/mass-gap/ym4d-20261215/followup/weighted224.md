# WL224. Coupling-uniform loss with a weight on the incoming side

27 December 2026 UTC. Working proof on the ordinary normalized four-dimensional isotropic Wilson SU(2) model, probability Haar and face action $\beta(1-\operatorname{Tr}U_p/2)$. Keep the hypotheses and mixed records of [MX224](mixed224.md), including $\beta\ge2$. We prove a weighted estimate avoiding both the worst $\operatorname{sech}^2\beta$ penalty in MX224 (2) and the restriction on the two outgoing links in (8). The weight has a uniformly bounded **inverse moment**. A rare-signal control shows why removing it would need more of the Wilson law.

## 1. Statement

At a single step write $T=T_i$, $Y=Y_i$, $W=W_i$, $U=U(T)$ for the known mixed staple of MX224 §3. Let $A$ be the sum of **five** actual staples of $Y$, excluding only the temporal face across to $W$. Orient them so the half traces are their dot products with $Y$. Use the same temporal gauge as MX224. Define
$$
 J=\beta|A-5U|^2,\quad
 M(T)=E\left[e^{\beta|Y-W|^2/4}
               +e^{c_0\beta|A+W-6U|^2}\mid T\right],\quad
 Z=\log M(T)+E[J\mid T,Y].
$$
There are absolute $c_0,c,C>0$ for which
$$
 E e^{cZ}\le C,\qquad
 \boxed{\quad E[\operatorname{Var}(f\mid T,W)\mid T]\ge
    c\inf_b E[e^{-C Z}|f-b|^2\mid T]\quad}                          \tag{1}
$$
for almost every $T$, simultaneously for all square-integrable $f=f(T,Y)$. Here $b$ can be chosen separately in each context. The exponential moment averages over the actual mixed record. Constants are independent of side, order, period, lag, mark and coupling. Apply this to the original $f=a_i$ of MX224. Neither $f$ nor the infimum has access to a freshly disclosed staple. In particular (1) pays a weighted share of the **between-staple** variance too.

The first assertion follows from [PL220x (1), §5](critic220x-length.md) and MX224 (5). Indeed $|Y-W|^2/2$ is the temporal face cost before multiplying by $\beta$. Each of the five squared distances of $Y$ to its actual staples is twice another face cost. By the triangle inequality and Hölder, $E e^{c_0 J}+E M\le C$ at sufficiently small $c_0$, since $Y-U$ is controlled by MX224 (5). Take conditional Jensen and then Cauchy, with $2c\le\min(1,c_0)$. The first exponent **$1/4$** in $M$ will matter.

## 2. The tilt comparison

Conditionally on $T,A,W$ the density of $Y$ is
$$
 p_h(y)=e^{\beta h\cdot y}/Z_\beta(h),\qquad h=A+W,
$$
relative to Haar probability, where $Z_\beta$ denotes the one-link integral. Condition first on every other link. The pilot ending at row two does not involve $Y$ at the allowed $v\ge2$. The crossing temporal gauge change is made at the next row, so the five other staples and the mixed record are measurable off $Y$. The full conditional depends only on $h$. The polar integral gives
$$
 Z_\beta(h)\asymp (1+\beta|h|)^{-3/2} e^{\beta |h|},
 \qquad
 1+\chi^2(p_h\Vert p_{h'})=
     \frac{Z_\beta(2h-h')Z_\beta(h')}{Z_\beta(h)^2}.               \tag{2}
$$
Integrate with angular density proportional to $\sin^2\theta$, taking a cap of radius $(1+\beta|h|)^{-1/2}$ for the lower and using the quadratic chord bound for the upper. The second formula integrates the squared likelihood ratio.

For $r=|A|\ge19/4$, $n=A/r$, $w=W$, write $d=1-n\cdot w$. Set
$$
 B=\tfrac12+|A+w/2|-|A+w|,\qquad
 G=|A+2w-n|+r+1-2|A+w|.
$$
Then
$$
 E[e^{\beta|Y-W|^2/4}\mid T,A,W]
       =e^{\beta/2}\frac{Z_\beta(A+w/2)}{Z_\beta(A+w)}
       \asymp e^{\beta B},\qquad
 B\ge c|w-n|^2,\qquad G\le\tfrac{336}{361}B.                       \tag{3}
$$
For the last two bounds let $u=|A+w|$, $a=|A+2w-n|$, $b=|A+w/2|$. The squares are respectively $(r+1)^2-2rd$, $(r+1)^2-4(r-1)d$, $(r+1/2)^2-rd$. As functions of $d$,
$$
 G''=2r^2/u^3-4(r-1)^2/a^3\le0,\qquad
 B''=r^2/u^3-r^2/(4b^3)\ge0
$$
since $a\le u$, $2(r-1)^2\ge r^2$ and $u/b\le(r+1)/(r-1/2)<4^{1/3}$. Both functions vanish at zero. Their initial slopes are $2/(r+1)$ and $r^2/((r+1)(2r+1))$, with ratio $2(2r+1)/r^2\le336/361$. This is the strict margin used below. At $r=4$ the ratio is $9/8$, so this comparison would fail near alignment.

Choose as references all $h'=A'+W'$ obeying $\beta |h'-6U|^2\le c_0^{-1}\log(2M)$. These have conditional probability at least $1/2$ by Markov. There are absolute $C_1,C_2$ such that for **each** reference
$$
 E\left[e^{-C_1 J}\chi^2(p_{A+W}\Vert p_{h'})\mid T\right]
                       \le C_2 M^{C_2}.                            \tag{4}
$$

Indeed the trivial likelihood ratio bound is $e^{24\beta}$ since $|h|,|h'|\le6$. For $r<19/4$ this is absorbed by $e^{C_1J}$ because $J\ge\beta/16$. If $|h'|<1$, use $\beta\le C\log(2M)$. Otherwise $|2h-h'|\ge2(r-1)-6\ge3/2$ on the remaining range, and (2) has a bounded prefactor. Write $h_0=A+n$, $z=h'-h_0$. Then $\beta |z|^2\le C(J+\log(2M))$ by $|n-U|\le2|A-5U|/r$. The exponent divided by $\beta$ in (2) satisfies
$$
 |2h-h'|+|h'|-2|h|
 \le G+C|w-n||z|+C|z|^2
 \le B+C'|z|^2 .
$$
For the first bound apply $|x+z|\le |x|+\widehat x\cdot z+|z|^2/(2|x|)$ at the two base vectors $h_0,2h-h_0$, whose norms are bounded below and whose difference has length $2|w-n|$. The second follows by Young with the strict margin in (3). This proves (4) by taking $C_1$ large and averaging the exponential of $\beta B$ using (3).

For $f=f(T,Y)$ put $m_h=p_h f$ and $s_h=\operatorname{Var}_{p_h} f$. For each reference,
$$
 |m_h-m_{h'}|^2\le\chi^2(p_h\Vert p_{h'})s_{h'}
$$
by centered Cauchy. Hence
$$
 \inf_b E[e^{-C_1J}|f-b|^2\mid T]
 \le E[s_h\mid T]+ C_2 M^{C_2}s_{h'} .
$$
Use $b=m_{h'}$ for this bound, then average over the conditional reference set. Its mean of $s_{h'}$ is at most $2E[s_h\mid T]$. Conditioning further on $A$ can only reduce the expected variance given $T,W$, so $E[s_h\mid T]$ is bounded by the left side of (1). Finally $E[e^{-C_1J}\mid T,Y]\ge e^{-C_1E[J\mid T,Y]}$. This proves (1), componentwise also for vectors.

## 3. What the weight buys and what could defeat it

Let $Y'$ be conditionally independent of $Y$ with the same marginal given $T$. Only one incoming active coordinate is drawn again. Write $Z'=Z(T,Y')$ and $F_i=|a_i(T,Y)-a_i(T,Y')|^2$. The weighted infimum in (1), with $\omega=e^{-CZ}$, equals
$$
 \frac{E[\omega\omega' F_i\mid T]}{2E[\omega\mid T]} .
$$
This follows by expanding about the weighted mean. Its denominator is at most two. Consequently on **one** physical interval $v=u,\ldots,u+h-1$,
$$
 P_u-P_{u+h}\ge c'\sum_{v,i} E\left[F_i e^{-C(Z+Z')}\right]
 \ \ge\ c' S\,\exp(-C B_*),                                      \tag{5}
$$
where $S=\sum_{v,i}E F_i$ and $B_*=S^{-1}\sum_{v,i} E[(Z+Z')F_i]$ when $S>0$. The last bound uses Jensen under the weighted law of both indices and both samples. The exponential cost is paid once. Zero $S$ gives zero loss by MX224 (2). No independent field for each summand is assumed. With exact conditional means one samples a uniform index and time, draws the true context and two independent incoming coordinates there. The weighted reading in the first lower is bounded by 16 for the scalar pilot. At positive mean $b$ the cost for relative error $\alpha$ and error probability $\delta$ is at most $\lceil16/(\alpha^2\delta b)\rceil$ independent trials, excluding conditional integration and sampling. Repeating a single coordinate makes $F_i=0$.

**A rare component.** The following single-channel control uses unit quaternions, Haar and two mixtures of ordinary linear tilts. It does not assert that the exterior of an actual Wilson field can be chosen this way. Fix $T$, $U=e$ the identity, and take two signs $\sigma,\tau$ with joint density in counting measure and two Haar variables proportional to
$$
 \exp\{\beta(5\sigma e\cdot y+5\tau e\cdot w+y\cdot w
                -\mathbf1_{\sigma=-1}-\mathbf1_{\tau=-1})\}.
$$
Take $A=5\sigma e$, $f=\mathbf1_{e\cdot Y<0}$. This has exactly the one-link conditional in §2 and the factorization MX224 (1). Nevertheless
$$
 M=O(1),\quad E e^{c_0J}=O(1),\quad
 \operatorname{Var}(f)\asymp e^{-2\beta},\qquad
 E\operatorname{Var}(f\mid W)\le C(1+\beta)^3 e^{-3\beta}.          \tag{6}
$$
Indeed set $D=(1-\sigma e\cdot y)+(1-\tau e\cdot w)$. By the chord triangle $|y\cdot w-\sigma\tau|\le2D$. The loss from the aligned-to-sign targets lies between $3D$ and $7D$. The two-sphere integral for each sign pair therefore costs a common factor comparable to $\beta^{-3}$ times its maximum integrand, by (2). Relative to $++$ the weights of $--$ and each mismatched pair have orders $e^{-2\beta}$ and $e^{-3\beta}$. A wrong hemisphere in either variable costs at most $C\beta^3 e^{-3\beta}$ conditionally by $D\ge1$. Predict the sign of $Y$ by the sign of $W$ to get (6). On the two matched pairs the extra temporal exponent is at most $\beta D$, while on mismatches it costs at most $\beta$. On $++$, $|A+W-6U|^2\le 2D$. Everywhere $|A+W-6U|^2\le144$ and $J\le100\beta$. Thus both asserted moments hold for sufficiently small fixed $c_0$, say at most $1/200$. The mixed prediction variance in this example is almost entirely in a rare sign. Even with these moment bounds, a positive constant multiplying the full unweighted variance is impossible for this class. Equal masses on the signs also fail the unweighted comparison if only the temporal moment is required.

## 4. Decision and controls

Under the order of limits in [MX224 (10)](mixed224.md), $h=\lceil T_0m\rceil$, $\beta_m\asymp\log m$, the first lower in (5) suffices if its sum has limit inferior at least a fixed positive multiple of the surviving $P_u^{\rm lim}$ at every sufficiently late $u$. In particular this follows from $S\gtrsim P_u$ and $B_*=O(1)$ with uniform constants on those indices. A positive fraction on a bounded range of $Z+Z'$ would suffice in place of the last condition. The estimate $E e^{cZ}\le C$ does **not** imply that condition. The mixed contexts contain all but one coordinate at the moving cut. Redundancy among them could instead make $S$ too small. In the equal-bond ladder of [LC224](controls224.md), $S$ summed over a physical interval is of the order of the surviving variance at late waits even though the worst contraction coefficient tends to zero. In the weaker-rung example the unweighted single-step sum can exceed the true loss by a diverging factor. These controls do not obey the five-staple hypothesis.

For a massless discriminator one may take the real modal oscillator of GP223 §5 in its independent basis. In that basis each step of a scalar pilot involves one active mode only. Its context includes the initial value and the scalar pilot observation. For a mode of ratio $r$, innovation variance $r/\beta$, and wait $v$, set $V_v=\operatorname{Var}(Y\mid C)$ for that mode. Conditional regression gives the fraction of the current prediction variance lost on passing to $W$ as
$$
                  \frac{1}{1+\beta r V_v}.
$$
Indeed the mark prediction given $Y,C$ is affine and $W=rY+\text{innovation}$. Thus even for a prescribed linear prediction a lower by a constant times the unweighted incoming variance can fail on the shell $1\le v(-\log r)\le2$, where $V_v\ge c v/\beta$ from the $v-1$ innovations after the early two rows. In this basis that incoming variance equals the current prediction variance. The compact Wilson tilt and (1) are not assumed for this field. The decisive **true** loss fraction still fails by GP223's shell lower. A gapped independent sign has a fixed late fraction at physical time by LC224 (1).

Next test the score-weighted tail in (5) using the earlier mark and the actual five staples jointly, especially on the events that make (6) possible for unrestricted exterior mixtures. Use MX224 (3) on any concentrated part before discarding it. The physical lower, nontrivial total construction and unselected uniqueness remain open. Compare the known-staple bound [ST222 §2](staple222.md), the late cut of MX224 and [RO224](rare224.md) for why an operator maximum can fail. The new input here is the exponent margin (3) in the actual single-face moment. [Finite checks](weighted224.py) concern the local algebra only. Same-family work with separate-context criticism, no formal or independent verification.
