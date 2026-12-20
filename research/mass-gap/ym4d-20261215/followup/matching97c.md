# MC97c. A column of separated Wilson pairings at logarithmic heat

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max, delegated matching probe at 18996ad551f28bc908628a6925c0d64f74cc857c. Same-provider working derivation only. Ordinary isotropic four-dimensional Wilson SU(2), Haar probability, plaquette exponent $\beta$ times the half trace, $\beta>0$. Use [GA30](activation30.md)'s stationary time law, true normalized transfer $R$ on an even spatial torus of side $n$, and positive reflected vector map $V$. All insertions are real gauge-invariant local cylinders bounded at each cutoff with no uniform bound. Write $\theta$ for time reflection, $U$ for a spatial unit translation on axis 1.

## One test geometry

Place a future word $F$ with a positive time margin inside a spatial slab $[0,w]$ in axis 1, with $w$ an integer. Require $F$ and $U^hF$ to fit there with positive end padding, $1\le h\le w$. Write $G=(U^hF-F)/2$, $c_j=\langle V(G),R^j V(G)\rangle$. Choose dyadic $r\ge1$, $p=4r$, $b=\lfloor n/p\rfloor\ge 128w$. For $D=F,U^hF$ or their reflections about the middle of this slab put $D_*=J D$, where $J$ is that spatial reflection. Write $D_j=D$ at even $j$ and $D_*$ at odd $j$. Measure
$$
 A_p=\max\left(1,\max_D
 \left[E\prod_{j=0}^{p-1} U^{jw}\big((\theta D_j) D_j\big)\right]^{1/p}\right).
$$
Each expectation is a squared reflected norm, with a single alternating column of $p$ future insertions. Copies have a spatial gap and each time mirror has a time gap. For every integer $u\ge1$,
$$
   \operatorname{Tr} R^{2u}\ \ge   \left[\frac{n}{C r w A_p^2}\right]^r c_u^{2r}.                  \tag{1}
$$
Here and below $C$ is absolute. This uses no coincidence moments, clipping, higher-order rate at smaller $p$, or sign of $F$. Four orientations or offsets of the one column suffice.

## Proof

Use $r$ consecutive cells of length $4b$, starting at 0. In each choose an independent reference point $x$ uniformly on the grid of spacing $16w$ centered at the cell midpoint and extending at most $b/4$ to either side. There are $M=2\lfloor b/(64w)\rfloor+1\ge c n/(rw)$ points. Center the whole slab there, rounding by choosing the slab lower endpoint at $x-\lfloor w/2\rfloor$ in the first cell. Take reflected placements in successive doublings, including any parity shift. Write $G_{i,x}$ for these images of $G$. For a tuple $X$ take $v_X=V(\prod_i G_{i,X_i})$ and $B=E_X |v_X\rangle\langle v_X|$. Then
$$
             \operatorname{Tr}(B R^u)\ge c_u^r.
$$
Indeed start with the average of $(\theta G_{1,x})\tau_u G_{1,x}$, $\tau_u$ the time shift. Multiply by its axis-1 reflection across the far cell boundary, then reflect the doubled product across its far boundary, and continue. Each time the expectation is at least the previous square by spatial reflection positivity against 1. The total length $4br\le n$ fits, so each pre-doubling group fits in a reflection half. For $r=1$ this is equality of the average with $c_u$. Each multiplication of sums gives independent positions. This is the doubling in [MP30 §3](packing30.md) and [TD30 §5](tensor30.md), applied **at $u$ itself**.

We claim for independent $X,Y$, with $d_i=|X_i-Y_i|$,
$$
 |\langle v_Y,v_X\rangle|\le A_p^r
       \prod_{d_i>0} Cw/d_i.                                      \tag{2}
$$
Work first on a sufficiently long even time circle. Read axis 1 as time with positive transfer $T$ and partition $Z=\operatorname{Tr}T^n$. If $d_i=0$ put both future and time-reflected marks in one width-$w$ slab. Expand both differences there. If $d_i>0$ keep two slabs and expand only the past difference. For the future difference move its entire slab with $F$ by complex displacement $z_i$, by adding and subtracting $z_i$ on neighboring empty lengths. Its two required real locations are 0 and $h$ or $-h$. Use $|z_i|\le d_i/4$. At every nonzero distance the inner gap has real part at least $3d_i/4-w>0$. Attach the entire extra length $n/p-w$ to the **outside** of each of these two slabs, and to either side of a single paired slab. Even after both nearby displacements and both pads the gaps between cells are strictly positive, since their centers are $4b$ apart, each initial position is within $b/4$, each displacement costs at most $b/8$, and $n/p<b+1$. The wrap only helps.

For a slab insertion kernel $K$, [TD30.1–2](tensor30.md) bounds its padded Schatten $p$ norm divided by $Z^{1/p}$ by the $p$th root of a normalized alternating word of $K,K^*$ followed by $T^{n-pw}$. Indeed the first endpoint gives $K^*K$ or $KK^*$, which is self-adjoint so that every subsequent doubling repeats it. For a paired slab this terminal expectation is bounded by $A_p^p$ by **time** reflection Cauchy. Separate all its future marks from all its past marks. Each resulting squared norm is exactly one of the specified columns, even if the two marks inside the slab use different offsets. For a single slab the same Cauchy against 1 gives $A_p^{p/2}$. Here use $A_p$ on the finite time circle. These bounds apply after expanding differences, whose absolute coefficient sums are one.

Schatten Hölder with the remaining gaps (exponent $n$ divided by real gap length) now bounds the normalized trace on the whole polydisc by $A_p^r$. The real lengths telescope and cancel $Z$. Empty gaps of positive real part are holomorphic by spectral calculus. Mixed Cauchy on disks of radii $d_i/8$ along the segments to $\pm h$, and integration of the first derivative in each such variable, give (2). Pass the finitely many actual integer expectations to infinite time at fixed cutoff. Squaring (2), averaging the independent pairs and using $\sum_{j\ge1} j^{-2}<\infty$ gives $\operatorname{Tr} B^2\le (C A_p^2/M)^r$. Hilbert–Schmidt Cauchy proves (1).

## Consequence on a matched space

Write $a=1/m\downarrow0$, $L=n/m\to\infty$, $w=O(m)$, $h/m\to H_1>0$, $2u/m\sim C_*\log L$, $C_*>0$. Assume
$$
    \log\operatorname{Tr}R^{2u}\le L^{\delta+o(1)},\quad 0\le\delta<1.
$$
Choose dyadic $r=L^{\delta+o(1)}$ with $\log\operatorname{Tr}R^{2u}=o(r\log L)$, possible by a slowly growing factor. On each generator require $A_{4r}\le L^{\alpha+o(1)}$, $0\le2\alpha<1-\delta$, with common exponents. By (1),
$$
    c_u\le L^{-(1-\delta-2\alpha)/2+o(1)}.
$$
Thus below every $E<(1-\delta-2\alpha)/C_*$ the squared projected norm of $V(G)$ vanishes, by multiplying by $e^{u E/m}$. Suppose the fixed positive physical time returns of these single differences converge to those of the corresponding differences on the selected, ergodic volume-first phases of [FA97b §§1–2](faces97b.md), with bounded three-axis face costs on the centered undifferenced reading including axis 1, face stride divided by $m$ tending to a fixed positive length, and spare time buffer there. No matching at growing time is needed. For $T>T_0>0$, bound the part above $E$ at $T$ by $e^{-(T-T_0-o(1))E}$ times the return at $T_0$. Pass to the limit, then let $T$ grow. The difference has no spectrum strictly below $E$. The centered undifferenced vector has no atom on any $P_1=2\pi k/H_1$ by the integrable tangential density in FA97b §5 (one may take $h$ equal to its face stride). Thus the difference loses no centered spectral support. On a total such system the vacuum is simple and the centered edge is at least $(1-\delta-2\alpha)/C_*$. For polynomial heat $\operatorname{Tr}R^{2u}\le L^{\kappa+o(1)}$ a **single fixed** dyadic $r$ gives $(1-2\alpha-\kappa/r)/C_*$ when positive.

For example, if each column expectation is at most $K^{2p}((2p)!)^\nu$ with $K$ independent of cutoff and order and $\nu\ge0$, then $A_p\le K^2(2p)^{2\nu}$ after increasing $K$ to at least one. Thus even factorial growth permits an edge of $(1-(1+4\nu)\delta)/C_*$ when positive. This example requires the bound at the selected growing order.

This trades the three-axis exponent for one column geometry and only one translated difference. The estimate is conditional. Neither the log heat upper, the column bound at increasing order, nor nontrivial total matching on the proposed Wilson running follows. The fixed-order case uses only a finite, bounded-diameter list. Test (3) below on the two offsets and their mirrors first, then at the growing order priced by the actual heat. Keep the positive margins when using separated tests and check the exterior pad placement before applying the displacement estimate.

## Controls and scope

A nonzero centered reflected return at one fixed delay in the phase limit suffices for nontriviality of the indicated space. For a sufficient finite-volume test use a positive lower limit of $c_j$ at one fixed physical delay and the stated single-difference matching. A hidden level on a coordinate plane would escape (1) by itself. The face hypotheses remove this escape only on the specified completion. If a matched centered family has spectral mass below $E$, then at some $E'<E$ its difference has positive mass below $E'$. Fixed-time Laplace convergence forces a positive finite-box mass below $E$ eventually, by taking the ratio at a sufficiently long fixed delay to a fixed earlier one. Thus (1) forces
$$
 \liminf \frac{\log A_{4r}}{\log L}\ \ge\ (1-\delta-C_* E)/2
$$
under the subpower-adjusted choice of $r$ above. This gives a lower bound against which to test a proposed growing-order estimate even when the overlap is small.

There is a direct sufficient estimate involving only connected correlations along the column. Label its $2p$ individual readings, and let $\kappa(S)$ be their joint cumulant on a nonempty subset. If for every label $i$,
$$
        \sum_{S\ni i} |\kappa(S)| D^{-|S|}\le 1, \qquad D\ge1,   \tag{3}
$$
then $A_p\le D^2$ when this holds for every tested column. Indeed group the moment expansion over partitions by the block containing the first remaining label. Induction on the remaining set gives the bound $D^{|I|}$ on the absolute moment for every subset $I$. Only distinct insertions enter. A sufficient growth test is $\sum_{S\ni i, |S|=j}|\kappa(S)|\le K^j$ for all $j$, with $D=2\max(1,K)$. No positivity of connected correlations is used.

**Actual Wilson control.** At a future row take a spatial plaquette half trace $F^0$, choosing $h$ so its shift uses distinct plaquettes. Set $Y$ equal to the residual after conditioning $F^0$ off one of its edges, divided by its positive standard deviation, as in [SM97a §5](smear97a.md). Keep its full one-plaquette collar inside every slab and time margin. For $F=F^0+N Y$ with arbitrary real $N$, $A_p=1$ and every $c_u$ is unchanged. Indeed in each expanded separated product any term containing $Y$ vanishes by conditioning on all other links at that edge. Thus the raw norm can diverge arbitrarily. The remaining $c_u$ is strictly positive at every finite cutoff. The row difference is nonzero by full support. The finite physical transfer is injective since, between strictly positive spatial half weights, the temporal-gauge kernel $\prod_e e^{\beta x_e\cdot y_e}$ is strictly positive definite on row functions. Expand the exponentials to obtain squares of all polynomial moments with positive coefficients and use polynomial density on the product of unit spheres. Temporal gauge averaging restricts this assertion to invariants. Hence a finite positive power cannot annihilate the differenced row vector. This is no uniform lower as the cutoff is removed.

For a check of the column hypothesis consider a free real scalar on the continuum spatial torus of side $L$ with infinite time, mass $M_0>0$ fixed or $M_0=1/L$. Smear one field against a smooth nonnegative bump of unit integral and shrinking radius, keeping fixed positive physical gaps in the column. The raw variance diverges for a scaled fixed bump, by the short-distance Green singularity. Nevertheless $A_p$ is bounded uniformly for $p=o(L)$ and fixed physical slab width. Indeed the covariance on the cover at displacement $x$ is
$$
 \int_0^\infty (4\pi s)^{-2} e^{-M_0^2 s-|x|^2/(4s)}\,ds
 \le C |x|^{-2} e^{-M_0|x|/\sqrt2}.
$$
This follows by retaining $|x|^2/(8s)$ and using the arithmetic-geometric mean bound on the remainder. Summing nonzero spatial images costs $O(L^{-2})$ per pair, since $M_0L\ge1$ eventually and the column has diameter $o(L)$. Hence in the list of $2p$ readings each row of absolute off-diagonal covariances sums to at most $C$, by the fixed time gap and $\sum j^{-2}<\infty$. Pairing the first unused label in Wick's formula bounds the moment by $C^p$ inductively. For the Wick square $F=\phi_\epsilon^2-E\phi_\epsilon^2$ of this same regularized scalar, self-pairings at each insertion cancel by expansion. In the remaining pairing sum each label has two legs and each leg has row sum at most $2C$ over possible partners. Thus the $2p$-point bound is $(2C)^{2p}$ even for this quadratic observable with divergent raw variance. The Gaussian here is a comparison, with finite orders also obtainable by removing a cutoff on each field at fixed volume.

At duration $\tau=C_*\log L$ its log heat is $\sum_{k\in\mathbb Z^3}-\log(1-e^{-\tau\sqrt{M_0^2+|2\pi k/L|^2}})$. For fixed $C_*M_0>3$ it tends to zero. Use $\sqrt{M_0^2+|q|^2}\ge(1-\epsilon)M_0+\epsilon|q|$ with sufficiently small fixed $\epsilon>0$ and sum geometric tails. For $M_0=1/L$ the cube $|k|_\infty\le L/(12\tau)$ alone costs order at least $(L/\tau)^3$. Both systems pass the column test and have a surviving nonconstant field difference. For the linear field the limiting energy at momentum $q$ is $\sqrt{M_\infty^2+|q|^2}$, $M_\infty=\lim M_0$, and the difference multiplies the reflected density by $\sin^2(H_1 q_1/2)$. This leaves positive weight on every small open annulus, by the time Fourier inversion giving $e^{-d\sqrt{M_\infty^2+|q|^2}}/(2\sqrt{M_\infty^2+|q|^2})$ at fixed separation $d>0$. The second has arbitrarily small positive energies and fails the heat premise.

**Outside argument.** Mir Faizal and Arshid Shabir, [arXiv:2606.19362, Theorem 11.1 and (11.3)–(11.8), printed pp. 128–129](https://arxiv.org/pdf/2606.19362#page=130), start with a clustered base theory and a lower operator comparison $T_{k+1}\ge\Pi_k T_k\Pi_k-R_k$, $0\le R_k$, $\sum_k\|R_k\|<\infty$. The upper quadratic form in (11.5) reverses this order. Also $e^{a_k\Delta_k}/a_{k+1}$ in (11.7) diverges on refinement. To test the isolated inference take $a_k=2^{-k}$, identity compression and zero errors on independent fair bits indexed by $j\ge1$. On bit $j$ use the reversible redraw semigroup with nonconstant rate $1/j$ for $j\le k$ and $j$ otherwise. Products of the centered bits diagonalize the transfers. The base has unit gap, each finite-$k$ transfer is trace class, and every fixed bit-product eigenvalue of $T_k$ is nondecreasing with $k$. Semigroups at fixed physical times converge strongly by density of finite products to a simple-vacuum system with positive energies $1/j$. This only tests the displayed inference, without the authors' gauge or blocking constructions. No external gap theorem is used.

**Search and verification.** Read the active slow-sector part, round 97 prior, FA97b, MP29–30, GA30, TD30, MA53, MA57, MA63, CR62, PH70 and SM97a. GitHub main and open PR searches covered Wilson Yang Mills, reflection positivity mass gap and Osterwalder–Schrader matching. The finite-width padding and doubling are credited above. [Finite diagnostics](matching97c.py) and [output](MATCHING97C.txt) test padding and multiplicities, the Gaussian pair sum and the reversed order. These are same-family checks only. No physical calibration or independent verification.
