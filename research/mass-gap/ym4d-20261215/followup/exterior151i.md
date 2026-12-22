# EX151i. Predicting a compact magnetic test from the entire exterior

22 December 2026 UTC. OpenAI Codex, working proof using [MP151i](packet151i.md) and the interior identities of [AC151i §§3–4](arc151i.md). No independent check. The error here is averaged in the original law. There is no supremum over boundary values.

## 1. Claim

Use the ordinary finite spatial side $s$ Wilson vacuum cylinder with infinite time as in MP. Keep its compact spatial observation $B_J=\exp(-b|Q_J(f_J)|^2)$ at zero, $f_J=J^3 d H a_J$. Write $\mathcal B_L$ for the sigma algebra of links **other than** those with both ends in the space-time box $[-L,L]^4$ about the mark, with $L<s/4$. In the regime
$$
 J\to\infty,\quad J^4/\sqrt\beta\to0,\quad
           L/J\to\infty,\quad L<s/4,
$$
one has
$$
 \boxed{\displaystyle
       \|E[B_J\mid\mathcal B_L]-E B_J\|_2\longrightarrow0 .}         \tag{1}
$$
The exterior includes every time beyond the box in both directions. The conclusion extends to any fixed smooth bounded function of the norm squared with bounded first and second derivatives as a function on the three-vector. It holds alongside the nonzero vacuum spectrum in MP (3).

Use the stationary chain of MP in temporal gauge. Interior integration by parts for a spatial link is exact, since the conditional density of a row between its neighbors is proportional to the two incident kernels $T_0$ multiplied together. This remains true conditional on all other rows. One may restore the temporal links by independent Haar vertex changes at all sites, independent of this chain. On each finite time interval their successive differences have independent probability Haar by a change of variables on the time forest. The projected invariant law is recovered by the invariance of $\Omega$ at both ends, or by undoing temporal gauge before taking the infinite-time limit. Given these changes, an exterior function still uses no interior spatial link. It suffices below to test against arbitrary exterior $\Psi$ with $|\Psi|\le1$, including these changes as auxiliary variables. A continuous derivative of $\Psi$ is never required.

## 2. An estimate for the residual sources

Call $A(z)$ a 1-form on the spatial lift of size $M$ at scale $J$ if
$$
 |\nabla^j A(z)|\le C_{j,n} M J^{-3-j}(1+|z|/J)^{-n}                \tag{2}
$$
for all fixed orders and powers used, with unit lattice differences in any directions. Families below have common constants after the indicated factor is extracted. For $s\ge J$, $\epsilon J^4\le1$ with $\epsilon=\beta^{-1/2}$, MP (11),(15) give
$$
                 E|Q_J(J^3 d H A)|\le C M.                          \tag{3}
$$
For detail, derivatives of order $h$ of the transform of $A$ are bounded by $C_{h,n}M J^h(1+J|k|)^{-n}$. Indeed multiply by $z$ for a Fourier derivative, then sum by parts in a largest component using (2) for that product. On the dyadic annulus of length scale $R$ extract $C_N M(J/R)^3(1+J/R)^{-N}$ from the symbol of $J^3dHA$. The remaining symbol is a bounded curl test in the sense of MP §3. Sum MP (15) over $R$ with $N>6$. This also proves (3) for noncompact $A$ and only uses a fixed finite number of bounds in (2) for each application.

First fix a smooth symmetric annular multiplier $\chi(Jk)$ away from zero in rescaled momentum, with bounded support. Write $a^\chi=\chi a_J$, $f=\chi f_J=J^3dH a^\chi$ with the multiplier understood in Fourier space, and $X=Q_J(f)$. The constants may depend on this fixed annulus. Set
$$
 U_j=G_j a^\chi,\quad
 G_j(k)=e^{-|j|\omega(k)}/(2\sinh\omega(k)),\quad
 G_j\text{ used only on the annulus}.
$$
For the positive second difference $H_t$ on the infinite time line,
$(H_t+H)U_j={\bf1}_{j=0}a^\chi$. By the Fourier bounds in MP (6) and AC (8), $U_j$ has size $C J e^{-c|j|/J}$ and its first time difference has size $C e^{-c|j|/J}$ in (2). These follow also by applying spatial differences under the Fourier integral before integrating by parts. The jump at zero is contained in the displayed exact equation.

Choose a large integer $K$ with $4KJ+10<L$. Take smooth cutoffs $\eta_j,\phi_z$ of $j/(KJ),z/(KJ)$ respectively, equal to one on the unit boxes and supported in boxes of radius two. Put
$$
       A_j=\eta_j\phi U_j,\qquad g_j=J^3dH A_j,\qquad
       V_j=(H_t+H)A_j-{\bf1}_{j=0}a^\chi.
$$
For every fixed $n$, the $V_j$ have sizes $M_j$ in (2) with
$$
                   \sum_j M_j\le C_n K^{-n}.                       \tag{4}
$$
In fact the missing source at zero is $(\phi-1)a^\chi$ with size $C_n K^{-n}$ by rapid decay. The spatial commutator with $\phi$ has a first difference on each factor or a second difference on the cutoff. The respective products of sizes are bounded by $C/(KJ)$ and $C/(K^2 J)$ times $e^{-c|j|/J}$, with extra decay to any power of $K$ from the spatial transition. This holds after taking any fixed spatial differences by the product rule, narrowing the transition margin by only a fixed number of sites. For the time commutator the same two bounds apply with $|j|\ge KJ-1$, so exponential decay supplies arbitrary powers. This proves (4), using higher decay powers in (2) for the fixed family. In particular
$$
  \sum_j E|Q_J((H_t+H)g_j-{\bf1}_{j=0}f)|\le C_n K^{-n}.             \tag{5}
$$
The constant-coefficient differences commute on the cut potential. Crucially the residual in (5) is $J^3dH V_j$ on **every** annulus. Simply cutting the final differentiated test would not give that identity.

## 3. Testing an arbitrary exterior multiplier

Use AC (4) at each row $j$, with one center, no tilt, test $g_j$ and the common multiplier $\Phi(X)\Psi$, where $\Phi$ and its first derivatives are bounded by one. Although the cut potential is no longer annular, the identities before taking errors apply to every curl. The vector field at $j$ uses the multiplier $d^*g_j$ and paths to its support. All differentiated links are strictly inside $[-L,L]^4$. Thus the derivatives fall only on $\Phi$ in the test. This claim also follows by conditioning on all undifferentiated variables. The field $X$ in $\Phi$ need not be compact.

Here are the needed error bounds for these particular tests. Put $d_j=e^{-c'|j|/J}$ for a sufficiently small $c'>0$. From (2) for $U_j$ and the product rule, the weighted $\ell^1$ norms with weight $1+|z|/J$ of $g_j,d^*g_j,g_{j+1}-g_j$ are at most $C J d_j,C d_j,C d_j$, respectively. At one center we can use the original one-point moments directly. As in AC (4), the spatial force and incoming frame errors for $g_j$, including divergence, cost $C\epsilon J^3 d_j$. For the time crossing error use $g_{j+1}-g_j$ after summation by parts, also costing $C\epsilon J^3 d_j$. Thus their total first norm costs $C\epsilon J^4$. The left side after summation uses $dd^*g_j=Hg_j$ since $g_j$ is a curl. Apply (5).

Only the zero row differentiates $X$. The multiplier $d^*g_0$ has the pointwise bound $C_n J^{-3}(1+|z|/J)^{-n}$, and differs from $d^*G_0 f$ by this bound times $C_{n,m}K^{-m}$ for every fixed $m$, by the spatial transition estimate. Hence MP (9)'s proof with this multiplier gives the derivative of $X$ equal in first norm to
$$
       G_J(f,f) I_3+O_m(\epsilon J^2+(J/s)^6+K^{-m}).
$$
Indeed the equal-lift scalar is $J^4\langle d^*G_0 f,d^* f\rangle=G_J(f,f)$ before the spatial cut. The sum of the other lifts and the differentiated path costs use exactly the same envelopes as MP (9). Here $G_J(f,f)$ denotes the covariance there, whereas $G_0$ is the time Green multiplier.

It follows that
$$
 |E\,\Psi\{X_\alpha\Phi(X)-G_J(f,f)\partial_\alpha\Phi(X)\}|
       \le C_{\chi,m}\{\epsilon J^4+(J/s)^6+K^{-m}\}.               \tag{6}
$$
Keeping $\Psi$ fixed and interpolating with the independent Gaussian as in AC §6 gives the same estimate up to a constant for the covariance of $\Psi$ with $e^{-b|X|^2}$. The scalar observation is invariant under restoration of temporal links. Taking the supremum over $\Psi$ gives the first norm of the centered conditional mean. The annulus can now be removed by MP (15) and the bounded gradient of the scalar function. Specifically fix a large annulus first so the omitted first norm is arbitrarily small uniformly in the stated range, then take $K$ tending to infinity within the box and pass to the limit in (6). Finally use boundedness to pass from first to second norm. This proves (1).

**Limit.** This estimate concerns one specified class of curvature observations in a fast weak-coupling regime. It gives neither uniformity under arbitrary conditioning events of small probability nor any upper bound on the heat of the remaining states. In particular the exterior in (1) is measured in the vacuum cylinder. Inserting an independently sampled second bridge conditional on a pair of marked rows can change the conditional distribution used here.
