# PS274. A sparse period test at relative precision of order inverse square root volume

29 December 2026 UTC. Working implication on [TE274 §1](end274.md) and [DC271 §§1–3](critic271.md), with [exact finite controls](sweep274.py) and [source comparison](sources274.md). The open Wilson upper here concerns a tighter interval. There is no claim of independent review.

## 1. Only a short list of successful periods is needed

Use four-dimensional isotropic pure SU(2) Wilson theory on the **same spatial cube** of side $s=2M$, $8\mid M$, $V=s^3$, $n=12V$. Use probability Haar, positive face cost $\beta(1-\operatorname{Tr}U_p/2)$, integrated time links, spatial halves, actual Perron divisor and $G_j=\log\operatorname{Tr}R^j$ including every physical level. Take the prescribed [UV235 §1](outside235.md) values, $M/m\to A_0\in(0,\infty)$, $\beta\asymp\log m$. Keep $\beta$ fixed as the period varies at this cutoff. No displacement in coupling.

At **any** $j\in[M/2,M]$ divisible by eight use the two opposite displays on the ordinary $j$-circle. For fixed $x\ge0$ put
$$
 a=\beta\exp(-x/\sqrt n),\qquad b=\sqrt{\beta/V},\qquad
 J_j=\tfrac12\int_b^a\int_b^a
 E_j\|\operatorname{Cov}(X+U,Y+W\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du .
$$
Here $X,U,Y,W$ are the DC271 spatial rows in the respective temporal frames. On [CW272 (2)](window272.md)'s stated inputs one may instead use $b=\beta^2/\sqrt V$. With either choice all cross-link terms and the full joint posterior stay in the integrand.

Write $k_0=\lceil\log_2\log s\rceil$. For any fixed $H\ge0$,
$$
 \boxed{\quad \#\{j:J_j\le H\}\ \ge k_0+\omega(1)
     \quad\Longrightarrow\quad
        \limsup G_M\le H+2x^2 .\quad}                          \tag{1}
$$
Here the excess over $k_0$ tends to infinity. Equivalently the implication holds along any subsequence with this count. No closeness between the successful periods is required. If $H+2x^2<\log(10/9)$ this suffices for [OR263 (1)](orbit263.md), hence for a fixed fractional loss after every wait on **all** larger cutoff cubes. For example $x=1/10$ permits $H=2/25$. The new omitted terminal width is asymptotic to $\beta x/\sqrt{12V}$ for $x>0$. The single-period bound in TE274 §3 uses $\beta s^{-12/5}$. The price of the larger width is a count of successful periods and the additive $2x^2$. No short-period heat premise enters (1) with the smaller $b$.

## 2. One quadratic recurrence for the same transfer

The endpoint arguments of DC271 and TE274 do not require $s=2j$. Both use the $j/2$ split of the same periodic trace. DC271 (1) loses at most $C V(b^2/\beta^2+b^4)=o(1)$ at the smaller $b$. At the larger $b$ use precisely the estimates of CW272 §1, replacing $M$ by $j$ there. The ordinary moment bound uses an even period and the surface error uses the shortest side. SH170i §4 at $j/2,j/2-1$ costs $O(V\log(1+\beta)s^{-p_*})$ since $j\ge s/4$. Thus the error is uniform. By TE274 (1), with $y=x/\sqrt n$,
$$
 G_j\le J_j+o(1)+4x\sqrt{G_{j-1}-G_j}
                 +4n(e^y-1-y)
     = J_j+2x^2+o(1)+4x\sqrt{G_{j-1}-G_j}.                         \tag{2}
$$
The square-root term need not be small at one prescribed period. We use it **before** any extensive bound on the increment.

Take successful indices $j_1<\cdots<j_k$ and set $g_i=G_{j_i}$, $g_0=G_2$. By monotonicity $0\le G_{j_i-1}-g_i\le g_{i-1}-g_i$. This step would fail if each successful period were read at a separately resized spatial side. We have $g_0\le C\beta V$. Indeed the unnormalized one-step kernel is at most one and at least $\exp(-C\beta V)$ pointwise by bounded action, so its Hilbert–Schmidt norm is at most one and its Perron value at least the lower bound. Hence
$$
 g_i\le A_s+4x\sqrt{g_{i-1}-g_i},\qquad A_s=H+2x^2+o(1)             \tag{3}
$$
with the same nonnegative upper error throughout. Put $D\ge1$ fixed larger than $A_s+4x$ eventually. Then
$$
 \max(1,g_i)\le D^2\max(1,g_0)^{2^{-i}} .
$$
This follows by iterating the square-root upper with the sum of exponents at most two. Since $\log\max(1,g_0)\le4\log s$ eventually, $g_{k_0}\le D^2 e^4$. If $g_k>A_s$ and $x>0$, summing (3) rearranged gives
$$
 (k-k_0)(g_k-A_s)^2\le 16x^2(g_{k_0}-g_k)
                                \le16x^2 D^2 e^4 .                    \tag{4}
$$
For $x=0$ no iteration is necessary. As $G_M\le g_k$, (4) proves (1). In particular at any fixed strict margin one needs only $k_0+C$ successes for a sufficiently large explicit constant from (4). A point with $G_M\ge H+2x^2+\delta$ can have at most $k_0+64 x^2 D^2 e^4/\delta^2$ successes once the error is at most $\delta/2$. This is a bound on exceptional periods on the actual normalized Wilson transfer.

The double logarithm cannot simply be deleted in this recurrence. For $x>0$ and any large initial $g_0=s$, set $g_i=x\sqrt{g_{i-1}}$ while $g_{i-1}\ge4x^2$. Then $g_i\le g_{i-1}/2$ and (3) holds even at $A_s=0$. At $i=\lfloor(1-\epsilon)\log_2\log s\rfloor$, $0<\epsilon<1$, the iterates still diverge by the exact geometric sum. This is a control on (3) alone, without claiming a Wilson realization.

## 3. A bounded sampling distribution on periods

As an alternative choose a list of $L$ distinct admissible periods with $L/k_0\to\infty$, even the last $L$ such periods. Put mass proportional to
$$
                  h(i/L)=[1-(1-i/L)^4]/(i/L),\quad 1\le i\le L .
$$
Then every mass is between $1/(4L)$ and $4/L$ by the geometric sum. Positive limiting lower probability of $J_j\le H$ suffices for (1). In particular $\limsup E_{\rm list} J_j< H$ suffices for $H>0$ by Markov. A lower bound on the number of **spectral** states has no such implication. The weights are optional. The operative step is that all observations use a common ordered positive spectrum.

For unbiased evaluation of the list mean, sample the index first. Use the experiment of DC271 §5 on its circle, with $t,u$ uniform on $[b,a]$ and four independent posterior draws given those same displays. Its second moment is at most $64(3V)^3(a-b)^3$, uniformly in $j$. Thus the ceiling of this bound divided by $\eta\epsilon^2$ independent outer draws suffices for absolute tolerance $\epsilon$ at failure probability $\eta$, given exact sampling. Reusing the field or using the same posterior difference twice does not give this estimate. The success-count argument needs actual bounds on the $J_j$, not a list selected from downward statistical fluctuations. Under $r$ independent replicas $G_j$ and $J_j$ add, and $n$ multiplies by $r$. Keeping the same relative endpoint requires $x$ to multiply by $\sqrt r$, so every term of (2) scales by $r$. There is no free improvement per replica.

## 4. Discrimination

At $s=2M$ six lowest massless scalar oscillators with the zero mode deleted give $G_M\ge -6\log(1-e^{-\pi})+o(1)>\log(10/9)$ as in DC271 §5. A bit with eigenratio $e^{-1/m^2}$ adds $\log 2+o(1)$ independently of its positive stationary weight. Thus a full test including all their outputs must fail the joint bounds, even if these modes are lost by some chosen observables. There is no Wilson action assumption for the auxiliary factors. More directly for a product control keep the additional positive dual outputs complete at both cuts and include their mutual information in each $J_j$. This adds at least their $G_j\ge G_M$ by the same square-root kernel argument. A fixed finite set of massive bits of ratios $e^{-b_0/m}$, $b_0>0$, has contribution at most $2\sum\log(1+e^{-b_0 M/(4m)})$, small for sufficiently large fixed aspect. Omitting the extra outputs in either case would test a smaller tensor.

**Decision.** Seek $J_j\le 2/25$ at $x=1/10$ for $k_0+\omega(1)$ periods on the same side, or a list mean strictly below that number. This removes the need to control the last precision interval through a uniform heat difference at the prescribed period. A failure confined to the other $j$ is allowed. The central range, including precisions around $m^{-1/2}$, remains uncontrolled. At the stated strict upper OR263 gives $\|R_l^h v\|\le e^{-ch/M}\|v\|$ for all $l\ge2M$, all $h\ge0$ integral and all vectors orthogonal to the finite Perron vector, including those renormalized after any previous wait. Passing to space first and then mesh at fixed physical delay $T>0$, $h=\lfloor mT\rfloor$, on a common total matched completion would give $e^{-cT/A_0}$. The actual upper, total interacting construction, unselected vacuum and physical edge remain open.
