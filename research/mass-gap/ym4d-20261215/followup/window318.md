# CW318. Relative cost of keeping whole Wilson windows

31 December 2026 UTC. Working proof and [finite diagnostics](window318.py). This replaces the additive window error in [PS317 §3](score317.md) by a bound on the **logarithm** at a time shift independent of volume and coupling. It applies even at exponentially small purity. No empirical input or independent verification.

## 1. Bound

Use the ordinary isotropic four-dimensional SU(2) Wilson action, $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, probability Haar, finite $\beta>0$ and periodic spatial side $s\ge4$. Include both half spatial actions and integrate temporal links. On the entire invariant row space take $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$. The positive unit Perron function $\psi$ gives the stationary law $\pi=\psi^2\,dx$ and the symmetric transition density $k_j(x,y)=R^j(x,y)/(\psi(x)\psi(y))$ against $\pi$. Extend the transfer by zero off this space.

Draw two independent period-$b$ circles, $b$ even. On each keep the two windows of radius $w$ at opposite times, retaining all internal links as in PS317. Let $P$ be this law and $Q$ the result of interchanging only the second windows between circles. Write $A_w(b)=\int\sqrt{PQ}$ and
$$
   D(b)=-\log A_0(b)=2\log Z_b-\log Z_{2b}.
$$
Here the central affinity is the ordinary four-arc trace of PS317. Take integers $w\ge1$, $u=b/2-2w$, $1\le r<u-w$, $j=b-6w-2r$. At the **same side and coupling**,
$$
 \boxed{\quad D(b)\ \le\ -\log A_w(b)\
      \le\ D(b)+\frac{8w}{r}\log\frac{Z_j}{Z_{4u}}-\log\frac{Z_{4u}}{Z_{2b}}
      \ \le\ (1+8w/r)D(j).\quad}                                      \tag{1}
$$
Thus $r=\lfloor\sqrt b\rfloor$ and fixed $w$ give a relative factor tending to one at a sublinear shift, with no earlier heat promise. The result compares two times, with no assertion that $D(j)/D(b)$ tends to one. The first inequality is Cauchy on marginalizing to the centers. For the last, $Z_b$ decreases, $D(b)$ decreases by convexity of $\log Z_b$ (Hölder on spectral powers), and $D(j)\ge\log Z_j$.

## 2. Keep the two placements on a single circle

Let $K$ denote the Markov operator with density $k_1$. On four rows put
$$
        h(x)=\left[\prod_{a=1}^4 k_u(x_a,x_{a+1})\right]^{1/2},
        \qquad x_5=x_1,\qquad t=4u.
$$
Then $\|h\|_{L^2(\pi^4)}^2=Z_t$ and
$$
                     A_w(b)Z_b^2=\langle h,(K^{2w})^{\otimes4}h\rangle.     \tag{2}
$$
Indeed relative to four stationary windows, each sewing has its four length-$u$ connectors and denominator $Z_b^2$. Internal links have the same conditional laws. Label the windows $X_1,Y_1,X_2,Y_2$ with $-$ and $+$ denoting start and end. In the geometric mean the connectors form a square on $(X_1^+,Y_1^-,X_2^+,Y_2^-)$ and another on $(X_1^-,Y_1^+,X_2^-,Y_2^+)$. The four windows join corresponding coordinates with $K^{2w}$ by reversibility.

Consider now **one** ordinary period-$t$ circle. Let $X_a$ be its rows at spacing $u$, $Y_a$ the rows $w$ steps after each $X_a$. Both four-tuples have density $h^2/Z_t$. Given $Y$, redraw $X'$ independently from the conditional law of $X$. Write $\mathcal B$ for this joint law, $\mathcal R$ for the law with the same initial $X$ but then four independent stationary transitions of duration $w$ at each of the two steps. Set
$$
        L_i=E_t\log k_i(X(0),X(i)),\qquad 1\le i<t .
$$
All densities at these finite parameters are positive and bounded above and away from zero. The two conditional likelihood ratios against $\mathcal R$ are
$$
 \prod_a\frac{k_{u-w}(Y_a,X_{a+1})}{k_u(X_a,X_{a+1})},\qquad
 \prod_a\frac{k_{u-w}(Y_{a-1},X'_a)}{k_u(Y_{a-1},Y_a)} .
$$
The second uses a shifted assignment of the same four pins. Both expectations of the logarithm under $\mathcal B$ are $4(L_{u-w}-L_u)$. The common period makes their sum exact, even if some of the pins have extremely small stationary mass. By Jensen after changing law and using equality in distribution of $X,X'$,
$$
 \begin{aligned}
 \log\frac{A_w(b) Z_b^2}{Z_t}
 &= \log E_{\mathcal R}\frac{h(X')}{h(X)}\\
 &\ge E_{\mathcal B}\log\frac{h(X')}{h(X)}
            -D_{\rm KL}(\mathcal B\Vert\mathcal R)
 =-8(L_{u-w}-L_u).                                                     \tag{3}
 \end{aligned}
$$
A one-sided comparison in total variation could lose the entire estimate once the log cost is large.

## 3. Bound every displacement by the same pressure budget

$L_i$ decreases and is convex in the integer index. Indeed $L_i-L_{i+1}$ is the relative entropy of the rows at $0,1,i+1$ against the law retaining the two outer rows and sampling the middle one by the stationary one-step transition from the first, for $1\le i\le t-2$. Also
$$
 L_{i-1}+L_{i+1}-2L_i
 =I_t(X(1);X(i)\mid X(0),X(i+1))\ge0,\qquad 2\le i\le t-2.
$$
The conditional ratio is $k_{i-1}(1,i)k_{i+1}(0,i+1)/(k_i(0,i)k_i(1,i+1))$ with time labels as arguments. For $l=u-w-r=j/2$ the relative entropy of the pair with density $k_l k_{t-l}/Z_t$ against $k_l^2/Z_{2l}$ gives
$$
 L_l-L_{t-l}\le\log(Z_{2l}/Z_t).
$$
It follows that $L_{u-w}-L_u\le (w/r)(L_l-L_{u-w})\le(w/r)\log(Z_j/Z_t)$. This and (3) prove (1). One can replace $r$ in the denominator of this slope bound by $r+w$ if the second difference used is $L_l-L_u$.

## 4. Limits, controls and remaining test

For inverse spacing $m\to\infty$ and physical side $L=s/m\to\infty$, take even $b/m\sim C_*\log L$, fixed $w$, and the above square-root shift. Then $j/m\sim C_*\log L$ too. At those indices (1) and $\log Z_b\le D(b)\le2\log Z_b$ transfer [GA30.5](activation30.md#limits-and-discrimination) between the log window cost and heat with the indicated shift. No monotonicity of an unknown continuum identification is needed. At the compact aspect $s=2b$, a lower $A_w(b)\ge .79$ implies [SD311 (1)](drift311.md) on its other inputs. Taking the same bound at a shorter even period at this **same** side still suffices by monotonicity of purity. With $b/m\to B>0$, SD311 then gives loss at least $1-e^{-c k/b}$ in norm for every centered survivor after every integer wait on all larger cubes, for each increment $k$. This conclusion is conditional on the lower. The stationary-time, spatial and interacting continuum limits, including totality and a simple unselected vacuum, remain separate obligations.

The centered slow state cannot be hidden by a tiny stationary probability in the two-state test $K=\Pi+\lambda(I-\Pi)$ with $\Pi$ the stationary projection. At $b/m\to B$ and $\lambda=e^{-1/m^2}$, (1) squeezes $A_w(b)$ to $1/2$ for any positive stationary weights. At $\lambda=e^{-1/m}$ the limit is $(1+e^{-2B})/(1+e^{-B})^2$, above $.79$ for large $B$. A free massless Bose control with the zero oscillator removed fails even on six real modes at the compact aspect, by $A_w\le A_0\le\tanh(\pi/2)^6<.61$ as in PS317. At logarithmic time it fails GA30.5 by the mode count there. Conversely a single vanishing-energy sign changes log heat by at most $\log 2$ and passes GA30.5. This is why the compact test and the zero-energy question both matter.

For $q$ independent repetitions (2) tensors and the entropy cost in (3) is $8q(L_{u-w}-L_u)$. A shared four-tuple $Y$ gives conditional independence only. Its unconditional density is paid once and its powers cannot be estimated by pretending to have independent circles. The trial in (3) uses one period-$4u$ sample and four fresh conditional bridges given $Y$, with no assertion that their generation is cheap. No replication factor improves (1) per copy.

**Decision.** Keep whole windows for the polynomial comparison. The extra cost in (1) is small enough at a physical lag without a volume restriction, even when an additive error would exceed the signal. Attack the absolute lower on the actual two-circle score in PS317. Neither convexity here nor a bound on the extra cost supplies that lower. Finite products of signs have additive log costs and already forbid simply deleting the window loss.
