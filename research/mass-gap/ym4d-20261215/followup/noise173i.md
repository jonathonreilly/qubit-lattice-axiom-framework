# NL173i. Loss on every initial noise interval

22 December 2026 UTC. OpenAI Codex. Working proof on [PE173i](edge173i.md) and [FH173i](four173i.md), pending independent verification. The new lower applies to **arbitrarily short** observation times, including times depending on the volume. In particular it does not use a terminal heat tail or subtract an extensive error from a small affinity. Compare the long-interval argument of [EI152i §4](pins152i.md).

## 1. Two experiments and one more observation

Use the ordinary periodic pure isotropic Wilson SU(2) law, probability Haar, exponent $\beta$ per half trace. Take large $\beta$, dyadic $\sqrt\beta\le J\le\beta^p$ with $p=1/2+1/3000$, even spatial side $s\ge64J$, $N=3s^3$, even $B=2d$ and actual period $2B=4d\ge64J$. Write $K$ for the symmetric projected transfer to power $d$ with both spatial half weights. Use
$$
 x=X_0,\qquad y=X_d,\qquad z=X_{2d},\qquad w=X_{3d}.
$$
Write $U$ for this four-row law, proportional to $K(x,y)K(y,z)K(z,w)K(w,x)$, and $P$ for the independent two-circle law proportional to $K(x,y)^2K(z,w)^2$. Write $D_B=D_{\rm KL}(U\Vert P)=2G_B-G_{2B}$ as in [CI62 (1)](circle62.md), $G$ the log heat in Perron units. Noise time is measured with generator $\Delta$ on the round unit three-sphere independently on each observed link. Use $U_T^x,P_T^x$ for the laws with noise on **just row $x$**, retaining the other three rows exactly.

Let $j_{\rm CI}(t)$ denote the actual posterior squared force difference per link of CI with noise on all four rows. Let $d_{\rm FR}(t)$ denote the half square of [FR62 (1)](force62.md) with two opposite rows heated, using the normalized **geometric** tilt there. For every real $T>0$,
$$
 \boxed{\begin{aligned}
 \min\left\{4\int_0^T j_{\rm CI}(t)\,dt,\ \int_0^T d_{\rm FR}(t)\,dt\right\}
 &\ge \frac{D_B-D_{\rm KL}(U_T^x\Vert P_T^x)}{N} \\
 &\ge c J^{-3}\min(1,\beta T/J)\, e^{-CB/J}.
 \end{aligned}}                                                       \tag{1}
$$
In the older dyadic range $J\le\sqrt\beta$ with $J$ large the same statement follows by the proof below with [FM171i (5)](moment171i.md) and [NP171i (2)–(3)](near171i.md) in place of FH and PE. In either case, for $T\le J/\beta$ the lower on the averaged force has the **same powers** as the clean endpoint in PE.

For the first inequality, further heating the other three rows gives the CI loss by data processing and CI (1). For FR heat the two opposite rows $x,z$. Swap $y,w$ to get $P'$ from $P$. This leaves $U$ invariant. At this display the two divergences from $U_T^{xz}$ to $P_T^{xz}$ and $(P')_T^{xz}$ agree, and equal
$$
          -\log A(T)+D_{\rm KL}(U_T^{xz}\Vert W_T),
$$
where $A$ is their reference affinity and $W_T$ the normalized geometric mean of the two reference densities. This follows by averaging the log ratios as in [CP75 §1](period75.md). FR gives $\log A(T)-\log A(0)=N\int_0^T d_{\rm FR}$, with $\log A(0)=-D_B$. Use data processing from the single heated row again. This comparison does not identify the two displays.

## 2. Price the extra observation directly

Retain all four clean rows as latent variables as well as the display. Lift **both** laws by drawing the ordinary bridges of the reference $P$ with those clean pins, in particular two independent $d$-bridges between $x,y$. Denote the lifted laws by $\widehat U,\widehat P$. The conditional divergence given the display, averaged under $\widehat U$, equals
$$
                        D_B-D_{\rm KL}(U_T^x\Vert P_T^x) .           \tag{2}
$$
This is the chain rule since all completions agree at fixed clean pins. The log density ratio of the lifts, up to a constant, is
$$
             \log K(y,z)+\log K(w,x)-\log K(x,y)-\log K(z,w).
$$
In particular the gradient with respect to $x$ is $m(x,w)-m(x,y)$ for $m=\nabla_x\log K$.

In one spatial box take $H=V+\operatorname{div}V/2$ of PE §2, the operator before the likelihood tilt. Set
$$
     Y=\frac{(H_y K)(y,z)}{K(y,z)},\qquad
     P_{xy}=\frac{(H_x K)(x,y)}{K(x,y)},\quad P_{xw}=\frac{(H_x K)(x,w)}{K(x,w)} .
$$
All depend on clean pins. Then
$$
       E_U[(P_{xy}-P_{xw})Y]=-2 L(d),\qquad
       c e^{-CB/J}\le L(d)\le C,\qquad \|Y\|_4\le C .                \tag{3}
$$
Indeed for $P_{xy}$ move the derivative at $y$ from the $3d$ arc to the $d$ arc by skewness after composing kernels. For $P_{xw}$ both derivatives act on the same $3d$ arc. This gives $-L(d)$ and $L(3d)=L(d)$ respectively, with the definition and bounds in PE (4)–(5) and log convexity. Here the whole next quarter is used for the mark. It remains fixed in a substitution at $x$. The fourth norm follows by projecting a height-$J$ FH score on the two pins of that quarter and using the bounded coefficients. The individual starting derivatives on either incident quarter have bounded second norm by PE §3.

Choose a single color direction $\alpha$ so that
$$
  \left|E_U Y b_\alpha(x) D_{\alpha,x}
                   \log\frac{K(x,y)}{K(x,w)}\right|\ge 2L(d)/3
$$
by (3) and cancellation of the half divergences. As in [DM173i §4](mixture173i.md), move the two reference bridges $x$ to $y$ with the same $J$-taper and move $x$ once. Use the parameter $b_\alpha(x)$ times $\tau Y$ clipped before multiplication to a small fixed interval about zero. Do this in each of $M\ge c N/J^3$ disjoint translates, using the same $\alpha,\tau$. All other clean rows and **all displayed data** stay fixed. This is a substitution on each reference fiber. The log change splits into the original Wilson terms, the Haar Jacobian and the observation likelihood change.

The first two together have $\widehat U$ mean per box at least
$$
                          (2/3)|\tau| L(d)-C\tau^2                    \tag{4}
$$
with the favorable sign. Indeed average first over the display given the latent variables. The parameter is independent of the noise. Integration by parts with the indicated ratio gives the displayed linear coefficient, including the starting Jacobian derivative. The clipping error is bounded by $C\tau^2\|Y\|_4^2$ times the second norm of the score difference in that direction. Each bridge separately in the lifted law has the ordinary $2B$-circle marginal. Thus FH (1) and Cauchy give the quadratic cost as in DM (4), including both interior Jacobians. The older frozen construction has the same bounds for this use by FM.

For the last term, if the new row is $x'$, the conditional mean over the display given the latent variables equals minus the divergence of heat from $x$ against heat from $x'$. This costs at most
$$
 \frac1{4T} E_{\widehat U}\operatorname{dist}(x,x')^2
                   \le C M \tau^2 \frac{J}{\beta T}                 \tag{5}
$$
after averaging, since each starting field has squared speed $\le C J/\beta$ and $E_U Y^2\le C$.

For completeness write $\mathcal H_v$ for heat on the product of spheres and $g>0$ smooth. For a constant-speed geodesic $\gamma$ from $x'$ to $x$ in time $T$, differentiate
$\mathcal H_v\log(\mathcal H_{T-v}g)(\gamma(v))$.
With $h=\log(\mathcal H_{T-v}g)$ the derivative is
$$
             -\mathcal H_v|\nabla h|^2+\dot\gamma\cdot\nabla\mathcal H_v h
                 \le |\dot\gamma|^2/4.
$$
The squared gradient contracts by Jensen since the heat is an average of isometries by group multiplication. Integrate and take $g$ equal to the ratio of the two positive heat densities to get (5). This argument uses the original heat channel even at very small $T$.

Apply entropy duality on the display fibers. Equations (2), (4), (5) bound (2) below by
$$
          M\left\{\tfrac23|\tau| L(d)-C\tau^2(1+J/(\beta T))\right\}.
$$
Taking $|\tau|=c' L(d)/(1+J/(\beta T))$ proves (1). In particular the cost of retaining the noisy observation occurs once, at the common initial row.

## 3. Exclusions and location of the loss

Take $J$ the dyadic floor of $\beta^p$ at sufficiently large $\beta$. For $B\ge32J$ the mean over a fixed interval $[0,T]$ with $T\ge J/\beta$, or $[0,aB]$ with fixed $a>0$ and $aB\ge J/\beta$, has lower $c J^{-3}e^{-CB/J}$ divided by the respective interval length for each experiment. Consequently every proposed positive exponent per period in FR (7) or CI (3) is at most $C\beta^{-p}$, also after taking space first. For (1) no long-noise estimate is necessary. By PE (7) the subcubic test [CR62 (2)](critic62.md), $G_B\le s^{\delta_\beta+o(1)}$ at $B\sim C_\beta\log s$ for each fixed coupling, likewise requires
$$
                  (3-\delta_\beta)/C_\beta\le C\beta^{-p}.
$$
Indeed the full heat dominates the neutral trace, with the same Perron top. These estimates impose the same necessary scale as PE (2) on distinct open tests.

There is also a lower away from the very first noise layer. Write $h=J^{-3}e^{-CB/J}$ with $C$ from (1), enlarged if necessary. For $T_*=J/\beta$, both integrals of (1) restricted to
$$
                      [c_1 h/\beta,\ T_*]
$$
are at least $c_2 h$. In fact the geometric integral up to $\sigma$ costs at most $36\beta\sigma$ by FR (2). For the ordinary law, CP75 (1) bounds the early loss by $C[(\beta\sigma)^2+\beta\sigma(\sqrt\xi+\xi)]$, $\xi=(G_B+G_{3B}-2G_{2B})/N$. Here $\xi\le G_B/N\le C\log(1+\beta)\min(B,s)^{-p_0}$ by [SH170i §4](heat170i.md) with $p_0>0.215$, bounded uniformly in the stated range. Choose $c_1$ small. These interval statements say nothing pointwise at a prescribed positive noise time. The unresolved physical upper must still tolerate positive loss in this range, and much slower decay is possible under these bounds.
