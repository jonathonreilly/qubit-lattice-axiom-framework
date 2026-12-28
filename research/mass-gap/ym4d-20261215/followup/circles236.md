# TC236. A finite loss test on two independent circles of the same length

28 December 2026 UTC. Remove the long return of [RD236 (5)](return236.md) for **additive** control of the fraction lost. This needs a different estimate on the symmetric part of the two-copy transfer. A gapped rare bit shows why the wait still involves the logarithm of a row density even when the heat is bounded by two.

## 1. The read

Keep RD236's finite, normalized four-dimensional isotropic pure SU(2) Wilson transfer $P$, probability Haar, both spatial half weights, integrated time links, Perron vector $\psi$, Perron value $\lambda$, stationary row probability $\pi$ and kernels $K_j$ against $\pi$. Take $\beta>0$, periodic spatial side $s\ge6$ even, inverse spacing $m\ge1$ integral, and $M\ge2$ with $K_m\le M$. No lower density bound enters. Let
$$
 a=\|P^m|_{\mathbf1^\perp}\|^2,\quad n\ge3,\quad b=nm,\quad
 d=\frac{2\log M+2}{n-1}.
$$
On each of two independent ordinary Wilson time circles read three rows $X_i,Y_i,Y'_i$ at successive arc lengths $b,2m,b$ around the circle, $i=1,2$. Put
$$
 A=K_b(X_1,Y_1)K_b(X_2,Y_2),\quad B=K_b(X_1,Y_2)K_b(X_2,Y_1),
 \quad S=A+B,\quad D=A-B,\quad f=D/S,\quad g=f(X,Y').
$$
All four endpoint factors and powers of $\lambda$ cancel in each quotient. Use the integrated $T^b$ arcs instead. No stationary draws, pinned circles or vacuum data are needed to evaluate it. Use the bounded nonnegative reads
$$
        U=(f^2+g^2)/2,\qquad V=(f-g)^2/2,\qquad 0\le V\le2U\le2 .
$$
For $a>0$, $EU>0$ and
$$
 \boxed{\quad \left|\frac{EV}{EU}-(1-a)\right|\le 88d .\quad}        \tag{1}
$$
If $a=0$, $D=0$ almost everywhere and the centered space is killed in one interval. Wilson has $a>0$ by [SP235 (3)](shuffle235.md) with $G=1$. This is a ratio of means. In particular $EV\ge\delta EU$ at **one** $n$ with $88d\le\delta/2$ implies
$$
       \|P^{w+m}F\|^2\le(1-\delta/2)\|P^w F\|^2                      \tag{2}
$$
for every centered $F$ and every integer $w\ge0$. Conversely if the true loss is at least $\delta$, the ratio is at least $\delta/2$ there. The numerical constant is only sufficient.

## 2. Retaining the actual pairing

Integrate against $\pi^6$ for the six rows and use the unnormalized positive measure
$$
    d\nu=S(X,Y)S(X,Y')\prod_{i=1}^2 K_{2m}(Y_i,Y'_i)\,d\pi^6 .
$$
Put $Z_j=\operatorname{Tr}P^{2j}$. The true two-circle density uses $A(X,Y)A(X,Y')$ in place of the two $S$ factors and divisor $Z_{b+m}^2$. Swapping the two $X$ rows preserves $U,V$ and interchanges the pairings on **both sides**. Thus for $J=U,V$,
$$
      EJ=\frac{\nu[(1+fg)J]}{4 Z_{b+m}^2}.                          \tag{3}
$$
In general $1+fg$ cannot be omitted.

Let $a_i$ be the eigenvalues of $P^{2m}$ in decreasing order, $a_0=1,a_1=a$. Write $z_{ij}=a_i a_j$, $H_n=\sum_{i<j}z_{ij}^n$, and $r=H_{n+1}/H_n$. With Hilbert–Schmidt norms against $\pi^2$ on each end, and $S_t$ formed at length $t$,
$$
 \|D\|^2=4H_n,\qquad \nu(fg)=4H_{n+1},\qquad
 \nu U=\int D^2\frac{S_{b+2m}}{S_b}\,d\pi^4.                       \tag{4}
$$
In fact $D$ is twice $P^b\otimes P^b$ on antisymmetric functions and zero on symmetric functions. For the cross term the middle operator is $P^{2m}\otimes P^{2m}$. For the last equality integrate the other end using the semigroup. Similarly
$$
 \|S_{b+2m}-S_b\|^2
 =4\sum_{i\le j}z_{ij}^n(1-z_{ij})^2
 \le20\sum_{i<j}z_{ij}^n(1-z_{ij})^2 .                              \tag{5}
$$
The vacuum diagonal vanishes and each other diagonal is bounded by four times the corresponding $(0,i)$ term. All integrals are finite at fixed size. The ratio in (4) is positive everywhere, so $\nu U>0$ when $a>0$.

Give strict pairs weights $z_{ij}^n/H_n$. Then
$$
 \Pr(a-z_{ij}>t)\le\min\{1,(M^2/a)e^{-(n-1)t/a}\},\qquad
             \|a-z_{ij}\|_{L^2}\le d .                              \tag{6}
$$
Indeed $H_n\ge a^n$ and $H_1\le Z_m^2\le M^2$ by the row bound. For $0\le t\le a$ factor out $(a-t)^{n-1}$ on the event. The tail is dominated by that of $a(\log(M^2/a)+E)/(n-1)$ for a unit exponential $E$. Use $\|E\|_2=\sqrt2$ and $-a\log a\le1/\mathrm e$. In particular $0\le a-r\le d$.

## 3. Two bounds for the symmetric error

Write $l=1-a$ and $x=\|f\|_\infty$. Pair the centered $K_m$ rows through $P^{b-2m}$ to get $\|K_b-1\|_\infty\le M a^{(n-2)/2}$. If this upper is $y<1/2$, both $A,B$ lie in $[(1-y)^2,(1+y)^2]$. Therefore
$$
 x\le\min(1,2M e^{-(n-2)l/2}),\qquad xl\le 2d .
$$
For the last bound maximize $t\min(1,2M e^{-t})$ at $t=\log(2M)>1$ and use $(n-1)/(n-2)\le2$. With (4)–(6) and Cauchy this gives
$$
 |\nu U-\|D\|^2|\le x\|D\|\|S_{b+2m}-S_b\|
                    \le \sqrt5 x(l+d)\|D\|^2\le 7d\|D\|^2.            \tag{7}
$$
A small $x$ is needed only when the leading mode already loses appreciable mass. For $d\le1/14$, put $L=\nu V/\nu U$. Then $L=1-\nu(fg)/\nu U$ and $|L-l|\le2(7d+d)=16d$.

Even if $x$ is near one, $\nu[(1+fg)U]\ge\nu U/2$. Indeed $(f+g)^2\le 2(f^2+g^2)(1+fg)$ by Cauchy when $fg\ge0$ and by $f^2+g^2\le2$ when $fg<0$. Integrate and use $\nu(fg)\ge0$. This proves positivity and
$$
 \left|\frac{EV}{EU}-L\right|\le
 \frac{x^2(\nu V+L\nu U)}{\nu U/2}\le 4x^2(l+16d)\le72d .
$$
Together these prove (1), using $V\le2U$ directly for $d>1/14$. This controls the effect of using the true two circles without paying for a separate normalization or an unbounded likelihood.

## 4. Cost

When $d\le1/14$, (3), (7) and $Z_{b+m}\le Z_b$ give
$$
 EU\ge H_n/(4 Z_b^2)\ge (Z_b-1)/(8 Z_b)\ge a^n/16 .
$$
Here $2H_n=Z_b^2-Z_{2b}$ and $Z_{2b}\le Z_b$. Both reads are bounded pointwise by $2x^2\le 8M^2 a^{n-2}$. Hence for $a>0$ their variances are at most $C M^2 a^{-2}(EU)^2$. As in RD236, $a\ge c_\beta^{2m}$ with $c_\beta=\beta^4 e^{-168\beta}/2048$. Thus $C M^2 c_\beta^{-4m}/(\eta^2\zeta)$ independent **pairs** suffice after rounding up for additive error $\eta$ on the ratio with failure probability at most $\zeta$, $0<\eta,\zeta<1/2$. Apply Chebyshev at tolerance $\eta EU/8$ to the two means. This bound is per chosen $n$ and does not grow with it. It presupposes exact circles and exact integrated arcs. Under log errors bounded by $\rho$ per arc the change in $f$ is at most $2\rho$ by its hyperbolic tangent form. Thus $O(\eta\sqrt{EU})$ log precision with a small constant suffices at the mean level by the $L^2$ triangle inequality. This precision can be exponentially demanding. The proof does not pay for evaluating those integrals.

With [RE216 (1)](rare216.md) on its inputs, $m\ge32\lceil\sqrt\beta\rceil$, $s\ge4m$, one can use $\log M=O_\epsilon(s^3(\beta^{-1/2+\epsilon}+\beta^{3/2}/m))$ at large $\beta$. The sufficient period for a fixed additive error is now $O(m(1+\log M))$, with no exponential return. The independent count can still be exponential in $\log M$, with logarithm per spatial site vanishing at $\beta\asymp\log m$ in the spatial limit followed by refinement. The crude unconditional $M=e^{36\beta s^3}$ in RD236 is also available.

## 5. A rare but gapped signal that fools shorter tests

Take a reversible bit with stationary probability $p$ for one and transition at stride $m$ given by $\sqrt a\,I+(1-\sqrt a)\mathbf1\pi$, $0<a<1$. Write $w=p(1-p)$, $r_0=a^{n/2}$, $R=r_0/w$, $j=(1-r_0)^2$, $k=(1-a r_0)^2$. Exactly
$$
 \frac{EV}{EU}=
 (1-a)\frac{R(1-r_0)(1+a r_0)+2j(1-a r_0^2)}
                 {aR^2+(k+aj)R+2jk}.                             \tag{8}
$$
Only mixed $X$ contributes. For $X=(0,1)$ the two mixed $Y$ orientations give $A=R+j,j$ respectively and $f=\pm R/(R+2j)$. Otherwise $f=0$. At length $b+2m$ the two values of $A$ are $aR+k,k$. The denominator for $E(fg)/EU$ after canceling the common factors is $(R+j)(aR+k)+jk$. In the numerator, both mixed orientations must be present. For the middle transition $Q=P^{2m}$ the two diagonal probabilities multiply to $a+w(1-a)^2$, the off-diagonal ones to $w(1-a)^2$. This gives numerator $a((R+j)^2+j^2)+w(1-a)^2R^2$. Subtracting yields (8).

For fixed $a\in(0,1)$ and $p/a^{n/2}\to0$ the measured fraction tends to **zero**, even though the true fraction is $1-a$ and the full heat at every tested period is at most two. For this family $\log\sup K_m=\log(1/p)+O_a(1)$ as $p\to0$. A wait $n=o(\log(1/p))$ cannot suffice uniformly for this read. At fixed $p$ the limit as $n\to\infty$ is $1-a$. On the prescribed accuracy scale in (1), a rate $2\pi/(s/m)$ or a hidden rate $(s/m)^{-2}$, with $a$ equal to the exponential of minus twice the rate, fails any proposed uniform positive loss as the physical length diverges. A static bit gives zero true loss and zero measured loss on its mixed trials. The strictly positive kernel assumptions exclude that last control.

**Decision.** For a fixed small $\delta>0$ take the first $n$ with $88d\le\delta/2$. Seek $EV\ge\delta EU$ on this pair of ordinary Wilson circles uniformly at large $m$ and the required spatial sides. The earlier lower of RD236 (7) does not reach it. Equation (8) precludes shortening this wait using bounded heat alone. Together with fixed-time Grams and a total unselected strongly continuous match, (2) would give a simple vacuum and physical edge at least $-\log(1-\delta/2)/2$. Neither the uniform estimate nor that nontrivial interacting construction is established.

[Exact finite checks](circles236.py) test the six-row integrals and the adverse control. Same-family proof and hostile reading only. Compared the bounded opposite-end swap of [L29 §1](lift29.md), SP235, RD236 and the source comparisons in [LS236 §6](synchronization236.md). The symmetric and antisymmetric products use the same two replicated paths and the same middle pair. The second available bound on the symmetric error in (7) is needed precisely when the first loses accuracy. The argument uses no arithmetic premise.
