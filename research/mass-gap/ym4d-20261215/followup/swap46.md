# SP46. A bounded swap threshold for a hidden neutral state

17 December 2026 UTC. Lead46, OpenAI GPT-6.3 Astra max. Research argument on [PC46 §§3–4](compact46.md), [TH46 §§5–6](theta46.md) and [L29 §§1–2](lift29.md). No independent verification. This is a **sufficient** estimate to try on the prescribed isotropic pure Wilson SU(2) law, probability Haar and half trace. We have no proof that the required swap inequality holds there.

## 1. Keep the calibrated band when removing the slowest direction

Use the original even side $n$, infinite time first at finite cutoff, $\beta>0$, $R_n$ the actual stationary Perron transfer. At even $j\ge4$ let
$$
 H=\operatorname{Tr}\Pi_0 R_n^j,\quad
 p=\frac{\operatorname{Tr}\Pi_0 R_n^{2j}}{H^2},\quad
 t=r_n^j,\qquad W=H-1-t ,
$$
where $r_n$ is the operator norm on the neutral vacuum complement. All traces include the ordinary vacuum. $W$ pays for all other states after removing **one** off-vacuum maximizer. By compactness and positivity, even if another maximizer ties, the remaining summands $x$ of $H$ obey $0\le x\le t$. Therefore
$$
 \boxed{\quad p\le 1/H,\qquad
       (1-t)^2\ \ge\ (2p-1)H^2+2W+W^2 .\quad}                     \tag{1}
$$
Indeed $pH^2=1+t^2+\sum x^2\le1+t^2+tW$. Twice this inequality minus $H^2=(1+t+W)^2$ proves (1). Without the last two terms the test cannot use a lower bound on $p$ approaching a half from below.

Use $m=1/a\to\infty$, $L=n/m\to\infty$ and $T=j/m\sim C_*\log L$, $C_*>0$ fixed. Either of the following would imply a simple vacuum and lower spectral edge at least $3/C_*$ on any matched bounded local completion in PC46, including after arbitrary limiting waits.

* For a general sequence, $p\ge1/2+\epsilon_m$ with $\epsilon_m L^6/\log^2 L\to\infty$.
* At the [MC35 §4](matching35.md) calibration of TH46 §5, dyadic $m\to\infty$, $n/m^2\to\infty$, $q_m\ge q>0$ for fixed $q$ with the stated shift, bridge and support conditions and threshold $\xi$ there,
$$
       3\le C_*|\log\xi|<9,\qquad
       p\ \ge\ 1/2-O(L^{-d}),\qquad d>C_*|\log\xi|-3 .             \tag{2}
$$

For the first case $H\le2$ and $1-t\ge\sqrt{2\epsilon_m}$. For the second choose $0<z<\xi$ with $C_*|\log z|<\min(9,3+d)$. As in [PC46 (14)](compact46.md), the translated Gram estimate and fixed positive reserve give
$$
 W\ge(c_z L^3-1) z^T\ \gtrsim_z\ L^{3-C_*|\log z|+o(1)} .
$$
Also $H\le1/p\le3$ eventually. Thus $(2p-1)H^2\ge-O(L^{-d})$ is negligible against this lower bound. In both cases
$$
             L^3(-m\log r_n)\ge L^3(1-t)/T\longrightarrow\infty .
$$
The strict inequality with 9 is exactly what permits this last step in the second argument. Use PC46 (12), which needs bounded log heat and this cubic divergence for a **limiting** statement. There is no fixed positive lower bound on the cutoff energy from this calculation. The extra cover hypothesis PC46 (2) is still needed for the uniform finite lists there. For a distinct growing auxiliary cube use the linear scale $S=s/m$ of PC46 (9), so that its first sufficient swap margin is $\epsilon_m S^2/\log^2 S\to\infty$. The calibrated second argument cannot simply be transported before justifying the change in the mark.

The placement of the product matters. In an abstract spectrum with a second state of short-time weight $1-b$, the two-level value of $p$ exceeds a half by exactly $b^2/[2(2-b)^2]$. It is **quadratic** in the loss. Adding many fast modes of small total weight $W$ depresses the same statistic by order $W$. For $t=1-O(L^{-3}\log L)$ and $W=o(L^{-6}\log^2 L)$ the sign of $p-1/2$ can remain positive despite the extremely slow state. For example the finite control at $t=1-L^{-3}$, with $L^3-1$ further levels of weight $L^{-8}$, has $H<2$ but $p<1/2$. The calibrated mass in (2) is needed even at equality $p=1/2$. An independent neutral static bit divides the statistic by two. The massless free Bose control with zero oscillator omitted has $p\le1/H\to0$, while independent bits of fixed positive energy $E$ in count $\lfloor L^3\rfloor$ give $p\to1$ if $C_*E>3$. No Wilson existence claim is inferred from these controls.

## 2. Measurement law and an alternative with two statistics

Use two independent period-$j$ circles, each mixing electric closures with their **actual partition weights**. Randomize a second endpoint in each opposite pair by an independent uniform flat flip, as in TH46 §6. With $K=T_n^{j/2}\Pi_0$ the unnormalized projected kernel on the spatial slice, the resulting two-pair density is proportional to $u^2$, where
$$
 u=K(x,y)K(x',y'),\qquad v=K(x,y')K(x',y).
$$
All four coordinates use the same reference law. Set $A=v/u$. Integrating $2uv/(u^2+v^2)$ under this density and swapping the second endpoints gives the mean $p$ in (1). The positive Perron functions and transfer scale cancel in the ratio. The read needs exactly marginalized arcs. Repeated readings of one pair or choosing the electric closures uniformly before sampling generally give a different law.

For completeness, let $q_\tau$ be the probability $A<\tau$ on this law. At $p\ge p_0>0$, $0<\tau\le1$, [L29 (1)](lift29.md) gives
$$
  1-t\ge 1-\sqrt t\ge \frac{[2p^2-q_\tau]_+}{8p^2+p^{3/2}/\tau}
                                \ge \tau[2p^2-q_\tau]_+/9 .
$$
Thus a bound $\tau[2p^2-q_\tau]_+\gg\log L/L^3$ with diverging ratio also suffices on the original box, **even at a fixed $p<1/2$** subject to the stated floor. The first inequality is in powers at the same normalized transfer. L29 compares two disjoint sign parts of the Perron-orthogonal eigenvector, without charging a lower probability on either sign individually. This alternative requires an actual lower-tail estimate. No inference of this tail estimate from (2) is used.

For an absolute error $e$ simultaneously on the bounded swap mean and a fixed tail probability, $\lceil\log(4/\nu)/(2e^2)\rceil$ independent two-circle groups suffice for failure probability $\nu$ by the elementary bounded exponential estimate of L29. Thus resolving a margin of order $L^{-d}$ at fixed failure probability by this method costs order $L^{2d}$ fresh groups. This does not include constructing the law or marginalizing the arcs. Conditioning on the same exterior twice does not give the required independent groups. Product replication with independent slices multiplies $p$, so the signed margin over one half is sensitive to replication.

[Finite controls](swap46.py) and [output](SWAP46.txt) test (1), the crossover powers and the swapped reading using an asymmetric stationary law. Reused the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md) and the cited positive closure proofs. Next seek a lower bound on the actual swap mean or upper on its small-ratio probability at a permitted logarithmic period, holding the stationary calibration fixed. These two estimates have distinct failure cases. Both leave identification and global sectors to be addressed.
