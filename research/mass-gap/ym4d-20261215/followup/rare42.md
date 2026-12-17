# RF42. The first flip after a quiet interval costs a full logarithm

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead42. Exploratory extension of [QB42](quant42.md), [BF42](freeze42.md) and [AX42](critic42.md). The binary event below converts a sum of squared predictions into the entropy of a location. This avoids the iterated logarithm of the earlier scale-by-scale argument.

## 1. The estimate

Use QB42 §§1–3 unchanged, including the actual stationary Perron normalization in four-dimensional isotropic pure SU(2) Wilson, infinite time first at even spatial side $n$, $a\downarrow0$, $L=na\to\infty$. With $R$ the physical normalized transfer and $Z_j=\operatorname{Tr}R^j$ assume
$$
 2au\sim C_*\log L,\qquad A=1+\log Z_{2u}=o(L),\qquad
 A\le L^{\delta+o(1)},\quad 0\le\delta\le1,\quad C_*>0.
$$
Put $T=L/A$. For $0<E<(3-\delta)/C_*$, $|F|\le1$ any of the bounded gauge-invariant local words there, $g$ its time prediction and $\nu_g$ its cutoff spectral measure,
$$
 \boxed{\qquad\int_{[0,E]}\min(Tx,1)\,d\nu_g(x)\lesssim
                                              \frac1{\log T}.\qquad} \tag{1}
$$
In particular all mass in $[\epsilon_L,E]$ vanishes for $\epsilon_L T\log T\to\infty$. This is an absolute bound for the specified observations. As before it gives no relative control on disappearing cutoffs. The constant can depend on $E$, the slack and the physical support bounds. No matching rate is used.

## 2. An entropy inequality for the time of a flip

Take a stationary time row of true bits $B_i\in\{-1,1\}$, with $B_i$ a translate by $is$ steps of $B_0$. Its reading is invariant under time reflection about its center, with temporal radius strictly below $s/2$, $s$ even. Take time site reflection positivity for these cylinder functions, as holds on the stationary Wilson path by the same finite-circle argument as AX42 §1. No Markov property of the bits is assumed.

Let $k\ge4$, $l=\lfloor k/2\rfloor$, and put
$$
 A_i^{\rm flip}=\{B_{i-k}=\cdots=B_{i-1}\ne B_i\},\qquad
 p_*=\Pr(A_0^{\rm flip}),\qquad p=\Pr(B_{-1}\ne B_0).
$$
For an $N$-bit row,
$$
 H_{\rm Sh}(B_0,\ldots,B_{N-1})
      \ \ge\ \left\lfloor\frac{N}{4k}\right\rfloor l p_*\log l .
                                                                    \tag{2}
$$

**Proof.** Divide the row into disjoint consecutive blocks of $4k$ readings, ignoring any terminal remainder. Use indices relative to the start of each block and let $\mathcal P$ be the bits strictly before the block within the row. At offsets $j\in\mathcal J=\{2k,\ldots,2k+l-1\}$ the flip events are disjoint and are functions of that block. Write $f_j=1_{A_j^{\rm flip}}$ and $u_j=\mathbb E[f_j\mid\mathcal P]$. For the site reflection $\theta$ at $-s/2$ relative to the block, the whole prefix and $f_j$ are on opposite sides. Thus
$$
 (\mathbb E u_j^2)^2=(\mathbb E u_j f_j)^2
       \le\mathbb E[u_j\theta u_j]\ \mathbb E[f_j\theta f_j]
       \le\mathbb E u_j^2\ \mathbb E[f_j\theta f_j].
$$
Crucially, **after translating** the first event by $-js$ to offset zero, its reflected partner is the event
$$
           B_{-2j-1}\ne B_{-2j}=\cdots=B_{-2j+k-1}.
$$
As $j$ varies these partner events are disjoint too. Two starting indices differ by at most $2(l-1)<k$, so one required change is inside the other's constant run. Consequently
$$
       \sum_{j\in\mathcal J}\mathbb E u_j^2
        \ \le\ \sum_{j\in\mathcal J}\mathbb E[f_j\theta f_j]
        \ \le\ p_* ,
       \qquad \sum_{j\in\mathcal J}\mathbb E u_j=l p_* .             \tag{3}
$$
The block reveals the index of the event, or a null symbol. Dropping the latter's nonnegative entropy contribution and using convexity of $-\log$ under weights proportional to $u_j$ gives
$$
 H_{\rm Sh}(\text{block}\mid\mathcal P)
 \ge \sum_j\mathbb E[u_j\log(1/u_j)]
 \ge l p_*\log\frac{l p_*}{\sum_j\mathbb E u_j^2}
 \ge l p_*\log l .
$$
The zero case is immediate. Sum the entropy chain. The argument applies to every fixed common public threshold and can then be integrated. A separate average of independently chosen thresholds at different positions would change the bit process.

For any $m>k$,
$$
        \Pr(B_0\ne B_m)\le k p + m p_* .                            \tag{4}
$$
Indeed a change among the first $k$ steps costs at most $kp$. If there is a first change later it has the required preceding constant run. No assertion of statistical independence of changes is involved. At $N\ge8k$ the last term in (4) is bounded by $8km\,h_s/(l\log l)$ for $h_s=H_{\rm Sh}(\mathrm{row})/(N-1)$.

## 3. Applying the inequality on Wilson paths

Use the $J$-term average $G$ of QB42 §2 and replace it by $\widetilde G=(G+\theta_0G)/2$, now exactly symmetric about time zero. The cutoff variable $Y=1_{[0,E]}(H)g(X_0)$ is fixed by this reflection. Both the error in QB42 (4) and the spatial shift bound are preserved by averaging. Use a single shared uniform threshold on $[-1,1]$ for all readings of $\widetilde G$, always taking the entropy and the predictions before integrating the threshold. Choose a temporal radius $r=O(Jh)$ containing the support in its interior. The proof of QB42 (5) applies verbatim, since its comparison is transverse in space, its row already allows either orientation and $N$ centers occupy time length at most $n/8$ before end padding. In particular all rows still fit the required half slab.

Use $0<\gamma<\min(\kappa,1-\alpha)$ from QB42 §4, an even step $s$ with $as\sim T^{1-\gamma}$, and put
$$
       m=\lfloor T/(as)\rfloor,\qquad k=\lfloor\sqrt m\rfloor,
       \qquad N=2\lfloor n/(16s)\rfloor+1 .
$$
Here $m\asymp T^\gamma$, $N\gtrsim A m$ and $s/r\to\infty$. Equation (4) is on the stationary path even if the auxiliary row for (2) is shorter than $m+1$. Write an overline for threshold integration. For this row and the separate row of spacing $s/2+r$, QB42 (5) gives integrated entropy per transition at most $C/m$. Since the orientations coincide, BF42 (3) at spacing $s/2+r$ yields $\bar p\le C/m$ at spacing $s$. Equation (2) at $s$, using $N/k\to\infty$, yields $\bar p_*\lesssim1/(m\log m)$. Therefore (4) gives
$$
      \mathbb E|\widetilde G-U_{ms}\widetilde G|
          =2\,\overline{\Pr(B_0\ne B_m)}
          \lesssim m^{-1/2}+1/\log m \lesssim 1/\log T .
$$
Since $|\widetilde G|\le1$, its squared displacement has the same upper order. Replace both endpoints by $Y$ using the power error. Now $ams\sim T$ and
$\|Y-U_{ms}Y\|_2^2=2\int_{[0,E]}(1-e^{-ams x})\,d\nu_g(x)$.
This proves (1).

## 4. Discriminating long-time tests

For a centered tested word with low-band mass at least $b>0$ on a subsequence, (1) places mass at least $b/2$ below $C_b/(T\log T)$ there for some fixed $C_b$. Thus, by cutoff vacuum simplicity,
$$
       Z_{n/2}-1\ge e^{-C_b A/(2\log T)},\qquad
       \langle g,R^{n/2}g\rangle\ge(b/2)e^{-C_b A/(2\log T)}.       \tag{5}
$$
The second test uses only a bounded reflected pair of the **original** mark. In particular, in addition to the short heat, either of the following would eliminate every extra vacuum on a total matched centered system.

* Require $(\log T/A)\log(1/(Z_{n/2}-1))\to+\infty$. Examples are $A=o(\log L)$ with $\limsup Z_{n/2}<2$, or $A=O(\log L)$ with $Z_{n/2}\to1$.
* For each centered mark require vanishing of its return at $n/2$ if $A=O(\log L)$. For general $A$, require $\log(1/\langle g,R^{n/2}g\rangle)/(1+A/\log T)\to+\infty$, allowing infinite deficit for zero return.

In particular the first bound allows $Z_{2u}$ **itself** as large as a fixed power of $L$ with long heat tending to one. In this example $\delta=0$, so the limiting lower edge would be $3/C_*$ on the whole vacuum complement, by positive-time spectral matching on the total family. The ratio bound for every fixed physical increment $\Delta>0$ and arbitrary limiting wait would be $e^{-3\Delta/C_*}$. These remain conditional statements. Neither the upper heats, the pair decay, totality in an enlarged sector nor the nontrivial interacting matching have been obtained.

The Markov process with independent flips of probability $1/m$ has $p_*\sim1/m$ when $k\sim\sqrt m$ and entropy rate asymptotic to $(\log m)/m$. This shows why the factor $\log m$ is paid. At probability $1/(m\log m)$ per step the entropy rate is asymptotic to $1/m$, and the change over $m$ steps has probability asymptotic to $1/\log m$. A power gain cannot follow from that row price and RP alone. A static bit costs at most one bit and is never detected by (2). Periodic flips once per $m$ steps with a uniform random phase avoid paying repeated location entropy. They violate the RP step (3) for late blocks. The second moment bound in (3) is specific to the reflection argument, even though the entropy chain uses only earlier bits. The gapped, gapless and Wilson comparison tests in BF42 still apply to the unchanged short-heat assumption.

For the scalar examples in QB42 §5 one can prescribe $1\ll A_0=o(L)$ consistently. Add $\lceil\exp(A_0-1+2au x_0)\rceil$ unobserved levels at fixed energy $x_0>E$ beside the cutoff vacuum and a single low level. Then $A=A_0+o(1)$ and these extra levels contribute $\exp[-Lx_0/2+o(L)]$ at the long period. This models only spectral prices. It has no asserted Wilson realization.

For background see the site reflection argument in M. Biskup, [Reflection positivity and phase transitions, §5, (5.5)](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=44). The actual Wilson RP input is AX42 §1. Reused the BF42 searches and the same separate arithmetic reading records. No arithmetic result is assumed. [Diagnostic](rare42.py) and [log](RARE42.txt) test the reflected disjointness, entropy price and a non-RP failure. Next either obtain one of the two upper witnesses in (5) at a matched coupling and the short heat, or test whether the location price can be paid with measured transverse information alone.
