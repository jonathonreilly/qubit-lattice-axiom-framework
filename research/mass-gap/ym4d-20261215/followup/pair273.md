# PA273. The four-period pressure error for a uniform orientation tilt

29 December 2026 UTC. Same-family working derivation. Use [FP272](fold272.md) and the rectangle arguments through [SH170i](heat170i.md) with the dependencies specified below. A finite [symmetry check](pair273.py) tests coefficient orbits and boundary fractions only. The arguments remain subject to independent verification.

## 1. Two active pairs

Use probability Haar and one Wilson SU(2) weight $\exp[-b_{ij}(1-\operatorname{Tr} U_p/2)]$ per positive plaquette in axes $i,j$. Partition the four axes into two pairs. Give squares internal to each pair coefficients $a$ and $c$ respectively, and all four mixed orientations a common coefficient $d$. These three numbers are constant in space and time, positive and at most $2\beta$, $\beta\ge2$. Write $\pi_L$ for raw log partition per site on the ordinary rectangular torus of periods $L$, $\pi_\infty$ for its thermodynamic limit with the same coefficients. For even periods $L_i\ge8$, $r=\min_i L_i$, $b=\log(1+\beta)$ and $p_*=0.2151298712$,
$$
    0\le \pi_L(a,c,d)-\pi_\infty(a,c,d)
                 \le C b r^{-1-p_*}.                              \tag{1}
$$
In particular $a=\beta(1-z)$, $c=d=\beta$ with $|z|\le1/2$ works for any **single** uniformly tilted orientation. No equality between $a,c$ is required.

Choose either pair active. Keep the other two periods fixed, with product $B$, and send the active ones to infinity to define the bulk per site $f$. For now call the active, spectator and mixed couplings $a,c,d$ in that order. Here are the details of the extension in the use of SH170i. Only its ordinary $K=1$ upper is needed.

* All reflections, turns and list reversals used in the active plane act by signed permutations of **active** axes on the fine lattice, with possible translations. They leave a face of coefficient $a$ within that orientation and fix the spectator orientation. When a mixed face changes active direction, its coefficient stays $d$. Reversal takes the real trace to itself. In particular the proof needs no symmetry exchanging an active axis with a spectator. The other pair becomes active in a separate application, exchanging the roles of $a,c$ throughout. Tilting a single mixed orientation while retaining this choice of active pair would in general break the proof.
* In [DC167i §1](corner167i.md) and [PS167i §1](projection167i.md), in the ordinary axial transfer include both tangential half weights and integrate the normal links. The temporal convolutions have coefficients $a$ for the active tangential direction and $d$ for each spectator. The exponential series gives positivity at each coefficient and the commuting gauge average still gives the physical transfer. On a diagonal cut the two path factors are $\exp(\sqrt a\,X\cdot\xi-a)$ and $\exp(\sqrt a\,Y\cdot\xi-a)$ against the same standard four-dimensional normal. They restore the full $a$ weight. The half-layer reflection is an active signed permutation and translation fixing the common data as in PS. The mixed faces of that layer carry $d$ and exchange with their mirrors, while spectator faces split with their coefficient $c$. Passing from axial to diagonal frame changes the bulk per cell from $f$ to $2f$ by the tiling argument, with all three coefficients unchanged. It is a change of cuts on the fine integral, with no rotation of the plaquette interaction through 45 degrees.
* For the bulk lower bound use all links in chord balls of radius $\beta^{-1/2}$ at identity. Each weight has bounded log cost by the triangle inequality, and each Haar log cost is $O(b)$. Thus $|f|\le C b$. Pin release in DC §1 and [UP132i §1](uniform132i.md) costs $O(Bb)$ per spectator array after contracting the paired features. Indeed each prescribed link occurs in boundedly many terms of Lipschitz constant $O(\beta)$, so integrate in a chord ball of radius $1/\beta$. In [US169i §1](unequal169i.md) any remaining unpaired path marks at the two open ends involve only active links. The prescribed spectator slots are released with the absolute test kernels held fixed. No release on a signed integral is needed.
* Consequently the kernel pairings, including reflection inside each open square, are unchanged in [PS167i (3)–(4)](projection167i.md), [AT168i (1)](angular168i.md), [ES168i (2)](split168i.md), US169i §§1–2 and [SM170i (1)](side170i.md). The matched lists restore the corresponding face factors one at a time. The necessary costs are the bulk lower and pin-release upper just given. The singular-value split, rank and Schatten estimates have no coefficient dependence. In particular [MT169i §3](moment169i.md) uses the narrow periodic and open estimates in US and the fourth moment in ES, without the third-moment turn of MT §2. In the axial frame, with $A(n)=B^{-1}\log\|T_n\|-nf$ for active circumference $n$, and $P,Q$ the log costs of DC (1), the needed inequalities are
$$
 \begin{aligned}
  P(x,y)&\le(x-y)A(2y)+2\sum_{k=4}^y A(2k)+Cb\quad(x\ge y\ge4),\\
  2Q(2w)&\le2Q(w)+P(2w,w)+Cb,\\
  12w A(w+v)&\le2Q(w)+P(w,v)+5w A(2v)+Cb\quad(w\ge v\ge4).
 \end{aligned}                                                      \tag{2}
$$
The initial bounds $0\le A(n)\le Cb$, $n\ge4$, and decreasing convex behavior follow by exchanging active axes and taking the limit of log traces of positive normalized powers as in PS §1 and SH §2. Here $Q(m)\le C b(1+m)$ follows by DC §3 midpoint splitting with the first bound of (2), or SM (1) at unequal halves and the same bound. At bounded sizes use paired weights at most one and the bulk estimate. Thus the rounding, scalar averaging and upper-bound arguments of SH §§2–4 apply with the same constants up to an absolute factor to give $A(n)\le C b n^{-p_*}$. This imports no short-period estimate uniform in the bare coupling.

For active periods $2x,2y$, $x\ge y\ge4$, the raw log partition minus bulk times volume is at most $2B P(x,y)$. In fact fix the four corner arrays on the $2$ by $2$ grid of rectangles. Pair the two checkerboard colors by Cauchy. Within each color the two rectangles have disjoint lists at fixed corners, so their second norms multiply. Integrate the pins and use the supremum as in UP132i §3. From (2), $P(x,y)\le C b x y^{-p_*}$. The lower bound on the pressure difference follows by sending each active length to infinity in turn using positivity of trace powers. We have proved
$$
     0\le\pi_{2x,2y,L_3,L_4}-f(L_3,L_4)\le C b y^{-1-p_*}
$$
uniformly in both spectator lengths. Apply the same result to the complementary pair with arbitrarily large first periods still finite, then pass in that bound to infinite first periods. The iterated bulk is $\pi_\infty$ by the bounded-interaction tiling argument at fixed couplings. Adding the two bounds gives (1). No diagonal reflection of the ordinary rectangle with a shifted seam has been assumed.

## 2. Sparse tilts

On the isotropic torus write $H_p=\beta(1-\operatorname{Tr} U_p/2)$, and write $p(\beta)$ for the isotropic thermodynamic pressure. For a set $F$ in a single orientation, $|z_p|\le1/2$,
$$
 \log E\exp\sum_{p\in F}z_p H_p
 \le\sum_{p\in F}\left[
     \frac{p(\beta(1-z_p))-p(\beta)}6+C b r^{-1-p_*}\right].        \tag{3}
$$
First use the finite axial replications of FP272 §2 on the actual torus. Only the resulting uniform one-orientation numerators need (1). The denominator is at least its bulk per site. Apply the thermodynamic comparison FP272 (1) to the limiting numerators. Zero tilts may be removed before charging any error. In FP272 (6) this changes the surface term $\beta/r$ to $b r^{-1-p_*}$. It does not bound the tangent error of $p$ at a prescribed coupling or give a critical radial strip bound by itself.
