# RA81. One-sided surface errors for the conditional square

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Inputs [UP80 (2)](posterior80.md), the conditional factorization [BE80 (6)](boundary80.md) and positive plane transfer as there. No independent verification.

## 1. The lower tail of the normalizer

Use [SQ81 §2](square81.md). Take **any** $j\ge1$ and $L\ge4$, with the whole initial exterior $b$ distributed by $\mu$ and the two readings restricted to the same spatial cube. Set $B=C\beta L^2$ for the one-step comparison cost. Let $U_b=q_{j,b}/\sqrt{p_b\tau_b}$ with its two true marginals, $Z_b=\int U_b^2$. Write $A=P^j$ and $D(y)=P^{2j}(y,y)$. Then
$$
 \boxed{\quad
   E_\mu\,\frac{A(x,y)^2}{U_b(x,y)^2}\le e^{C jB},\qquad
   E_\mu\,\frac{e^{G_{2j}}}{Z_b}\le e^{C jB}.
 \quad}                                                           \tag{1}
$$
The first bound is uniform in the **fixed** arguments. The average is outside the reciprocal. In particular
$$
 \mu\{\log Z_b<G_{2j}-CjB-u\}\le e^{-u},\qquad
 E_\mu\log Z_b\ge G_{2j}-CjB .
$$
We can replace the finite remote reading in the second bound by the whole remote plane, by conditional Jensen on the information density (before taking its log). This result has no net, no factor $\log L$, and no restriction $j\le L$. It does not give the corresponding upper by reversing the ratios.

## 2. Two positive operators on the exterior

Here are two inequalities for different measures on the same exterior pair. Write $f_b(x)=\sqrt{p_b(x)}$, $s=P^j f$, $r=M^j f$ with $M$ the exterior compression of UP80 acting on $b$. For positive functions write $\asymp_a$ for pointwise factors between $e^{-a}$ and $e^a$, or comparisons on nonnegative tests for measures and kernels. The comparison at the fixed vector, and the pair comparison after projection, give
$$
 \begin{gathered}
 f\asymp_{jB} M^j s=P^j r,\qquad
 q_{j,b}(x,y)\asymp_{jB} f_b(x)A(x,y)r_b(y),\\
 \tau_b(y)\asymp_{jB}s_b(y)r_b(y),\qquad
 U_b(x,y)^2\asymp_{3jB} A(x,y)^2 r_b(y)/s_b(y).                 \tag{2}
 \end{gathered}
$$
All comparisons use continuous finite-link versions as in BE80. Write $N$ for the **actual one-step conditional operator** of the exterior row given its predecessor. This compression on functions of the exterior is positive semidefinite on $L^2(\mu)$, preserves nonnegativity, and fixes one. Its powers below need not be the exterior probabilities at those lags. We have
$$
                            N\le e^B M
$$
on nonnegative tests. In fact put back both amplitudes in the one-step upper bound of UP80 (2) and integrate the two interior arguments. The extra factor $\langle f_b,P f_c\rangle$ is at most one by contraction. Compose the inequality on positive functions. We get
$$
 f\ge e^{-2jB} N^j s,\qquad r\ge e^{-jB} N^j f,\qquad
 r\ge e^{-3jB} N^{2j} s .                                         \tag{3}
$$

If $K$ is a symmetric, nonnegative Markov kernel for a probability $\mu$ and is positive semidefinite, then for $g$ bounded above and bounded away from zero,
$$
                    \int g/(Kg)\,d\mu\le1 .                       \tag{4}
$$
Indeed for $w=g/(Kg)$ the square of the mean of $w$ is at most $\langle w,Kw\rangle$ by positivity on $w-\int w$. But this pairing is at most the mean of $w$. In the joint integral apply $2uv\le u^2+v^2$ to the reciprocal denominators, retaining the factor $g(b)g(c)$, then use symmetry. A swap on two points would violate (4). All functions here meet the boundedness conditions at fixed sizes, by finite Gibbs bounds and (2) with strictly positive continuous $P^j$.

At **each** $y$, (3) and (4) give
$$
 E_\mu(s/f)\le e^{2jB},\qquad E_\mu(f/r)\le e^{jB},\qquad
 E_\mu(s/r)\le e^{3jB}.                                          \tag{5}
$$
In particular (2) gives the first inequality of (1). Average $U_b^2/A^2$ against the ordinary circle law $R=e^{-G_{2j}}A^2$. Jensen for its reciprocal gives the second.

## 3. The other direction with a longer period

Let $\nu_m(y)=e^{-G_m}P^m(y,y)$. For any positive bounded $h$ with positive lower bound and integers $m-k\ge 2$, $k\ge1$,
$$
                 E_{\nu_m}\frac{h}{P^k h}\le e^{G_{m-k}-G_m}.    \tag{6}
$$
Indeed put $W$ equal to multiplication by $h/(P^k h)$. Then $W^{1/2}P^k W^{1/2}$ has norm at most one. It has positive fixed vector $h/\sqrt W$, and division by this vector gives a Markov contraction for the invariant measure with density proportional to the square of the vector. Equivalently use the weighted Schur test. Thus $P^{k/2} W P^{k/2}\le I$ as quadratic forms by the operator norm, using spectral powers. Trace against $P^{m-k}$ and cycle. The diagonal trace formula follows by the continuous positive kernel formula or splitting off two Hilbert–Schmidt factors. This proves (6).

In particular for **every** allowed exterior, at $j\ge2$,
$$
 E_{\nu_{2j}} f/s\le e^\Delta,\qquad
 E_{\nu_{2j}} r/f\le e^{jB+\Delta},\qquad
 E_{\nu_{2j}} \sqrt{r/s}\le e^{jB/2+\Delta},\qquad
 \Delta=G_j-G_{2j}.                                               \tag{7}
$$
For the second use $f\ge e^{-jB}P^j r$, and for the third use Cauchy. Even the full ratio obeys
$$
             E_{\nu_m} r/s\le e^{jB+G_{m-2j}-G_m}
                    \qquad(m\ge2j+2),                            \tag{8}
$$
since $s\ge e^{-jB}P^{2j}r$. In (8) setting $m=2j$ would leave the trace of the identity on the continuous row. The half power in (7) does not give the first moment needed for an upper bound in (1).

## 4. The ordinary circle test with a surface error

Use $i_b=\log(q_{j,b}/(p_b\tau_b))$, $D=P^{2j}_{\rm diag}$, $B_b(x)=\log(D(x)/p_b(x))$. Under **independent** $\mu$ and $R$, with $j\ge2$,
$$
 \boxed{\quad \log E_{\mu\otimes R}
      \exp\!\left(c\sum_{z=x,y}|i_b(x,y)-B_b(z)|\right)
                        \le C(1+\Delta+j B).\quad}                \tag{9}
$$
Here and below $c,C$ are absolute. Indeed set
$$
 T_x=\log\frac{A(x,y) f_b(x)}{D(x)f_b(y)},\qquad
 T_y=\log\frac{A(x,y) f_b(y)}{D(y)f_b(x)} .
$$
The negative exponential of either has mean at most $e^{2jB}$ by integrating the other end and (5). The mean of $e^{(T_x+T_y)/2}$ is at most $e^\Delta$ by the Gram and contraction argument of SQ81 (3) with $A^2/\sqrt{D(x)D(y)}$. Hölder as there controls either absolute exponential at order $1/3$. By (2), for $z=x,y$,
$$
 i_b-B_b(z)=T_z+\log(f_b(y)/s_b(y))+O(jB).
$$
Use (5), (7) and Hölder. This establishes (9) without the larger uniform error in BE80. On changing the initial links by either experiment of [MV81](motion81.md), its (1) now holds on $\mu\otimes R$ with $jB$ in place of $d$. Indeed subtract (9)'s residual functions at the two points, keeping $B_b(y)$ fixed, and use MV81 (3) to charge the changed law by Cauchy. The same proof works for heat of duration $t$ with $w=3V\beta^2t^2$ at $2\beta t\le c_*$ by [NS75 (1)](noise75.md).

These sharper errors in (9) average the exterior on a common **ordinary** circle. The normalized conditional square can favor large $r/s$. We retain SQ81 and MV81 with their original errors for that sampling law.
