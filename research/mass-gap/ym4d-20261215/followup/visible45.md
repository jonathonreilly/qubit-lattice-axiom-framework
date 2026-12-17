# VH45. A neutral heat lower bound on the calibrated spatial box

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead45. Research argument for the supplied pure isotropic Wilson SU(2) dynamics, probability Haar, half trace, action $\beta\sum_p(1-\operatorname{Re}U_p)$ at any $\beta>0$. No field identification, phase hypothesis, empirical assumption or independent verification. Uses [GA30](activation30.md), [TR42 §§1–2](tensor42.md), [TP35 §1](theta35.md), [MC35 §4](matching35.md) and [CS43 §1](seed43.md). The pressure bound concerns the **original** box on which the reading survives. See [TH45](theta45.md) for a separate comparison on auxiliary cubes.

## 1. Statement

Take time infinite first on each even spatial period $n$. On the physical slice space with stationary measure $\pi$ write $R$ for the actual Perron-normalized transfer, $H=-m\log R$, $L=n/m$, and
$$
 Z_t=\operatorname{Tr}R^t,\qquad h_t=\log\operatorname{Tr}\Pi_0 R^t,
$$
for positive integers $t$, where $\Pi_0$ projects to the flat-neutral sector, retaining the vacuum. Thus $1/m$ is the chosen spacing and $\log Z_t\le h_t+\log 8$ by [J9](joint9.md). For integer $u\ge1$ write $T=2u/m$. At the stationary calibration of MC35 with $q_m\ge q>0$, define
$$
 d=\frac{2}{3\sqrt3},\qquad
 \kappa_j=1-\frac{2-d}{j^2+(j+1)^2},\qquad
 M=\left(\frac29\right)^2\kappa_3\kappa_2^2,\qquad
 M\zeta^4(1-\zeta)^2=q,\quad 0<\zeta<2/3 .
$$
Then at every sufficiently large $m,L$ with the stated support margins, **simultaneously at all** $u\ge1$,
$$
 \boxed{\qquad h_{2u}\ \ge\ c_q\min\left\{ L,\ 
       L\max\{1,L/(1+T)\}^2\zeta^T\right\}.\qquad}               \tag{1}
$$
Constants may depend on fixed choices in the calibration. Existence and the strict upper endpoint for $\zeta$ follow below. This parameter is strictly larger than the small root of $z^4(1-z)^2=16q$ in CS43. No continuum comparison is used. At $T\sim C_*\log L$ the lower power for neutral log heat is $\min(1,3-C_*|\log\zeta|)$ up to $o(1)$. In particular [GA30.5](activation30.md#limits-and-discrimination) with exponent $\delta<1$ requires
$$
                      C_* |\log\zeta|\ge 3-\delta .                \tag{2}
$$
Equation (1) still allows a positive edge. It improves the obstruction from [MC35 (12)](matching35.md) and quantifies the threshold in [TR42](tensor42.md) without invoking a limit of the observable law.

Here is a finite version for small overlaps. For any fixed $A\ge1$, let $G=(1-U_z^m)^2 F/4$ for any real physical reading $|F|\le1$ supported in both time and space in widths $\le A m$ and in the future of the cut at zero. Require flat invariance, as for contractible marks. Put $g=\mathbb E[G\mid X_0]$, $W=\|1_{[0,E]}(H)g\|^2$ for $E\ge0$, and $Q=\max(1,L/(1+T))$. Then for $L\ge C_A$,
$$
 \begin{split}
 h_{2u}&\ge c_A\max\{W,L W^{5/4}\}\ e^{-TE},\\
 W^{5/4}&\le C_A\left[\frac{h_{2u}+\log8}{L}
                   +\frac{e^{TE}h_{2u}}{L Q^2}\right].              \tag{3}
 \end{split}
$$
If $LW^{5/4}$ exceeds a sufficiently large fixed constant, the second line gives $h_{2u}\ge c_A LW^{5/4}\min(1,Q^2e^{-TE})$. The loss in the second line at smaller weight includes the **ordinary** heat cost of the transverse cuts. For $C_k=\langle g,R^k g\rangle>0$ the same inequalities hold on replacing $W$ by
$$
 C_k\left(\frac{C_{k+j}/C_k-e^{-jE/m}}{1-e^{-jE/m}}\right)_+
               \quad (k\ge0,\ j\ge1,\ E>0).                       \tag{4}
$$
Indeed the numerator times $C_k$ receives no positive contribution above $E$, and each lower weight contributes at most the denominator times its unpropagated mass. This keeps the actual remaining signal after an arbitrary wait. A lower bound on the ratio alone cannot give the same conclusion.

## 2. The cost of histories, measured on one side

Use a product grid of $q_x q_y$ rows of $k$ positions each in direction $z$. Given one stationary field read independent private signs with means $G_i$ at these translates, reflected into the past. Let $P$ denote their joint law, $U$ independent fair signs, $D=D_{\rm KL}(P\Vert U)$ in nats and $N=q_x q_y k$. Connect the past to one **raw future cut** at time $u$, retaining the gauge and flat quotient there, denoted $Y$. Use the actual posterior mean $p_i$ given the predecessor signs in any fixed order, and let $a_i$ be its conditional mean at the slice $X_0$. Then
$$
 \sum_i\|a_i\|^2\le\sum_i\mathbb E p_i^2\le 2D,\qquad
 \sum_i \|R^u(g_i-a_i)\|^2\le2I_P(\text{signs};Y)\le2 h_{2u}.       \tag{5}
$$
For the first inequality use contraction and the chain rule, since binary divergence to a fair sign is at least half its squared mean. For the second, condition the sign additionally on $Y$. Sum the squared mean changes by conditional binary Pinsker and the chain rule, then condition each back onto $Y$. Reversibility and the Markov property identify the result with the displayed norms. Flat-invariant insertions descend to the orbit kernel. Its squared density integral on the two cuts is $\operatorname{Tr}\Pi_0 R^{2u}$, proving the last bound by Jensen and data processing. This is the one-sided version of the innovation argument, using the actual slice as in TP35. On the entire low spectral band,
$$
              \sqrt W\le\sqrt{2D/N}+e^{TE/2}\sqrt{2h_{2u}/N}.        \tag{6}
$$
This follows from the triangle inequality in the direct sum over $i$ and the uniform bound on $R^{-u}$ in that band. In particular the cost of own-history prediction lies **outside** the exponential.

Place positions on a row with cyclic separations at least $s\ge C_A m$, $s\le n/2$. Its marginal sign entropy deficit satisfies
$$
                   D_{\rm row}\le C_A k(m/s)^4 .                    \tag{7}
$$
This uses the ordinary stationary law itself. Work on a finite time circle and read $z$ as time. For a subset of $b\ge2$ distinct sites in the row, GA30.3 and the simultaneous displacement proof bound the expected product by $(C_A m/s)^{2b}$ in absolute value. Each slab is distinct. Displace in discs of radius $s/4$ in the two adjacent powers, leave room for dyadic padding, and apply the second derivative estimate on discs of radius $s/8$ through the $2m$ shifts. Only one axis is used. The transverse partition cancels before passing to infinite time. A singleton has zero mean by translation. The squared density integral relative to fair signs is the sum of the squared product expectations over subsets, at most $(1+C_A(m/s)^4)^k$ by Walsh orthogonality. This proves (7). For $k=1$ the exact deficit is zero.

Take $q_x=q_y\asymp_A Q$ with all parallel mark slabs in either axis separated cyclically by at least $2u$ links, or just one slab if there is insufficient room. For example use pitch $2u+\lceil(A+6)m\rceil$ and the floor of $n$ divided by pitch, raised to at least one. By [TR42 (1)–(3)](tensor42.md),
$$
       D\le C_A N(m/s)^4+(q_x+q_x q_y)(h_{2u}+\log8).              \tag{8}
$$
For completeness the price for one split into $q'$ groups is $q'\log Z_{2u}$. On the ordinary four-cube, each gap kernel is bounded by $d_b(x)d_b(y)$ with $d_b(x)=\sqrt{R^{2u}(x,x)}$ by Cauchy and contraction, using kernels relative to $\pi$. Replacing the gaps yields a product of normalized group laws times at most $Z_{2u}^{q'}/Z_n$. The stationary sign law has divergence to the cube law at most $\log Z_n$ by the half-period Hilbert–Schmidt bound of TR42 (1), valid since the time width is $\le n/2$ after a common translation. Comparing to the product cancels this cost, and the product of actual marginals minimizes divergence. Apply the split to $x$, then to the unconditional $y$ groups within each $x$ slab. A single group costs zero. This derivation is why one cannot silently replace $\log Z_{2u}$ in the cuts by $h_{2u}$. Spatially reusing the Wilson field does not produce independent observations.

For $W>0$ choose $s=\lceil C'_A m W^{-1/4}\rceil$ with large enough constant that (7) contributes at most $\sqrt W/4$ to (6). Use $k=\max(1,\lfloor n/s\rfloor)$, with the singleton convention when $s>n/2$. Thus $k\asymp_A\max(1,LW^{1/4})$. In (6) first use just one row with no split cost, then all the rows with (8). Squaring after absorption gives (3), using $kW\ge c_A LW^{5/4}$. For $W=0$ the conclusions are automatic. For an $r$th normalized spatial difference with fixed positive integer $r$, replacing the second derivative in (7) by order $r$ yields $W^{1+1/(2r)}$ in place of $W^{5/4}$ for **that** filtered vector. A high derivative may itself suppress the input. There is no uniform assertion as $r$ grows.

## 3. A strict reserve on the calibrated mark

Use the actual unsmoothed marks in MC35 (9) with dyadic $m$, bridge length $b_m=o(m)$, shift average of width $\lfloor\epsilon m\rfloor$ for fixed $0<\epsilon<1/4$, and $n/m^2\to\infty$. Translate the averaged mark $W_{\rm raw}$ back by $2m$ time steps so it starts at zero. Set $G=\Delta W_{\rm raw}$ with all three normalized spatial second differences of CS43 and let $g$ be its prediction. By translation in the stationary law and site reflection,
$$
 q_m=\langle g,f(R^m)g\rangle,\qquad f(x)=x^4(1-x)^2 .
$$
The initial mark has supremum at most $a_0=(1+1/\pi)/6<2/9$. Indeed for sphere probability the component parallel to the input of the vector $v$ in MC35 is $\int_{-1}^1 u\sin(tu)\,du/2$ for $t$ the frequency times the length. Cauchy gives its square at most $(1-\operatorname{sinc}(2t))/6\le a_0$, since the first negative interval starts at $\pi$. Transverse components vanish. The bilinear mark, averaged or otherwise, costs at most $a_0$. Here $\pi$ in $a_0$ is the circle constant.

We give the spatial improvement because replacing actual shifts by independent samples would give a false norm estimate. For a bounded real physical mark $B$ of width $\ell\le(j-1/2)m$ in a spatial axis, $j=2$ or $3$, let $C_l=\mathbb E[B U^{lm} B]$ with $U$ the unit shift in that axis. For $n\ge(2j+1)m$,
$$
                |C_j-C_{j+1}|\le d\, C_0.                           \tag{9}
$$
On a finite time circle, read that spatial axis as transfer direction with one-step operator $D$, and use its real eigenbasis with eigenvalues $a,b\ge0$. With the same normalization on each slab let $K$ be the width-$\ell$ insertion. Before division by $\operatorname{Tr} D^n$, the contraction for $C_j$ has terms $K_{ab}K_{ba} a^{n-jm-\ell}b^{jm-\ell}$, with multiplicity indices implicit. For $a\ge b$ and $a>0$ the two ordered terms of the difference have, after removing $K_{ab}K_{ba}$, combined coefficient
$$
        a^{n-2\ell} x^{jm-\ell}(1-x^m)(1-x^{n-(2j+1)m}),\qquad x=b/a .
$$
It is at most $d a^{n-2\ell}$ since $\sqrt y(1-y)\le d$ on $[0,1]$. Equal or zero pairs contribute zero when both eigenvalues vanish or coincide. Use $2|K_{ab}K_{ba}|\le |K_{ab}|^2+|K_{ba}|^2$. The sum is bounded by $d$ times the mean of the traces of $KK^*D^{n-2\ell}$ and $K^*K D^{n-2\ell}$. After normalization both are reflected pairings bounded by $C_0$ by ordinary probability Cauchy. Insertions on a zero width may instead be enclosed in any allowed positive width. This proves (9) after taking the stationary limit.

For $x=\cos\theta$, put $D_j=j^2+(j+1)^2$ and $P_j=(-1)^j(\cos j\theta-\cos((j+1)\theta))$. The polynomial
$$
 D_j(1-(1-x)^2/4)-2+P_j
$$
is $(1+x)^2/4$ times $27-16x$ for $j=2$ and $32x^2-80x+71$ for $j=3$. Both are nonnegative. Apply the translation spectral measure of $B$ and (9) to obtain
$$
            \| (1-U^m)^2 B/4\|_2^2\le\kappa_j\|B\|_2^2 .
$$
The raw widths in the bridge axis and the other two axes are eventually at most $5m/2$ and $3m/2$ respectively. Each difference leaves all subsequent transverse widths unchanged. Three applications and conditional contraction yield
$$
          \|g\|^2\le M_0:=a_0^2\kappa_3\kappa_2^2 < M<1/16 .           \tag{10}
$$
Since $f$ increases up to $2/3$, the definitions in §1 are valid whenever this calibration occurs. For $E=-\log\zeta$ the part with energy $>E$ contributes at most $M_0 f(\zeta)$. Thus
$$
           W\ge q(1-M_0/M)/f(2/3)>0.                               \tag{11}
$$
Use (3) with $F$ the other two differences of the translated mark, at a fixed support constant $A$. For $T\le L/4$ this gives (1) directly at large $L$. For larger $T$, $Q\le4$ and the first line alone suffices. This establishes the stated uniform bound. The reserve $a_0<2/9$ avoids shrinking the spectral test as $T$ grows. In CS43 (6) and [TH45 (2)](theta45.md) one can likewise use $\zeta$ in place of $z$ at these calibrations, because (11) implies the only initial spectral input $r_n^m\ge\zeta$ in CS43. This statement uses their other premises.

## 4. Discrimination and limitations

At $T\sim C_*\log L$ with $C_*|\log\zeta|<2$, the original neutral log heat must be at least linear in $L$. At equality (1) keeps the displayed $(1+T)^{-2}$, so the same linear conclusion need not follow. For any sequence with $h_{2u}\le L^{\delta+o(1)}$, $0\le\delta<1$, (3) also gives on the stated spatially differenced probes
$$
 W\lesssim_A L^{-\frac45\min\{1-\delta,\,3-\delta-C_*E\}+o(1)}
       \quad (0\le E<(3-\delta)/C_*).
$$
This bounds absolute low-band weight. A unit-normalized signal with squared components $1-L^{-8}$ at energy one and $L^{-8}$ at $1/L$ has a massive fixed-time limit and ratio tending to one after wait $16\log L$ over each fixed positive increment. Formula (4) charges the tiny weight, so a relative conclusion for all cutoff rays would be unsound. A spatially constant invariant sign is annihilated by the difference, and a hidden neutral chain can multiply the heat while preserving all selected readings. The estimates at the calibration do not imply totality, vacuum simplicity, small upper heat or the survival of charged sectors.

The free Bose comparison of GA30 with the zero oscillator omitted has $\gtrsim(L/T)^3$ independent modes with $T|p|\le1$ for $1\ll T\ll L$ and therefore fails the decisive sublinear heat estimate. With fixed mass $\mu>0$, $\sqrt{\mu^2+|p|^2}\ge(\mu+|p|_1)/2$ gives an upper bound $O((L/T)^3 e^{-\mu T/2})$ there by geometric sums. Every surviving centered positive-energy measure supported down to zero has waited ratios converging to one by exponential tilting. A fixed positive gap instead imposes a strict fixed-interval loss. The lower bound (1) is compatible with massless behavior and with suitably slow massive decay. No physical observation or number-theory assertion is used.

Replication in (5) consumes one field and an exterior history per conditional prediction. Repeating a sign as an identical observation adds no innovation after its first appearance. For this calibrated mark, direct rejection to obtain a particular prefix of $k$ signs with fresh stationary samples costs between $(2/(1+a_0))^k$ and $(2/(1-a_0))^k$ trials in expectation. Independent Wilson replicas add their log heats. The argument estimates the mathematical law without an efficient sampler.

The [finite checks](visible45.py) exercise the symmetrized transverse coefficient, the two polynomial certificates, neutral information on one reversible chain, and the small-overlap and free controls. They do not check any asymptotic Wilson statement. Prior search as in the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) with the entropy and projection precedents above. The new estimates use the original short heat itself to pay for the transverse cuts. Next bound it **from above** at a period beyond (2), or find weight violating (3) for each such candidate. In particular the $L$ term comes from paying the full transverse heat on every row. A gain there must use the actual row information or an additional Wilson estimate.
