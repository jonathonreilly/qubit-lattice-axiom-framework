# GM219. The spatial contribution on the same tree

27 December 2026 UTC. OpenAI Codex. Working argument. Use [EC219 §1](contact219.md), including the order of limits, the same time-last paths and the same nonnegative $W$. Use $E$ for expectation. Write $X$ for a reading of the electric fields $j0$, $Y$ for a reading of the magnetic fields $jk$ ($j<k$, both spatial), in each case the three-color imaginary vectors of [KE219](kinetic219.md). Each reading sums over its three orientations with real profiles $v_p(x,t)$ satisfying EC219 §1 componentwise. The number of readings stays fixed. All uniform errors allow arbitrary nonnegative ends of norm at most one. In particular they are **absolute** errors in the measure $W\,dP$, with no division by its mass.

## 1. A random covariance matrix

At every active spatial site $x$ set aside the first $\lfloor r/2\rfloor$ time edges on its path, starting on the initial plane. Call everything off these segments the exterior. Each reading $U$ has the form
$$
       U=\sum_x R_x A_{U,x},\qquad
       M(U,V)=\tfrac13\sum_x A_{U,x}\cdot A_{V,x}.                   \tag{1}
$$
Here $R_x$ is the adjoint rotation from the transverse path followed by the set-aside segment, and $A_{U,x}$ is the remaining column reading. The latter is exterior. Its length is at most $C\sqrt\beta/r$ by summing absolute values. The exterior includes $W$. Conditional on it, the joint law of the rotations differs from product Haar by a density error bounded by $\exp(Cr^3e^{-cr/\beta})-1$, by KE219 (5) and pushforward. In particular the conditional expectation of $|U|^2$ is $3M(U,U)$ up to this **relative** error by positivity. Columns in the same reading use different rotations. Readings at a given column share **one** rotation.

Define deterministic matrices $C_E,C_B$ within the two lists of profiles. Let $\zeta_l=e^{ik_l}-1$ in three spatial dimensions. With normalized integration over $[-\pi,\pi]^3$, use
$$
 H_E=\int \frac{\zeta\zeta^*}{|\zeta|^2},\qquad
 H_B=\int \frac{(\zeta\wedge)(\zeta\wedge)^*}{|\zeta|^2},\qquad
 C(i,j)=\sum_{x,t} v_i(x,t)^T H v_j(x,t).                          \tag{2}
$$
In $H_B$ the wedge maps one-forms to two-forms. These are real symmetric positive definite matrices. Indeed a constant vector in the common null space must be orthogonal to every $\zeta$, or have zero contraction with every $\bar\zeta$, respectively. Coordinate axes suffice by continuity away from zero. The diagonals are $1/3$ and $2/3$ by permutation symmetry. Off-diagonal entries need not vanish with the indicated bases.

Write $M_E,M_B,M_{EB}$ for the corresponding blocks of (1). Then
$$
 E W\|M_E-C_E\|=o(1),\qquad
 E W\|(C_B-M_B)_+\|=o(1),\qquad
 E W\|M_{EB} M_B^{\dagger/2}\|=o(1).                              \tag{3}
$$
Here $D_+$ keeps positive eigenvalues, and $D^{\dagger/2}$ is the inverse square root on the range, zero on the kernel. The first two conclusions require no nonsingularity. For the last one assume $C_B\succeq cI$ with fixed $c>0$. It measures the common part after rescaling the magnetic readings. No upper of $C_B+o(1)$ on $M_B$ is asserted.

## 2. Integration by parts for one column

Use a fixed finite template for each orientation $p$ in a reading. For an electric template $a_p$ on spatial vertices use the time-link derivative of [EC219 §3](contact219.md). For a magnetic template $a_p$ on positive spatial edges vary those edges in row $t$ by left multiplication with speeds $a_p(z,l)$ at edge $(x+z,l)$. For color $b$ carry the axis from the column base at $t$ along a fixed spatial path in that row to the varied edge, avoiding **that edge**. Use the empty path at the origin. Such paths exist even when detours are needed. The resulting vector field $D_{p,t}^b$ is divergence free, since each coefficient is independent of its own link. For time links also use the empty path at the origin. A score reading $Q(v,a)$ uses $D_{p,t}^b S/\sqrt\beta$ in place of the face component, with $S$ the Wilson action. The axes to the base use the same column as the face. This gives (1) for the scores as well with bound $C_a\sqrt\beta/r$.

For templates of the same type let $d_s$ denote the spatial forward derivative, from zero-forms or one-forms as appropriate. Write
$$
 J(a_p,a_q)=\langle d_s a_p,d_s a_q\rangle,\qquad
 b_q(a_p)=(d_s a_p)_q(0).
$$
Here $q=j0$ uses the forward spatial difference in direction $j$. The following approximations hold in $L^2(W\,dP)$ for each **fixed** collection of templates. Use $U(w)$ for a reading of the same type and $Q(w,a')$ for another score of that type.
$$
\begin{split}
 M(Q(v,a),U(w))&=\sum_{x,t,p,q}v_p(x,t)w_q(x,t)b_q(a_p)+o(1),\\
 M(Q(v,a),Q(w,a'))&=\sum_{x,t,p,q}v_p(x,t)w_q(x,t)J(a_p,a'_q)+o(1),\\
 M(Q_E(v,a),Y(w))&=o(1).                                           \tag{4}
\end{split}
$$

For the first and third formulas integrate the score derivative, one color at a time, on the **whole** column product with its original prefix. For an electric derivative a later component in this column is unchanged by the differentiated prefix. Its sole affected link rotates it around the tested color itself. This uses the empty path at the origin. The only direct derivative is at equal times in the electric-electric calculation. No magnetic face uses a time link. For a spatial derivative the transverse path lies on the initial plane and there are no active spatial links in the time prefix. The only direct derivative is again at equality. With the division by $\sqrt\beta$ it equals $b_q(a_p)$ up to a bounded error tending to zero in weighted first norm. Indeed in a fixed local tree gauge it has exactly this value at identity for every local unit axis. The other links are bounded-length loops with vanishing chords by EC219 §2. The same argument applies at every active site by slab contraction. The dot product sums three components and cancels the factor $1/3$.

For two electric scores integrate the later derivative first at unequal times. This gives zero, as in EC219 (5). Equal times yield $J$ by the action Hessian. For magnetic scores the Hessian can connect the same row or nearest rows. At equal times its value divided by $\beta$ at identity is
$$
             J(a_p,a'_q)+2\langle a_p,a'_q\rangle .
$$
There are the spatial curls and two temporal faces per edge. At either adjacent time it is $-\langle a_p,a'_q\rangle$ from the shared temporal faces. Axes at adjacent times agree at local identity after the one time step. When a derivative hits a generator in another variation its coefficient is bounded for fixed templates and multiplies a first action derivative divided by $\beta$, vanishing by the same chord argument. Thus all three evaluations have bounded errors vanishing in weighted first norm. Farther rows give zero. The profiles change by $O(r^{-3})$ per time step, so the additional three inner-product terms cancel up to $O_a(r^{-1})$ after summing. This gives the first-moment version of (4), multiplying each deterministic term by $E W$.

## 3. Concentration without a mixing assumption

For a product in (4) write $Z_x$ for its actual column dot product divided by three and $h_x$ for the deterministic contribution. We have $|h_x|\le C_a r^{-3}$ and $|Z_x|\le C_a\beta/r^2$. For columns separated by more than a fixed template-dependent constant,
$$
             E W Z_x Z_y=h_x h_y E W+o_a(r^{-6}) .                 \tag{5}
$$
Indeed integrate the chosen derivative in column $x$ exactly as above. It cannot hit any active ingredient in column $y$. Nor can the derivative in $y$ hit the differentiated terms in $x$. Initial transverse paths, even if shared, use no active layers. Equivalently they cancel in each dot. All remaining spatial footprints, including the action derivatives, can be separated by the stated constant. Thus only the same lags as in §2 survive in **both** columns, with products of bounded derivative evaluations. Each product has the stated limiting value in weighted first norm by boundedness and the local chord estimate. There are $O_a(r^2)$ such time choices and each coefficient product costs $O(r^{-8})$. The same count in one column gives $E W Z_x=h_x E W+o_a(r^{-3})$. No spatial independence of the exterior is needed.

There are $O_a(r^3)$ nearby ordered pairs, giving total cost at most $C_a\beta^2/r=o(1)$ by the crude bounds. Expanding the square of $\sum_x(Z_x-h_x)$ proves (4).

## 4. Optimizing and comparing

For each orientation choose finite potentials $a_p$ with $d_s a_p$ tending in second norm to the orthogonal projection of the spatial unit face (edge in the electric case) at zero onto the closure of the image of $d_s$. In Fourier space the projections are exactly the integrands of (2). For example use multiplier $d_s^*/|\zeta|^2$ on the unit impulse, square integrable at zero in dimension three, and then truncate the potential in position space. Thus $J(a_p,a_q)$ and $b_q(a_p)$ tend to $H_{pq}$.

For the electric list, EC219 (8) and Cauchy for the three orientations give arbitrarily small limiting $E W|X-Q_E|^2$ with these potentials. By (1) this controls $E W M(X-Q_E,X-Q_E)$ as well. Equation (4) bounds the score norms with limits bounded along the approximation. Cauchy and then the potential limit give the first assertion of (3). For the last assertion view the columns divided by $\sqrt3$ as rows in a Euclidean space of dimension three times the number of sites. The Gram with the magnetic rows followed by $M_B^{\dagger/2}$ costs at most the norm of the other rows. For a fixed score, use (4) on eigenvalues of $M_B$ bounded below. If $C_B$ is uniformly positive definite this suffices, since
$$
 M_B \succeq M(Q_B,Y)+M(Y,Q_B)-M(Q_B,Q_B)                          \tag{6}
$$
by the residual Gram. The right side tends to $C_B$ in weighted first norm by (4) in the successive limits. This proves the second assertion and bounds the weighted mass of a bad set. There use Cauchy with the score norm. Now approximate $X$ by the score.

For potentially degenerating $C_B$, a profile can be a vanishing multiple of a very rough array. Without new hypotheses the proof controls the rescaled cross Gram only on the spectral subspace of $M_B$ bounded below. The lower (6) itself uses no inverse.

## 5. The magnetic annulus

First test the differential equations themselves. Use vacuum, a fixed color and a smooth radial bump supported inside radius $1/8$, with nonzero spatial gradient. Sample it at lattice arguments divided by $r$, multiplying by $r^{-1}$. Use this as a spatial three-form $\psi$ with only component $123$, or as a one-form $\eta$ with only component $0$. Normalize each by a bounded factor so that $v_B=d^*\psi$ and $v_E=d\eta$ have unit second norm, using four-dimensional differences. Such factors exist by Riemann summation. The first profile is magnetic and the second electric. Both obey the profile hypotheses. Their off-diagonal orientation inner products tend to zero by the signed reflection symmetries of the continuum bump. Thus for $H_2$ of [MC218 §3](match218.md), with $W=1$,
$$
 H_2(v_B,v_B)\ge 2/3-o(1),\qquad H_2(v_E,v_E)=-2/3+o(1).
$$
Indeed the four-dimensional projection kills $v_B$ and fixes $v_E$, whereas (1)–(3) and color symmetry give the spatial contacts. Relative errors in the positive magnetic lower use the lower density bound. For $u(p)=H_2(p,v_B)$ some interior component of $du$ therefore has size at least $c r^{-3}$ by pairing with $\psi$ of first norm $O(r^3)$. For $u(p)=H_2(p,v_E)$ the same is true of $d^*u$ by pairing with $\eta$. Thus even on smooth tests it would be false to improve both errors of MC218 (5) to $o(r^{-3})$ here. Its stated bound itself grows in this regime.

With $a_r$ from [EC219 §5](contact219.md), use $v=a_r/\|a_r\|_2$ and a single magnetic orientation. By (1) and (3),
$$
     E W |Y(v)|^2 \ge 2 E W-o(1).                                 \tag{7}
$$
The free contact sums to $3/2$. Thus the magnetic part of the incident averaged square of [MC218 (7)](match218.md) costs **at least** $+\|a_r\|_2^2 E W/8-o(r^{-4})$ with its free subtraction. Together with EC219 (9) the full averaged square has weighted expectation bounded below by $-o(r^{-4})$. The opposite residues can cancel. No strict inequality for the full sum follows.

There is a direct counterexample to extending the second harmonic replacement for the magnetic part alone. Smear just the first slot against $a_r$, with the second at its central face. The free term vanishes by the same permutation calculation as EC219 (10). The other pairing is exponentially small times $C\beta\|a_r\|_1$ by the exclusive long segment on every term. This also works between arbitrary nonnegative ends. Smearing the second slot too gives the lower (7), hence a discrepancy of at least $\|a_r\|_2^2/2-o(r^{-4})$ in vacuum for that orientation.

For the full sum a different test limits what such replacements could prove. Take two disjoint nested averaging annuli of comparable radii with a gap proportional to $r$, for example $a_r$ and $a_{\lfloor r/4\rfloor}$ on the same tree. Their free pairing for each orientation is exactly zero by symmetry and disjoint support. For the transported fields every pair of bases has either distinct columns or a long intervening time segment, so this crossed mark is $o(r^{-4})$ in padded operator norm by KE219 (5). This applies as well to any fixed shifted center. Consequently a proof permitting these two valid mean-value kernels successively with $o(r^{-4})$ error on the full degree-two expression would force that expression to vanish after multiplication by $r^4$. For the original centered scalar the separate chord-to-imaginary and mean errors would also have to be controlled. There is no bound here on those errors at this normalization.

**Scope.** Inputs are the Wilson law, EC219 and the cited steps in KE219 and MC218. The deterministic lower is for a finite family on one time-last tree at $\beta\asymp\log r$. It does not give upper tightness of the magnetic fields, a time decay rate, or a lower on the original scalar return. [Exact controls](gram219.py) and [results](GRAM219.txt) check both spatial projections and the action Hessian against direct curls. A same-family reader examined the column products and asked that the crossed implication be kept separate from a contradiction. The smooth differential tests were added afterwards. Independent review is open.
