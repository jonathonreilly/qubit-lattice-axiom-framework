# CC43. Bounded integer samples and longer time circles

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, conecheck43. Same-family adversarial reading and working extension of [CE43](cone43.md) at [7b8d3b2](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7b8d3b2ad6d37407bdd5abf0d788c77b455f1c8d). No independent standing. The extension spends the logarithm of the **ratio** of the skew upper bound to the actual torus partition. The principal estimate charges the physical heat on the actual circle linearly.

## 1. Finite statement

Keep CE43 §1, including the even spatial period $n$, infinite time first, full physical Wilson transfer at the true Perron normalization, real gauge-invariant mark of modulus at most one, even $d$ and even pitch $h\ge8d$. Write $y=\tau x$, $M=n/h$, $L=na$, $g=V(F)$. For any integer $m\ge1$ set
$$
 Z=Z_{mn},\qquad D=Z_{n/2}^{2m}/Z,\qquad B=1+\log D,\qquad A=B+\log M.
$$
Here $D\ge1$ by the inequality for powers of the sum of nonnegative numbers. For $M$ sufficiently large and $0<\tau E<c_0$, with absolute constants,
$$
 \int_{[0,E]}\min(1,mLx)^2\,d\nu_g(x)
 \le C Z B^3\left[(\tau E)^2+\frac{m A^3}{M^2}\right].             \tag{1}
$$
There is a separate estimate without the logarithm of $M$,
$$
 \int_{mLx\le1}(mLx)^2\,d\nu_g(x)
 \le C Z^2\frac{m B^3}{M^2}.                                       \tag{2}
$$
One can use the smaller of (1) and CE43 (1) at $m=1$. For $Z_{n/2}=O(1)$, (2) costs $O(M^{-2})$ at $m=1$. This is only the very lowest band.

## 2. Geometry and the real samples

Use ordinary probability $Q_m$ on the $mn\times n^3$ torus. CE43 (2) holds with $n$ replaced by $mn$ in the Hilbert–Schmidt padding and with price $Z$. Indeed the squared norm of $R^\ell K_F R^{mn/2-d-\ell}$ on the unit vacuum is bounded by its squared Hilbert–Schmidt norm. Expanding the latter gives the trace of $K_F^*R^{2\ell}K_FR^{mn-2d-2\ell}$. Its unnormalized path integral carries exactly $\lambda^{-mn}$. This applies also to products of shifts combined linearly in one time slab. No stationary and periodic expectations are identified.

For sign $\sigma=\pm1$ and spatial axis $i$, put $v=e_0+\sigma e_i$, $w=e_0-\sigma e_i$. The level $t+\sigma x_i$ has period $n$. In its covering strip the pure tangent period is $mnw$, since the original period lattice is generated in these two coordinates by $mnw$ and $\sigma n e_i$. One transfer step advances two levels by $v$. At closure after $n/2$ steps the residual shift is
$$
 (n/2)v-\sigma n e_i=(n/2)w\pmod{mnw}
$$
up to the convention of action on functions. Even $n$ is sufficient. The shift need not be an involution.

Use [NT39 §1](tensor39.md) and [DT40 §2](diagonal40.md) on this strip. In coordinates $(t,\sigma x_i)$ reflection in level $q$ sends $(t,s)$ to $(q-s,q-t)$, hence preserves the tangent period and carries the preceding plane to the next by $v$. This reflection need only act on the strip. It fixes both endpoints of each split crossing plaquette in that plane. For the paths $s_1,s_2$ in the same endpoint order the private Gaussian factors give $e^{-\beta}\mathbb E\exp(\sqrt\beta N\cdot(s_1+s_2))=e^{\beta s_1\cdot s_2}$ by unit quaternion norms. Retain separately the action's constant per face. Thus the two-level transfer $S$ is a half kernel times its adjoint, with nonnegative kernel and finite Hilbert–Schmidt integral. Reversing axis $i$ reverses the corresponding links as well. A bounded real insertion, in either orientation, is dominated by the unmarked slab power.

For the plain trace $W=\operatorname{Tr} S^{n/2}$ the periods are $mnw,(n/2)v$. Subtract $2m$ times the second from the first to get $-2m\sigma n e_i$. Read in time at length $n/2$ with spatial period $2mn$ in $i$ and a closing translation. Drop that unitary in a positive trace, then use $\sum a_j^{2m}\le(\sum a_j)^{2m}$ on the rotated $i$ transfer with $a_j$ its nonnegative eigenvalues to power $n$. With identical local constants this gives
$$
 W\le\mathcal Z(n/2,2mn,n,n)
 \le\mathcal Z(n/2,n,n,n)^{2m}=\lambda^{mn}Z_{n/2}^{2m}.
$$
The denominator is $\lambda^{mn}Z$. In particular replacing the true closure by the plain trace as an equality would change the quotient.

For two bounded marks separated by $b\ge C h$ cyclic levels, use the two empty gaps of CE43 §2. Their total, plus both common slab widths $q'=O(h)$ in transfer steps, is $n/2$. Each anchor can be padded to an adjacent even level. With the seam away from the motion, replace the gaps by $g_1+z,g_2-z$ on $|z|<c b$, retaining real parts above $2q'$. Use [GA30.3](activation30.md) with largest dyadic $p\le n/(2q')$, reserving $n/(2p)-q'$ from each following gap, splitting at the seam or commuting the seam shift through a plain power as needed. The two padded costs $W^{1/p}$ and the remaining powers' costs $W^{2\operatorname{Re}(l)/n}$ multiply to $W$. The closing unitary costs one. The two slab kernels are Hilbert–Schmidt and the positive-real gap powers are operator-holomorphic, including for degenerate $S$. Hence the displaced expectation $f$ is holomorphic with $|f|\le D$. At **every integer** inside the disk it is a genuine expectation of translated marks, so $|f|\le1$ there. When applying spatial differences one of the directions can be $-v$, which only reverses the displacement parameter.

## 3. A derivative estimate from the integer samples

For positive integers $s,j$ with $js\le c b/4$ the preceding function satisfies
$$
 |\Delta_s^j f(0)|\le\left(\frac{C(B+j)s}{b}\right)^j .            \tag{3}
$$
Here $\Delta_s$ is a forward difference. The backward version follows by reflection. Set $N=\lceil16(B+j)\rceil$ and $R_0=cb/4$. For $R_0<C_1 N$ use the trivial $2^j$ from the samples and enlarge $C$. Otherwise fix any real $|t|\le R_0$. The function $f(t+R_0 u)$ is bounded by $D$ on $|u|\le2$. Its degree-$N$ Taylor polynomial $P$ at zero has error at most $D2^{-N}\le1$ on $|u|\le1$. The polynomial
$$
 Q(u)=(1-u^2)^N P(u)
$$
has degree at most $3N$, modulus at most two at every sample $u=(k-t)/R_0$ in $[-1,1]$, and modulus at most $2D(3/4)^N\le1$ for $1/2\le|u|\le1$ real.

Here is the needed interior polynomial bound. Put $S_* =\sup_{[-1,1]}|Q|$. The maximum principle on $|w|\ge1$, including infinity, applied to $w^{-3N}Q((w+w^{-1})/2)$ gives $|Q(z)|\le S_* |w|^{3N}$ at a root $w$ of $w+w^{-1}=2z$ with $|w|\ge1$. For $|z|\le 7/8$ one has $\log|w|=|\operatorname{Im}\arcsin z|\le C|\operatorname{Im} z|$, by integrating the bounded derivative vertically from the real axis. Cauchy on radius $1/(16N)$ gives $|Q'|\le C_2 N S_*$ at real $|u|\le3/4$. If $S_*>2$, its maximizer lies in $(-1/2,1/2)$. Comparing to a sample within $1/R_0$ yields $S_*\le2+C_2 N S_*/R_0$. Choosing $C_1\ge2 C_2$ gives $S_*\le4$. The endpoint weight is what permits spacing of order $1/N$.

On $|u|=j/(8N)$ the same polynomial bound gives $|Q|\le4e^{Cj}$ and $|(1-u^2)^{-N}|\le e^{Cj^2/N}$. Cauchy for $P$ there yields
$$
 |f^{(j)}(t)|=R_0^{-j}|P^{(j)}(0)|
 \le R_0^{-j}j!(8N/j)^j 4e^{C'j}\le(C''N/b)^j .
$$
Integration over the $j$ difference intervals proves (3). This argument requires no uniform bound by one between samples.

As in CE43 (5), a single-axis order-$k$ difference of even stride $u$ with both diagonal projections separated by $b$, $ku\le c' b$, now costs at most
$$
 \left(\frac{C(B+k)u}{b}\right)^{k/2}.                            \tag{4}
$$
Indeed split the stride into its two half-diagonals. Keep at least $k/2$ differences of one sign in each term, expanding all others as translations. The signs can be selected separately per term. Expanding a second order-$k$ difference on the other mark also costs at most $2^k$. For small $c'$ all resulting base separations remain at least $b/2$, so (3) applies. Coefficients cost at most $8^k$, absorbed in $C$. If the base before absorption exceeds one use the original trivial $4^k$.

## 4. Spectral estimates

Let $F_r$ average the translated mark over the CE43 spatial grid $h\{0,\ldots,r-1\}^3$ with normalization $r^{-3}$, allowing arbitrary real weights of modulus at most one, $r\le M/100$. Split it about time $d/2$ and form $C_\pm(j)$ as in CE43 §3 with $Q_m$. Every fixed symmetric stencil vanishing to order eight at one costs $C B^3/r^3$. Factor out the eighth difference. At grid separation $l$ in maximum norm, using a largest spatial coordinate and time, (4) gives $C\min(1,(B/(1+l))^4)$ including the bounded shifts of the stencil and the trivial nearby estimate. Summation costs
$$
 C r^{-3}\sum_{l\ge0}(1+l)^2\min(1,(B/(1+l))^4)\le C' B^3/r^3 .
$$
The weights only decrease the absolute majorant.

The spectral sign computation of CE43 applies with $M$ replaced by $mM$ in the circle length. At each strictly separated lag $1\le j\le16$, $\pm C_\pm(j)$ is a nonnegative mixture of $e^{-jz}+e^{-(mM-j)z}$, since $K_\pm^*=\pm K_\pm$. Zero transfer modes vanish in the two positive gaps. Thus the odd terms satisfy $C_-(1)\le\cdots\le C_-(4)\le0$. Use the centered eighth difference directly,
$$
 35 C_-(0)\le35 C_-(0)-56 C_-(1)+28 C_-(2)-8 C_-(3)+C_-(4)
 \le C B^3/r^3.
$$
For the even terms use CE43 (6). Indeed $0\le D_{2j}\le2D_j$ for $j=1,2,4$ by the monotone gap between the exponential factors. The coefficient lower bound is $4096-2\cdot1344-8=1400$. The stencil kills powers zero through seven by symmetry and the three roots $4,16,64$ of $4096-1344X+84X^2-X^3$. Keeping the vacuum pairs in $D_1$ costs $Z$, with factor $e^{ad x}\ge1$ and kernel
$(1-e^{-y})e^{-y}(1-e^{-(mM-3)y})\ge c y(1-e^{-mMy/2})$ on $y\le1$. For the odd part use the Hilbert–Schmidt estimate at $\ell=0$ and reflection Cauchy. Consequently
$$
 \int_{y\le1} y(1-e^{-mMy/2})\,d\nu_{V(F_r)}
 \le C Z B^3/r^3 .                                                 \tag{5}
$$
There is no spectral sign assumption at lag zero.

For (2) take $r=\lfloor M/100\rfloor$. Given any joint spatial character $\chi$, weight the grid separately by the real and imaginary parts of $\overline{\chi}$ on the actual translated sites. The complex linear combination of the two resulting spatial multipliers equals one on that character, even with pitch aliases. The sum of their squared moduli is at least $1/2$ there. Apply (5) twice and restrict to that character and $mMy\le1$, using $(mMy)^2\le C mM y(1-e^{-mMy/2})$. This gives $C Z m B^3/M^2$ per character. The number of occupied characters on this band is at most the rank of the band, at most $eZ$ by the actual heat. This proves (2).

For (1) use the unweighted mean. Set $\ell=\lfloor n/10\rfloor$. Spatial differences of stride $jh$, $1\le j\le r$, on both copies in the Hilbert–Schmidt estimate have initial separations $2\ell+d\ge n/6$ modulo **$n$** in both diagonal projections. By (4),
$$
 \|R^\ell(1-U_i^{jh})^k g\|^2
 \le Z\left(C(B+k)r/M\right)^{k/2},\qquad kr\le c'M.
$$
Use dyadic $r\le c_3 M/A$, $k=\lfloor\epsilon M/r\rfloor$. First take $\epsilon$ small, then $c_3$ sufficiently small that $k\ge B$, $k\ge\epsilon M/(2r)$. This makes the right side at most $Z\,12^{-2k}e^{-4k}$. On $y\le c_1/r$ the squared inverse heat price is at most $e^{2c_1 M/r}$, independent of $m$. Take $2c_1<\epsilon$. For the joint measure of $g$, this bounds the integral of $|1-\omega_i^{jh}|^{2k}$ on that band by $Z\,12^{-2k}e^{-c_2 M/r}$. When the product of the three averaging multipliers has modulus below $1/2$, some coordinate has mean distance of its phases from one above $1/6$, since $(5/6)^3>1/2$. Jensen over $0\le j<r$ and the union bound give exceptional mass at most $3Z e^{-c_2 M/r}$. By (5),
$$
 \int_{y\le c_1/r} y(1-e^{-mMy/2})\,d\nu_g
 \le C Z(B^3/r^3+r^{-1}e^{-c_2 M/r})\le C' Z B^3/r^3
$$
after decreasing $c_3$ to make the exponential at most $M^{-3}$. On $c_1/(2r)<y\le c_1/r$ the mass is at most $C Z B^3/r^2$. Summing only shells meeting $y\le\tau E$ costs $C Z B^3(\tau E)^2$ for $c_0<c_1/2$. At the largest admissible dyadic $r$ use $\min(1,mMy)^2\le C mM y(1-e^{-mMy/2})$, costing $C Z B^3 m A^3/M^2$. If no dyadic fits the latter bound is trivial by $A>c_3 M$. This proves (1).

## 5. Conditional consequences

Let $a\downarrow0$, $L\to\infty$, with $\tau$ bounded above and away from zero. A first case uses no short heat. For $m=1$, $Z_{n/2}=O(1)$, (1) gives the CE43 conclusion
$$
 \lim_{E\downarrow0}\limsup\nu_g([\varepsilon/L,E])=0
 \quad\text{for every }\varepsilon>0.                              \tag{6}
$$
A second case allows a growing ratio. Use [TR42 §4](tensor42.md) with $2au\sim C_*\log L$, $1+\log Z_{2u}\le L^{\delta+o(1)}$, $0\le\delta<1$. Suppose
$$
 1+\log Z_{n/2}\le L^{\alpha+o(1)},\qquad
 m\le L^{\eta+o(1)},\qquad Z_{mn}\le L^{\rho+o(1)}
$$
for nonnegative $\alpha,\eta,\rho$. One can always take $\alpha=\delta$ here. If
$$
 \rho+3(\alpha+\eta)<2(1-\delta),\qquad
 \rho+6\alpha+7\eta<2,                                             \tag{7}
$$
then for every $0<E_0<(3-\delta)/C_*$,
$$
 \int_{[0,E_0]}\min(1,mLx)^2\,d\nu_g(x)\longrightarrow0 .           \tag{8}
$$
Indeed choose $(\rho+3(\alpha+\eta))/2<\gamma<1-\delta$. Apply (1) to $E=L^{-\gamma}$ using $A,B\le L^{\alpha+\eta+o(1)}$, and TR42 to $[L^{-\gamma},E_0]$ for a centered word. Subtracting a constant affects only energy zero and costs at most a factor two in the modulus. For $\alpha=\delta$ the single condition $\rho+6\delta+7\eta<2$ suffices.

Alternatively, given [RF42 (1)](rare42.md) with its hypotheses including $T=L/(1+\log Z_{2u})\to\infty$, $0\le\delta\le1$, write $J=Z B^3$. The left side of (8) is bounded by
$$
 C\left(\frac{1}{\log T}+\left(\frac{J}{(T\log T)^2}\right)^{1/3}
                 +\frac{Jm A^3}{M^2}\right).                         \tag{9}
$$
Indeed split at $E=(JT\log T)^{-1/3}$, use (1) below and the RF42 upper bound $C(1+(TE)^{-1})/\log T$ on the mass above. Constants may depend on $E_0$ and the support bounds. This separate implication reads RF42 and requires its fixed positive edge slack.

Suppose now there is positive-time Gram matching as in CE43. Compact spectral tests pass to the limit by approximating continuous functions of $e^{-x}$ vanishing at infinity in $x$ by polynomials with zero constant. This uses the bounded norms of the marks. Under (6) with $m=1$ or (8), the Gram matrix on $[0,1/(mL)]$ converges to the limiting Gram matrix at zero. Indeed use a fixed continuous compact cutoff equal to one near zero and supported in $[0,E]$, use the corresponding mass bound outside the moving interval, then let $E\downarrow0$. Cross terms follow by Cauchy. The long return $\langle g,R^{t}g\rangle$ converges to that same diagonal entry whenever $at\to\infty$ and $t\le Cmn$. To see this, outside $[0,E]$ pay $e^{-atE}$, in $[\varepsilon/(mL),E]$ use the mass bound, and below it the return multiplier lies between $e^{-C\varepsilon}$ and one. Thus vanishing of the original centered late pairs suffices for simplicity on a total matched centered family. There is no conclusion for an orthogonal sector omitted from that family.

More quantitatively take $q$ centered marks with positive definite limiting zero Gram matrix. Work with common padding and pitch for this finite list. Under the first or second case above with $Z$ bounded, (2) forces
$$
 Z_{mn}\ge1+q\exp\!\left(-C_q Z\sqrt{mB^3}/M\right)              \tag{10}
$$
eventually. The constant also depends on the least eigenvalue of the limiting Gram matrix. Indeed $s=C_q Z\sqrt{mB^3}/M$ tends to zero by the stated bounds. The trace of the discarded Gram matrix on $s<mLx\le1$ is at most $C q Z^2mB^3/(M^2s^2)$, smaller than half that least eigenvalue for $C_q$ large. Hence at least $q$ cutoff states counted with multiplicities survive below $s/(mL)$ in addition to the Perron vacuum, as the marks are exactly centered at cutoff. Each contributes at least $e^{-s}$ to the trace. For the version of (9) use this argument when its right side tends to zero and $Z$ is bounded.

In particular, at bounded $Z_{n/2}$ an extra matched centered atom forces $Z_{n/2}\ge Z_n\ge2-O(1/M)$. Even a subsequence with $M(2-Z_{n/2})\to+\infty$ excludes it. Under $6\delta+7\eta<2$ and the short bound, $\liminf Z_{mn}<2$ suffices by restricting to a subsequence with $Z\le2-\varepsilon$ for fixed $\varepsilon>0$. This allows, for example, $\delta=0$ and any $\eta<2/7$. Under (8) the strict threshold can instead apply in a common reducing sector containing the observed centered states and vacuum, while (7) still reads the full physical heats. Indeed a strict margin excludes all positive levels through $\varepsilon/(mL)$ there for some fixed $\varepsilon>0$. No claim about simplicity is available from (10) for an extra level of energy $o((mL)^{-1})$ without a discriminating price or pair. The examples of invisible labels in TR42 and RF42 still apply. All heat and matching hypotheses remain to be supplied at a nontrivial interacting tuning.

## 6. Reading and tests

The CE43 argument survived the same-family reading within its stated assumptions. In particular $M$ need not be integral, the projection grids can alias momenta without invalidating the mean estimate, and a fixed finite upper bound in an observed sector does not replace the full torus price. The trace, both diagonal orientations, parity signs, dyadic cutoff and limiting order are included above. This reading used CE43, GA30.3, NT39 §1, DT40 §2, TR42 §4 and RF42 (1), with the earlier source context in the round 43 prior digest. Targeted GitHub reads on 17 December 2026 found no default-branch hits for Joukowski Wilson, “diagonal transfer”, or “Taylor” with “Schatten”, and no matching open PRs for “diagonal transfer” or “Wilson” with “Schatten”. The retrieval was restricted to GitHub. The polynomial estimate has been derived here. No priority claim.

The [finite test](conecheck43.py) with [output](CONECHECK43.txt) exercises the quotient and seam, central polynomial weighting, stencil, character multipliers and long trace scale, including perturbed comparisons. It provides no experimental Wilson input or proof of the analytic bounds.

One diagnostic takes $M=L=j^6$ and prescribes the heat eigenvalues at $n/2$ as $1,1/2$ and $2^{-2j}$ repeated $2^{3j}$ times. Then $Z_{n/2}=3/2+2^j$, $Z_n=5/4+2^{-j}$. Put unit centered weight on the level $x=(\log 4)/L$. At $E=x$, $m=\tau=1$, CE43 (1) alone has a diverging upper factor whereas (1) here costs $O(j^{-6})$ against a left side of one. The runner prints the two factors before absolute constants, using floating point only for this illustration. This distinguishes the estimates on prescribed spectra. It gives no Wilson realization. Next seek $Z_{mn}<2$ with a strict margin or a vanishing centered pair on the same short-heat tuning, including any missing sector.
