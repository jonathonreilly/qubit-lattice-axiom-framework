# RE71. Necessary length for a positive Wilson endpoint rate

19 December 2026 UTC. Input edfc7a503. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [PS71](phase71.md) and [RT70](rate70.md). Independent checks open.

Use the ordinary isotropic four-dimensional pure Wilson SU(2) experiment of [UF71](upper71.md), even spatial side $s$, time period $2B=4d$, full pins $X,Y,Z$ at $0,d,2d$ and $N=3s^3$. The per-link score square is $j(0)=2E|p|^2/N$, and $\delta=I(A;Y\mid X,Z)/N$ includes the first temporal links. Put
$$
 \lambda=\sqrt\beta,\quad J=\log(2\lambda),\quad
 L=\beta^{17/36}/J^A,\quad r=\min(s,B,L)
$$
for a sufficiently large fixed $A$. Then at sufficiently large $\beta,s,B$,
$$
       \boxed{\ \min(j(0)/\beta,\delta)\ge c r^{-4}e^{-CB/r}.\ }    \tag{1}
$$
For each fixed $\epsilon>0$, sufficiently large $\beta$ depending on it and $s,B\ge C_\epsilon L$,
$$
       \boxed{\ \min(j(0)/\beta,\delta)
                   \ge c_\epsilon L^{-4}e^{-\epsilon B/L}.\ }       \tag{2}
$$
The same lower envelopes hold for $(G_l-G_{l+2})/N$ in the even period $l$ in place of $B$, with $G_l$ log heat for the full transfer divided by its actual Perron top. Consequently any eventual exponential upper on one of these quantities along jointly diverging sides and times at each fixed coupling must have lattice rate $\gamma_\beta$ satisfying
$$
                         L\gamma_\beta\longrightarrow0.             \tag{3}
$$
In particular $h_\beta/L\to\infty$ is necessary for $\liminf h_\beta\gamma_\beta>0$. Here $h_\beta$ is the number of lattice steps per physical unit. [GX71](gibbs71.md) gives the separate direct spectral obstruction at $h_\beta\le C L$ for the indicated fields.

## 1. Recover the first-order signal

Use $B_t=\Phi(M_t)$ and $O_t$ of RT70 §1 at dyadic scale $m$ in PS71 (1), with exactly the spatial mask, shift and paths there. Thus $\Phi(v)=\sin|v|/|v|$, $M_t$ is the tangential magnetic $12$ sum with smooth nonnegative nonzero bump $b$ at weights $m^{-1}b(x/m)$, and $O_0$ pairs the forward minus backward scaled scores with the masked spatial vector of RT70. This vector is fixed off its active links, of bounded length. For fixed positive multiples $a$ of four, (2) of PS71 gives exactly RT70 (3),
$$
   \sqrt m\, E O_0 B_{am}\ \simeq\
       -k_*(a)e^{-v}\int_{-1}^1 u e^{-u c(a)}\,du/2,\quad
                       E O_0^2\le C .                             \tag{4}
$$
Here $v,c,k_*$ are the integrals in RT70 §1. Accuracy is arbitrary by taking a sufficiently large fixed enlargement, then large enough periods and coupling in the specified range. In detail, for a magnetic combination $f$ the scaled argument $t f$ gives the characteristic equation on $0\le t\le1$ by adjunction in PS71 (2). Its solution at 1 is $e^{-\langle Pf,f\rangle/2}$ up to $O(K^{-2})+o_K(1)$. For the multiplied electric $q$ the same calculation gives $E U(q)e^{iU(f)}$ equal to $i\langle Pq,f\rangle$ times the magnetic characteristic value to that accuracy. The error already includes the full factor $m$ on the electric observable. A first-norm approximation of a magnetic reading alone could not be multiplied by that factor.

The lattice pairings are unchanged. The two electric layers cancel at zero time and give the difference of the shifted lattice Poisson kernels at $am$. The alternating half of the mask shifts one smooth Fourier transform to frequency $\pi$ and vanishes. Integrating independent unit color directions gives (4) by RT70 §1, with second moment bounded by its opposite translations of the untouched links. Thus the right hand signal is at least $c a^{-9}$ uniformly for $a\ge4$ by the shifted kernel calculation of RT70 §2.

Apply the positive transfer secant of RT70 §2 to $Q(t)=-E O_0 O_t$. Reflection gives $Q(2am)\ge c a^{-18}/m$ and the absolute second moment and odd signs give $Q(4m)\le C/m$. Thus for $2am\le t\le B$,
$$
             Q(t)\ge(c a^{-18}/m)e^{-c_a t/m},
           \qquad c_a=(C+18\log a)/(2a-4)\to0 .
$$
With $d\ge(2a+4)m$ project each cell's current on the forward segment from $Y$ through $Z$. Pairing with the average of $m$ odd translates starting at $d+1$ yields squared projection at least $c a^{-36}m^{-1} e^{-2c_a B/m}$ by Cauchy and the signed cross terms. Adding $X$ to the segment gives the masked pairing with $p/\lambda$. The $c s^3/m^3$ disjoint cells give the force bound. The information bound uses the very same projections as velocities multiplying the masked fields in the Haar substitution of RT70 §2. They depend on the remote segment, and the fields avoid every translated link. The linear gain is the sum of squared projections and the quadratic loss is bounded by a constant times that sum. A fixed small translation parameter therefore works at every signal level.

For (1) take $a=4$ and $m$ a sufficiently small fixed multiple of $r$ rounded down dyadically. If $m<\lambda^{79/100}$ then $r=\min(s,B)$ and RT70 (1) applies with this same minimum for large coupling since its length exceeds every fixed multiple of $\lambda^{79/100}$. For (2) choose $a$ so that $4c_a\le\epsilon$ before the margins, then take dyadic $m\in[L/2,L]$. Increase the single log power in $L$ if needed to cover fixed enlargement factors. For log heat apply [PA66 (3)](pair66.md) at $d=l$, $k=l/2$ and use convexity $G_l-G_{4l}\le(3l/2)(G_l-G_{l+2})$. The tested circle has $B=2l$, so use half the prescribed exponential constant and absorb fixed factors in (1). To obtain (3), take the growing-size limit at fixed large coupling first, then let $\epsilon$ decrease. The coupling and size thresholds need not be uniform in $\epsilon$.

## 2. Integrated blocks

Write $M=\beta^{3/8}$ and allow powers of $J$ in $\lesssim$. For the two pairs of shifted pins in [MV70 (3)](shift70.md) take $s\ge d$, $n=\lfloor d/2\rfloor$, $m_*=\min(d,M)$. With its $H_I,H_F$ we obtain
$$
              H_I\lesssim m_*^{-3}/d,\qquad
              H_F\lesssim m_*^{-7/2}d^{-1/2}.                      \tag{5}
$$
The first follows from MV70 (4) with [OS40 (2)](oneside40.md), retaining its log powers. For the second, MV70 §2 gives $H_F\le2D_F(d-n,2d)$. Apply [VI71 (1)](price71.md) with the nearer pin at $d-n$ and the opposite pin still at $2d$. All forward variations fit before that nearer pin on choosing a smaller fixed patch. The reference still has two identically distributed steps at the opposite pin. The duplicate posterior in VI71 §4 uses the new nearer pin, so the entropy is $N D_I(d-n,2d)\le N H_I$. No time midpoint of the forward arc was used. This gives (5).

For $d\le K_0 L$, fixed $K_0$, use (1) to divide the absolute variation bound MV70 (3) by $D_*=D(d,2d)\ge c_{K_0}d^{-4}$. For $1\le b_0\le n/2$ this gives
$$
 \frac{\sum_{t=0}^{n-b_0}(|U_{t+b_0}-U_t|+|V_{t+b_0}-V_t|)}
      {(n-b_0+1)D_*}
 \lesssim \frac{b_0}{d}
   \begin{cases}
        (d/m_*)^{7/2}& F,\\
        (d/m_*)^3 & I .
   \end{cases}                                                     \tag{6}
$$
At $d\asymp L$ these are $\lesssim b_0\beta^{-19/144}$ and $\lesssim b_0\beta^{-13/72}$ respectively. At the previous length of RT70 they are $\lesssim b_0\beta^{-5/16}$ and $\lesssim b_0\beta^{-13/40}$. Keep UF71 (8) for its absolute constant on the shorter range. As in MV70, when the bound tends to zero at least one of the two pairs has nearly unchanged integrated cost at all but a vanishing fraction of positions. For the first pair alone a uniform strict contraction $U_t\le q U_{t+b_0}$ with fixed $q<1$ along the entire shifted chain on jointly diverging sizes is impossible for $b_0=O(L)$ by iteration and (2). Neither conclusion controls relative variation of an arbitrarily small late signal at a prescribed position.

The same inequalities permit $d^{-4}$ out to arbitrarily late times on $s\ge d$ and also allow a sufficiently small positive rate beyond $L$. In particular these results exclude a range of candidate scales and do not give a positive mass gap.
