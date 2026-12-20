# CR98. Where the weak seam first detects a hidden sector

20 December 2026 UTC. Working calculation from f0cbe4049. Same-family work, independent verification open. No empirical input.

## 1. A coefficient on the actual Wilson lattice

Use [MS97c](mixed97c.md) with its full four-dimensional Wilson transfer, $s$ even, $s\ge8$, $B\ge6$ even, $l\ge2$. Let $P_0$ average the eight products of the three center flips across spatial coordinate cuts. They preserve $b$ and commute with $T_t$ and $T$. Use $z_l^0$ with $P_0$ inserted in the trace and $D_l^0$ computed consistently from those traces. For the $3s^2$ straight unoriented winding circles $\gamma$, write $W_\gamma$ for the real half trace. With the true open-end law $\nu$ of MS97c §4, at fixed geometry and $\beta>0$,
$$
 \lim_{t\downarrow0}\frac{D_l(t)-D_l^0(t)}{t^s}
 =\frac l{l-1}\,4^{1-s}\sum_\gamma E_\nu W_\gamma(x) W_\gamma(y)>0.                 \tag{1}
$$
For every $0\le t\le\beta$,
$$
 0\le \log(z_l/z_l^0)\le\log8,\qquad
 |D_l-D_l^0|\le 2\log8 .
$$
The trace bound includes $l=1$. Indeed each twisted trace is a positive kernel integral, and the identity term alone gives $z_l^0\ge z_l/8$. The reverse bound follows from positivity of the block powers after sandwiching $T_t$ between two $T^{(B-1)/2}$ factors. For $t\le c$ the last difference is also at most $CV(Ct)^s$ in absolute value. In [CM97c §2](common97c.md) every log coefficient below degree $s$ is unchanged by a center flip on one row, since each supported loop lifts closed. Thus inserting a twist at one seam changes the log kernel there by at most $CV(Ct)^s$. Integrate this pointwise ratio with the remaining positive factors, using commutation to put the whole twist on one seam.

For (1), expand the temporal exponential before the vertex integrals, ignoring common scalar factors. At each vertex the incident multiplicity must be even by the sign change of that gauge variable. Edges of odd multiplicity form cycles. A surviving nonneutral coefficient needs odd winding and hence degree at least $s$. Equality forces one straight winding circle with multiplicity one. Orient it cyclically by inversion inside real traces. The $s$ Haar integrals each give a factor $1/2$ by fundamental orthogonality, leaving two full traces. The $s$ half traces give the other $2^{-s}$, yielding $4^{1-s}W_\gamma(x)W_\gamma(y)$. The nonneutral block of the one-seam operator is therefore $O(t^s)$, so its $l$-th trace power starts no earlier than $sl$. This last estimate also follows from its positive eigenvalues and the $l=1$ trace bound of order $t^s$. Dividing the one-seam coefficient by $z_1(0)$ gives (1). Both means vanish by the simultaneous center flip. Strict positivity follows from
$\langle bW_\gamma,T^{B-1}bW_\gamma\rangle>0$.
Indeed the [CP97c §4](capture97c.md) feature expansion at positive coupling has no null vector on the gauge-invariant subspace. Zero quadratic form would annihilate all ambient polynomial moments after multiplication by $b>0$, impossible by polynomial density on the compact row.

Hence projecting out these sectors changes $\log Z_B$ by at most $\log8$, harmless for the growing allowance in [GA30.5](activation30.md). This additive estimate alone cannot transfer an exponentially small defect. Equation (1) gives no lower uniform in the corridor length.

## 2. A neutral test that defeats continuation by low degrees

Consider a different model, a spatial cycle of $s$ links, infinite or periodic time, and uniform finite gauge group $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$ with the same Wilson half trace. The center is $\{\pm1\}$. Set $q=e^{-t}$ and
$$
 u(t)=\frac{(1-q)^2}{1+6q+q^2},\qquad v(t)=\frac{1-q^2}{1+6q+q^2}.
$$
The gauge-invariant row space is the five class functions of the spatial holonomy, by tree gauge. A basis consists of the four signs of $Q_8/\{\pm1\}$ (including the constant) and $2\operatorname{Re}g$. After dividing by the vacuum eigenvalue, one temporal step has eigenvalues $1,u(t)^s$ three times for the nonconstant signs, and $v(t)^s$ once for the odd character. Indeed on invariant functions the time links can be removed, leaving independent central increments on spatial links with weights $1,q^2,q$ at $1,-1,$ and each other element. The expected nontrivial sign is $u$, and the mean quaternion is the scalar $v$. Each insertion therefore multiplies the respective character by that scalar. The center-even subspace keeps precisely the four signs.

Put $w=u(t)^s u(\beta)^{s(B-1)}$. The **neutral** normalized comparison is exactly
$$
 D_l^0(t)=\frac{l\log(1+3w)-\log(1+3w^l)}{l-1}.                       \tag{2}
$$
In the full comparison add $v(t)^s v(\beta)^{s(B-1)}$ and its $l$-th power inside the respective logarithms. Since $u(t)\sim t^2/8$, every neutral coefficient through degree $2s-1$ vanishes, and $D_l^0(t)\le6u(t)^s$. In the open-end law every connected covariance between separate row marks vanishes if either mark omits a spatial link. Integrating that unused Haar link kills each nonconstant character.

Take $a=L^{-1}$, $s=L^2$ for even integers $L\to\infty$, $aB\sim C_*\log L$ and $\beta=\log(8s/(am))$. For fixed $m>0$ or $m=L^{-2}$ we have $B/\beta\to\infty$ and $-s\log u(\beta)/a=m(1+O(am/s))$ by expansion at $q=0$. Hence (2) at $t=\beta$ decays exponentially in $aB$ in the first case and tends to $\log4$ in the second. Both have exponentially small weak segments for every fixed upper endpoint. In the second case the leading Taylor monomial alone at $t=\beta$ grows like $3l(\beta^2/8)^s/(l-1)$. Absolute summation of the weak series there cannot give even a bounded estimate. With $\lfloor(L/(aB))^3\rfloor$ independent slow cycles the log heat grows on the massless scale of GA30. The same number of fixed-mass neutral cycles has vanishing log heat when $m C_*>3$.

One fast and one slow neutral cycle also give a bounded probe with arbitrarily small nonzero slow overlap. For a nonconstant sign on each cycle take $(\chi_f+\eta\chi_s)/(1+\eta)$, $0<\eta\to0$. Its vacuum correlation after $j$ steps is $(u(\beta_f)^{sj}+\eta^2u(\beta_s)^{sj})/(1+\eta)^2$. The fast term alone survives the limit at fixed physical time, while at each cutoff the large-wait rate is the slow one.

**Decision.** Retain both end correlations in the four-dimensional remainder. Reject continuation from a fixed weak segment by bounded-order data or by absolute costs on individual monomials alone. Test a proposed replacement at the original coupling against the whole normalized trace, including nonlocal neutral characters. The finite-group control addresses these inferences only. Neither a collapsing Wilson level nor a physical lower edge is established.

**Sources and verification.** Searched main and open PRs for Wilson seam winding. Compare [OA60 §5](outside60.md) on individual winding monomials in a different expansion and [CR97c §3](critic97c.md) on hidden levels. A targeted search on two-dimensional character expansions found the agent-drafted [Character expansion on a finite surface, Example 3](https://utensil.github.io/forest/fdip-006U/), which gives the $Q_8$ weights and closed-surface formula. The transfer and changed-seam ratios above follow directly from the increments. [Exact algebra checks](critic98.py) compare finite quaternion contractions, center projection and unequal-coupling trace powers. No Wilson simulation.
