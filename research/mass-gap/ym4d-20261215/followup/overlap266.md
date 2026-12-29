# CQ266. Overlapping dense tests on both thermal circles

29 December 2026 UTC. Working extension of [DP266](patch266.md) using [DA33.1](divergence33.md) and [ST227](tilt227.md). [Finite checks](overlap266.py). Same-family only.

Use the ordinary isotropic four-dimensional Wilson SU(2) transfer of DP266 with probability Haar, integrated time links and both spatial half actions. Take $M,s\ge\beta^4$ divisible by eight, $\beta\asymp\log m\to\infty$, including $s=2M$, $M/m\to A_0>0$. Write
$$
 \rho=T^M/\operatorname{Tr}T^M,\qquad
 P=\operatorname{Tr}\rho^2=\operatorname{Tr}T^{2M}/(\operatorname{Tr}T^M)^2 .
$$
At arbitrary deterministic spatial centers on one row take an ordered list of the collar-controlled orthogonal projections $Q_i$ of DP266 (5) with $a_i/l_i,l_i/B\to0$ uniformly, $B=\lfloor\beta^{1/29}\rfloor$. Neither disjointness nor commutation is required. Put
$$
 F=Q_k\cdots Q_1,\quad
 d=\sum_i[(a_i/l_i)^4+(l_i/B)^4].
$$
For $d=o(1)$,
$$
    \operatorname{Tr}F\rho F^*\ge 1-Cd,\qquad
    \frac{\operatorname{Tr}[(F\rho F^*)^2]}
        {(\operatorname{Tr}F\rho F^*)^2}=(1+O(d))P.                 \tag{1}
$$
The estimate is relative even for an arbitrarily small ordinary purity. No thermal tail or band-rank estimate enters.

**One common projection.** On the ordinary temporal circles of lengths $M$ and $2M$, the raw row law with its surrounding fields has the same local specification as in DP266. The mean of the unit cell $F_c$ is at most $9/2+O(B^{-4})$ by DA33.1 with the present period lower bounds, and ST227 (2) gives the same exponential single-face tails. Hence DP266 §§2–3 apply on either circle with the unit tilt. In particular the reference Gaussian for a fixed small record uses just the same outer box, zero-boundary curl covariance and tree on both circles. The two conditional kernels use the same $q_C$. At the cut, condition also on the complementary row and the small wall. The outside of the box may join the two ends but is fixed. Inside, the two halves have common unmodified integral $\int L_+L_-$ and the factor $W$ of DP266 §4 for a single insertion. Thus on each circle
$$
 1-\operatorname{Tr}\rho^j Q_i/\operatorname{Tr}\rho^j
 \le C[(a_i/l_i)^4+(l_i/B)^4]\qquad(j=1,2)
$$
by $W\ge1-\mathsf H^2$. This uses the unmodified thermal weights before any successive selection.

**One cumulative loss.** For any unit vector $v$ let $v_i=Q_i v_{i-1}$, $v_0=v$. By orthogonality and Cauchy,
$$
 D=1-\|v_k\|^2=\sum_i\|v_{i-1}-v_i\|^2,\qquad
 D/2\le\operatorname{Re}\langle v,v-v_k\rangle
 \le \sqrt{D\sum_i\|(1-Q_i)v\|^2}.
$$
In the last step each increment belongs to $\ker Q_i$. Thus $E=F^*F$ satisfies $0\le I-E\le4\sum_i(I-Q_i)$ even for overlapping tests. Trace this against $\rho$ and $\rho^2/P$ separately. For $D'=I-E$,
$$
 0\le P-\operatorname{Tr}\rho E\rho E
     =2\operatorname{Tr}\rho^2D'-\operatorname{Tr}\rho D'\rho D'
     \le 2\operatorname{Tr}\rho^2D' .
$$
The first inequality follows from Hilbert–Schmidt contraction and the last from positivity of the sandwiched square. This proves (1). An additive first-norm comparison on the short circle alone would lose a factor $1/P$. On the stationary slow band DP266 (5) similarly gives $H E H\ge(1-C_b(d+k\sqrt{B/m}))H$, including tensoring with any reference. This is a bound on the joint success operator. Earlier postselections need not keep the vector inside the band.

At $l_i$ near $\sqrt{aB}$ for common $a$, the permitted count is $k=o((B/a)^2)$ even without separation. An independent repetition of the entire sequence on $j$ fresh fields costs a relative factor between $(1-Cd)^j$ and $(1+Cd)^j$ for purity. Repeated adjacent identical projections on one field collapse exactly. A tensor product with an unobserved static bit leaves all local success bounds intact and halves the purity. The massless scalar in [CR266](crit266.md) also fails the decisive ordinary lower for every fixed $A_0$ despite successful remote erasure there.

**Decision.** Keep the full ordered success operator and the long circle. The new loss bound does not allow processing order $(m/a)^3$ patches of radius $a$ by this sum. On [UV235](outside235.md) the unresolved target is a strict limiting lower above $41/50$ on (1)'s conditional purity for one permitted list and one fixed $A_0$. The all-wait implication of [OR263](orbit263.md) still needs that bound and the total interacting match.
