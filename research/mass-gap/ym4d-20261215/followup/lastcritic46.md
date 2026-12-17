# JC46. A finite calibration root controls the trace after removing one state

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lastcritic46, with lead46. Same-family working argument on [TH46 §5](theta46.md), [VC45 §2](vhcheck45.md), [PC46 §4](compact46.md) and [SP46 §1](swap46.md). No independent or formal verification. The estimates below are lower bounds on the cost of a calibrated signal. The required opposite bounds on heat or swap remain open.

## 1. Keep the finite root

Take isotropic pure four-dimensional Wilson SU(2), probability Haar, half trace, stationary time first on the original even spatial side $n$, true physical Perron transfer $R=R_n$. Use the [MC35 §4](matching35.md) calibration of TH46 §5, including all its support, bridge and averaging margins, $m$ dyadic tending to infinity, $n/m^2\to\infty$, $L=n/m$, $q_m\ge q>0$ with $q$ fixed. Keep the same coupling throughout. At every even $j$ with $T=j/m\ge5$ define
$$
 H=\operatorname{Tr}\Pi_0 R^j,\qquad t=r_n^j,\qquad W=H-1-t,\qquad
 p=\frac{\operatorname{Tr}\Pi_0 R^{2j}}{H^2},
$$
where $r_n$ is the ordinary neutral norm off the vacuum. In TH46 notation put
$$
 \phi_m(x)=x^4(1-x)^2 B_m(x)^2,\qquad
 B_m(x)=\frac{1}{J+1}\sum_{i=0}^J x^{i/m},\quad J=\lfloor\sigma m\rfloor,\quad 0<\sigma<1/4 .
$$
Use $0^0=1$. For TH46's constant $M=A^2\kappa_3\kappa_2^2$, let $\xi_m$ be the **first** root $M\phi_m(x)=q$ in $[0,1]$. Then $\xi_m\to\xi$ of TH46, and at all sufficiently large cutoffs, simultaneously for these $j$,
$$
 \boxed{\displaystyle W\ge c L^3 M\,\xi_m^T.}                         \tag{1}
$$
Here $c>0$ is independent of $j,m,n$. This retains the whole finite power, even in the presence of a single arbitrarily slow state.

**Concavity.** Let $g_0$ be the spatially filtered prediction from TH46 §5, omitting the time average and moving the support back by $2m$. The stated inputs give $\|g_0\|^2\le M$ and $q_m=\langle g_0,\phi_m(R^m)g_0\rangle$. Divide the spectral measure of $R^m$ at $g_0$ by $M$ and pad it at zero to a probability $\mu$. Thus $\int\phi_m\,d\mu\ge q/M$, which ensures existence of the first root.

For $0<x<1$ view $B_m^2$ as a positive mixture of powers $x^a$, $0\le a\le1/2$. Write $u,v$ for the mean and variance of $a$ under weights proportional to the original weights times $x^a$. Then $du/d\log x=v\le1/16$. Put
$$
 D=4+u-2x/(1-x),\qquad
 \frac{d\phi_m}{d(x^T)}
   =\frac{x^{4-T}(1-x)^2 B_m^2}{T}D.
$$
The bracket $D$ is at least $10/3$ for $x\le1/4$, and strictly decreasing thereafter since $dD/d\log x=v-2x/(1-x)^2$. Thus there is a unique maximum. While $D>0$ the derivative of the log slope in $\log x$ is
$$
                 4-T+u-2x/(1-x)+\frac{v-2x/(1-x)^2}{D}<0 .
$$
Indeed the first three terms sum to at most $-1/2$ and the fraction is at most $3/160$ below $1/4$, negative above. Consequently $y\mapsto\phi_m(y^{1/T})$ continued constantly from its maximum to $1$ is concave, nondecreasing and continuous, including zero. Jensen applied to $y=x^T$ now gives
$$
        \langle g_0,R^j g_0\rangle=M\int x^T\,d\mu\ge M\xi_m^T .  \tag{2}
$$
The scalar estimate is sharp for a point mass at the first root. Applying Jensen without the constant continuation would generally be invalid near one.

The same uniqueness-of-maximum calculation applies to the limiting mixture $B(x)^2$ from TH46. Uniform convergence of $\phi_m$ gives convergence of first roots when $q/M$ lies strictly below the limiting maximum, by bracketing on the strictly increasing part. At equality all cluster points must be the unique maximizer. In particular $0<\xi<1$. Convergence alone does not justify replacing $\xi_m^T$ by $\xi^T$ for an unbounded time.

**One state removed.** Apply the translated Gram bound of VC45 §2 directly to $g_0$. The retained three differences are $\Delta=\prod_{i=1}^3[(1-U_i^m)^2/4]$. The earlier time translation and omission of the temporal average preserve locality, the bound of one on the input and the support conditions. For translates $g_b$ on the grid of $\lfloor L\rfloor^3$ origins spaced $m$ apart,
$$
       \sum_b |g_b\rangle\langle g_b|\le C I .
$$
All are neutral and centered. Taking the trace against $R^j$ on the neutral vacuum complement gives $C(H-1)\ge\lfloor L\rfloor^3\langle g_0,R^jg_0\rangle$. The positive off-vacuum norm is attained by compactness and (2). With multiplicity at least two, $W\ge(H-1)/2$. With multiplicity one, choose a real eigenvector. Each spatial translation preserves its real line, hence acts on it by $+1$ or $-1$. Since $m$ is even, $\Delta^*$ kills that line. Every $g_b$ is orthogonal to it, so the same trace calculation with the line removed bounds $CW$ below by the full grid sum. This proves (1). A simple eigenvalue without the translation symmetries would not support this deletion.

## 2. Endpoint tests on the original cube

For $T\sim C_*\log L$, $0<C_*<\infty$, write $Y=L^3\xi_m^T$. Either of the following is sufficient for [PC46 (12)](compact46.md) **and** bounded neutral log heat.

* $[H-2]_+=o(Y)$ and $L^3Y/T\to\infty$.
* $[1/2-p]_+=o(Y)$, $p\ge p_0>0$ and $L^6Y/T^2\to\infty$.

In the first case $1-t=2-H+W\gtrsim Y$, so $Y$ and $H$ are bounded. In the second case [SP46 (1)](swap46.md) yields $H\le1/p_0$ and $(1-t)^2\ge (2p-1)H^2+2W+W^2\gtrsim Y$. Both give $L^3(-m\log r_n)\ge L^3(1-t)/T\to\infty$. PC46 then gives a simple vacuum and edge at least $3/C_*$ on the matched bounded local completion, including arbitrary waits in that limit. These conclusions need the inputs of PC46. No claim about arbitrary waits before the limit or unmatched sectors follows.

For instance fix $a>3$ and $b>0$, and round
$$
              T=\frac{a\log L-b\log\log L}{|\log\xi_m|}
$$
down to the nearest multiple of $2/m$. This selects the period, leaving the law and calibration unchanged. Now $C_*=a/|\log\xi|$ and $Y\sim L^{3-a}(\log L)^b$. Thus an excess $[H-2]_+=O(L^{3-a})$ suffices for $a<6$ and **also at $a=6$ if $b>1$**. A deficit $[1/2-p]_+=O(L^{3-a})$ suffices for $a<9$ and **also at $a=9$ if $b>2$**. The floor on $p$ is automatic in this example. At $a=6,b=1$ or $a=9,b=2$ the respective divergence test stays bounded. These are conditional thresholds at the specified times. An upper bound only at a later time cannot be moved backwards by monotonicity.

[Finite controls](lastcritic46.py) and [output](LASTCRITIC46.txt) exercise the concavity, the need for continuation, real translation signs, multiplicity and critical powers. These are algebraic tests only. Reused the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md) and the cited proofs on the working branch through 25748b4f. Additional default-branch code and open PR searches for “Wilson heat Jensen translation Gram” returned no hits. Targeted literature screening on the Wilson transfer, heat trace and Jensen gave no external premise. Total continuum matching, the actual upper estimate at the same coupling and independent verification remain open.
