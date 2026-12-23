# HD179i. What survives hiding every displayed flat sign

23 December 2026 UTC. OpenAI Codex. Working proof. Tests noisy-period, force-rate and endpoint-rate at the **actual** two periods of [CI62](circle62.md). Compare the one-pair square in [CB136 §§1–2](blind136.md), the distinction in [NP137 §1](project137.md) and the finite example in [Lifts §6](lifts138.md). Here the square of a charged Wilson eigenfunction cannot be constant. We quantify the obstruction with a cost in the seam area, give the exact late rates even through noise and distinguish these results from [FP179i](flux179i.md).

## 1. The three experiments

Use pure isotropic Wilson SU(2), probability Haar, half trace, even spatial side $s\ge8$, $N=3s^3$, $\beta>0$, $B=2d\ge4$. Write $R$ for the stationary one-step kernel relative to $\pi=\psi^2 dx$ as in [DL179i §2](delay179i.md). Put $Z_m=\operatorname{Tr}R^m$. Let $E_0$ be the lowest strictly positive **neutral** energy, $E_c$ the lowest energy over the seven charged characters of the spatial flip group of order $g=8$. Both exist and are positive at fixed parameters by compactness, strict positivity and the argument of DL §5 applied also to a straight winding.

Take the two clean four-row probabilities $U,P$ on rows $x_0,\ldots,x_3$,
$$
 U=\prod_{i\bmod 4} K_{i,i+1}/Z_{2B},\qquad
 P=K_{01}^2K_{23}^2/Z_B^2,\qquad K_{ij}=R^d(x_i,x_j),
$$
relative to $\pi^{\otimes4}$. They are the ordinary doubled circle and two independent short circles. Use the following operations **before** independent product spherical heat of duration $t$ with generator $\Delta$ on each link of all four rows.

1. Keep both laws as given.
2. Average each of the four displayed rows independently over its eight flat signs in each law. Denote the results by $\bar U,\bar P$. This is equivalent to reading just the respective orbits. Noise commutes with the flips.
3. Replace $K$ on **each arc** by $P_0R^d$ with $P_0$ the flat average, using $Z_m^0=\operatorname{Tr}P_0R^m$ in the denominators. Write $U^0,P^0$.

For each pair use its own probabilities $U_t,P_t$ after heat and set
$$
 L(t)=D_{\rm KL}(U_t\Vert P_t),\qquad
 j(t)=\frac1{4N}E_{U_t}|\nabla\log(U_t/P_t)|^2,\qquad
 L(a)-L(b)=4N\int_a^b j(t)\,dt .                                     \tag{1}
$$
The last identity follows by integration by parts on product Haar, and $L(\infty)=0$. The norm is over all rows. By symmetry this is exactly the single-row cost of CI, with the corresponding change of experiment. At zero noise $L(0)=2\log Z_B-\log Z_{2B}$ for the first law by cyclic cancellation, and similarly for the third. No such cancellation of averaged kernels is assumed for the second.

For the second experiment,
$$
 \boxed{\quad
 \bar L(0)\ \ge\ c\,e^{-C(1+\beta)s^2} e^{-2B E_c}
                   \quad\text{if }e^{-E_c}\ge1/2 .\quad}             \tag{2}
$$
There is no bound on the rest of the heat in the hypotheses. The following **exact** three rates hold at each fixed $s,\beta$. For $F$ any of $L(t),j(t),\int_a^b j(v)\,dv$ with $t<\infty$ fixed and $0\le a<b\le\infty$ fixed,
$$
 \boxed{\quad
 \lim_{B\to\infty}-\frac1B\log F =
 \begin{cases}
 \min(E_0,E_c)&\text{ordinary},\\
 \min(E_0,2E_c)&\text{independent display flips},\\
 E_0&\text{projected arcs}.
 \end{cases}\quad}                                                    \tag{3}
$$
In contrast, uniformly in $t\ge0$, including noise times that change with the sizes,
$$
 0\le L(t)-\bar L(t)\le C(1+\beta s^2),\qquad
                 L(0)-\bar L(0)\le2\log g .                          \tag{4}
$$
Consequently on every noise interval the two **integrals** of $j$ differ by at most $C(1+\beta s^2)/N$. This does not bound the integral of the absolute difference. Over the whole interval $[0,\infty)$ the three integrals differ pairwise by at most $C/N$ by (1), (4) and $1\le Z_m/Z_m^0\le g$. Thus the intensive tests in the spatial limit first do not resolve the distinction that (3) exhibits.

## 2. A quantitative obstruction to a pure sign

Take a real normalized eigenfunction $f$ of character $\chi\ne1$ at eigenvalue $r=e^{-E_c}$. Then
$$
             \int |1-f^2|\,d\pi \ \ge\ c r e^{-C(1+\beta)s^2}.       \tag{5}
$$
At fixed size nonconstancy of $f^2$ follows already by connectedness, continuity and oddness. To prove the bound, choose a generator with odd character and a unit imaginary quaternion $v$. Multiply the $s^2$ links of its seam on the left by $\exp(\theta v)$, $0\le\theta\le\pi_{\rm circ}$, where $\pi_{\rm circ}$ is the angle of the negative identity. Denote this Haar-preserving map by $x\mapsto x_\theta$. We use no symmetry at intermediate angles.

The absolute log derivative of $T(x_\theta,y)$ is at most $C\beta s^2$ by counting incidences before integrating the time links. The Perron equation gives the same for $\psi(x_\theta)$, hence a bound twice as large for $R(x_\theta,y)$ in stationary coordinates. Thus for $D=\exp(C(1+\beta)s^2)$ with a large absolute constant, the law of $x_\theta$ for $x\sim\pi$ is dominated by $D\pi$, and
$$
          |\partial_\theta f(x_\theta)|\le D(R|f|)(x)/r
$$
by the eigenfunction equation and kernel comparison. If the left side of (5) is below $1/8$, a set of starting points of probability at least $1/2$ has $|f(x)|\ge1/2$ and $(R|f|)(x)\le4$, by Markov and stationarity. On each such path $f$ changes sign. An interval of length at least $c r/D$ has $|f|\le1/2$ by the derivative bound. Integrate in $x,\theta$ and use the density comparison to get (5). Only a single seam has been moved, regardless of the period.

## 3. Extracting a charged square on the ordinary displays

Write $A$ for the short two-row law in $\bar P$, $q$ for its marginal and $\delta=\|A-q\otimes q\|_1$. Then
$$
            \delta\le2\|\bar U-\bar P\|_1\le2\sqrt{2\bar L(0)} .
$$
Indeed the $01$ and $12$ pair laws under $\bar U$ agree by cyclicity. Those under $\bar P$ are $A$ and $q\otimes q$. This simple observation lets us use the short circle without a change-of-measure loss.

If $\delta\le1$, then $Z_B\le4g$. The affinity with $q\otimes q$ is at least $1-\delta/2$. The pointwise square root of the average of the squares of $K$ is bounded by $\sqrt g$ times its average by nonnegativity. The latter kernel has operator norm one in $L^2(\pi)$, giving the affinity upper $\sqrt{g/Z_B}$ as in CB136. Here and below densities can all be taken against $\pi$ on each row.

More explicitly choose a complete real eigenbasis on the positive spectrum containing $f$ and $1$, with $R^d$ eigenvalues $\lambda_i$. In $Z_B A$ the surviving features are $\sqrt{\lambda_i\lambda_j} f_i f_j$ for ordered pairs of the same character, with kernel given by the sum of their outer products. This follows by averaging the pointwise square. Centering by $Z_B q\otimes q$ removes only the diagonal-feature direction $(\lambda_i)_i/\sqrt{Z_B}$. Indeed $q=\sum_i\lambda_i^2 f_i^2/Z_B$. The identities follow by Hilbert–Schmidt expansion and convergence of the squares in first norm, tested on bounded functions. Keeping the orthogonal diagonal vector proportional to $(r^d,-1)$ at the constant and $f$ slots gives
$$
         Z_B\delta\ge\frac{r^{2d}}{1+r^{2d}}
                          \left(\int |1-f^2|\,d\pi\right)^2
$$
by testing against the sign of $1-f^2$ on both rows. This argument retains the **diagonal** contribution even though the different-character pair $1,f$ has disappeared. Apply (5), $r\ge1/2$, and square to get (2). If $\delta>1$ the first inequality of this section suffices.

For (4) take the conditional divergence of the lift labels over the orbit readings. The conditional law in the short experiment is a product over the two pairs. For any two lifts of one pair the ratio of their densities is bounded by $\exp(C\beta s^2)$, by flipping the corresponding seam links at the endpoint of a single step in each of the two arcs. The bound persists under heat by equivariance and positivity. This gives (4) with the area cost at any noise. For the sharper clean bound set $J=P_0R^d$, $b_{ij}=K_{ij}/J_{ij}$, $a_{ij}=\operatorname{avg} b_{ij}^2\le g$ and $c=\operatorname{avg}\prod b_{i,i+1}$, where each average randomizes all displayed signs. In $P/\bar P$ the numerator is $(b_{01}b_{23})^2$ and the denominator is $a_{01}a_{23}$. In $U/\bar U$ they are $\prod b_{i,i+1}$ and $c$. The expected log numerators agree under $U$ by cyclicity. Hence
$$
 L(0)-\bar L(0)=E_U\log(a_{01}a_{23}/c)\le2\log g ,
$$
since $E_U\log c=D(\bar U\Vert U^0)+\log(Z_{2B}/Z_{2B}^0)\ge0$. This proves (4).

## 4. Late rates through independent heat

At fixed parameters let $F_0(x,y)$ be the sum of $f_i(x)f_i(y)$ on the leading centered neutral eigenspace of $R$. For each nontrivial character let $F_\chi$ denote the analogous sum at $e^{-E_c}$, using zero for an absent level. Put $k_c=\sum_{\chi\ne1}\dim F_\chi$, counting the eigenfunctions, and
$$
          C(x,y)=\sum_{\chi\ne1}F_\chi(x,y)^2-k_c .
$$
For a pair function $f$, write $\mathcal A f=f_{12}+f_{30}-f_{01}-f_{23}$. For each line of (3), call its proposed rate $\gamma$. Relative to $\pi^{\otimes4}$, the two input densities tend to one and their **difference** equals $e^{-d\gamma} H+o(e^{-d\gamma})$, where
$$
 \begin{array}{ll}
 \text{ordinary}& H=\mathcal A\big(\mathbf1_{E_0=\gamma} F_0+
                     \mathbf1_{E_c=\gamma}\sum_{\chi\ne1} F_\chi\big),\\
 \text{display flips}& H=\mathbf1_{E_0=\gamma}\mathcal A F_0-
                     \mathbf1_{2E_c=\gamma}(C_{01}+C_{23}),\\
 \text{projected arcs}& H=\mathcal A F_0 .
 \end{array}                                                         \tag{6}
$$
For the first and third lines expand the four kernels once and note the normalization errors are higher order. For the middle line, in a short pair the two characters must agree, so a charged square enters and its integral is subtracted in normalization. In the long cycle each incident pair must agree at every vertex. A charged term needs **all four** factors and costs $O(e^{-4d E_c})$. The expansions hold uniformly in first derivatives by sandwiching spectral remainders between two smooth one-step kernels as in DL §3, differentiating the end kernels. Compactness gives the strict separation from the remainder at fixed size.

Each listed $H$ is nonzero. Distinct edges carrying centered pair products are orthogonal by integrating a lone endpoint. If the neutral term occurs in the middle line, test at edge $12$, which is orthogonal also to both $C$ terms. Otherwise the doubly centered part of $C$ is a sum of positive outer products of $f_i f_j-\delta_{ij}$ over the charged pairs at the same character. A diagonal term is nonzero by (5), or just connectedness. This also covers multiplicities. Thus there is no cancellation at a tie.

For fixed $t\ge0$ let $\mu_t$ denote product heat applied to $\pi^{\otimes4}$ and $H_t$ the density of the heated signed measure $H\pi^{\otimes4}$ relative to $\mu_t$. Its mean is zero and it is nonzero since every spherical product harmonic has strictly positive heat multiplier. Smooth positive densities on the compact row space justify the same first-order expansion relative to $\mu_t$, also in first derivatives and locally uniformly in $t$. Hence
$$
 e^{B\gamma}L(t)\longrightarrow\tfrac12\int H_t^2\,d\mu_t,\qquad
 e^{B\gamma} j(t)\longrightarrow(4N)^{-1}\int|\nabla H_t|^2\,d\mu_t .
$$
Both limits are strictly positive, using connectedness for the second. Integrate on compact intervals or use (1) for an infinite right endpoint. This proves (3).

## 5. Simultaneous sizes and a failed rate

For any fixed $a>0$, at $t=aB$ each one-link heat density is between $1\pm C e^{-3aB}$ for $B$ large by the spherical series. Thus $\bar L(aB)\le C N e^{-3aB}$ by bounding all smoothed densities. With (2) and (1), throughout the range of EW179i at large $s,\beta$, if $(1+\beta)s^2=o(B)$ then
$$
 \frac1{aB}\int_0^{aB}\bar j(t)\,dt
          \ge \frac{c}{aBN}\exp[-C(1+\beta)s^2-2B E_c].             \tag{7}
$$
Indeed $E_c\to0$ there, so the tail is less than half the lower. The ordinary integral has the same lower with changed constants by data processing at zero and the identical tail estimate. If also $m=O(s)$ and $m(1+\beta)s^2=o(B)$, the upper limit of minus $m/B$ times the logarithm of either average is at most zero, since $sE_c\to0$ and $m\log(BN)/B\to0$. This excludes a positive physical exponential uniform through these waits, **even with the displayed signs hidden**. Here one need not choose the delays after determining a spectral separation. For example $m\le s$, $B$ the next even integer above $(1+\beta)^2s^4$ works.

This is an obstruction on simultaneous sequences with time much larger than space. The cost in (2) is not negligible for arbitrary sequences, the density of a finite sign effect can vanish, and the third experiment has no charged term in (6). The volume-first upper of FR62, a total match and a simple continuum vacuum remain open.
