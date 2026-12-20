# TP97b. A bounded parity test for the full Wilson heat

Working derivation at d055f73fe14b7c01db420f705ab38d7bf120ee89. Independent verification open. No framework or empirical input.

## One ordinary circle

Use [TT63 §1](tensor63.md), [PE63 §1](period63.md) and [GA30](activation30.md). Take even spatial side $s\ge8$, $N=3s^3$, even period $B\ge6$, probability Haar, Wilson half traces at $\beta>0$, and the full positive transfer $R=T/\|T\|$ with half spatial weights and temporal links integrated. Put $G_B=\log\operatorname{Tr} R^B$. Let $X,Y$ be opposite rows. Choose any fixed order of the $N$ links of $X$ and an independent uniform index $i$. Keep $A=(i,X_{<i})$. Write $u,p$ for the conditional Haar densities of $X_i$ given $(A,Y)$ and $A$ respectively. Define
$$
 m=(u+p)/2,\quad z=(u-p)/(u+p),\quad
 W=E_{A,Y}\int m z^2,\qquad M=64(1+6\beta)^{3/2}.
$$
For zero $W$ take the continuous extension. With $I_B=I(X;Y)$ in nats,
$$
 \boxed{\max\{G_B,NW\}\le I_B\le
 \min\{2NW[1+\min(24\beta,\log(M/W))],\ (B/2)G_{B-2}\}.}       \tag{1}
$$
Thus the probability of a rare pin does not introduce an exponential loss. The logarithmic estimate uses the *actual* marginal over $Y$. The test is a conditional form of half the triangular discrimination.

Indeed $K=R^{B/2}e^{-G_B/2}$ has pointwise square equal to the joint density. The square root $h$ of the row marginal is unit, so the joint affinity with the product is $\langle h,Kh\rangle\le e^{-G_B/2}$. Log Jensen gives $G_B\le I_B$. The last upper follows from TT63 (1) with $d=2/B$. The chain rule gives $I_B/N=E D(u\Vert p)$. Both densities are averages of the complete one-link conditional
$$
 H(c,v)=e^{c\cdot v}/Z(|c|),\quad
 Z(r)=\tfrac2\pi\int_0^\pi e^{r\cos t}\sin^2t\,dt,\quad |c|\le6\beta ,
$$
where the six staples enter $c$ with their coupling. These histories include the integration of the current link. Restriction to $t\le(1+r)^{-1/2}$ gives $Z(r)e^{-r}\ge 8e^{-1/2}(1+r)^{-3/2}/(3\pi^3)$ using $\sin t\ge2t/\pi$. In particular $e^{-12\beta}\le u,p\le M$ and $|\log(u/p)|\le24\beta$.

By affinity Jensen, $D(u\Vert p)\ge\int (\sqrt u-\sqrt p)^2\ge\int mz^2$. In the other direction
$$
 t\log t-t+1\le(1+\log_+ t)(t-1)^2/(t+1),\quad t>0.
$$
Subtract the term with coefficient one on the right from the left. The difference is $t\int_1^t [(v-1)/(v+1)]^2dv/v$, nonpositive below one and bounded above by $t[(t-1)/(t+1)]^2\log t$ above one. Thus the cost is at most twice $\int mz^2(1+\log_+(u/p))$. Put $w(A,v)=E[m(v)z(v)^2\mid A]$. Crucially $w\le E[m\mid A]=p$. Therefore
$$
 E\int mz^2\log_+(u/p)\le E\int w\log(M/p)\le W\log(M/W)
$$
by concavity on a probability space. This proves (1).

A variation has an unshifted reverse bound. Use PE63's four equally spaced rows from a $2B$ circle as law $U$, compared with $P$ from two independent $B$ circles pairing rows $01,23$. Use $4N$ links and sample every prefix under $U$. Compare the two conditional densities at that same prefix, obtaining $W_4$ as above. The ratio of row densities is
$e^{2G_B-G_{2B}}K_{12}K_{30}/(K_{01}K_{23})$.
The four expected logs cancel by time translation. Hence
$$
 4NW_4\le 2G_B-G_{2B}\le8N(1+24\beta)W_4.                    \tag{2}
$$
This time $E[m\mid A]=p$ is unavailable. The denominator of a short-circle conditional must use its own law.

## Exact replication and work

The race is [TT58 §3](tensor58.md) with a whole opposite row in place of the first letter, together with BS56 §2's reuse of the initial sign. This step is prior work. TT58 (6) also gives a sharper multilevel trial budget for its own two-letter sums. Our $W$ replaces TT63's unweighted squared density difference. The four-row comparison uses PE63's exact entropy. LR97a uses interpolated histories at many periods for a different signed quantity.

For either experiment, draw the outer context, then a fair sign $S$. Draw $v$ from $u$ for plus or $p$ for minus, using a fresh completed history under the designated pins. Thus $v$ has density $m$ and $E[S\mid v,\text{context}]=z(v)$. Retain the same context and $v$. In each independent attempt choose a fresh fair sign, sample a fresh history with just that branch's pins, and accept its sign with probability $H(c,v)/M$. The fresh history leaves its own current link free. Its other links determine $c$. Success probability conditional on the displayed data is $m(v)/M$. The accepted sign $S'$ has the same conditional mean $z(v)$ and is conditionally independent of $S$. Return $SS'\in\{-1,1\}$. It has mean $W$ or $W_4$. Reusing $S$ returns one. Redrawing $v$ independently from $m$ for the second sign gives zero since $\int mz=0$.

The exact conditional mean number of attempts is $M/m(v)$, possibly exponential in $\beta$. Averaging over the shared $v$ gives **exactly $M$** per context. Thus one trial uses $2+M$ history draws in mean counting each designated product history as one draw. To estimate a mean to absolute tolerance $\epsilon$ with failure probability at most $\eta$, $\lceil1/(\eta\epsilon^2)\rceil$ independent trials suffice by Chebyshev. This can still be expensive for a small signal.

Use exact real arithmetic, exponentials, Haar and uniform proposals. A history of period $l$ with arbitrary pins is generated by drawing free links with Haar and accepting the shifted action weight. Mean proposals are at most $\exp(12\beta l s^3)$, each costing $O(ls^3)$. For (2) use total length $2B$. The bound applies to all pins and each attempted draw, including unsuccessful attempts, by conditioning on reaching it. TT63 (8) offers a smaller recursive upper. No normalizer oracle is needed. The spherical moments give $Z(r)=\sum_{k\ge0}r^{2k}/[4^k k!(k+1)!]$ by integrating even powers of the first coordinate. After term $k$ the tail is bounded by $e^r r^{2k+2}/(2k+2)!$ by Taylor's formula at odd degree. Refine the acceptance probability interval until it avoids the uniform coin. Its width is at most $e^{2r}r^{2k+2}/(2k+2)!$, summably small for $2k+2\ge 8e(1+r)$ by the factorial bound. This costs $O(1+\beta)$ series operations in mean per attempt.

## Decision and checks

At $L=as\to\infty$, $aB\sim C_*\log L$, an upper $NW[1+\log(M/W)]\le L^{\delta+o(1)}$, $0\le\delta<1$, or $N(1+\beta)W_4\le L^{\delta+o(1)}$, supplies GA30.5. For an all-wait bound put $F$ equal to twice the first expression or $8N(1+24\beta)W_4$. Since $r_1^B\le e^F-1$, every unit centered survivor after any wait has return at integer increment $j\ge1$ at most $\min(1,(e^F-1)^{j/B})$. This needs exponentially small $F$ in physical duration to give a positive uniform rate. An independent level at physical energy $L^{-2}$ adds nearly $\log2$ to heat at this period and passes the growing allowance. It can dominate after a long wait irrespective of a small nonzero initial overlap.

The need for a logarithm in the information comparison can be tested with two equal Haar cells and a label of probability $q\downarrow0$ determining the cell, uniform inside it. Then $M=2$, $I\sim q\log(1/q)$ and $W\sim3q/2$ by summing the two masses. Strict positivity follows by flipping the selected cell with probability $q^3$ without changing those equivalents. This tests the bounded-density proof only. On a nonzero-mode massless Bose spectrum, $\gtrsim(L/\log L)^3$ modes have bounded exponent at the proposed period and force failure of the heat allowance. On a massive one with mass $m_0>3/C_*$ heat tends to one by bounding each energy below by $m_0-\epsilon+c_\epsilon|k|$ and summing the geometric series. These compare spectra only. Neither the required Wilson upper nor nontrivial total matching or vacuum uniqueness is established here.

## Small costs without a logarithm

Write $b=(1+\sqrt5)/2$, $C=1+b$. Then
$$
 1-e^{-G_B/2}\le C NW.                                               \tag{3}
$$
TT57 (3) already gives this form with coefficient 4. The proof of TT58 (4), first remainder with $b=3/2$, gives $8/3$ by its crossed certificate for $x\ge1\ge xy$ and at most $5/2$ in its other cases. The displayed intermediate function $F_2$ itself can cost four near one. The change here is a smaller coefficient $C=2.618\ldots$ and an elementary crossing argument. For $C NW<1$, one can thus also take $F=-2\log(1-CNW)$ in the all-wait bound.

Let $h_0(x)=(\sqrt x-1)^2$, $\phi(x)=(x-1)^2/(1+x)$, $f(x)=x-1+(x^{-b}-1)/b$, and use $H=h_0$ below one and $H=f$ above. This continuously differentiable function majorizes $h_0$ since $f'-h_0'\ge0$ above one. For $x,y>0$,
$$
 H(xy)-H(x)-H'(x)x(y-1)\le C\phi(y).                               \tag{4}
$$
For $x\le1$ the remainder is $\sqrt x h_0(y)$ plus at most $f(y)-h_0(y)$ if $xy\ge1$. Use $h_0\le\phi$ and $f(y)\le C\phi(y)$ for $y\ge1$ by $f''(y)=C y^{-b-2}\le8 C/(1+y)^3$. If $x,xy\ge1$ the remainder is $x^{-b}f(y)$. For $y\le1$, $y^bf(y)\le C(1-y)^2/2$ by integrating its derivative $C y^{b-1}(y-1)$.

For $x\ge1\ge w=xy$ the remainder is $C-2\sqrt w-(b-y)(y/w)^b$. Minimize the two subtracted terms together over all $w>0$. Their sum is at least $C[b(b-y)y^b]^{1/(2b+1)}$ since the minimum has $w^{b+1/2}=b(b-y)y^b$ and $2+1/b=C$. This is at least $Cy(3-y)/(1+y)$. Indeed
$$
 \frac{d}{dy}\log\left[b(b-y)y^{-b-1}\left(\frac{1+y}{3-y}\right)^{2b+1}\right]
 =-\frac{(y-1)^2(by+6b+3)}{y(b-y)(3-y)(1+y)}.
$$
The bracket equals one at one. This proves (4).

Reveal $Y$ then the ordered links of $X$ under the actual joint law. The prefix likelihood $x$ of product versus joint starts at one and multiplies by $y=p/u$ with conditional mean one. Consequently (4) telescopes to $E H(x_{\rm end})\le2C NW$. The lower bound by $E h_0(x_{\rm end})$ is twice the affinity loss in the proof of (1). This proves (3).

## Necessity of the logarithm at growing heat

An example even for heat uses $N$ sphere coordinates each split into equiprobable cells 0 and 1. Let the transfer be the orthogonal projection onto the normalized indicators of the $N$ words with exactly one 1. Then $G_B=\log N$ at every positive integer period. Opposite rows share the uniform word, otherwise sampling independently within those cells. With $j$ coordinates left the probability the 1 is still to come is $j/N$. Given this active prefix the label specifies a cell of prior probability $q=1/j$ or its complement. Hence
$$
 NW=\sum_{j=2}^N\frac{j}{N} q(1-q)
        \left(\frac1{1+q}+\frac1{2-q}\right)\longrightarrow\frac32.
$$
To impose strict positivity and a simple top add $\epsilon|1\rangle\langle1|$ for the constant unit function and renormalize at the actual norm. At each fixed $N,B$ take $\epsilon$ small enough to preserve both values to within $1/N$. Continuity follows from finite cell summation, with vanishing prefix probabilities costing at most their mass. All conditional one-link densities in this example are at most two. Thus $G_B\le C'NW$ for an absolute $C'$ fails for this larger class. Wilson locality is absent.

## Source audit of the transfer

Read selected original OpenAI LaTeX sources through GitHub at d8a83e95f2784780115951f4e26343f0de305676. The linked arguments motivate a concrete two-bit contraction. No number-theoretic conclusion is an input.

* [Euclidean](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L20-L92), introduction lines 20–92, separates one shared label from three independent ones. [Arithmetic](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L489), lines 432–489, deletes inconsistent copies on a cut, exhibiting repeated identity blocks. The Frobenius error is averaged on disjoint blocks before the divisibility step. Here we use one shared context and one shared $v$, weighted by $m$. Neither the rank of a binary matrix nor modular divisibility controls these weights.
* [Adelic](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1959-L1987), lines 1959–1987, inserts the binary midpoint tensor $(-1)^{c(a+b)}/2$, then controls the dyadic denominator via the two sign matrices. Use twice the $c=1$ component on the two conditional sign bits. For the actual vector $d=(u,p)/(u+p)$ this contraction on $d\otimes d$ equals $z^2$. A diagonal copy instead yields one. This identity uses neither a height nor an arithmetic product formula.
* [Simultaneous](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4790-L4825), lines 4790–4825, takes separate contexts and uses convexity and eventual constancy after vertical translation to suppress one input. Only the fresh completions conditional on the full display have the needed product law here. [Dedekind](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3909-L3946), lines 3909–3946, retains the old linear readings and transfers the new polynomial readings by translation. The Wilson replacement retains $A$ and integrates $Y$ from its true conditional law in (1). An independent redraw of the old pins need not preserve $w\le p$. The independent Alpöge–Anonymous–Claude project-zeros work is distinct and unused here. No Lean replay or whole-manuscript review.
* For functional domination compare Igal Sason and Sergio Verdú, [§III](https://arxiv.org/pdf/1508.00335#page=13). For the conditional race compare Sebastian M. Schmon, Arnaud Doucet and George Deligiannidis, [Algorithm 2 and Proposition 2](https://arxiv.org/pdf/1903.00939#page=4). Read TT57, TT58, BS56, TT63, PE63, PE97a, LR97a and the branch tensor reading. Default-branch code searches for “triangular discrimination” and “Bernoulli race” and open PR searches with those terms returned no hits. TT58 on the target branch already contains the race. No priority claim. See the companion finite replay for scalar tests.

## Removing the coupling cost except on three links

For (1), take the spatial version of [TT61 §5](tensor61.md)'s triangular order. First reveal nonwrapping links of direction $j$ whose base has every coordinate above $j$ equal to zero. These form a spanning tree since each nonorigin vertex has a unique incoming link along its highest nonzero coordinate. Their costs are zero. A gauge at a fresh endpoint extends along any already pinned tree by transport, so the next link is Haar even given $Y$. Keep all tree values. Reveal the remaining nonwrapping links by increasing sum of coordinates. For each, the plaquette one step below it in the highest nonzero coordinate above $j$ has both transverse links in the tree and the parallel link earlier. Finish with wraps in order of increasing transverse sum. Except the three axis wraps, use the plaquette one step below in any nonzero transverse coordinate. Its transverse links are nonwrapping and the parallel wrap is earlier.

Write $n=2s^3-2$ for the count with such a completed plaquette and $W_r,W_a$ for the means over those and the three axis wraps separately. Then $NW=nW_r+3W_a$. Taking the Wilson single-face estimate [H17.3](heat17.md) as an input, there is an absolute $C_0\ge1$ such that
$$
 G_B\le 2nW_r[1+2\log(C_0/W_r)]+6 W_a[1+\log(M/W_a)].         \tag{5}
$$
Use zero at vanishing costs. Indeed the completed face has action $h(A,v)=1-v\cdot v_0(A)$ for a known unit quaternion. By H17.3, $E\int p e^{\beta h/2}\le C$ at each regular index, also trivially for $\beta<2$. This is an average over genuine prefixes, with no pointwise assertion at rare pins. The polar integral gives $\int e^{-\beta h/2}\le C/M$ by $1-\cos t\ge 2t^2/\pi^2$ and $\sin t\le t$. Cauchy yields
$$
 E\int\sqrt{Mp}\le C_0,\qquad
 E\int w\log(M/p)\le 2W_r\log(C_0/W_r).
$$
In the second inequality use log Jensen with density $w/W_r$ and $w\le p$, averaging over the regular indices. This proves (5). The three wraps cost at most $6(1+\log M)$ in this upper. No reason to discard them is assumed.

There is also a coupling-independent bound on the **expected number of histories and second moment** per regular index if the output may be unbounded. Let $\tau$ be the attempt of first acceptance. Conditionally it is geometric, so
$$
 E\sqrt\tau\le E\int\sqrt{Mm}\le E\int\sqrt{Mp}\le C_0
$$
by conditional Jensen twice, integrating the full display including $Y$. Draw an independent positive integer $D$ with $\Pr(D\ge j)=j^{-1/2}$, for example $\lfloor U^{-2}\rfloor$ for uniform $0<U<1$. Stop at the earlier of acceptance and $D$. Return zero if no acceptance and otherwise $\sqrt\tau\,SS'$. Conditioning first on the full proposed attempt sequence gives mean $E SS'$ and second moment $E\sqrt\tau$. Also $E\min(D,\tau)\le2E\sqrt\tau$. This changes neither the retained old data nor the sought mean. It avoids paying the large mean duration of rare attempts by increasing their successful weights. Without that multiplier the answer changes. A fixed deterministic stop after $k$ attempts with output zero on failure has absolute bias at most $C_0/\sqrt{k}$. Use the original race on the three exceptional links. No uniform bound on the work of generating each pinned history follows.

[Replay](parity97b.py) and [output](PARITY97B.txt). The probability identities and finite tree checks use exact arithmetic. Logarithms and finite scalar grids are numerical diagnostics, without certified error bounds. To advance (5), bound the two posterior laws after retaining the entire previous forest and every earlier cycle. A coupling-independent number of conditional draws does not bound their mean signal.

## A Wilson lower on the three exceptional links

Continue with the order in (5), placing all three axis wraps before any other wrap.

Given [H17.3](heat17.md) and [TT61 (9)](tensor61.md), if $\beta\to\infty$ and $s^3 B=o(\log\beta)$ then
$$
 \liminf W_a\ge1/6.
$$
Indeed $G_B\ge(3/2)\log\beta+\log\log\beta-O(s^3B)$. The regular term in (5) is $O(s^3)$ while the last term is at most $9 W_a\log\beta+O(1)$. Hence one cannot simply remove the three exceptions from (5).

In fact each of their three individual costs is at least $1/3-o(1)$ in the same joint range. To see this, base all three periods at the origin on row zero. For axis $j$ multiply every $j$ wrap throughout spacetime by the center element $-1$. Every face is preserved and all earlier pins in $A$ are unchanged, as the three axis wraps precede all other wraps. The trace sign of the based $j$ period, obtainable from the tree and the current link, is thus a fair bit under $p$. Ties have zero Haar probability.

Under $u$ predict that sign by the corresponding period on $Y$. Put $V=s^3B$, $\delta=\beta^{-1/4}$ and use the four-dimensional tree of TT61 §5 rooted at this same base. Its three spatial periods are the same based holonomies up to conjugation. The event $|\operatorname{Re}H_j|\le\delta$ has Haar mass at most $C\delta$ on the designated holonomy. Throughout this event $|\operatorname{Im}H_j|\ge1/2$ for large $\beta$. In the upper integral $I(t)$ of TT61 retain the three pair factors involving $H_j$ only. For each of the other three independent Haar quaternions its two imaginary coordinates perpendicular to $\operatorname{Im}H_j$ are uniform on the unit disk by spherical projection. The transverse Gaussian integral costs at most $C/t$. The restricted upper integral is thus at most $C\delta t^{-3}$, $t=c\beta/V$. The ordinary partition upper in that proof with this restriction, divided by its unrestricted lower, gives
$$
 \Pr(|\operatorname{Re}H_j|\le\delta)
 \le \frac{e^{CV}\beta^{-3(3V-3)/2}\delta (V/\beta)^3}
          {e^{-CV}\beta^{-9V/2+3/2}\log\beta}
 \le e^{C'V}\delta V^3/\log\beta=o(1).
$$

Transport the opposite period back along a time segment. The chord difference is bounded by the sum of the chords on the $sB/2$ strip faces, by telescoping the rectangle and using unitary conjugation. H17.3 makes its expectation $O(s B/\sqrt\beta)$. Outside the small-trace event, a sign mistake requires chord difference at least $\delta$. Its probability there is $O(sB/(\delta\sqrt\beta))=o(1)$.

At each display coarsen to whether the predicted sign is correct. Cauchy on each cell only decreases $\int m z^2$. The two resulting laws are $(1-e,e)$ and $(1/2,1/2)$ where $E e=o(1)$. The bounded continuous two-cell cost tends in mean to $1/3$, since at $e=0$ it is $\tfrac12[(1/2)^2/(3/2)+(1/2)^2/(1/2)]$. The restriction $V=o(\log\beta)$ need not hold at the desired physical calibration.

**Falsification.** A test should keep the original axis trace, all earlier links and the conditional sign under each of the two branches. A previous wrap in the same direction breaks the symmetry argument. Two copies of the fair branch have zero discrimination. The scalar check is exact by substitution above. No independent numerical Wilson test.

### The conditional cost actually tends to one

In this same regime $V=s^3 B=o(\log\beta)$ let $r_j=|\operatorname{Im}H_j|$, $\Delta=\beta^{-3/8}$. Under $u$ predict $r_j$ to within $\Delta$ from the corresponding opposite holonomy. The strip argument above gives mean failure probability $O(sB/(\Delta\sqrt\beta))=o(1)$. Under $p$ the mean success probability of this predictor goes to zero. Here is why the latter statement is uniform over the earlier data.

The $p$ experiment keeps $A$ and draws $Y$ from its conditional law given $A$, independently of the current link. Thus it suffices to bound the probability on the true circle that $r_j$ lies in an interval of length $4\Delta$ selected as a function of $A$ alone. Indeed one can cover every radius-$\Delta$ window by a member of a finite such list and use a conditional maximizing choice, with ties settled by the list order. Keep the tree links as independent reference variables in the gauge change in [TT61 §5](tensor61.md). The time-zero nonwrapping links there are determined by the tree and the earlier triangular nonwrapping plaquette variables. The previous axis wraps use their own holonomies and the tree. Thus after fixing these variables the interval may depend on the other holonomies but **not** on $H_j$. It is essential here that the time-zero tree is the restriction of the four-dimensional tree, with time the last coordinate.

In the commutator integral of the same proof write $\tau=c\beta/V$, $\rho=\tau^{-1/4}$. Its restricted upper bound, uniformly in the earlier variables, is
$$
                    C\tau^{-3}(\Delta/\rho+\sqrt\Delta).          \tag{6}
$$
For maximum imaginary radius below $\rho$, use the four small three-balls, taking a radial interval of width $4\Delta$ for $j$. This gives $C\rho^{12}\Delta/\rho$. For a maximum in a dyadic shell $[a,2a]$ below $1/2$, choose a largest index $k$. Dropping all but the three penalties paired with $k$ and replacing its radius by $a$ in them, the bound without an interval is $C a^3(C/(\tau a))^3$. Indeed at radius $r\le 2a$ the normalized angular integral for another vector is at most
$C\min(1,(\tau a^2 r^2)^{-1})$
by integrating $e^{-\tau a^2 r^2(1-z^2)}$ over a uniform cosine $z$. The radial density is at most $C r^2$ in this region after enforcing the upper cutoff $1/2$. If $j\ne k$, condition on all the other holonomies first. The integral over the allowed $j$ interval is bounded by $C\Delta/(\tau a^2)$, gaining $\Delta/a$. If $j=k$, hold its direction fixed and integrate its radius last, gaining the same factor from the interval. Sum over shells starting at $\rho$.

For maximum at least $1/2$ use that lower bound in the three penalties. The radial density of each remaining vector is at most $C r^2/\sqrt{1-r^2}$. The angular estimate now gives $C/\tau$ for each unrestricted one and $C\sqrt\Delta/\tau$ for the one in a selected interval. If $j=k$, integrate its radius last, costing $C\sqrt\Delta$ by the same radial singularity. This proves (6). The argument works for the restricted integral at fixed other triangular coordinates before their Gaussian integrals.

Divide the resulting partition bound by the unrestricted lower as above. The probability under $p$, averaged over displays, is at most
$$
       C e^{CV} V^3(\Delta/\rho+\sqrt\Delta)/\log\beta=o(1).
$$
Coarsening to the two cells of success and failure gives conditional probabilities tending in mean to one under $u$ and zero under $p$. The two-cell discrimination therefore tends to one, the largest possible value. This establishes the assertion for each axis separately.

**Checks and decision.** [Additional replay](additional97b.py) and [output](ADDITIONAL97B.txt) test the center change, coarsening and the binary formula. The uniform small-window estimate is analytic. Keep all three terms at arbitrary calibration. This lower applies to small spacetime volumes relative to $\log\beta$ and gives no adverse verdict on their physical-period cost.
