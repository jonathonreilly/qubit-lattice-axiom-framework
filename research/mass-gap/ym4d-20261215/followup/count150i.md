# NT150i. Positive levels of the full Wilson transfer on long tori

22 December 2026 UTC. OpenAI Codex. Working proof using [FP150i §§2–3](pressure150i.md) and the Jacobians in [FT147i §§2–5](flat147i.md). No independent verification. These are absolute excitation energies, including every multiplicity on the vertex-invariant space. There is no local mark.

## 1. A count in a band that misses zero

Keep the ordinary isotropic SU(2) Wilson model of FP, $J=\log(2\beta)$, $S_\beta=\frac32\log\beta+\log\log\beta$. Write $E_i=-\log(\lambda_i/\lambda_0)$ in the spatial cube of side $s$ with actual Perron value $\lambda_0=\|T_s\|$. For all sufficiently large $\beta$ and all integers
$$
                         4\le s\le t\le \beta^{1/41},
$$
there are absolute $0<c<C<\infty$ so that
$$
 \boxed{\quad
 \#\{i:c/t\le E_i\le C/t\}
       \ \asymp\ \operatorname{Tr}(T_s/\lambda_0)^t
       \ \asymp\ \beta^{3/2}\log\beta\,(s/t)^{9/2} .\quad}                      \tag{1}
$$
The comparison constants are absolute. In particular the finite-volume gap is at most $C'\beta^{-1/41}$ throughout this side range. At fixed side the number in the indicated shrinking band diverges. For an inverse spacing $m\le s$ with $m=o(\beta^{1/41})$ in this range, one can take $t=\lfloor\beta^{1/41}\rfloor$ and the upper **physical** energy $Cm/t$ goes to zero. This does not show that any of those states survives in a specified continuum system.

The key point is to replace **both** of the aspect-dependent losses in the raw integral by constants. Just an $O(\log(t/s))$ remainder in log heat could change the power in (1).

## 2. Bounding the charged determinant uniformly in the aspect

Use four lengths $n=(s,s,s,u)$, $4\le s\le u$, $R=u/s$, $W=s^3 u$. Use principal twist angles $\theta=(\alpha,\phi)$ in the three spatial directions and in time. Write $D_\theta$ for the full product of eigenvalues of the twisted scalar lattice Laplacian when $\theta\ne0$, $D_0$ for the untwisted product omitting zero. Then for an absolute $c_1>0$
$$
              D_\theta/D_0\ge c_1\big(|\alpha|^2/s^2+\phi^2/u^2\big).           \tag{2}
$$
This improves the needed direction of FT (8) on these shapes.

Let $K_\theta(v)$ be the heat trace, with eigenvalues
$\mu_\theta(k)=4\sum_j\sin^2((2\pi k_j+\theta_j)/(2n_j))$.
It factors over coordinates. For each group of coordinates its value is at most the untwisted trace by expanding nearest-neighbor walks and taking absolute values of the phases. It is positive. Let $a$ and $b$ be the spatial and time parts of $\mu_\theta(0)$, so $a\le C/s^2$, $b\le C/u^2$. By integrating the scalar log differences,
$$
 \log\frac{D_\theta}{(a+b)D_0}
 =\int_0^\infty
      [K_0(v)-K_\theta(v)-1+e^{-v(a+b)}]\,\frac{dv}{v}.                         \tag{3}
$$
On $0<v\le s^2$ the bracket is at least $-v(a+b)$. For $s^2\le v\le u^2$, drop the temporal twist in the subtracted trace. The common untwisted time factor is at least one and the spatial trace difference is nonnegative. Hence
$$
 K_0(v)-K_\theta(v)\ge K^{\rm sp}_0(v)-K^{\rm sp}_\alpha(v)
                       \ge 1-e^{-va}-C e^{-c_2 v/s^2}.
$$
Indeed the nonzero-index spatial tail is bounded by the sum of $e^{-c v|k|^2/s^2}$ over nonzero integer triples by principal representatives. Thus on the middle interval the bracket in (3) is at least $-v b-C e^{-c_2 v/s^2}$. Above $u^2$ use the nonzero-index bound in all four coordinates with denominator $u^2$. All three lower bounds integrate to at least an absolute negative constant. Since $a+b$ is comparable to the right side of (2) up to constants, this proves (2).

## 3. Two separate holonomy integrations

We show, uniformly for $s\le u\le U=\lfloor\beta^{1/41}J^2\rfloor$,
$$
             P(u,s)\asymp c_\beta^{3(W-1)} W^{3/2}D_0^{-3}
                                          \beta^{-3}\log\beta .                \tag{4}
$$
Use FP §2's good event, tree, central cutoff $\rho=\beta^{-3/20}$ and deviations. All the upper chart errors in (7),(9) there still have bounded **total** cost with $M=u\le U$. The strict inequalities $6/41<3/20$ and $8/41+3/10<1/2$ absorb any fixed powers of $J$. The upper retains at least half the original Wilson probability. The Jacobians are unchanged.

First consider $r_0>\rho$. By the charged calculation in FP §2 the remaining integral, after division by the right of (4) without the logarithm, is bounded by a constant times
$$
 \int_{|\theta|\ge c_3\rho}
       \frac{R^3\,d^3\alpha\,d\phi}{(\phi^2+R^2|\alpha|^2)^2}
                         \le C \log(C R/\rho) \le C' J .                       \tag{5}
$$
Here we used (2), $u^4/W=R^3$, and bounded angular multiplicity. Rescale only $\alpha$. The inner radius remains at least $c_3\rho$ and the outer one is at most $C R$. Dropping the anisotropy before integrating would cost a power of the aspect.

For $r_0\le\rho$ take $v_i=\operatorname{Im}g_i$ for each axis holonomy. Haar there is comparable to Lebesgue in these triples summed over central signs. The exact quadratic minimum in FT (9) is
$$
         Q_{\min}=\tfrac12\beta W\sum_{i<j}
                    |\operatorname{Im}[g_i,g_j]|^2/(n_i n_j)^2 .
$$
The commutator is close to one and its chord is $2|v_i\times v_j|$. Set
$$
              w_i=R^{1/4}v_i\ (1\le i\le3),\qquad w_4=R^{-3/4}v_4.
$$
The **joint** Jacobian is one. Now $Q_{\min}\asymp\beta\sum_{i<j}|w_i\times w_j|^2$. The transformed product contains the product of balls of radius $\rho R^{-3/4}$ and is contained in one of radius $\rho R^{1/4}\le1/2$ for large $\beta$. The radial integral of $e^{-Q_{\min}}$ over the latter is at most $C\beta^{-3}\log\beta$ by FT §4. Explicitly, given one largest radius $z$ the integral per remaining triple is at most $C\min(z^3,1/(\beta z))$. Integrate its cube against $z^2 dz$. For the lower take
$\beta^{-1/4}\le z\le \rho R^{-3/4}/2$
and the three remaining radii in $[z/2,z]$, with directions within $c_4/(\sqrt\beta z^2)$ of the first. The mass is at least a constant times $\beta^{-3}\int dz/z\ge c_5\beta^{-3}\log\beta$ since $1/4-3/20-3/(4\cdot41)>0$. The minimum is bounded there.

For this lower region verify the chart error again. A double-wrap face can now have $\sqrt\beta|b|\le C\sqrt R$ since the mixed cross products scale back by $R^{1/2}$. Under the translated Gaussian the mean of $dX$ is $-\sqrt\beta$ times $b$ with its constant part removed. Its fluctuations are projected standard Gaussians. Keep the event with fluctuations bounded by $C\sqrt J$ on all faces, of probability at least half. Thus $\max|X|\le C u^2\sqrt{RJ}$ by linearized word sorting. The scaled quadratic face is bounded by $C\sqrt{RJ}$. Relative to FP (7) this costs at most $R$ on the vector error, and $R^{3/2}$ on the per-face action error, including the discarded scalar part bounded by $C R/\sqrt\beta$. The vector error is small since $R\le u\le U$. The Haar log error per triple costs $C u^4 R J/\beta$. Multiplication by $W=u^4/R^3$ absorbs all these extra powers of $R$, with the same strict inequalities. This establishes (4).

## 4. Locating the actual positive levels

Set
$$
           b'_s=3s^3\log c_\beta-3\sum_{k\ne0}\omega(2\pi k/s)
$$
with the spatial indices of FP §3. Its exact temporal root product gives, using (4),
$$
           \log P(u,s)=u b'_s+S_\beta-\tfrac92\log(u/s)+O(1)
                                    \qquad (s\le u\le U).                       \tag{6}
$$
Indeed the thermal sum is bounded, and $\tfrac32\log(s^3u)-6\log u=-\tfrac92\log(u/s)$. This exact linear coefficient matters on a long cylinder. For $s\le\beta^{1/41}$ bound the top from below by the log secant between $\lfloor U/2\rfloor$ and $U$ and from above by $\log P(U,s)/U$. Consequently
$$
              b'_s-O(1/U)\le \log\lambda_0\le b'_s+O(J/U).
$$
With $Z(u)=\sum_i e^{-u E_i}$, (6) proves
$$
       c_6 e^{S_\beta}(s/u)^{9/2}\le Z(u)\le C_6 e^{S_\beta}(s/u)^{9/2}
                            \quad(s\le u\le U/J).                             \tag{7}
$$
The same comparison holds at $\max(4,\lceil s/2\rceil)\le u<s$ by FP (6) in its smaller range and the bounded-aspect determinant.

For $t\ge8$ in (1), the weight in $Z(t)$ of energies above $C/t$ is at most $e^{-C/2}Z(\lfloor t/2\rfloor)$. The ratio of that trace to $Z(t)$ is bounded by (7) and the same bounded-aspect calculation for $\lfloor t/2\rfloor\ge4$ even if $s=t$ is odd.

For the low tail use $\sum_{E_i<c/t}e^{-tE_i}\le e^{Kc}Z(Kt)$ with a fixed large integer $K$. By (7), $Z(Kt)/Z(t)\le (C_6/c_6)K^{-9/2}$ for all sufficiently large $\beta$ since $Kt\le U/J$. First take $K$ large and $c=1/K$, then $C$ large. Each discarded weight is at most a quarter of $Z(t)$. At least half the thermal weight remains in the stated band. Each level there contributes between $e^{-C}$ and one. For $4\le t<8$ use the lower count just proved at $t=8$ with the same $s$, reducing the lower band endpoint constant by a factor two. By (7), $Z(8)$ and $Z(t)$ are comparable. The upper count at the enlarged band follows again by weighting with $e^{-tE_i}$. This proves (1) with the vacuum excluded by the lower cutoff.

This finite-volume population does not decide the order in which the interacting construction takes the limits. In particular neither its upper nor its lower is uniform at $s\to\infty$ with $\beta$ fixed.

## 5. Counts with many thermal wavelengths across the box

In the other limit [FP (4)](pressure150i.md), take $\beta,B,s/B\to\infty$, $B^4\beta^{-1/22}\log^6(2\beta)\to0$ and write $V_*=(s/B)^3$, $p=\pi^2/15$. For fixed $0\le l<h<\infty$,
$$
 \boxed{\quad
 \log\#\{i:l<BE_i/V_*\le h\}
       = S_\beta+\left[4p\left(\frac h{3p}\right)^{3/4}+o(1)\right]V_* .\quad}    \tag{8}
$$
Here $S_\beta$ stays outside the error even when it dominates $V_*$. The count excludes the vacuum at $l=0$.

Indeed for every fixed $q>0$,
$\log Z(qB)=S_\beta+(p q^{-3}+o(1))V_*$
by rounding above and below in FP (1) and monotonicity. Under the normalized weights $e^{-qB E_i}/Z(qB)$, the probability that $BE_i/V_*$ differs from $y=3p q^{-4}$ by more than any fixed $\epsilon>0$ is exponentially small in $V_*$. For the upper tail apply the exponential Markov inequality at $0<z<q$. The upper exponent per $V_*$ is
$p[(q-z)^{-3}-q^{-3}]-z(y+\epsilon)+o(1)$,
negative for sufficiently small fixed $z$. Use $q+z$ and $+z(y-\epsilon)$ for the other tail.

For any $y$ strictly between $l,h$, take $q=(3p/y)^{1/4}$ and a sufficiently small $\epsilon$. The retained thermal weight gives the log count lower
$S_\beta+[p q^{-3}+q(y-\epsilon)+o(1)]V_*$.
Let $\epsilon\downarrow0$ then $y\uparrow h$. For the upper count use $Z(qB)e^{qhV_*}$ with $q=(3p/h)^{1/4}$. The constants agree, proving (8).

For example choose integer $s=mL$, $B=\lfloor mL^{1-\delta}\rfloor$, $0<\delta<1/4$, and stay within the stated weak-coupling window. Then the upper physical energy in (8) is asymptotic to $hL^{4\delta-1}$. Thus there are many **positive** levels collapsing in physical units even with $B/s\to0$ in this regime. A lower on the list of eigenvalues alone does not identify a single vector with nonvanishing overlap in the intended limit.
