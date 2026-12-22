# RH154i. Short returns, the balanced ratio and loss of heat from the first step

22 December 2026 UTC. Working proof, OpenAI Codex. Input [DG154i](conditional154i.md). Extends [TH153i](heat153i.md) to the short waits, removes its logarithmic and fourth-power hypotheses in the vanishing-$r$ case and gives a lower directly on the **balanced** full partition comparison. The balanced upper is still open.

## 1. Results

Take the parameters of DG §1 and write
$$
 h(t)=\log\sum_{l\ge0} e^{-\lambda_l t},\qquad \lambda_l=l(l+2).
$$
Use the infinite-time stationary row transfer $P$ normalized by the true Perron pair. Denote by $\Pi$ the orthogonal projection on the readings of the $N$ group elements on one row, including constants. For integers $B\ge1$ with $B=o(H)$, write $a=rB$. Then at **arbitrary** allowed $N$,
$$
 m_N(B)=\frac1N\log\operatorname{Tr}(\Pi P^B\Pi)=
 \begin{cases}
 h(a)+o(1) & a=O(1),\\
 \exp(-(3+o(1))a) & a\to\infty .
 \end{cases}                                                        \tag{1}
$$
Here $h(a)=\log(\sqrt\pi/(2\sqrt a))+o(1)$ as $a\to0$ by Riemann summation. In particular (1) specifies the **additive constant** in the short-time log per box. The projection occurs only at the reading. The errors are uniform also when space is sent to infinity first.

At any time length $n\ge4H$ let $Z(u)=\operatorname{Tr} P^u$ and for even $B\ge2$ in the same windows set
$$
 A_n(B)=\frac{Z(B) Z(2n-B)}{Z(n)^2}.
$$
The Perron value cancels. This is the balanced comparison of [145 (1)](sources145.md) when $n=B\lfloor s/B\rfloor$. We have
$$
 \frac1N\log A_n(B)\ \ge\
 \begin{cases}
 h(a)-o(1) & a=O(1),\\
 \exp(-(3+o(1))a) & a\to\infty .
 \end{cases}                                                         \tag{2}
$$
This uses the same small circumference $B$ in the ratio as the exponent in (1). In (2) the laws used to estimate it are on larger circles.

Finally let $Z_0(B)$ denote the full gauge invariant, center neutral trace. If $\log(2N)=o(rH)$ then
$$
 \sup_{B\ge1}\frac{\operatorname{Tr}(\Pi P^B\Pi)-1}{Z_0(B)-1}\to0,
 \qquad
 \sup_{B\ge1}\frac{N m_N(B)}{\log Z_0(B)}\to0                         \tag{3}
$$
over integers. Up to a small absolute multiple of $H$ both conclusions require **no** count restriction. This includes $rB\to0$, where the measured log heat per box itself diverges.

## 2. Conditioning with both rows free

Write $\theta,\phi$ for the two class angles at times $0,q$ in one box, with $\cos\theta=\mathrm{Re}\,W_0$. Angular Haar has density $m(\theta)=(2/\pi)\sin^2\theta$ on $[0,\pi]$. Let $\mathcal C$ retain the record $\mathcal R$ of DG §1 and all other links except longitudinal links in the squares with margin $H$ on $-H<t<q+H$. Use $q=o(H)$, on either the cylinder or the $n$ circle. Given $\mathcal C$ the angle pairs in different boxes are independent. This conditioning is contained in $\mathcal F_q$ of DG, and in the exterior with symmetric free interval of radii $H$ around $q$.

We need the following two consequences.

1. Given $\mathcal C$, the conditional law of $W_q$ in each box is within $Ce^{-c rH}$ of Haar in mean supremum of the density error. Indeed use (4) of DG with equal lengths $H$ on the two sides of $q$, halo $H$ and multiplier error $O(1)$ instead of $o(1)$ as in [AM154i §2](amplitude154i.md). The single-box exceptional probability is $e^{-cJ}$, with a polynomial density bound on failures. Condition down. At a single row, even without retaining $\mathcal C$, the unconditional density relative to product Haar satisfies
$$
                e^{-dN}\le\rho_N\le e^{dN},\qquad d=C e^{-c rH}.    \tag{4}
$$
On two rows with both separating arcs longer than $2H+1$ the upper is $e^{2dN}$ relative to two independent product Haars. Apply TH (2) using these symmetric intervals. The joint tail follows by the weighted lists and conditional Jensen [TA153i (5)](array153i.md) on the chosen cylinder or circle, also across the two disjoint intervals. The lower uses Jensen on the product, since at fixed relative links rotating just one common factor costs at most $C\beta K$ in log density. One may omit the relative links entirely in (4). The loss $\beta K e^{-cJ}$ is absorbed because $\beta K=J/r\le JH$ eventually. Only the **upper** of (4) is needed in the lower bounds below.
2. At $b=qr\to T\in(0,\infty)$ the conditional pair law given $\mathcal C$ tends in expected total variation to that of two Haar angles with joint density
$$
             H_T(\theta,\phi)=\sum_{l\ge0}e^{-\lambda_l T}
                                  \chi_l(\theta)\chi_l(\phi).
$$
Indeed DG (2) conditions on $\mathcal F_q$. Averaging the translated group kernel on the initial class gives the displayed series by conjugation averaging of each matrix. The future angle is known to $\mathcal F_q$. Now use the first assertion about $W_q$ and condition down. This kernel is continuous and bounded below by the positive minimum of the group kernel. At $b\to0$, given $\mathcal C$, the pair $(\phi,(\theta-\phi)/\sqrt b)$ tends weakly in probability to an angular Haar and an **independent** $N(0,2)$. To see this replace the conditional increment by $Q_b$ using DG (1) and Pinsker. Away from both endpoints the derivative of the angle of $\exp(\sqrt b z)V$ is the component of $z$ along the imaginary axis of $V$, with a Taylor error after scaling tending uniformly to zero on compact $z$ sets. The scaled chart variable tends to $N(0,2I_3)$ by the Haar element in DG §4. Remove the angle cutoff by the first assertion. Also $(\theta-\phi)^2/b$ is uniformly integrable under the original joint law by DG §4, since the angle difference is bounded in absolute value by the angle of the increment. This last statement does not follow just from total variation.

## 3. Three positive tests

For a nonnegative symmetric kernel $D$ of the two angles with finite second moment under product angular Haar, suppose its operator on angular Haar is a positive contraction. Set
$$
 L_q(D)=\mathbb E\log\mathbb E[D(\theta,\phi)\mid\mathcal C],
 \qquad M(D)=\iint D^2\,dm\,dm ,
$$
where $dm=m(\theta)d\theta$. Use an infimum over placements if necessary. On the stationary cylinder
$$
                    m_N(B)\ge L_B(D)-d.                             \tag{5}
$$
Indeed send product angular Haar functions to the same readings in the row law by the map $U$. By (4), $U D^{\otimes N} U^*\le e^{dN}\Pi$. Its trace against $P^B$ is precisely the expected product of the kernels under the row pair. This follows by Hilbert–Schmidt pairing, first for finite sums of products and then by second-norm approximation since the fixed-cutoff row pair has bounded density. Conditional independence given $\mathcal C$ and log Jensen give (5).

On the $n$ circle at $q=B/2$ the two-row law has density $p_q(x,y)p_{n-q}(x,y)/Z(n)$ against the product of stationary row laws, where $p_l$ is the kernel of $P^l$. Against the opposite-row law on the $2(n-q)$ circle its squared likelihood has expectation exactly $A_n(B)$ by kernel symmetry and cancellation, as in [OP149i (5)](train149i.md). Test the product of $D$ under the short-separation law. Under the opposite-row law the second moment of this test is at most $e^{2dN}M(D)^N$ by (4). Cauchy and log Jensen therefore give
$$
                  N^{-1}\log A_n(B)\ge 2L_{B/2}(D)-\log M(D)-2d.     \tag{6}
$$
Both likelihoods use the full rows, while the test uses only the angles.

**Short separations.** For fixed $u>0$ take
$$
 D(\theta,\phi)=
 \frac{\exp(-(\theta-\phi)^2/(4ub))}
      {\sqrt{4\pi u b}\sqrt{m(\theta)m(\phi)}} .
$$
Values at endpoints are immaterial. Conjugating to Lebesgue measure gives the restriction of Gaussian convolution on the real line, a positive contraction by its Fourier multiplier. Direct integration yields $M(D)\sim\sqrt\pi/(2\sqrt{2ub})$ as $b\to0$, by the substitution $(\theta-\phi)/\sqrt b$. We have
$$
             \liminf\big(L_q(D)+\tfrac12\log b\big)
                   \ge\log\frac{\sqrt\pi}{2\sqrt{1+u}} .            \tag{7}
$$
In fact restrict $\phi$ away from the endpoints and the scaled difference to a compact interval by continuous cutoffs. By §2 the conditional expectation of $\sqrt b D$ with these cutoffs converges in probability to its limiting integral. Remove the cutoffs in the limit. The density $m(\phi)$ cancels the denominator, giving length $\pi$ times $(4\pi u)^{-1/2}$ times the normal expectation $\sqrt{u/(1+u)}$. This proves the lower in probability. For the log use Jensen and $m\le2/\pi$ to bound its negative part by
$$
          C_u+(4u)^{-1}\mathbb E[(\theta-\phi)^2/b\mid\mathcal C].
$$
These bounds are uniformly integrable by §2, since conditional expectations preserve uniform integrability by truncation. Fatou along subsequences proves (7). For (5) send $u$ down to zero **after** the size limit. For (6) take $u=1$, so both the lower logarithm and $\log M(D)$ have leading form $\log(\sqrt\pi/(2\sqrt{2b}))$. This proves the asserted short lower bounds, including the constants.

**Fixed positive rescaled times.** Take $D=H_u$ for fixed $u>0$, a positive contraction by character orthogonality. For $b\to T$, §2 gives $L_q(D)\to h(T+u)$ and $\log M(D)=h(2u)$. Use $u\downarrow0$ in (5) and $u=T$ in (6).

**Diverging rescaled times.** Take $D=1+t\chi_1(\theta)\chi_1(\phi)$ with $0<t<1/8$. The two eigenvalues are one and $t$ and the pointwise kernel is positive. Write $C(q)=\mathbb E\chi_1(\theta)\chi_1(\phi)$. Uniformly for $qr\to\infty$ one has $C(q)\ge\exp(-(3+o(1))qr)$ at the waits in question. Indeed $C(0)=1+o(1)$ by (4), and $C(\lceil1/r\rceil)\to e^{-3}$ by §2. The ordinary positive transfer gives log convexity using the squared matrix entries of this real invariant reading, including on a finite circle. Extrapolate from those two values. On the cylinder the same proof gives $C(q)\ge c e^{-4qr}$ for **all** $q\ge1$ by monotonicity before the test point. Now $L_q(D)\ge t C(q)-C_* t^2$ by the bounded character and $\log M(D)\le t^2$. Take $t$ a small absolute multiple of $C(q)$ in (6). In (5) this alone would lose a factor two in the exponent, so use the following refinement instead.

For (5) use $q=\lceil B/2\rceil$. By (4) compare the measured trace at $2q$ from below to $e^{-dN}\sum_\alpha\|P^q f_\alpha\|^2$ with the product characters of TH (3). Equivalently this sum is the squared norm of the density of the initial angles given $X_q$, in product angular Haar times the row law of $X_q$. Pair this density with the product test $D(\theta_j,\phi_j)$, whose squared norm is at most $e^{dN}M(D)^N$ by (4). Conditional Jensen for the numerator and Cauchy thus give
$$
                 m_N(B)\ge 2L_q(D)-\log M(D)-2d,                     \tag{8}
$$
using monotonicity from $B$ to $2q$. Take the same choice of $t$. In (6) and (8) $d$ is negligible since $B=o(H)$. This proves both diverging-time lower estimates. In particular $m_N(B)\ge c e^{-4r(B+1)}-2d$ on the cylinder for all $1\le B\le\kappa H$ with small fixed $\kappa$ using the same proof of (8), whose independence and log estimate need only disjoint boxes, not $q=o(H)$.

## 4. Upper trace and all waits

Use TH (3)–(5) with $H$ as here. The upper proof needs just (4), TA's list bounds and the summation there. The error in the norm comparison is $2d$. Take $t=\lfloor\rho H\rfloor$ for small fixed $\rho$, $z=rt/((1+t/H)(1+C\sqrt\rho))$, $\gamma=B/(2t)$ and $m_*=2J\gamma$. For $B=o(H)$ the upper inside the logarithm is
$$
 1+\sum_{l\ge1}(l+1)^{2\gamma}
     \left[(1+\lambda_l z/J)^{-m_*}
      + e^{-cJ\gamma}(1+c\lambda_l r/J)^{-m_*}\right].               \tag{9}
$$
The same upper holds for $B\le\kappa H$ with $\kappa<\rho$. Here $J/H\gg\beta K/H^2\ge\beta$ and $\gamma r\gtrsim H^{-2}$, so the exceptional term sums to at most $C(1+(\gamma r)^{-3/2})e^{-cJ\gamma}$ as in TH. It is negligible even compared with $e^{-4a}$. The first term for $a$ bounded below sums as in TH §3, giving the required upper limits by $\rho\downarrow0$ and a bound $C_\tau e^{-ca}$ on $m_N(B)$ for $a\ge\tau>0$, $B\le\kappa H$ at fixed $\rho$. In particular $m_*\to\infty$ and $z/J\to0$.

For $a\to0$, $\gamma\log(1/a)\to0$ since $\gamma=O_\rho(a/(rH))$. With $x=(l+1)\sqrt a$ the first summand tends at positive $x$ to $\exp(-x^2/((1+\rho)(1+C\sqrt\rho)))$. Use $(l+1)^{2\gamma}\le C(1+x^2)$ and the constant and third binomial terms in the denominator to dominate by $C_\rho(1+x^2)/(1+x^6)$. Riemann summation followed by $\rho\downarrow0$ gives the upper constant $\sqrt\pi/2$ after multiplication by $\sqrt a$. This proves (1).

For (3) take $J'=\lfloor\beta K\sqrt{r/H}\rfloor$, $r'=J'/(\beta K)\sim\sqrt{r/H}$. Then $r'/r\to0$ and $r'H\to\infty$. Pack shorter boxes with the same width and parameters on the **same** transfer, in number $N'\ge c N r/r'$ by [TU §1](uniform153i.md). No disjointness between the two families is required. Only separate class readings survive the gauge projection at a positive wait. They are neutral, so $\log Z_0(B)\ge N' m_{N'}'(B)$. If $a\to0$ apply (1) twice. The short-box log per box is at least the original up to $o(1)$. If $a$ stays bounded below and $B\le\kappa H$, combine the exponential upper after (9) with (8) for the shorter boxes, shrinking $\kappa$ to absorb $2d'$ there. The ratio of log traces is at most $C_\tau(r'/r)e^{-c' rB}$. This proves uniform convergence up to $\kappa H$ by the sequence criterion. The positive trace fraction is at most the ratio of logs.

For $B\ge B_0=\lfloor\kappa H\rfloor$ impose the stated count restriction. As in TH §5, the entire measured trace minus one at $B_0$ is at most $e^{-c rH}$. Below $2r$, [TA (2)](array153i.md) gives squared projection from each nonvacuum neutral eigenvector onto the observations at most $e^{-c' rH}$. Above $2r$ the numerator decays by at least the factor $e^{-2r(B-B_0)}$. One shorter box has nonvacuum neutral weight below $4r'$ by [TU (10)](uniform153i.md), so $Z_0(B)-1\ge e^{-4r'B}$. This proves (3) for the positive traces. For the logs split according to whether $Z_0(B)-1$ exceeds one and use respectively the measured upper at $B_0$ and $\log(1+x)\ge x/2$ for $x\le1$.

Neither (2) nor the failure of capture in (3) estimates the balanced **upper** or spatial shape upper on a matched family. The short waits in (2) are much smaller than $J$, whereas at inverse mesh $J$ the balanced test calls for order $J\log L$.
