# GAS37. A finite Dirichlet weight and a sharp charged-sector bound

Exploratory working arguments on the supplied isotropic Wilson SU(2) transfer. The finite sum motivated the first test. The charged estimate in §2 uses only positivity, a sign measurement and two time scales. Neither argument gives the missing physical Wilson estimates. Same-family work, no independent check.

## Source and scope

16 December 2026. The [Carlos E. Perez post](https://x.com/IntuitMachine/status/2132994229559500949) and reply crediting Chain Theory were read on a [public mirror of the same status](https://nitter.gq/IntuitMachine/status/2132994229559500949). The numerical expression is reproducible. The explanation via two primes needs a correction. Restricting the [Euler product](https://dlmf.nist.gov/27.4) to 2 and 3 gives $[(1-2^{-s})(1-3^{-s})]^{-1}$ for $\Re s>0$, with unbounded occupation numbers. At inverse temperature 2 the means are $1/3,1/8$ and the nonzero-occupation probabilities are $1/4,1/9$. Even independent binary occupations with multiplicities cannot give the four coefficients below, as $79\cdot3-48\cdot42=-1779$. On the [critical line](https://dlmf.nist.gov/25.10) $\Re s=+1/2$ the absolute value of the finite sum is at least $79-48/\sqrt2-42/\sqrt3-3/\sqrt6>19$. This estimate holds throughout the half-plane to its right.

A. D. Wissner-Gross, [Letter, Table I, Theorem 2 and Conjecture 1](https://github.com/alexwg/chain-theory/blob/a28db8998bce5bd5ef11195c05f13c86cd9dac5c/papers/alpha/alpha.tex#L94-L171), counts records of two reads. At the same ends there are $8^2+3^2=73$ products with $8+3=11$ fixed by exchange, hence 42 even and 31 odd. Mixed ends give 96 with no fixed products, hence 48 of each parity. Three qubit commutator differences complete the count. By the model's definition, odd products have unit weight, the two even types carry $\sqrt3,\sqrt2$ respectively and the last three carry $\sqrt6$. The separately defined denominator is $24\cdot36^2$. The reciprocal at $s=-1/2$ in the post's notation is $137.035999189566\ldots$. Identification with the zero-transfer electromagnetic coupling is conjectural. [Supplement §S8, Fig. S2](https://alexwg.org/publications/ChainTheoryAlpha.pdf#page=20) explicitly excludes a charged loop in this calculation. We did not recover a separate derivation of the post's loop or upper-bound claims. The compendium's [conditional claim 171.1](https://github.com/alexwg/chain-theory/blob/a28db8998bce5bd5ef11195c05f13c86cd9dac5c/compendium/tex/parts/09-cell-3-3-strong.tex#L22-L31) concerns which finite records are readable. No identification with the Wilson Hamiltonian is supplied by those statements. The following operator substitution is our test.

## 1. A negative exponent and three positive-time tests

Use [AD36 §1](adjacent36.md) at fixed finite periodic spatial side $n\ge4$, $a,\beta>0$, on the gauge-invariant space or its flat-neutral sector. Let $R$ be the transfer divided by its Perron eigenvalue and $H=-a^{-1}\log R$. Then $R$ is positive, compact and injective, with infinitely many eigenvalues decreasing to zero. Indeed the Bessel multipliers of the crossing in AD36 are strictly positive, its spatial sandwich factors are bounded and boundedly invertible at this cutoff, and all irreducible characters of a single plaquette give an infinite orthogonal family even in the neutral space. For every real $t>0$, $X=e^{-tH}$ is trace class. The positive crossing multipliers decay factorially with polynomial multiplicities on each of finitely many links. Sandwiching by bounded factors multiplies singular values by at most a fixed cutoff constant, by finite-rank approximation. Restriction to the invariant space only reduces the count. No uniform estimate in the cutoff follows.

Take $j=1,2,3,6$, $m_j=79,48,42,3$ respectively, $r_j=\log j/\log 6$, and $p_j=m_j/172$. On energy $E$, the exponent $s$ in $\sum m_jj^{-s}$ becomes $-tE/\log 6$. The value $-1/2$ samples one energy, $tE=(\log 6)/2$. A scalar multiplier such as 31104 cancels on dividing a reciprocal by its vacuum value. Shifting $H$ by $cI$ before applying the reciprocal and then normalizing at the original vacuum gives
$$
 \widetilde p_j=\frac{p_j e^{tc r_j}}{\sum_i p_i e^{tc r_i}},
 \quad \bar r=\sum_j \widetilde p_j r_j,
 \quad D(x)=\sum_j\widetilde p_j x^{-r_j},\qquad F(x)=1/D(x).
$$
Use $c=0$ for the original normalized transfer. Shifting and renormalizing the transfer itself *before* the test leaves $R$ unchanged.

The raw $D(X)$ is unbounded with divergent trace at every cutoff, already from $\widetilde p_6X^{-1}$. This does not rule out inverse moments on particular vectors as in AD36. Multiplication by $X^h$ makes it trace class exactly for $h>1$, when
$$
 \widetilde p_6 X^{h-1}\le X^hD(X)\le X^{h-1}.
$$
At $h=1$ a nonzero identity term remains. Likewise replacing the negative powers by positive powers leaves the $j=1$ identity. Delete that term and renormalize to obtain $B(x)=\sum_{j>1}\widetilde p_j x^{r_j}/(1-\widetilde p_1)$, between $\widetilde p_2 x^{r_2}/(1-\widetilde p_1)$ and $x^{r_2}$.

The reciprocal itself is legitimate by bounded spectral calculus, $F(0)=0$. For $0\le x\le1$,
$$
 x\le F(x)\le\min(x/\widetilde p_6,x^{\bar r}),\qquad
 \bar r(1-x)\le1-F(x)\le1-x.                                      \tag{1}
$$
Use $\widetilde p_6\le xD(x)\le1$, weighted AM–GM and the tangent of $x^{\bar r}$ at one. The constants in the linear comparisons are sharp by the endpoint limits. The loss bound also holds on the normalized state after any wait. With $Z(t)=\operatorname{Tr}X$,
$$
 0\le\log\operatorname{Tr}F(X)-\log Z(t)\le\log(1/\widetilde p_6).\tag{2}
$$
For $c=0$ this costs at most $\log(172/3)$ at the **same** period $t=2au$ in [GA30.5](activation30.md). Thus the two growth hypotheses are equivalent. For a moving tilt the cost must be retained. Even subtracting $X$ gives just a heat difference up to constants,
$$
 (1-\bar r)x(1-x)\le F(x)-x\le (1/\widetilde p_6-1)x(1-x).
$$
Indeed $1-xD(x)=\sum_j\widetilde p_j(1-x^{1-r_j})$ and each summand without its weight is between $(1-r_j)(1-x)$ and $1-x$ for $x>0$. Take the continuous extension of the final inequality at zero. Tracing compares with $Z(t)-Z(2t)$.

A positive spectral function need not be a positive mixture of ordinary time steps. The second derivative of $\log F(e^{-v})$ in $v$ is minus the strictly positive variance of $r_j$ under weights proportional to $\widetilde p_j e^{v r_j}$. A positive mixture of $e^{-uv}$, $u\ge0$, has convex logarithm by Hölder. They cannot agree even at three distinct spectral points.

For $k$ independent replicas the logarithmic cost of separate replacements is at most $k\log(1/\widetilde p_6)$ over $k\log Z(t)$. Applying $F$ once to $X^{\otimes k}$ costs this constant just once over $k\log Z(t)$. On the **same** transfer,
$$
 Z(kt)\le\operatorname{Tr} F(X^k)\le\operatorname{Tr} F(X)^k
        \le\min(\widetilde p_6^{-k} Z(kt),Z(\bar r kt)).
$$
Here $F(x^k)\le F(x)^k$ by Jensen on $x^{-r_j}$. Replica counts do not advance Wilson time.

For the nonzero free massless Bose modes of GA30 at $t=C\log L$, each of order $(L/t)^3$ modes with $0<|2\pi j/L|\le1/t$ contributes at least $\log(1+e^{-1})$ to $\log Z(t)$, even restricting occupations to zero and one. By (2) the reciprocal trace fails the same sublinear budget. Conversely appending a two-level factor of energy $L^{-2}$ to a passing heat test adds at most $\log2$ to ordinary log heat. By (2) the reciprocal test still passes at zero tilt. The extra state has loss tending to zero at every fixed physical increment. The separate vacuum and coverage problems remain.

## 2. A sign test at two time scales

Keep the stationary Markov representation of [ES36](sector36.md). Let $q$ be the largest one-step eigenvalue on the neutral complement of the constant, and $x$ the largest one-step eigenvalue on the entire vacuum complement. Thus $0\le q\le x<1$, $\Gamma_b=1-q^b$ and $d_b=1-x^b$ for integers $b\ge1$. Let $\omega_b$ be the minimum of the three stationary endpoint overlaps with the second endpoint flipped, as in ES36 §3. Then
$$
 x^b\,\frac{x-q}{1-q}\le 1-\omega_b.                              \tag{3}
$$
This gives an upper bound on $x$ by the unique root in $[q,1]$ with equality on the right. The bound survives every wait since it is on the whole complement.

If $x=q$ the assertion holds. Otherwise take a real unit eigenfunction $f$ of eigenvalue $x$ in a nontrivial character. Put $s=\operatorname{sgn}f$, zero at zeros, and $\mu=\pi|f|=\langle s,f\rangle$. Since $|f|$ is neutral and the kernel is nonnegative,
$$
 (1-q)(1-\mu^2)\le \langle |f|,(1-R)|f|\rangle\le1-x.
$$
Take a seam flip $\sigma$ under which $s$ is odd. The **operator** positivity of $R^b$ and the actual lag-$b$ endpoint law $J_b$ give
$$
 x^b\mu^2\le\langle s,R^b s\rangle
 =\tfrac12\int s(y)s(z)\,d(J_b-J_b^\sigma)(y,z)
 \le 1-\omega_b.
$$
The first inequality keeps the projection onto $f$. The last uses probability-convention total variation. Combining proves (3).

Using the neutral estimate only at lag $b$ gives the explicit weaker consequence
$$
 d_b\ge \frac{1+\Gamma_b-\sqrt{(1+\Gamma_b)^2-4\Gamma_b\omega_b}}{2}
 \ge\frac{\Gamma_b\omega_b}{1+\Gamma_b}
 \ge\frac{\Gamma_b\omega_b}{2}.                                 \tag{4}
$$
Indeed $(x^b-q^b)/(1-q^b)\le(x-q)/(1-q)$ by convexity, so $(1-d_b)(1-d_b/\Gamma_b)\le1-\omega_b$. This sharpens the $1/4$ constant in ES36 (3). For $ab\to T>0$, if $\liminf(-\log q)/a\ge m>0$ and $\liminf\omega_b\ge w>0$, the lower limit of $(-\log x)/a$ is at least the unique $E\in[0,m]$ with
$$
 (1-E/m)e^{-TE}=1-w,\qquad E\ge w/(T+1/m).
$$
For any subsequential limit below $m$, use $(x-q)/(1-q)=1-(1-x)/(1-q)$ and $q\le e^{-a(m-\varepsilon)}$ eventually, then let $\varepsilon\downarrow0$. Use $1-e^{-TE}\le TE$ for the simpler bound. Both physical inputs are open.

**Sharp control.** For any $0\le q<1$ take a two-point neutral variable with $\pi(A)=p\in(0,1)$ on one point and kernel $K=qI+(1-q)\Pi$, where $\Pi$ draws from $\pi$. Append three uniform independent signs. Retain all signs when both successive neutral states belong to $A$, otherwise refresh all uniformly. The reversible chain has neutral block $K$ and each nontrivial character block $1_A K1_A$, a rank-one positive operator with eigenvalue $x=q+(1-q)p$. At lag $b$ all signs are transmitted with probability $p x^b$. The transmitted pair law and its one-sign flip are disjoint, and the refreshed part is unchanged. Thus $1-\omega_b=p x^b$ and (3) is exact at **every** lag simultaneously. At $b=1$ this saturates (4)'s quadratic. Taking $q=0$ and $p\uparrow1$ gives $d_1/(\Gamma_1\omega_1)\to1/2$. Mixing the one-step kernel by a vanishing fraction of $(I+\Pi_{\rm full})/2$ gives strictly positive entries and a positive definite operator with the same limiting examples at each fixed lag. These are abstract reversible controls. No sharpness within the Wilson family is asserted.

[Exact finite tests](gas37.py) and [output](GAS37.txt) check the scalar comparisons, time versus replicas and the sharp sign control. They do not establish the Wilson physical estimates or a matched continuum theory.

The sharp sign argument and finite control are by heat_probe37. Source inspection by chain_source37 and the lead, with integration and proof review by lead37. All three were explicitly selected OpenAI GPT-6.3 Astra at max. The dispatching launcher was unconfirmed and did no research. No Lean replay. Searches of main and open PRs for Chain Theory, Dirichlet polynomial and twist overlap gave no corresponding estimate. Compared [Lange, Liu, Peyerimhoff and Post](https://arxiv.org/abs/1502.06299) on magnetic Cheeger inequalities as in ES36. The proof above uses neither a graph theorem nor a zeta assertion. Next bound the actual Wilson endpoint ambiguity and neutral loss at one matched physical scale.
