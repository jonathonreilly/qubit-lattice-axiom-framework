# BN144. Many neutral Wilson levels in each resolved band

21 December 2026 UTC. Working implications of [the stopped Wilson comparison](blocking143i.md), [the normalized Gaussian comparison](gaussian143i.md), [MS143i](signal143i.md) and [the independent pair bound (4)](heat144.md). Same-lineage checks only. All source and uniformity dependencies of those inputs remain. Use their pure isotropic four-dimensional SU(2) Wilson conventions, probability Haar, both spatial half weights, temporal link integration, gauge projection and the ordinary Perron divisor.

## 1. What is counted

On the spatial cube of side $s$ with stationary infinite time let $R$ be the ordinary normalized transfer, $P_0$ the flat-neutral projection and $E=-\log x$ for a positive eigenvalue $x$ of $R$. Count with multiplicity in $P_0$. Let $\kappa=11/(3\pi^2)$ and take any fixed $\eta>0$. Suppose
$$
 U\to\infty,\qquad (\kappa+\eta)\log U\le\beta,\qquad \beta U^4/s\to0.
$$
For each fixed interval $I=(a,b)$ with $0<a<b<\infty$, there is $c_I>0$ depending also on the fixed comparison inputs such that eventually
$$
                 \#\{E:UE\in I\}\ \ge\ c_I(s/U)^3 .                 \tag{1}
$$
The interval can be arbitrarily narrow if fixed before taking the limit. Zero energies, energies $o(1/U)$ and the kernel of $R$ are all excluded. The proof controls how many dimensions carry a given return of the local probes. A lower bound on a heat trace by itself would allow that trace to come from a much larger population at higher energies.

At the [gated first crossing](calibrate111.md), use [MS143i (6)](signal143i.md) and the stated [MP112](match112.md) coupling upper on its inputs. With $s=m^{12}$ and physical energy $mE$, $U=m$ resolves each fixed physical band. At $U=m\log m$ the band in physical units is $(a/\log m,b/\log m)$. A count in this shrinking window alone gives no conclusion about survival of the corresponding eigenvectors in a continuum completion. Sections 4 and 5 use local Gram limits separately.

## 2. A projection bound from independent copies

Fix the odd block length $L$ in RB143i. First take $r=L^n\to\infty$ under the same inequalities with $r$ in place of $U$. Use the MS143i conditional spatial plaquette readings $F_x$ at $N=(1+o(1))(s/r)^3$ grid points inside a single slab as in [the heat proof (4)](heat144.md). Write $\mu=(1+2v)^{-3/2}$ for the predicted Gaussian mean and $G=(F_x-\mu)_x$ in the stationary law. Thus $\|G\|^2\le N$. For an independent copy $G'$ the input is, for each sufficiently small fixed $h>0$,
$$
           N^{-1}\log \mathbb E e^{h G\cdot G'}\le C h^2+o(1).       \tag{2}
$$
The coordinates within one copy can be dependent.

For each fixed $0<p<1$ there is $\delta>0$ such that eventually, for every real orthogonal projection $Q$ of rank $d\le\delta N$,
$$
                         \mathbb E\|QG\|^2 < pN .                   \tag{3}
$$
Indeed, otherwise $\|QG\|\ge\sqrt{pN/2}$ with probability at least $p/2$. Cover the unit sphere of its range by a $1/2$-net of at most $5^d$ points. Use a maximal separated set and disjoint balls of radius $1/4$ inside the ball of radius $5/4$. Some unit direction has dot product at least $\sqrt{pN/8}$ with $G$ on an event of probability at least $(p/2)5^{-d}$. Condition both independent draws on this **same** event. Their conditional mean overlap is the squared length of the conditional mean vector, at least $pN/8$. Jensen gives a lower bound on the left of (2) of
$$
              hp/8 - 2(d/N)\log 5 + (2/N)\log(p/2).
$$
Take $h$ small enough that $Ch\le p/16$ and $\delta=hp/(64\log 5)$. This contradicts (2). The argument includes a projection selected from the population covariance at that cutoff.

Choose a fixed integer $H>c_0+1$ with $c_0$ the support radius in MS143i. Let $v_x$ be the conditional expectation of the centered mark on $[-Hr,Hr]$ given its first row, in stationary row coordinates. Time reflection about the center gives the identical function for the last row. The marks are gauge invariant and individually invariant under flat flips because their enlarged support is contractible. Hence $v_x$ belongs to $P_0$. Define the real column map $V e_x=v_x$ and $B=VV^*$. Conditional Jensen gives
$$
             V^*V\preceq \mathbb E GG^{\mathsf T}.
$$
For any real row-space projection $P$ of rank at most $\delta N$, project the coordinate space onto the range of $V^*P$ by $Q$. Then $PV=PVQ$ and
$$
             \operatorname{Tr}(PB)=\|PVQ\|_{\rm HS}^2
                         \le\|VQ\|_{\rm HS}^2 <pN.                 \tag{4}
$$
The transfer is real, so its spectral projections admit the same real calculation with unchanged multiplicities.

## 3. Resolving an arbitrary interval with finitely many lags

Write
$$
             D(j)=N^{-1}\operatorname{Tr}(B R^{jr}),\qquad j\ge1 .
$$
The Markov rule evaluates this as the mean diagonal two-mark return at center separation $(j+2H)r$. The stationary mean differs from $\mu$ by $o(1)$, so the remaining constant term is its squared difference. By [MS143i (1)–(2)](signal143i.md), for each fixed integer $j$,
$$
 D(j)=A_v(j+2H)^{-8}+O((j+2H)^{-9})+o_j(1),
 \qquad A_v=\frac{6}{\pi^4(1+2v)^5}.                               \tag{5}
$$
The $O$ bound is uniform and $A_v$ stays between positive constants. The same effective symbol is used at every lag. The last error is taken to zero at **fixed** lag.

Let $d\sigma=N^{-1}\operatorname{Tr}(B\,dP_E)$ denote the positive spectral measure on finite energies. For a fixed sufficiently large integer $J$, weight it by $e^{-JrE}/D(J)$ and push to $z=e^{-JrE}\in[0,1]$. This probability has moments
$$
              \frac{D((n+1)J)}{D(J)},\qquad n=0,1,\dots .
$$
For each $n$ the limsup of their distance from $(n+1)^{-8}$ as the cutoff tends to infinity goes to zero as $J\to\infty$, by (5). Those target moments are exactly those of $z=e^{-y}$ under the probability $e^{-y}y^7\,dy/7!$ on $y>0$, by integration by parts. Uniform polynomial approximation on $[0,1]$ gives the same ordered comparison for continuous tests. In particular choose $a<a'<b'<b$ and a continuous $0\le f\le1$ supported inside $(e^{-b'},e^{-a'})$, positive on some open interval. For every sufficiently large **fixed** $J$, eventually
$$
         \int e^{-JrE} f(e^{-JrE})\,d\sigma(E)
                         \ge c_f D(J) \ge c_f' J^{-8} .             \tag{6}
$$
One may take $c_f$ to be half the positive target integral. Only a polynomial of fixed degree for that accuracy is needed. Thus the spectral projection of $a'<JrE<b'$ has $\operatorname{Tr}(PB)/N$ bounded below, and (4) forces rank at least $\delta N$ after choosing $p$ smaller than this bound.

For the general scale $U$, choose $J_0$ sufficiently large for (6) and $(1+1/J_0)b'<b$. Choose $r$ the largest power of $L$ at most $U/J_0$, and $J=\lfloor U/r\rfloor$. Then $J_0\le J<LJ_0$ and $1\le U/(Jr)<1+1/J_0$. The smaller band lies in $I$ after rescaling, the hypotheses at $r$ follow at once, and the finite set of possible $J$ allows one common positive lower bound in (6). Since $N\asymp(s/U)^3$, this proves (1). No estimate on the error at a diverging lag was used.

As a check at one wider band, (5) gives $D(2J)\le D(J)/100$ and $D(J/2)\le500D(J)$ for sufficiently large fixed even $J$, eventually. For $y=JrE<1$ use $e^{-y}\le e\,e^{-2y}$, and for $y>20$ use $e^{-y}\le e^{-10}e^{-y/2}$. The two tails together cost at most $(e/100+500e^{-10})D(J)<0.051D(J)$.

## 4. The spectral weight of one limiting vector

Use precisely the completion and local reading $w$ in [MS143i §3](signal143i.md). Let $\nu$ be its positive spectral measure for the time generator $\mathcal H$. With their limits $\lambda=\lim r/m$ and $v_*$, put $C_*=6\lambda^8/[\pi^4(1+2v_*)^5]$. Their (5) gives $\int e^{-TE}\,d\nu(E)\sim C_*T^{-8}$. Then
$$
                    \nu((0,\epsilon])\sim
                         \frac{C_*}{8!}\epsilon^8
                       \qquad(\epsilon\downarrow0).                \tag{7}
$$
Indeed the decay first excludes an atom at zero. Weight $\nu$ by $\epsilon^{-8}e^{-E/\epsilon}$ and push to $z=e^{-E/\epsilon}$. All moments, including the total mass, converge to $C_*/(n+1)^8$. These finite measures converge weakly on $[0,1]$ to $C_*$ times the law used in §3 by polynomial approximation. Test against $1_{[e^{-1},1]}(z)/z$, defined as zero below the indicated interval. The only jump has zero limiting mass. The result is $C_*\int_0^1 y^7\,dy/7!$, proving (7). This controls spectral weight without asserting that a density exists.

## 5. Fixed physical bands in the full buffered system

Suppose the hypotheses of MS143i §3 hold on the chosen law, including the size condition there when needed. Use one common refinement of the **full** strictly buffered local system of [AP138 §2](application138.md) containing the families below. Then every open positive energy interval has infinite-rank spectral projection in this system.

Indeed take $U=m$ and the choices of $r,J$ from §3 for a desired $I$. The support width of each reading in physical units is bounded, and the shifted center $Hr$ leaves a strictly positive physical buffer because $r/m>1/(LJ_0)$. Assume $r/m\to\lambda>0$ and $J$ constant along the refinement, passing to a further refinement if needed. The return of the limiting vector $w_0$ at $j\lambda$ is the limit of the two-mark return in (5), now using MS143i for the chosen law. For this assertion one can center by the actual mean. Thus the integral in (6) passes to the vector by polynomial approximation, with $JrE$ replaced by $J\lambda E$ for physical energy $E$. In particular
$$
       A=e^{-J\lambda\mathcal H}f(e^{-J\lambda\mathcal H})
$$
is positive, supported spectrally in $I$, and $\langle w_0,A w_0\rangle>0$. This step only uses the local return comparison. It requires neither a spatial volume estimate nor convergence of finite-volume eigenvectors.

Let $w_p$ come from translating the same fine reading by $pr$ sites along one spatial axis, for any fixed integer $p$. These are still bounded local families with the same time buffer. For each fixed positive integer $j$ the cross pairing at time $j\lambda$ tends to zero as $|p-q|\to\infty$ **after** the cutoff limit. In fact the disjoint time neighborhoods permit the same conditional product and Gaussian determinant as MS143i (1) with displacement $(j+2H)e_0+(p-q)e_1$. The relevant covariance tends to zero uniformly over the symbols. Cut out a small ball at the origin at cost bounded by a constant times its volume using [GL143i (5)](gaussian143i.md), then integrate by parts on the smooth remainder using the uniform derivative bounds there. Each displacement was fixed for the comparison before this decay estimate.

Approximate $z f(z)$ by polynomials with zero constant term, so the same cross decay holds for $A$. The diagonal is identical and strictly positive by translation invariance. For any prescribed finite number of vectors, choose their integer shifts far enough apart to make the Gram matrix of $A^{1/2}w_p$ strictly diagonally dominant. This proves the infinite rank. The choices can be restricted to countably many rational intervals and integer shifts. Continuous spatial translations and separability were not needed.

This full system has spectrum $[0,\infty)$, with infinite-rank projections on all its open bands. No conclusion about spectral type, uniqueness at zero, a smaller family of selected fields, or identification with interacting Yang–Mills theory follows. The comparison requires the fixed margin above $\kappa$ and does not settle the scale at limiting ratio $\kappa$.

[Finite controls](band144.py) check the projection cost, a rank-one obstruction, the tail constants and the moment normalization. They do not verify either Wilson input.
