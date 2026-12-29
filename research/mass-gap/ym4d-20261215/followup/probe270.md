# FS270. One finite pressure difference tests the scalar action on physical boxes

29 December 2026 UTC. Same-family working argument on [PS269 §§1–4,6](physical269.md), [OC268 §2](corner268.md), [CC248 (2)](crit248.md), [SD244 §§1–2](scalar244.md) and [RS269 §§1–3](rare269.md) with their stated inputs. [Finite rational checks](probe270.py). No independent verification.

## 1. Test on the same tuning

Use the unselected isotropic four-dimensional Wilson SU(2) law $\mu$ of PS269, Haar probability, $H_p=\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Take stationary time with both spatial half actions, integrated time links and each cylinder's actual Perron divisor, then a spatial limit through sides divisible by eight at fixed $\beta$. Write $\nu,\rho$ for arbitrary positive-mass restrictions of $\mu$ to joint translation-invariant events, including the whole law. Let $m\to\infty$, $\beta\asymp\log m$, $n=\lfloor m\rfloor$. Write $p(\beta)$ for the infinite-volume log **raw** partition per site. Set $c=9/2$.

For any fixed $A\ge1$ choose just one $0<a\le A$ per cutoff and put $u=a/n^2$. Assume
$$
 C_n(a)=\frac{p(\beta(1-u))+p(\beta(1+u))-2p(\beta)}{u^2}
                 \le c+\delta,\qquad 0\le\delta=o(1).                 \tag{1}
$$
This allows $a=1$ throughout. No derivatives of pressure are required. At fixed $k,L$ take **every** $k$-row orthonormal real matrix $w$ of elementary face coefficients in a translate of a cube of side $Lm$. Use the original centering $W=w(H-E_\mu H)$, the independent curl reference $W_w^0$, boundary prediction $M$ and distant link exterior $Y$ of PS269 §1. Then uniformly over the rows and restrictions,
$$
 E_\nu|M|^2=o(1),\qquad
 d_{\rm TV}\big(\mathcal L_\nu(W,Y),\mathcal L(W_w^0)\otimes\mathcal L_\nu(Y)\big)=o(1).
                                                                        \tag{2}
$$
Thus [RS269 (3)](rare269.md)'s bounded-Lipschitz diameter vanishes, with the resulting control of static weight for all measurable raw second-norm units after centering and all its allowed invariant reweightings. For uniformly bounded centered tests even the reflected norm after a fixed positive physical buffer tends to zero, by (2) against the reflected test. This last conclusion extends to uniformly integrable squares by clipping. It does not price renormalization after a long wait.

## 2. Subtract the quadratic before clipping

Use the scalar cube $F$ of [CC243](critic243.md), the sum of its 24 face actions divided by four, centered in $\mu$. Put $X=n^{-2}\sum_{x\in[0,n)^4} F_x$. For independent draws under $\nu,\rho$ use $D=X_\nu-X'_\rho$. Applying CC248 (2) to the uncentered cube with opposite signs in the two laws cancels the common centering. Interchanging the signs gives
$$
             E\cosh(aD)\le \exp(a^2 C_n(a)).                         \tag{3}
$$
All products here use independently drawn configurations even for $\rho=\nu$.

Let $Z$ be the curl reference for the coefficients of $X$ and $G=Z-Z'$ with independent copies. The coefficient norm is bounded above and below by positive constants by counting interior and boundary faces. Normalize the row, apply PS269 (1) and rescale. If $\epsilon=C\beta^{-\lambda}$ is its single-row error, $D$ is within $2\epsilon$ in total variation of $B+G$, where $B$ is the difference of the two corresponding boundary predictions and is independent of $G$. There is no assumed moment bound on $B$.

Write $h_n=(1+\log n)/n$. Then
$$
 E G^2=2c+O(h_n),\qquad E\cosh(aG)=e^{ca^2}+O_A(a^2 h_n),
               \qquad E e^{6A|G|}\le C_A .                           \tag{4}
$$
Indeed $\operatorname{Var} Z$ is the product Fejér average of $S^0$ in OC268 §2. The value at zero is $6\cdot3/4=c$ by the row sum of $K=3(P\circ P)/2$ in PS269 §4. The reference has bounded first derivatives, and the one-angle kernel $n^{-1}|\sum_{j=0}^{n-1}e^{ijq}|^2$ is bounded by $C\min(n,1/(nq^2))$, giving the stated error. Write $Z=\frac12\sum_j t_j(N_j^2-1)$ for independent standard normals. The curl covariance is a projection and the maximum face weight is $n^{-2}$, so $|t_j|\le n^{-2}$ and $\sum_j t_j^2=2\operatorname{Var} Z$. For $|v|\le6A$ and large $n$,
$$
 \log E e^{vG}=-\tfrac12\sum_j\log(1-v^2t_j^2)
               =v^2\operatorname{Var}Z+O_A(v^4 n^{-4}).
$$

Use $g(x)=\cosh(ax)-1-a^2x^2/2$, nonnegative, even and convex, and $g_T=\min(g,g(T))$. For $|z|\le T/2$ and any $b$,
$$
                [g_T(b+z)+g_T(b-z)]/2\ge g(z).
$$
With no clipping use convexity at $z$ on $z+b,z-b$. With clipping one summand already pays $g(T)\ge2g(T/2)$. By symmetry of $G$, independence and the TV comparison,
$$
 E g(D)\ge E g(G)-C_A a^2(\epsilon e^{2AT}+e^{-2AT}).
$$
Here $g(x)\le C_Aa^2 e^{2A|x|}$ by Taylor's formula, and (4) pays the missing tail. Take $T=\log(1/\epsilon)/(4A)$ for sufficiently late cutoffs. Combining (3)–(4), subtracting the common exponential and dividing by $a^2/2$ gives the sharper form
$$
 E D^2\le 2c+2\frac{e^{a^2 C_n(a)}-e^{a^2 c}}{a^2}
                   +O_A(\sqrt\epsilon+h_n).                          \tag{5}
$$
In particular $E D^2\le 2c+O_A(\delta+\sqrt\epsilon+h_n)$ under (1). The argument obtains a second moment even though the original comparison was only in total variation.

## 3. A single box controls the low-frequency excess for all rows

Use the face covariance measure $D_\nu$ centered separately in $\nu$, the reference $D^0$, normalized angular Haar $dq$, and the diagonal cube multiplier $M_{\rm c}$ denoted $M$ in OC268 §2. The corrected measure
$$
 \mathcal R=D_\nu-D^0+C\beta^{-1/10}I\,dq
$$
is positive by that section. Its scalar compression $d\sigma=\mathbf1^* M_{\rm c}^*\mathcal R M_{\rm c}\mathbf1$ includes any atom. Integrating against the product Fejér kernel shows $\operatorname{Var}_\nu X\ge c-C(h_n+\beta^{-1/10})$. With
$$
          e=\delta+\sqrt\epsilon+h_n+\beta^{-1/10}
$$
and the decomposition of $E D^2$ into two variances and a squared mean difference, (5) therefore gives
$$
  |\operatorname{Var}_\nu X-c|+|E_\nu X-E_\mu X|^2\le C_A e,
          \qquad n^4\sigma\{|q|_\infty\le 1/n\}\le C_A e .           \tag{6}
$$
The kernel is at least $c_1 n^4$ on this small cube by the sine ratio. The variance lower and (5) also force $C_n(a)\ge c-O_A(\sqrt\epsilon+h_n+\beta^{-1/10})$ without the upper premise, by convexity of pressure and the mean value theorem.

For the scalar density $S$ off the origin use coordinate monotonicity and [SD244 §2](scalar244.md). For $0<\alpha<1$ sufficiently small, integration over the cube of radius $\alpha/n$ and (6) give
$$
 S(\alpha/n,\alpha/n,\alpha/n,\alpha/n)
                       \le c+C_A(e\alpha^{-4}+1/n).
$$
Indeed $S$ is at least its diagonal value throughout that cube and $S^0=c+O(1/n)$ there. Keeping one angle $1/n$ fixed while inserting the three angles $\alpha/n$ loses at most a relative $C\alpha^2$ by the tangent cone and the positive kernel in SD244 (2). Decreasing the first angle only increases $S$. Thus by symmetry and monotonicity, taking $\alpha=e^{1/6}$,
$$
 \sup_{|q|_\infty\ge 1/n} S(q)\le S(1/n,0,0,0)
                          \le c+C_A e^{1/3}.
$$
To bound the difference from $S^0$ use this up to radius $r=\beta^{-7/800}$, costing another $O(r)$, and [OC268 (3)](corner268.md) from $r$ up to a fixed small radius.

For a unit row its Fourier column has supremum $O_L(n^2)$ by Cauchy and support size. On the fixed small cube split its image under $M_{\rm c}^{-1}$ into the common scalar and the orthogonal components. The inverse is bounded there. The scalar term in the corrected form costs $O_{A,L}(e)$ inside $1/n$ by (6), then $O_{A,L}(e^{1/3}+\beta^{-1/200})$ by Parseval and the preceding estimates. The orthogonal component costs $O(\beta^{-1/180})$ by OC268 §2, with zero atom. Positivity bounds the whole form by twice the sum. Outside the fixed small cube the full discrepancy is $O(\beta^{-1/180})$ in operator norm. Also the mean difference of each orientation between $\nu$ and $\mu$ is $(E_\nu X-E_\mu X)/(6n^2)$ by symmetry, costing $O_L(\sqrt e)$ per row. We obtain
$$
  E_\nu |W|^2\le \operatorname{tr}(wKw^t)
                + C_{A,L} k(e^{1/3}+\beta^{-1/200}).                  \tag{7}
$$

For the shifted grid selected in PS269 §2, its expected conditional variance is at least $\operatorname{tr}(wKw^t)-Ck\beta^{-1/200}$ by PS269 (5). Subtract from (7). The conditional mean is within $C\sqrt{k\beta^{-1/200}}$ in second norm of $M$ by PS269 (6)–(8) and their nested projections. This proves the first bound of (2). For the second use PS269 (1), then approximate $x\mapsto E_0 f(x+W_w^0,Y)$ uniformly by its Gaussian smoothing as in PS269 §6, for each fixed exterior value and $|f|\le1$. At fixed smoothing width the Lipschitz bound is uniform. Send the cutoff to infinity before removing the smoothing.

## 4. Finite test, failure controls and decision

For $a=1$, one may replace all three pressures in (1) by the ordinary raw periodic pressures on side $s=8\lceil n^5/8\rceil$. Indeed tiling a large multiple of $s$ by independent periodic boxes changes at most $12/s$ faces per site, by counting two seams per orientation. Each action changes by at most $2\beta$ at coupling $\beta$. Thus the error in the normalized second difference is at most $96\beta/(s u^2)=o(1)$. For raw partitions $I_-,I_0,I_+$ the test reads $\log(I_-I_+/I_0^2)/(s^4u^2)$. Equivalently it is minus twice log affinity divided by $s^4u^2$ for the two outer ordinary Wilson laws. The affinity is $I_0/\sqrt{I_-I_+}$ by the common action. The Perron powers would change this ratio if divided out separately. Independent copies multiply affinities and add log costs. Duplicating an observation preserves affinity.

As a convexity control in local source coordinates, $p_*(v)=cv^2/2+n^{-3}|v|$ has infinite infinitesimal symmetric curvature but gives $c+2/n$ at $u=n^{-2}$. Replacing $n^{-3}$ by $n^{-2}$ costs two extra units. A constant independent fair sign added at amplitude $n^{-2}$ to each scalar site produces a shift of one in $X$ and costs a factor $\cosh(a)^2$ in (3) on top of Gaussian noise of variance $c$. It cannot pass (1) at fixed $a>0$. Conversely an invisible static sign leaves all measured laws unchanged. An independent hidden sign with one-step eigenratio $e^{-1/m^2}$ retains squared fraction $e^{-2\lfloor Tm\rfloor/m^2}\to1$ over every fixed physical interval $T>0$ after every wait. A sign with ratio $e^{-b/m}$ for fixed $b>0$ gives $e^{-2bT}$ in the same limit. These controls concern the inference only. Even a subcubic log heat as in [GA30](activation30.md#limits-and-discrimination) would still need a test of the whole static sector.

For comparison, Marek Biskup and Roman Kotecký [Theorem 2.4, (2.10), p. 6](https://www.math.ucla.edu/~biskup/PDFs/papers/forbidden-gap-final.pdf#page=6) use a reflection-positive torus law and distinct block positions with reflected events. Here the infinite-law exponential bounds are those of CC248 (2), retaining shares of boundary faces. The additional step uses a pair of opposite sources and the clipped remainder in §2. Main and open PR searches for Wilson pressure secant, Wilson plaquette physical pressure second secant and Wilson angular response scalar susceptibility returned no matches. The targeted literature search covered Wilson specific heat, reflection positivity and finite-source variance bounds. No external theorem or priority inference.

**Decision.** On [UV235](outside235.md) test the finite ratio at $a=1$. Its upper to $o(1)$ would exclude this entire fixed-rank class of bounded measurements as a source of the nonstatic match. A smaller direct sufficient test is (6)'s variance and common mean condition to $o(1)$ on every invariant restriction. A failure of the pressure upper alone establishes no spectral signal. The averaged curvature of [SD244 (5)](scalar244.md) and [CA245](calibration245.md) leaves the prescribed sequence open. Neither that Wilson upper, an interacting total match, unselected vacuum simplicity on the full space nor a physical edge is proved.
