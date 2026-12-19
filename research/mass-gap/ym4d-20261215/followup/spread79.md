# SS79. Spreading a row change into both slabs

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [FD79](fold79.md), [UC79](current79.md), [GX71 (3)](gibbs71.md), and for the upper only [OS40 (2)](oneside40.md). Earlier estimates and this argument await independent verification. No framework axiom.

Use FD79's ordinary infinite four-dimensional Wilson SU(2) setting. Let $s_\eta=\lim_{l\to\infty} J(l)$, $r=\min(j,L_*)$ with $L_*=\beta^{17/36}/\log^A(2\sqrt\beta)$ as in UC79. At all sufficiently large $\beta,j$, uniformly over stationary Gibbs states and $1\le k<j$,
$$
 \boxed{\displaystyle
 \min\left\{a(2j)-J(j),\ J(j)-s_\eta,\
       \frac{J(j-k)-J(j)}{\min(k/r,1)}\right\}
      \ge c r^{-3}\exp(-C j/r).}                                    \tag{1}
$$
For each fixed $\epsilon>0$, at sufficiently large $\beta$ depending on it and **all** $j\ge C_\epsilon L_*$, the right hand side can be replaced by
$$
                   c_\epsilon L_*^{-3}\exp(-\epsilon j/L_*).        \tag{2}
$$
In particular in the range $j_0\le j\le\beta^{3/8}$ the following three quantities each lie between $c j^{-3}$ and $C \log^P(2\beta) j^{-3}$ for some fixed $P$,
$$
              a(2j)-J(j),\qquad J(j)-s_\eta,\qquad
                       j[J(j-1)-J(j)].                             \tag{3}
$$
Thus each of the first two costs at least an inverse log power of $a(2j)$ in this window. [GI78](growing78.md) gives sharp leading coefficients in its shorter asymptotic regime. Neither (1) nor (2) supplies a fraction bounded away from zero at arbitrarily late times for fixed coupling.

## 1. A common translation of the two copies

Fix $a,m$ as in UC79 with $j\ge 2am$. In FD79 use depth $h=m$ for the closed trial and $h=\min(m,k)$ for the open trial. On the two arcs use the same instructions counted out from row zero. Write the respective times as $t\ge0$ and $t\le0$. Work in disjoint spatial cells of side $4m$ with buffers to the seams. For a link in direction one use the path $G_{t,x}$ from the spatial lower corner at zero, by the dyadic bits of $(x,|t|)$ in a box of side $4m$, taking time last in each bit with the appropriate sign. At zero this is the path of UC79. Define
$$
 h_{t,x}=(1-|t|/h)_+\,m w(x)\operatorname{Ad}_{G_{t,x}^{-1}}\nabla\Phi(M_0).
$$
The value is common at zero. Let $g_i$ be the conditional mean in UC79 (4) projected onto a finite translated patch of $Y$ for cell $i$. Its support can exceed the cell size. Keep cells for which the patch lies inside the spatial cube. Simultaneously send
$$
               U_1(t,x)\mapsto
               \exp(\tau g_i h_{t,x}/\lambda)\,U_1(t,x)             \tag{4}
$$
for $|t|<h$, leaving all other links fixed. Every velocity is evaluated on the original configuration. By monotonicity in the first coordinate, the triangular argument in UC79 §2 works in the whole time band. $Y$ is fixed. The open end at $-k$ is fixed, even if $h=k$. Thus (4) preserves product Haar and the open reference end factors. No smoothness of $g_i$ is required.

Write $\ell(\tau)$ for log reference density after (4). By substitution and the entropy inequality
$$
                   D(R\Vert Q)\ge E_R[\ell(\tau)-\ell(0)]
$$
for each of the two pairs of FD79. The exponential of the difference integrates against $Q$ to its original mass, at most one. The linear term per cell is exactly
$$
                       E_R\ell'_i(0)=E_\eta g_i O_0 .               \tag{5}
$$
Indeed a varied interior row of either arc retains its actual joint law with $Y$ in every incident term, including its path to zero. For a link there the coefficient avoids that link, so the mean derivative vanishes by the Gibbs rule. The two terms at zero, splitting the spatial score in halves, both have mean $E_\eta g_i H\cdot u_A/\lambda$. In the true law $E_\eta g_i H\cdot(u_A+u_C)=0$ by the same single-link integration. This proves (5) even for the copy stopped before $Y$. Conditional independence alone would not justify replacing the two contributions by the true sum.

## 2. Cost of the variation

Every affected plaquette has two parallel first-direction edges, allowing zero velocity. Start at one tail and transport the opposite generator by the transverse edge there. Up to cyclic order and inversion its half trace along (4) has form
$$
       \operatorname{Re}\big[e^{z u} e^{-z v} U\big],
       \qquad z=\tau g_i/\lambda ,
$$
where $u,v$ are the two imaginary velocities in that frame and $U$ the original plaquette (possibly inverted). For example write the product as $e^{zu} U e^{-zv}$ before cyclic permutation, exchanging the roles and signs of the generators if necessary. Its second derivative in $z$ is bounded absolutely for **every real** $z$ by
$$
                 C\left(|u-v|^2+(|u|+|v|)^2|1-U|^2\right).         \tag{6}
$$
For $U=1$, with lengths $b,c$ and cosine $\alpha$ between the velocities the trace is the sum of $\cos(z(b-c))$ and $\cos(z(b+c))$ with weights $(1+\alpha)/2,(1-\alpha)/2$. The weighted squared frequencies sum to $|u-v|^2$. Zero lengths follow by continuity. On $U-1$ the product second derivative contains $u^2-2uv+v^2=u(u-v)-(u-v)v$ between two unit quaternions. Use the norm and the elementary product inequality. The factor $\beta$ in the log score cancels $\lambda^{-2}$ exactly.

The scalar spatial differences cost at most $C h m^3/m^4$, the temporal ones at most $C h m^3/(m h)^2$. The total second derivative in absolute value per cell is therefore at most
$$
 C g_i^2(m/h+Z_i),\qquad
 Z_i=m^{-2}\sum_p\big(|1-U_p|^2+|1-V_p|^2\big),                    \tag{7}
$$
where $V_p$ compares the two paths to neighboring tails via the single transverse edge. This uses $|\operatorname{Ad}_V z-z|\le2|1-V|\,|z|$ and the uniform bound on $\nabla\Phi$. Include a layer of zero coefficients at the cutoff, choosing the path on the same arc there. No plaquette touches the supports in two cells.

Here is the cost of the frame comparison under the **trial**. Each summand in $Z_i$ belongs to just one closed arc piece, so its law is the corresponding true marginal, with reflection if appropriate. After cancellation of the common prefix at the smallest shared dyadic box of side $s$, the loop is a product of $O(\log(2m))$ axial runs inside that box, with bounded enlargement. At most $C m^4/s$ transverse neighbor pairs have that side, including the largest side, by counting dyadic boundaries in the full box on each arc. For $0$ to $-1$ use the negative box. Sort runs by coordinate. Each interchange costs a conjugated rectangle with sides at most $C s$ and there are $O(\log^2(2m))$ interchanges. Runs can be kept separate until the end, when collinear paths cancel. By GX71 (3) at exponent $1/200$ and the triangle inequality in second norm,
$$
 E_R Z_i\ \le\
 C\log^P(2\lambda)\frac{m^2}{\lambda^2}
       \left(1+\sum_{s\ {\rm dyadic}\le 4m}s^{1/100}\right)=o(1).
$$
Indeed $m\le\lambda^{17/18}$ gives power slack. Also $0\le Z_i\le C m^2$ deterministically. For $q=1+1/\log(2\lambda)$ this gives $\|Z_i\|_q\le (Cm^2)^{1-1/q}(E_R Z_i)^{1/q}$, still power small. By UC79 (4) the squared $2q/(q-1)$ norm of $g_i$ is at most $C\log^2(2\lambda)$ since the trial keeps the true law of $Y$. Hölder in (7) now gives
$$
                   E_R|\ell_i''(\tau)|\le C m/h .                  \tag{8}
$$
Neither a conditional rectangle bound given $Y$ nor a bound on the maximum of all the paths in a box was used. The extra term in (6) is essential for noncommuting velocities.

## 3. Limits and scales

Use Taylor with (5) and (8), at first for fixed finite patch. Packing density is $(4m)^{-3}$ in the spatial limit independently of the patch size. After taking that limit in FD79 (2), increase the patch to all of $Y$ by convergence of conditional means in second norm. The first-order coefficient tends to (5) of UC79. Optimizing $\tau$ gives
$$
 \min\left(d(j),\frac{b_k(j)}{\min(k/m,1)}\right)
 \ \ge\ c m^{-3} a^{-36}\exp[-2 c_a(j+m)/m].                       \tag{9}
$$
In particular charging a single row for the closed trial would have lost a whole factor $m$. For $J(j)-s_\eta$ use $b_m(j+m)\le J(j)-s_\eta$ and repeat (9) with the same $m$. With $a=4$ choose $r/32<m\le r/16$ dyadic to get (1). For (2) take a fixed multiple $a$ of four large enough that $4c_a\le\epsilon$ before taking the coupling threshold. Use $L_*/2<m\le L_*$ dyadic and $j\ge2a L_*$. This proves (2) without extrapolating a continuum asymptotic in $a$ at fixed cutoff.

For (3), $d(j),J(j)-s_\eta\le a(2j)$ by (721). Take the spatial limit in OS40 (2). Also $b_1(j)$ is decreasing. Indeed in the conditional information of FD79 §1 for $k=1$ use (723) with the output the first step given $X$, then given $X,Y$. Replacing $Y$ by the next plane can only increase the latter conditional entropy by (708), first for finite output conditioned on the full planes. Thus $(j-\lfloor j/2\rfloor)b_1(j)\le J(\lfloor j/2\rfloor)\le a(2\lfloor j/2\rfloor)$. Apply the same estimate. The lower bounds follow from (1).

At fixed coupling the envelope in (2) tends to zero. Even in a maximizing state where $s_\eta=a_\infty$, these inequalities leave the value of $s_\eta$ undetermined. They imply that an eventual exponential upper on any of $d(j)$, $J(j)-s_\eta$, $b_1(j)$ with rate $\gamma_\beta$ requires $L_* \gamma_\beta\to0$. They supply no such upper at the longer physical length.
