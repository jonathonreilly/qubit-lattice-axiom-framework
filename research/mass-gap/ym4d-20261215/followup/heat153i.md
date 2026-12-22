# TH153i. The measured heat per box at arbitrary spatial volume

22 December 2026 UTC. OpenAI Codex. Working proof pending independent verification. Uses [TA153i](array153i.md) and [TB153i](bands153i.md). The operator here is the actual transfer with one orthogonal projection in the trace. The projection matters.

## 1. Result

Use TB (1) with **no upper bound on $N$** except that the separated boxes fit. Thus $w^4\log^2\beta=o(\beta)$, $r=J/(\beta w^2)\to0$ and $rw/\log\beta\to\infty$. The spatial side $s\ge4(J+4w)$ may grow arbitrarily quickly, and we may use every cell in the packing of [TU §1](uniform153i.md). Let $\Pi$ be conditional expectation in the stationary row law onto the $N$ polar loops, including the constants. Define
$$
       b_N(B)=\frac1N\log\operatorname{Tr}(\Pi P^B\Pi),\qquad B\ge1.
$$
In particular for integer $t\ge1$, $b_N(2t)$ is the logarithm per box of the squared Hilbert–Schmidt norm of prediction from a full row at lag $t$, on the whole observation space. The order of projection and powers is as displayed. We claim, uniformly in volume and placements,
$$
 \begin{aligned}
 rB\to T\in(0,\infty):\qquad
    &b_N(B)\ \longrightarrow\ \log\sum_{l\ge0}e^{-T l(l+2)},\\
 rB\to\infty,\quad B=o(w):\qquad
    &\frac{\log b_N(B)}{rB}\ \longrightarrow\ -3 .                  \tag{1}
 \end{aligned}
$$
The scalings apply also after taking a spatial limsup or liminf at each set of parameters. For unrestricted later times use monotonicity to keep any earlier upper bound. The second limit in (1) does not assert a rate as $B\to\infty$ at fixed coupling.

## 2. Row density and trace comparison

Put $H=\lfloor w/8\rfloor$ and let $\rho_I$ be the density of the readings in any subset $I$ with respect to product Haar. Uniformly,
$$
       e^{-d|I|}\le\rho_I\le e^{d|I|},\qquad d=C e^{-c rH}.           \tag{2}
$$
Apply TA §§2–3 with a fixed sufficiently small fraction of $H$ for the short time. The conditional product density has factors $k_j$ within $C e^{-c rH}$ of one except at bad boxes, with joint failures bounded by TA (5). At failures use the upper $1+C(1+r^{-3/2})$. Expanding over the exceptional subset gives the upper in (2) directly, without assuming the whole product close to one. For the lower, every conditional factor is at least $e^{-C\beta K}$ almost everywhere. Indeed keep only the $K$ links in one original section at time zero free, conditioning further on the others. At most $6K$ faces touch them. Their density relative to product Haar is bounded below by that factor from the action range. The image of independent Haar under the polar rule is Haar by simultaneous left invariance. The other factors are fixed unitaries, and inversion preserves Haar. Average back. Thus $\mathbb E\log k_j\ge-C e^{-c rH}-C\beta K e^{-c_1J}$ almost everywhere. Jensen on the product gives the lower in (2).

At positive duration only functions of the separate conjugacy classes contribute to this trace. Gauge projection averages over independent root changes and kills the orthogonal complement in the observation space. Consequently, with $f_\alpha$ as in TB but now allowing all labels,
$$
 \left| b_N(B)-\frac1N\log
           \sum_{\alpha\in\mathbb N_0^N}\langle f_\alpha,P^B f_\alpha\rangle
                  \right|\le d .                                    \tag{3}
$$
Indeed the map $A$ taking a class function under product Haar to the same function of the measured loops is onto the class subspace and satisfies $e^{-Nd}I\le A^*A\le e^{Nd}I$ by (2). Use its product-character basis on the source and the operator inequalities for the map times its adjoint on the target. The trace is finite by positivity and the finite-volume trace class property for $B\ge1$. This is a comparison in log per box. Ordinary total variation of the entire array need not be small.

## 3. Upper, with all angular frequencies retained

Fix a small $\rho>0$, $t=\lfloor\rho H\rfloor$, and use TA's shorter exterior with halo $\lceil\sqrt\rho H\rceil$. For $l\ge1$ write $\lambda_l=l(l+2)$ and
$$
 u_l=(l+1)^2\left[
        (1+\lambda_l z/J)^{-2J}
         +e^{-c_1J}(1+c\lambda_l r/J)^{-2J}\right],
 \qquad z=\frac{rt}{(1+t/H)(1+C_0\sqrt\rho)} .
$$
Put $u_0=1$. For any label vector, including arbitrarily high degrees,
$$
                 \|P^t f_\alpha\|_2^2\le\prod_j u_{\alpha_j}.         \tag{4}
$$
This is the unsimplified form of TB (13). Use TA's matrix bounds separately on good and bad boxes, with the one-row score also on failures, and expand the product of squared bounds using the joint tails. Dropping the frequency decay on bad boxes would give an infinite trace estimate.

In both windows of (1), $\theta=B/(2t)\in(0,1)$ eventually. Hölder for the spectral measure, (2), (3) and (4) give
$$
                b_N(B)\le 2d+\log(1+\sum_{l\ge1}u_l^\theta).         \tag{5}
$$
The interpolation starts at the true squared norm, bounded by $e^{Nd}$. This removes the dimension prefactor in the limit at fixed $T$.

Here are details for the sum in (5). Split the two terms using subadditivity of the power $\theta$. In either, factor out the $l=1$ denominator and write $m=2J\theta$, $x=z$ or $c r$. The relative denominator contributes
$$
   \left(1+\frac{(\lambda_l-3)x}{J+3x}\right)^{-m}.
$$
In both windows $m\to\infty$, $x/J\to0$. In the first term $mx/(J+3x)\ge c_\rho rB$ eventually. Use $(1+y)^m\ge1+\binom{\lfloor m\rfloor}{3}y^3$ with $(l+1)^{2\theta}\le(l+1)^2$ to obtain a summable majorant independent of the size parameters when $rB$ stays above a positive constant. For the second term $mx/(J+3x)\ge c\theta r$. The same bound, splitting at $1/\sqrt{\theta r}$, makes its sum at most $C(1+(\theta r)^{-3/2}) e^{-c_1 J\theta}$. This is negligible even relative to $e^{-4rB}$, since $J\theta/(rB)=\beta K/(2t)$ and $\theta r$ is bounded below by a constant times $1/H$ in the stated windows.

At fixed $T$, each first term tends to $\exp(-T\lambda_l/((1+\rho)(1+C_0\sqrt\rho)))$. Take the sum, then $\rho\downarrow0$. At diverging $rB$, the sum of first terms is at most
$C_\rho\exp(-(3-o(1))rB/((1+\rho)(1+C_0\sqrt\rho)))$
by the factored denominator. Also $d=o(e^{-4rB})$ since $B=o(w)$. This proves both upper limits by sending $\rho\downarrow0$ after the size limit.

## 4. Lower without any bound on the number of occupied boxes

Fix an arbitrary finite alphabet $0\le l\le l_*$. The following bound is uniform over the labels in that alphabet and every $N$,
$$
       \langle f_\alpha,P^B f_\alpha\rangle
               \ge\exp(-(1+o(1))rB\Lambda_\alpha),\qquad B\ge1.      \tag{6}
$$
To see this, use the polynomial $g$ of TB §3. Choose any fixed large $D$, for instance 30, in TB (5) and the polynomial approximation. The estimates of TB §§2–5 are per box and (4)–(5) there hold for any subset, with no dependence on $N$. Thus the upper on the inverse in TB (12) still holds by multiplication and expansion. Do **not** use the global approximation (8) of TB, which assumed a polynomial bound on $N$.

Instead, for $k$ active boxes,
$$
       \|g\|_2^2\ge\exp(-o(r)k),\qquad
       \langle f_\alpha,g\rangle\ge\|g\|_2^2 .
$$
Indeed the conditional squared norm in each active box in the basic TB exterior is at least $1-O(\beta^{-D})$ on a good box. On every exterior it is at least $e^{-C\beta JK}K^{-2Jl_*}$. Leave just the original $2JK$ longitudinal links at row zero free. Their density is at least $e^{-C\beta JK}$ relative to product Haar by the range of the incident faces. Under this Haar law the independent means have uniform polar directions independent of the radii by rotation invariance. Their mean squared radius is $1/K$ and $b_i\ge |M_i|$. The angular character square has mean one, and Jensen on each radius gives the bound. TB (5) makes the expected log loss from bad boxes at most $C\beta^{-D}(\beta JK+J l_*\log K)=o(r)$ per box. Apply Jensen to the log of the conditional product and then use the nonnegative attenuation. This avoids discarding an event that could have probability close to one in large volume.

Cauchy with $P^{1/2}$ and $P^{-1/2}$ now bounds the one-step return below by $\langle f_\alpha,g\rangle^2/\int e^E\,d\sigma_g$. This is at least $\exp(-(1+o(1))r\Lambda_\alpha)$ by TB (12). For real $B\ge1$, Jensen on the normalized measure gives the $B$-th power of this lower bound times $\|f_\alpha\|_2^{2(1-B)}$. By (2) on just the active boxes, $\|f_\alpha\|_2^2\le e^{dk}$ with $d=o(r)$. This proves (6), including the constant by equality.

Use (3) and sum (6). We have
$$
    b_N(B)\ge -d+\log\sum_{l=0}^{l_*}\exp(-(1+o(1))rB\lambda_l).
$$
At fixed $T$ send $l_*$ to infinity after the size limit. At diverging $rB$ keep just the first character in addition to the constant. This proves (1).

In particular one has an actual upper as well as a lower after space first for the measured heat. Since $\Pi$ is a proper subspace projection, (1) bounds the **full** heat only from below. The physical width of the readings and the time range remain incompatible with the requested full pressure estimate. For example a function of the relative section data minus its conditional expectation given the readings belongs to the untested complement.

## 5. How much of the positive heat is missed

One can test this limitation on the **same** Wilson transfer. Keep $w^4\log^2\beta=o(\beta)$, $\beta,w\to\infty$, $s\ge4(J+4w)$, $rw/\log\beta\to\infty$ but now allow any $r=J/(\beta w^2)$, including $r\to\infty$. As before, the measured loops have disjoint boxes with the stated margins. Let $Z_0(B)=\operatorname{Tr}_{\rm neutral}P^B$ on the entire center-neutral sector, and put
$$
   F_N(B)=\frac{\operatorname{Tr}(\Pi P^B\Pi)-1}{Z_0(B)-1},
   \qquad r'_\circ=\sqrt{\min(1,r)\log\beta/w}.
$$
For $r$ large the hypotheses alone need not give $w/\log\beta\to\infty$. Impose **also** $w/\log\beta\to\infty$ in this section. Then $r'_\circ\to0$, $r'_\circ/r\to0$ and $r'_\circ w/\log\beta\to\infty$. For every $\tau>0$, for some absolute $\kappa,c>0$ and sufficiently large sizes,
$$
 \begin{aligned}
 F_N(B)&\le C_\tau(r'_\circ/r)e^{-c r B}
          &&(B\ge1,\ rB\ge\tau,\ B\le\kappa H),\\
 F_N(B)&\le e^{-c rH}
          &&(B\ge\kappa H,\ \log(2N)=o(rH)).
                                                                    \tag{7}
 \end{aligned}
$$
The first line has **no volume restriction** beyond fitting. The same bounds hold for the ratio of the two log traces including the top in the first line, and also in the second line under its stated restriction. Recall $H=\lfloor w/8\rfloor$. These fraction estimates leave the decay rate of the full heat open.

For the first line the upper proof §§2–3 did not require $r\to0$. Indeed $rt/J=t/(\beta K)$ and $r/J=1/(\beta K)$ are still small, $r^{-1}=o(w)$ and $J/(rH)\to\infty$. Take fixed small $\rho$, $t=\lfloor\rho H\rfloor$ and $\kappa<\rho$. In (5) use $\theta\le1$ and $rB\ge\tau$. The factored bound gives
$$
              b_N(B)\le C_\tau e^{-c_2 rB}\qquad(B\le\kappa H)
$$
for some absolute $c_2>0$. The denominator for the tail relative to the $l=1$ term has the same summable majorant with constant depending on $\tau$. The term $2d$ is absorbed by decreasing $c_2$. The measure on each loop is conjugation invariant. Every surviving class function is center neutral, so the positive trace in this calculation is part of the neutral heat.

Now shorten the loops, keeping $\beta,w,s$ fixed, to length $J'=\lfloor\beta w^2 r'_\circ\rfloor$, and set $r'=J'/(\beta w^2)\sim r'_\circ$. Pack all available shorter boxes as in TU §1. Their number $N'$ is at least $c_3 N r/r'$ by the volume of each original box and the explicit cell lengths for the new ones. The two packings need not be disjoint from one another. The shorter family satisfies §§1–4 including $r'\to0$. Apply (6) and (3) to the shorter family with alphabet $\{0,1\}$. This gives
$$
      \log Z_0(B)\ge N'\{\log(1+e^{-4r'B})-C e^{-c_4 r'H}\}
                          \ge c_5 N'e^{-4r' B}
                          \qquad(1\le B\le\kappa H),
$$
on reducing $\kappa$ so $4\kappa<c_4$. This proves the first log ratio since $r'/r\to0$. For $0<x\le y$, $(e^x-1)/(e^y-1)\le x/y$, so the positive trace fraction obeys the same bound.

For the second line take $B_0=\kappa H$. Then $x_0=N b_N(B_0)\le e^{-c_6 rH}$ by the size restriction. Let $L$ be the neutral spectral projection onto $0<E\le2r$. By TA (2), $\|\Pi L\|\le e^{-c_7 rH}$ by adjointness and removal of the constants. Thus the low contribution to the numerator of $F_N(B)$ is at most $e^{-2c_7 rH}(Z_0(B)-1)$. By monotonicity the entire positive measured trace is at most $e^{x_0}-1$. Above $2r$ the numerator is at most
$$
             (e^{x_0}-1)e^{-2r(B-B_0)} .
$$
One short box already gives a positive neutral level at $E\le4r'$ by TB (2) with $N=1$. Hence $Z_0(B)-1\ge e^{-4r'B}$. Since $r'/r\to0$, these bounds prove the second line of (7), after decreasing $c$. For the ratio of log traces, if $Z_0(B)-1\le1$ use $\log Z_0(B)\ge(Z_0(B)-1)/2$. Otherwise the denominator is at least $\log 2$ and the numerator at most $x_0$.

For example at inverse spacing $J$, take $\beta$ comparable to $\log J$, $w$ the dyadic floor of $\beta^{1/5}$ and polynomially bounded $s$ satisfying the geometric condition. Then (7) applies from the first positive lattice step through **every** later wait, including fixed physical separations, for the whole packing. This is a scale example, with no identification of a matched tuning. In particular no estimate that these arrays capture a fixed positive fraction of the neutral positive heat at those waits can hold on that example. The comparison uses no assumption of a gap or a closing of the gap.
