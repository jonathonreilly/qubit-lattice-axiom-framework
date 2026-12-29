# LT275. Rare pairs on the evolved Wilson circle and a direct massless test

29 December 2026 UTC. Working estimates on [MD275 §§1–3](motion275.md) with [finite controls](tail275.py). Same-family derivation. No empirical or phase assumption.

## 1. The log likelihood need not have a bounded mean

Use the same unselected isotropic four-dimensional SU(2) Wilson circle, probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, temporal links integrated, both spatial halves and each spatial cube's Perron divisor. Keep the whole kernel, including all positive levels. Use [UV235](outside235.md)'s prescribed $\beta\asymp\log m$ at $s=2M$, $8\mid M$, $M/m\to A_0\in(0,\infty)$, $n=12s^3$. Vary $8\mid j$ in $[M/2,M]$ at this same spatial size and coupling. Write $p,h,k$ for MD275's actual marginal, positive square root of the relative joint density and relative density after the common random time. Write $P=k(p\otimes p)$, $A_k=\int\sqrt k\,d(p\otimes p)$. Use either column
$$
\begin{array}{c|cc}
 & \text{identity matrix} & \alpha_z(I+\Sigma_z)^{-1}\\ \hline
 \tau & 10^{-12}\sqrt{M/n} & 10^{-12} M\\
 \gamma & 1/3 & 2/3 .
\end{array}
$$
Call a period successful if
$$
 \boxed{\quad A_k\ge19/20,\qquad
        P\{\log k>u\}\le u^{-\gamma}\quad(1\le u\le G_2/2).
 \quad}                                                            \tag{1}
$$
One may replace $G_2$ by any explicit upper such as $24\beta s^3$ from bounding a raw step between $\exp(-12\beta s^3)$ and one. The tail test can use instead the stronger inequality $P(E)\le u^{-\gamma}$ whenever $(p\otimes p)(E)\le e^{-u}$, since the likelihood event has this latter property. If at least $M/32$ periods are successful, then eventually $G_M<21/200<\log(10/9)$. This removes bounded entropy from MD275 at a smaller fixed time coefficient. A moment upper $\int k\log k\le1/10$ **at the same time law** implies (1) by Jensen and Markov since the negative part costs at most $1/e$.

To see the gain, let $G=G_j$, $b=\mathcal E_A(h)$ and $q=\tau b$. From MD275 (3)–(4) there is a nonnegative $a$ with $a^2\le k$, $\int a\le e^{-G/2}$ and $w=\int a^2\ge e^{-4q}$. Therefore
$$
 A_k\le e^{-G/2}+\sqrt{1-w}\le e^{-G/2}+2\sqrt q .
$$
If $G\ge L=21/200$ and (1) holds, $q\ge10^{-7}$, by $e^{-L/2}\le1-L/2+L^2/8$. For $G\ge2$ use the other subdensity, of mass at least $e^{-1/2}(1+8q)^{-1/2}$. On $\log k\le G/2$ its square root is at most $e^{G/4}$. Consequently
$$
    e^{-1/2}(1+8q)^{-1/2}
       \le e^{-G/4}+P\{\log k>G/2\}\le 4G^{-\gamma}.                 \tag{2}
$$
The first term uses the bound on $\int a$, even if most small entries are exceptionally small. For $G^{2\gamma}\ge96$ this gives $q\ge G^{2\gamma}/768$ since $e<3$. Combining with the constant lower, every success with $G\ge L$ satisfies $q\ge10^{-9}G^{2\gamma}$.

By (1) of MD275 each success now forces
$$
 \Delta_j\ge G_j^{4/3}/B,\qquad
 B=10^{18}n\tau^2=10^{-6}M\ \text{or}\ B=10^9\tau=10^{-3}M          \tag{3}
$$
respectively. If $G_M\ge L$, the disjoint increments within each dyadic range, except for its first success, give at most
$O(\log s)+B L^{-1/3}/(1-2^{-1/3})<M/32$
successes in total, as in MD275 (5). This proves the test. More generally the same proof works for $\gamma>1/4$ in the first column and $\gamma>1/2$ in the second, up to one, with any fixed multiplicative constant in the tail and sufficiently small fixed time coefficient depending on the constants. The exponents of $G$ in (3) become $4\gamma$ and $2\gamma$. At equality the geometric series argument breaks down.

The gain over the mean condition is real for probability laws. On a disjoint union of one label of mass $1-\epsilon$ and $N=\lceil e^l\rceil$ labels sharing mass $\epsilon=(2l)^{-\gamma}/2$ equally, copy the label exactly to both sides. Then $k$ on the diagonal is the reciprocal of the label mass and $A_k\ge(1-\epsilon)^{3/2}$. The small labels have log likelihood $\log(N/\epsilon)\le2l$ eventually, the large label less than one. Thus (1) holds for all large $l$, even without the upper cutoff, although the mean grows at least as $\epsilon l$. This control is on the information comparison alone. It does not assert the existence of a Wilson circle with these probabilities. The uniform distribution on the same $N$ copied labels with total mass one instead fails both tests.

For independent replicas with independent clocks, the likelihood multiplies and the log likelihood adds. Affinities multiply too, so a fixed slack cannot be divided out for free. The union bound for $r$ copies gives $r^{1+\gamma}u^{-\gamma}$ where $u/r$ is in the single-copy range. At a given threshold Bernoulli indicators on independent exact outer pairs cost at most $\lceil1/(4\delta^2\zeta)\rceil$ trials for absolute accuracy $\delta$ at failure probability $\zeta$ by Chebyshev. For affinity use $k^{-1/2}$ on the joint draws, with second moment at most one. This still requires evaluating the likelihood and gives no uniform tail assertion from a finite sample.

## 2. Evolve the actual massless readings too

The identity-on-an-added-factor control of MD275 is unnecessary for the scalar field. Take [CR266 §1](crit266.md)'s full isotropic Gaussian action with $\mu=1/(m\log m)$ on the **same finite circles**. One can also delete the spatial zero mode. There is no SU(2) or gauge premise for this comparison. Use real orthonormal modes and let $\omega$ be the energy of any of the six real unit-momentum modes in lattice units. At each of the two cuts use the actual full crossing observation $Z=X_i+X_{i+1}+N$, with independent standard normal noises. As for the Wilson factorization, the product of its likelihood and the temporal weight $\exp[-(X_i-X_{i+1})^2/2]$ factors over the endpoints. The spatial halves remain on them.

For each of these modes the periodic row covariance and the variance and opposite correlation of its displayed value are
$$
 C_a=\frac{\cosh((j/2-a)\omega)}{2\sinh\omega\,\sinh(j\omega/2)}
 \quad(0\le a\le j),\qquad
 v=\coth(\omega/2)\coth(j\omega/2),\qquad r=\operatorname{sech}(j\omega/2).
$$
Indeed $2\cosh\omega\, C_a-C_{a-1}-C_{a+1}=\mathbf1_{a=0}$ around the circle by substitution. Now $v=1+2(C_0+C_1)$ and $vr=2(C_{j/2}+C_{j/2-1})$. Uniformly for all the tested periods, eventually $v\ge M/2$ and $r\ge3/8$ since $M\omega\to\pi$.

Run the same common-time experiment on **all** the scalar displays. In fact allow any conservative reversible display semigroup at this marginal with quadratic form bounded by $\int|\nabla f|^2\,dp$ on linear and quadratic polynomials. This includes both displayed matrix choices in their form realizations. For the Gaussian model the normalized arm Gram factors and their averages are smooth and strictly positive locally by Gaussian integration. The matrices are positive, locally elliptic and bounded above by $I$. Cutoffs as in MD275 work also for polynomials by Gaussian tails. The semigroup may mix the modes.

Write $f_i$ for the six displayed coordinates divided by $\sqrt v$ and $S=\sum_{i=1}^6 f_i(z) f_i(w)$. Under $p\otimes p$ the first two moments of $S$ are $0,6$. Under the original joint law they are $6r,6+42r^2$ by Gaussian pairing. For all $0\le t\le\tau$,
$$
 \|(P_t-I)f_i\|_2\le\sqrt{t/v},\qquad
 \|(P_t-I)(f_i f_l)\|_2\le 2\sqrt{t/v}.
$$
Use $(1-e^{-x})^2\le x$ and the gradient bounds, including the square when $i=l$. For any $f$ the change in a joint product mean is at most $2\|f\|_2\|(P_t-I)f\|_2$ by Cauchy and contraction, with no hypothesis of joint Gaussianity after the evolution. For $f_i f_l$ the norm is at most $\sqrt3$. Sum these inequalities and average over the common time. Since $\tau/v\le 2\cdot10^{-12}$ eventually in both columns,
$$
                 E_P S\ge6r-10^{-3},\qquad
                 E_P S^2\le6+42r^2+10^{-2}.
$$
Finally Cauchy on $(\sqrt k-1)(\sqrt k+1)S$ gives
$$
           1-A_k\ge \frac{(6r-10^{-3})^2}{4(12.01+42r^2)}>1/20.        \tag{4}
$$
Thus the massless scalar fails the very first inequality in (1) at **every** admissible period after smoothing, with no help from the spatial zero mode or a frozen label. The same calculation at $\tau/v\le 2\cdot10^{-8}$, replacing $10^{-3},10^{-2}$ by $.002,.04$ respectively, still gives $1-A_k>1/20$. Hence it also fails $D_j\le1/10$ at the two times of MD275 by $D_j\ge-2\log A_k$.

For the massive case $\mu=\lambda/m$, $\lambda>0$ fixed, the original information is a sum of $-\tfrac12\log(1-r_i^2)$ over **all** real modes with $r_i=\operatorname{sech}(j\omega_i/2)$. This follows by the two-dimensional Gaussian density or its covariance determinant. It tends uniformly to zero on taking the mesh limit and then the fixed aspect large. Indeed $M\omega_i\ge c|i|$ for nonzero centered indices and the tails are uniformly summable, while each fixed frequency tends to zero in correlation as the aspect grows. Acting on the two sides independently at fixed time decreases information, and averaging densities preserves this upper by convexity since the product marginal is unchanged. Thus both parts of (1) hold at sufficiently large fixed aspect. These comparisons have a simple stationary continuum vacuum and very different lower edges in the volume-first limit of CR266. They do not match an interacting Yang–Mills field.

The same Cauchy test applies on Wilson without Gaussianity. For any centered $f\in L^4(p)$ with $f,f^2$ in the form domain, use $S=f(z)f(w)$ and write $C(g)=E_{\rm original} g(z)g(w)$. Then
$$
 1-A_k\ge
 \frac{(C(f)-2\|f\|_2\sqrt{\tau\mathcal E_A(f)})_+^2}
 {4(\|f\|_2^4+C(f^2)+2\|f^2\|_2\sqrt{\tau\mathcal E_A(f^2)})}          \tag{5}
$$
for $f\ne0$. The form here acts on one display. This supplies a way to disprove an attempted upper using an actual unsmoothed Wilson reading. The absence of such a witness on one family does not give (1).

**Decision.** Seek both the affinity lower and the rare-pair bound of (1), beginning with the identity matrix. A large information contribution from rare configurations alone no longer retires the test. Check (5) against spatially smeared gauge-invariant readings on the same periodic law. Retain DR275 (2) if computing the marginal drift consumes the gain. On the stated upper, [OR263 (1)](orbit263.md) gives the full norm loss on every larger cube for every additional delay after any wait, as specified in MD275 §4. The spatial limit at each cutoff followed by the mesh limit still needs a common total interacting match with the constant and centered translated Gram limits. None of the Wilson inputs (1), the interacting total match, simplicity of the unselected vacuum or a physical gap has been established.
