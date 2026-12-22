# EI152i. Zero noise and intermediate rows on the same circle

22 December 2026 UTC. OpenAI Codex. Working argument, independent check open. This applies the signed insertion of [ED152i](shift152i.md) directly to [FL64 (3)](flow64.md) and the paired change in [PA66 §1](pair66.md). Compare [RT70 §2](rate70.md). Only a fixed exponential constant is obtained at the new scale.

## 1. Result

Use the ordinary isotropic Wilson SU(2) law, probability Haar and half trace as in [LM152i](motion152i.md). Use even spatial side $s$, even $B=2d$ and **period $2B=4d$**. Write $X,Y,Z,W$ for the full spatial rows at $0,d,2d,3d$, $X_l$ for the row at $l$, $p_j$ for the symmetric kernel of the $j$-step transfer in ED and $N_s=3s^3$. In the product unit sphere metric put
$$
 m_y=\nabla_X\log p_d(X,y),\qquad
 j(0)=E|m_Y-m_W|^2/N_s,\qquad
 \delta_h=I(X_h;Y\mid X,Z)/N_s\quad(1\le h<d).
$$
For clarity $j(0)$ is the squared difference per link of the row-zero log density gradients for the ordinary long path and for the two paired short returns. Those gradients are $m_Y+m_W$ and $2m_Y$. Including the first temporal links in $\delta_1$ adds zero since both incident rows are fixed given $X,X_1$. The force difference in [FR62 (1)](force62.md) at zero noise is $d_{\rm FR}(0)=2j(0)$ by the same four half-period kernels and the factor $1/2$ there.

For dyadic $J$ sufficiently large, $\beta\ge J^2$, $s\ge64J$ and $B\ge32J$,
$$
 \boxed{\quad j(0)/\beta\ \ge\ c J^{-4}e^{-CB/J},\qquad
      \delta_h\ \ge\ c J^{-4}\min(h,J)e^{-CB/J} .\quad}             \tag{1}
$$
In particular the one-step estimate has scale $r^{-4}e^{-C B/r}$ with $r=\min(\sqrt\beta,s,B)$, for $r$ sufficiently large, by the dyadic floor of $r/64$. The constants are uniform in the torus sizes. This is a lower on the actual quantities requested in the endpoint-rate test. It does not give a positive rate.

## 2. A current read between the two pins

Use ED with middle period $n=4d$. In the disk proof of ED §4 set the center $R=d$, keeping the radius formula $R-3l_0/4$. Its right boundary is below $2d$ and its left boundary is $3l_0/4$, so it lies in the same strip. The integer count and interpolation at $l_0$ are unchanged. Hence there is $d\le l\le5d/4$ with $|C(l)|\ge c e^{-CB/J}$. This uses just ED's bounded strip and early signal. The argument $2d$ would be outside the stated range of its balanced theorem.

Let $V_i$ be the row velocity in ED (3), and $f_i$ its bounded observation, in each of $M=\lfloor s/(16J)\rfloor^3$ disjoint translates. Skewness of $H=V+\operatorname{div}V/2$ gives in a single box
$$
         2 C(l)=E[f_i(X_l)\langle V_i(X),m_Y-m_W\rangle].           \tag{2}
$$
Indeed integrate the divergence of $V_i$ against $p_l(x,y)p_{4d-l}(x,y)$ in the starting row. The derivative of the first kernel minus that of the second remains, in logarithmic form. Split each kernel after $d$ steps outgoing from $X$, by the semigroup identity. Both derivatives now hit only $p_d$, and $X_l$ lies on the intervening arc, proving (2). If $l=d$ use the first kernel as is. Since $|V_i|^2\le C J/\beta$ by LM (10), Cauchy, summation over the disjoint supports and $M/N_s\ge c J^{-3}$ give the first bound of (1).

## 3. A substitution pricing only the first h steps

For $h\le J$, put $K(x,u)=p_h(x,u)$, $F(x)=p_{2d}(x,Z)$, $G(x)=p_d(x,Y)$. Let $\mathcal D$ be the whole forward arc from $Y$ to $Z$ including endpoints. At fixed $\mathcal D$ the density of $X$ is proportional to $FG$. For any smooth diffeomorphism $x\mapsto x'$ depending on $\mathcal D$ with positive Haar Jacobian $D(x)$,
$$
 N_s\delta_h\ \ge\
       E\left[2\log\frac{K(X',X_h)}{K(X,X_h)}+\log D(X)\right].      \tag{3}
$$
Indeed at fixed $X,\mathcal D$ compare the true posterior of $X_h$ to its law given just $X,Z$. The conditional divergence averaged over pins is $N_s\delta_h$ by the bridge property. Test it by the log ratio of $K$ in (3). Its exponential mean under the reference is $F(X')/F(X)$, under the true posterior $G(X')/G(X)$. The product of these ratios times $D(X)$ has mean one given $\mathcal D$, by substitution in $FG$. Thus the negative mean log reference ratio dominates the mean log true ratio plus the mean log Jacobian. Another log Jensen lower bounds the mean log true ratio by the mean of the test. This proves (3).

Use the simultaneous row change of ED §5 with parameters $\tau b_i(X) f_i(X_l)$. It is allowed since $X_l$ belongs to $\mathcal D$. The log Jacobian costs its linear term plus $O(M\tau^2)$ by ED (8). At fixed endpoints open the first $h$ steps in $K$ and make the same interior changes with taper $(1-t/h)_+$ using **height $J$ axes**. When those axes read temporal or spatial links past $h$, they may be treated as extra fixed data only if the integral conditional on these data is the unchanged bridge. To ensure this, use the following precise prescription.

At fixed endpoints $X,X_h$, also fix the entire outside of the $h$ arc including the other pins, and generate the interior with its ordinary bridge law. The height $J$ construction may use the part from $h$ to $J$ now fixed. It reads no active links at any layer. At the varied initial row it has exactly the axes of ED (8), independent of these extra data. Thus for each such exterior the changed and unchanged integrals still represent $K(X',X_h)$ and $K(X,X_h)$. The interior map has Haar Jacobian one for frozen initial parameters, with tips fixed at $h$. After log Jensen the bound is in the **original** joint law. For a box the absolute mean second-order cost is at most $C\tau^2 J/h$. Indeed the face count is $O(J^3 h)$ and the estimate at zero is NC152i (3)'s calculation with the half weight at zero. The third derivative error from ED §2 adds at most $C\beta J^3 h(\epsilon/J)^3|\tau|^3\le C\tau^2$, where $\epsilon=1/\sqrt\beta$. These estimates hold for the expected supremum over bounded parameter directions.

The linear arc derivative after integration is the derivative of $K$ at $X$, exactly, since the interior variables were changed by substitution. Pair it with the half divergence from (3). Integrating out $X_h$ up to the observation at $l$ gives ED (3) by the semigroup identity, because $h\le J<d\le l$. Consequently
$$
                N_s\delta_h\ge 2M\tau C(l)-C M\tau^2 J/h .
$$
Take $\tau$ a sufficiently small fixed multiple of $(h/J)C(l)$, with its sign. This proves (1) up to $J$. For $J<h<d$, conditional on $X,Z$ the rows $X_J,X_h,Y$ form a Markov chain. Data processing gives $\delta_h\ge\delta_J$, as required.

## 4. Other open upper tests

Use the same $J,s,\beta$ and write $g_s(b)=\log\operatorname{Tr}(T/\lambda_0)^b$. The following use the trace bound separately from the exact pin estimate.

* The two-step log heat drop satisfies $(g_s(B)-g_s(B+2))/s^3\ge c J^{-4}e^{-CB/J}$. Use ED (1) with **middle period $4B$** and argument $B$, compare with $g_s(B)-g_s(4B)$ by monotonicity, then use convexity and absorb the factor $J/B$ in the exponential.
* For the two tails of [CR59 (4)](critic59.md), $(1-u_-)(1-u_+)\le\cosh^2(w/2)\exp[-c(s/J)^3 e^{-CB/J}]$ at half-width $w$, uniformly over centers and reference periods. Indeed the square-root affinity between opposite rows and a product of two copies of a common reference density $\eta$ is $\langle\sqrt\eta,(T/\lambda_0)^{B/2}\sqrt\eta\rangle e^{-g_s(B)/2}\le e^{-g_s(B)/2}$. Use the scalar secant bound of CR59 and ED (1) with an arbitrarily long middle period. For bounded $w$ and $s/J\to\infty$ the larger tail tends to one through $B\le\gamma J\log(s/J)$ for small absolute $\gamma$.
* In FR62 (7) use uniform noise time up to $aB$ with fixed $a>0$ and $J$ sufficiently large depending on $a$. Then $J_{s,B}\ge c(a B J^3)^{-1}e^{-CB/J}$. Indeed [LW151i §4](wait151i.md) gives $g_s(B)/s^3\le 3aB J_{s,B}+C e^{-3aB}$ by integrating the exact derivative of the assignment affinity and bounding the remaining sphere heat tail. Its proof uses no scale condition on $J$. Absorb this error in ED's lower as $B\ge32J$. This uses the correct noise-dependent tilt and is separate from (2).

For fixed large $\beta$ let the sides and periods tend to infinity and use the dyadic floor of $\sqrt\beta$. Any eventual upper exponent for $j(0)$ or $\delta_1$ on a joint growing sequence, or for the volume-first force average as in FR62, is at most $C/\sqrt\beta$. In the notation of FR62 (5), $g_\beta\le C/\sqrt\beta$ by the same log heat lower. Thus an inverse spacing $m_\beta$ with $m_\beta/\sqrt\beta\to0$ cannot pass these positive scaled rate tests. Much smaller positive exponents in lattice units remain possible. The intended interacting scaling, the large-volume upper and the matching premises are open.
