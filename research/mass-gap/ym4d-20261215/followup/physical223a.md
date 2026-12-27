# PS223a. Separated Wilson action moments through a larger power

27 December 2026 UTC. Same-family working proof. Use the pure four-dimensional isotropic SU(2) Wilson law, normalization, translation-invariant Gibbs states, fixed-coupling order of limits, local Haar, face moment and reflection inputs of [PS223 §1](physical223.md). The ordered-space assertion also requires site and bond reflection positivity for arbitrary finite gauge-invariant half-space words as in [PS221c](matching221_gibbs.md). We use the exact identity PS223 (6), the elementary local Wilson equations of [PS221 §3](matching221.md), the nonlinear sign of [PS222 §2](physical222.md), and the Green estimates of [PS221b §2](matching221_power.md). Neither the power iteration nor the moment conclusions of PS223 enter. This route avoids the raw full-plane conditional independence and growing rectangle estimates of [MC106 §1](match106.md). That work reaches larger powers and more observables on its own inputs.

The strongest conclusion is in §9. It reaches the fourth root using a shorter chart to start the segment estimate. Sections 1–8 retain the preceding bounds and the estimates used for that step.

## 1. Claim

Put $R=\lfloor\beta^{2/9}\rfloor$, $\epsilon=\beta^{-1/2}\le R^{-9/4}$. Keep the same point action $h_0$ with coefficient $\beta/24$ and its actual mean, or the magnetic sublist with this same coefficient. For each fixed $k\ge2$ and $k$ sites at mutual sup distances between $ct$ and $Ct$ with fixed $0<c<C<\infty$, $1\le t\le R$, the centered product expectation differs from the corresponding free lattice Wick value by at most
$$
                C_k t^{-4k}\big[(t/R)^2+R^{-7/4}t\big].          \tag{1}
$$
The free reading for a single face is $\tfrac12\sum_a :F_a^2:_P$ with $P=dd^*\Delta^{-1}$ diagonal in color. Average these readings with coefficient $1/24$. Pair only between different readings, retaining the bounded base shifts. Constants can depend on $c,C$ and the list. The proof also works for individual faces with coefficient $\beta$.

Throughout $O_p(B)$ means an $L^p$ bound $C_p B$ at every fixed finite moment order. Charts have size at most a fixed multiple of $R$ with finitely many enlargements at each fixed order. Write $F_i^a$ for the scaled imaginary component in the chosen coordinate tree, $V$ for its rooted links, and $K(x)=(1+|x|)^{-3}$.

## 2. Two preliminary improvements

Retain $X_i,N_i,D_i$ of PS223 (6) and put $H_i=X_i+N_i$. Here $X_i$ is the compact average, $N_i$ the integrated cube and force discrepancy and $D_i$ the rooted infinitesimal variation, including its factor $\epsilon$. For a fixed color and orientation the identity is
$$
             E[F_i^a Y]=E[H_iY]+E[D_iY] .
$$
For global point identities take cutoff $l=\lfloor\delta R\rfloor$ with a small fixed $\delta>0$. We also use other cutoffs up to $R$ as specified. Tests at size $t$ have absolute weights at most $Ct^{-4}$ supported on a cube of radius $Ct$. Write $D_u$ for the weighted derivative.

Suppose $V-1=O_p(v)$ with $\epsilon\le v\le C\epsilon R$. The force equation and exact cube give $N_i=O_p(Rv)$ at any cutoff up to $R$. Indeed each local discrepancy costs $O_p(v+\epsilon)$ by bounded prefixes and face moments. Changing trees across a size-$t$ test changes the averaged vector by a common random rotation and $O_p(tv)$ by telescoping neighboring relative frames and Hölder. For two size-$t$ tests,
$$
 D_u F(u')=P(u,u')-P(u*a_l,u')+O_p(vt^{-3}+\epsilon t^{-2}).        \tag{2}
$$
As in PS223 (8) the edge coefficients before $\epsilon$ have maximum $Ct^{-3}$ and path sums $Ct^{-2}$. The direct generator mismatch costs $O_p(v)$ and the frame derivative has a factor $\epsilon F$. Thus (2) costs $O_p(t^{-4})$ in total since $t\le R$, $\epsilon R^2\le1$. This also holds for another common smoothing cutoff.

More generally, if $N_i=O_p(B)$ at cutoffs $R,l$ and the averaged tree change at size $l$ costs $O_p(B)$ after the rotation, then for $B\ge R^{-2}$
$$
             F(u_t)=O_p(t^{-2}+B),\qquad H_i=O_p(B)
                    \quad\text{at cutoff } l.                     \tag{3}
$$
Indeed take any even $p\ge2$ and the reflected difference $W=U-V_{\rm ref}$ at size $l$ of PS223 §5. Write $M=\|U\|_p$. The sign test $\operatorname{sgn}(x)|x|^{p/2}$ gives $M\le C_p\|W\|_p$. All translated vector averages with the same weights have norm at most $3M+C_{p,\delta}B$ by the tree change, translation invariance and color symmetry. Apply PS223 (6) to $W$ against $W^{p-1}$ at cutoff $R$. The two translates of $a_R$ have first norm difference $O(\delta)$. By (2), division by $\|W\|_p^{p-2}$ when nonzero gives
$$
 \|W\|_p^2\le (C\delta M+C_{p,\delta}B)\|W\|_p+C_{p,\delta}R^{-4}.
$$
Absorb after fixing $\delta$ small for that order. Then apply the identity to $F(u_t)$ against its $(p-1)$st power with cutoff $l$. The averaged term and residual cost $O_p(B)$, the derivative $O_{p/2}(t^{-4})$. This proves (3). The resulting bound on size-$t$ averages applies also to any other fixed ratio $l/R$.

For a deterministic array $g$ of first norm $O(R)$, applying the identity to $F(g)$ against $F(g)^{p-1}$ similarly gives
$$
            \|F(g)\|_p\le C_p\big(R B+\|g\|_2+R\sqrt v\big).        \tag{4}
$$
The point derivative has deterministic part $P-P*a_l$ of bounded operator norm on $\ell^2$ and error $O_p(v)$ by (2) at $t=1$ or the individual path bound. Indeed the two coefficients in the power inequality are bounded in norm by $C_pRB$ and $C_p(\|g\|_2^2+R^2v)$. For a segment of length $d\ge1$ and bounded coefficients replace $R$ outside the norms in (4) by $d$, with $\|g\|_2\le C\sqrt d$.

Start with $v=\epsilon R$ by the elementary rooted product, $B=Rv\le R^{-1/4}$. A length-$O(R)$ segment now costs $O_p(R^{3/4})$. The linear link expansion with $O_p(\epsilon^2R^2)$ remainder improves $v$ to $C\epsilon R^{3/4}$. Repeating with $B=Rv=O(R^{-1/2})$ bounds every segment of length $d\le CR$ by $O_p(\sqrt d)$. For a rooted link with all its segments of length at most $d$ the same expansion with remainder $O_p(\epsilon^2d^2)$ yields
$$
 V-1=O_p(\epsilon\sqrt d).
$$
In particular take $v=C\epsilon\sqrt R$ in the crude estimates. Equation (3) now holds with $B=R^{-3/4}$.

## 3. Differentiation in the chosen field color

Let $W_{ij}$ bound $K(i-j)$ plus sums of $K(e-j)$ along a bounded list of coordinate paths to sites within bounded distance of $i$, chosen to include all local terms. Bounded shifts are understood. Then
$$
  W_{ij}\le C,\qquad
  \sup_{x,i}\sum_j K(j-x)W_{ij}\le C.                              \tag{5}
$$
Indeed $K*K(y)\le C(1+|y|)^{-2}$ by splitting at half the distance and using dyadic shells. This majorant is summable on each of the boundedly many coordinate runs.

For a point residual $N_x$, or its average $N_u$, expand the force and cube **exactly** as a finite sum of expressions
$$
                   Z=\sum_i w_i b_i F_i^a .                       \tag{6}
$$
Take a single fixed color $a$ of the selected local field in each expression. The field is within a bounded shift of the equation site $i$. Separate the finitely many possible shifts and orientations before applying the operator bounds below, taking the point derivative at the corresponding shifted face. The deterministic Green weights $w_i$ are bounded by $CK(i-x)$ for a point, by $C\sum_x |u_x|K(i-x)$ for an average with the actual support retained. Thus $\|w\|_1\le CR$. The $b_i$ are local functions of rooted links and faces. If $1\le d_i\le CR$ bounds the local segment lengths up to a constant then
$$
 b_i=O_p(\epsilon\sqrt{d_i}),\qquad
 D_j^a b_i=O_p(\epsilon^2\sqrt{d_i}\,W_{ij}).                     \tag{7}
$$
Here $D_j^a$ is the derivative with color $a$ and point source at $j$ at cutoff $l$.

For a force term or linear transported cube correction the coefficient is an entry of $\operatorname{Ad}_Q-I$ on column $e_a$, where $Q$ is a bounded local product of rooted links. By the exact path derivative of PS223 §6, now using (5) and §2,
$$
 Q-1=O_p(\epsilon\sqrt{d_i}),\qquad
 D_j^a Q=\epsilon c_{ij}e_a+O_p(\epsilon^2\sqrt{d_i}\,W_{ij}),
                   \qquad |c_{ij}|\le C W_{ij}.
$$
The first commutator on $e_a$ vanishes. Scalar corrections to the linear part carry $q-1=O_p(\epsilon^2)$ or products of $q$ differing from one, with $D_j^a q=O_p(\epsilon^2 W_{ij})$. For a cube term with two imaginary factors select the first as $F_i^a$, leaving in its coefficient $\epsilon$ times the cross product of $\operatorname{Ad}_Q e_a$ with another transported field. The derivative of that field is along $e_a$ up to $O_p(\epsilon\sqrt{d_i}\,W_{ij})$ by the direct generator and frame calculation of (2). Hence the leading cross product vanishes. Terms with at least three imaginary factors after division by $\epsilon$ already carry $\epsilon^2$. This proves (7). When the output of the original force or cube is also $a$, $b_i=O_p(\epsilon^2 d_i)$ by the quadratic longitudinal mismatch and the perpendicular cross product.

## 4. All moments of a weighted sum

The following bound uses the same differentiation of a summed score as [P34H §1](period34-high.md) and [MC106 §2 (5)](match106.md), here with coordinate paths, fixed moment orders, and the exact coefficients (7). In (6) write $g_i=w_i b_i$ and freeze the coefficients when forming $D_g=\sum_i g_i D_i^a$. Use (3) at cutoff $l$. For even $p\ge2$ put
$$
 L_1=\sum_i g_i H_i+\sum_i D_i^a g_i,\qquad
 L_2=\sum_{ij}g_i g_j D_i^a F_j^a+\sum_{ij}g_i(D_i^a g_j)F_j^a.
$$
Apply PS223 (6) to $F_i^a$ against $g_i Z^{p-1}$. Then
$$
 \|Z\|_p^2\le \|L_1\|_p\|Z\|_p+(p-1)\|L_2\|_{p/2}                 \tag{8}
$$
by division when positive. In particular this estimates a random sum without differentiating absolute majorants.

Using $\sum |w_i|\le CR$ gives
$$
 \|L_1\|_p\le C_p(\epsilon R^{3/2} B+\epsilon^2 R^{3/2}),\quad
 \|L_2\|_{p/2}\le C_p\left(\epsilon^2\sum_i |w_i|^2d_i
                                    +\epsilon^3 R^{5/2}\right).    \tag{9}
$$
Indeed the deterministic part of the first derivative in $L_2$ uses the $\ell^2$ operator bound pointwise on the random array. Its error costs $O_p(\epsilon\sqrt R\, W_{ji})$, by the direct and path derivatives. Both this error and the other term of $L_2$ now use
$\sum_i |w_i|W_{ji}\le C$ by (5), then $\sum_j|w_j|\le CR$. The derivative error costs at most $C_p\epsilon^3 R^{5/2}$ and the coefficient derivative at most $C_p\epsilon^3 R^2$ by (7).

Point weights have $\sum |w_i|^2d_i\le CR$ by square summability of $K$. With $B=R^{-3/4}$, (8)–(9) give $N_x=O_p(R^{-3/2})$ uniformly in cutoff and tree. For the tree transfer use the dyadic argument of PS223 §3. At child side $s$ the change of frame costs $O_p(s\epsilon\sqrt R)$, and (3) bounds the normalized field reading by $O_p(s^{-2}+R^{-3/4})$. Summing over children cancels their volume fractions. The sum over dyadic $s\le CR$ is therefore $O_p(\epsilon\sqrt R(1+R^{1/4}))=O_p(R^{-3/2})$. Applying (3) permits $B=R^{-3/2}$, and (8)–(9) then give $N_x=O_p(R^{-7/4})$ in general. Two more precise consequences with this new $B$ are
$$
 \begin{split}
 N_x&=O_p(R^{-2}) &&\text{if the root is at distance }\le C\sqrt R
                                      \text{ from }x,\\
 N_u&=O_p(R^{-2}) &&\text{if }u\text{ has size comparable to }R.
 \end{split}                                                       \tag{10}
$$
For the first take $d_i\le C(\sqrt R+|i-x|)$ and sum the square of $K$ times this weight to get $O(\sqrt R)$. For the second $\sup_i|w_i|\le C R^{-3}$, so that $\sum |w_i|^2d_i\le CR^{-1}$. In either case the last term of (9) is $O(R^{-17/4})$.

## 5. The last tree change and smooth readings

For a size-$t$ test put $E_t=R^{-2}+R^{-7/4}/t$. In (9) use $|w_i|\le C(t+|i-\operatorname{center}(u)|)^{-3}$ and $\sum |w_i|^2\le Ct^{-2}$ to get $N_u=O_p(E_t)$ on every tree. We show the change of tree after a common rotation is also $O_p(E_t)$.

Let $h_i$ be the relative adjoint rotation of two trees and $h_*$ its value at the center of the test. For one matrix entry $b_i$ of $h_i-h_*$, use (6) and (8) with $w_i=u_i$. Here $b_i=O_p(\gamma)$ for $\gamma=\epsilon\sqrt R\,t$ by neighboring links. Its derivative $D_j^a b_i$ is $O_p(\epsilon W_{ij})$, enlarging $W_{ij}$ to include the two paths to the center and to $i$ in both trees. This follows by differentiating the path products with unitary factors, irrespective of the tree defining $D_j^a$. The enlarged majorant satisfies
$$
                 \sum_j |u_j| W_{ij}\le C t^{-2}
$$
by summing the size-$t$ convolution of $K$ on each path. Consequently
$$
 \begin{split}
 \|L_1\|_p&\le C_p(\gamma B+\epsilon),\\
 \|L_2\|_{p/2}&\le C_p\big(\gamma^2 t^{-4}
             +\gamma^2\epsilon\sqrt R\, t^{-2}+\gamma\epsilon t^{-2}\big).
 \end{split}
$$
The first term of the second line uses the deterministic operator norm and the second norm of $u$. The others use the error in the derivative of the field and the derivative of the coefficient itself. With $B=R^{-3/2}$ these are bounded by $C_p E_t$ and $C_p E_t^2$ respectively, proving the claimed transfer.

We can therefore run the proof of (3) once more on the reflected averages of size $\lfloor\delta R\rfloor$. In this application replace the point bound on $N_i$ by the bound on $N_w$ for their difference, namely $O_p(R^{-2})$ by (10). It follows that $F(a_l)=O_p(R^{-2})$ on every relevant tree. For arbitrary $u_t$, apply the same power inequality using the averaged error $O_p(E_t)$, with $E_t\le Ct^{-2}$. This proves
$$
 F(u_t)=O_p(t^{-2}),\qquad
 H(u_t)=O_p(E_t),\qquad
 D_u F(u')=P(u,u')+O_p(E_t t^{-2}),                                \tag{11}
$$
where the last two assertions use cutoff $l$. Indeed (2) applies with $v=C\epsilon\sqrt R$ and the removed pair has magnitude $O(R^{-2}t^{-2})$ by second norms. For a fixed list of $n$ such tests on one tree, the raw product expectation is the free Gaussian one up to $O_n(E_t t^{-2(n-1)})$. Apply the identity to the first factor against the others. The $H$ term and each derivative error have this order by Hölder. Each free pair costs $O(t^{-4})$ against a product shorter by two, proving the statement by induction. Sizes within fixed factors are interchangeable.

## 6. Exterior replacement with an intermediate root

In PS223 (13) use a cutoff $r$ comparable to $t$ and a root at $h e_j$ relative to the marked face, with $j$ last in the tree and
$$
                       h=\min(r,\lfloor\sqrt R\rfloor).
$$
In particular (10) applies to the residual there. The earlier path runs can now meet the derivative support. At an equation site $i$ measured from the mark they lie at last coordinate $h$, so the path majorant for differentiation at the mark is bounded by
$$
             W_i=C\big((1+|i_\perp|)^{-2}+h^{-2}\big).
$$
Use $d_i=C(h+1+|i|)$ for local segment lengths. Then
$$
 \sum_{|i|\le Cr} K(i)^2 d_i\le C h,\qquad
 \sum_{|i|\le Cr} K(i)\sqrt{d_i}\,W_i
                  \le C(\sqrt h+r^{3/2}/h^2)\le C\sqrt R.          \tag{12}
$$
The first follows by shell counting. For the transverse term in the second, summing $K$ and $K(1+|i|)^{1/2}$ along the last coordinate gives respectively $O((1+|i_\perp|)^{-2})$ and $O((1+|i_\perp|)^{-3/2})$ before the transverse weight. Both products are summable in three dimensions. The constant part uses $h\le r$.

Write $b$ for the **output** color at the mark, and $D$ for its derivative. As in PS223 (11), keeping the incidence and path terms distinct, one has for local fields
$$
 \begin{split}
 D F_i&=(dv)_i e_b+
 O_p(\epsilon\sqrt{d_i}\,K(i)+\epsilon W_i),\\
 D F_i^b&=(dv)_i+O_p(\epsilon^2 d_i K(i)).
 \end{split}                                                       \tag{13}
$$
Here $v$ denotes the actual incident edge coefficients. The frame term vanishes exactly in the second line, and the mismatch parallel to the generator is quadratic. The longitudinal bound gives $D(F_{\rm mark}^b+X_{\rm mark})$ equal to a deterministic constant up to $O_p(\epsilon^2\sqrt R)$, since $d_i K(i)\le C h$. In (6) for the residual with this output color $b$, the bound $D b_i=O_p(\epsilon^2\sqrt{d_i}\,W_i)$ holds for **every** chosen field color $a$. In the proof of (7) the first commutator or cross product is now projected onto $e_b$ and hence zero, instead of having two repeated input colors. For $a=b$ the coefficient itself is $O_p(\epsilon^2 d_i)$. Thus (13) and (12) bound the derivative of the residual by
$$
 C_p\epsilon^2\sum_{|i|\le Cr}
              K(i)\big[d_i K(i)+\sqrt{d_i}W_i\big]
                 \le C_p\epsilon^2\sqrt R\le C_p R^{-4}
$$
in $p$th norm. This step uses the intermediate root for both bounds in (12).

## 7. Products and the ordered space

For $t$ sufficiently large take $r=\lfloor c' t\rfloor$ with $c'$ small enough to keep the charts from §6 disjoint including their paths and incident faces. Apply PS223 (13) at each end in turn, using smooth exterior products. Its exact local expression is
$$
          (X_{\rm mark}+N_{\rm mark})^2+
                      D(F_{\rm mark}^b+X_{\rm mark}+N_{\rm mark})
$$
for the chosen component square. Sum the three colors with factor $1/2$ and retain $\epsilon^{-2}(1-q)^2/2=O_p(\epsilon^2)$ in the action. By (10), (11) and §6, each resulting action is a constant plus the half squared length of its smooth vector and $O_p(R^{-2}t^{-2}+R^{-4})$. Transferring to one common tree by §5 increases the error to $O_p(E_t t^{-2})$. The random rotation disappears in the length. Actual means are obtained by the same replacements with all other factors omitted. These identities compare expectations, with no assertion of pointwise approximation of the bare action in random norm.

Each centered replacement has norm $O_p(t^{-4})$. Expanding the product and using Hölder puts all errors within (1). Apply (11) and the ensuing finite Gaussian recursion to the smooth half-squares and their means. Centering cancels the within-reading pairs and $P\Delta=dd^*$ makes each crossing pair equal to the original point pair by disjoint supports. This proves (1). For bounded $t$ below the fixed threshold, apply (11) directly to point tests at size one and use $O_p(\epsilon^2)$ for the action correction. This includes overlapping incident lists.

Consequently $A\le C(R)=O(R^{-8})$ for the spectral representation of PS223, and (1) applies to the invariant-subtracted covariance with an additional $O(R^{-8})$ error. For every integer sequence $J\to\infty$, $J=o(R)$, the mass on $b\le-J\log z\le d$ for fixed $0<b<d$ is asymptotic to $a J^{-8}(d^8-b^8)/8!$ with the respective constants $a$ in PS223 §7. Use the same compact moment argument there. At the two lags $\lfloor c_*R\rfloor,2\lfloor c_*R\rfloor$ the relative errors are $O(c_*^2+R^{-3/4})$ for small fixed $c_*$. For sufficiently small $c_*$ log convexity thus gives
$$
 C_+(t)\ge c R^{-8}e^{-Kt/R},\qquad
 C_+(t+u)/C_+(t)\ge e^{-Ku/R}
                           \qquad(t\ge R,\ u\ge0).                \tag{14}
$$

Take $m\to\infty$ with $m=o(R)$ and multiply the centered readings by $m^4$ each. At lattice points converging after division by $m$ to distinct physical points their moments converge uniformly on compact sets of such configurations to the centered free Wick moments described in §1 with continuum covariance $dd^*(-\partial^2)^{-1}$. For clarity, $m^4P$ converges off the diagonal to that kernel. Its Fourier symbol on the lattice is the curl projection formed with multipliers $e^{ik_j}-1$. On a dyadic annulus of radius $s$ near zero the derivatives of order $n$ are $O_n(s^{-n})$. A smooth partition and integration by parts in a largest displacement coordinate bound the scaled annular integral by $C_N(ms)^4(1+ms)^{-N}$ for separated points. The part outside a fixed neighborhood is smooth and periodic. Both tails in $ms$ are therefore uniformly negligible, and on a compact annulus in the rescaled variable $mk$ the symbol converges to the continuum one. Bounded shifts disappear. This proves the claim using (1).

In particular the **ordered space of these readings** has a simple time vacuum and centered lower edge zero in this short running. Use the span of the empty word and words at strictly increasing positive physical times. For the inner product take the limiting reflected product. All points in each such product are distinct, including for squared norms. Positivity and positive contractive forward shifts pass from the lattice by rounding times and the common shift, since all these scalar insertions are reflection even and have bounded lattice time thickness. More explicitly, for each finite combination the lattice squared norm after the shift is bounded by the original squared norm and its pairing with the unshifted vector is nonnegative. Pass these two inequalities to the limit. Quotient by null vectors and complete. Forward shifts are symmetric by stationarity and reflection, and strongly continuous on the span by continuity away from contact, hence on the completion. Their matrix elements at large time factor through the empty word by Wick expansion since every crossing covariance tends to zero. The contraction bound extends this to the completion, proving simplicity there. A single centered insertion at a positive time $s$ has matrix element $a(2s+t)^{-8}$ against its translate by $t$. This is nonzero and contradicts any strictly positive centered edge on that space.

This result has no implication of uniqueness in a larger unselected completion. At $\beta_m\asymp\log m$ the lower in (14) still allows a vanishing physical ratio, including the small-overlap control of PS223 §8. The total interacting identification and physical gap remain open. No general compact simple group result is claimed.

The search and comparisons of PS223 apply, with the additional direct comparison of [WC104 §§1–2](wick104.md), [MC105 §§1–2](match105.md), MC106 and P34H above. The summed derivative came from that line of work. The direct fixed-order estimates here use (3), (7) and the two root costs in (12). The [finite controls](physical223a.py) check exponents and color cancellations, without verifying analytic estimates or limits. The obstruction before the improvement in §8 was that the two terms $h$ and $r^{3/2}/h^2$ at $r=R$ balance at $h=\sqrt R$. To improve the power, retain cancellation when differentiating the transported linear term, or change the paths while preserving the signed reflected estimate.

## 8. Further improvement by differentiating the unexpanded force

The two costs in (12) can in fact be avoided. Here is a separate extension, retaining the preceding proof for comparison. For every fixed $\alpha>2$ take
$$
 R=\lfloor\beta^{1/(2\alpha)}\rfloor,\quad \epsilon\le R^{-\alpha},
 \qquad E'_t=R^{-2}+R^{-3/2}/t.
$$
Then (1) holds with $R^{-7/4}t$ replaced by $R^{-3/2}t$, and (14) and the ordered-space consequences hold at this $R$. Constants may depend on $\alpha$. The following changes suffice.

**Initial moments.** In §2 start with $v=\epsilon R$ and write $v=\epsilon R^s$ at a given step. The crude $B=Rv$ can be enlarged to $R^{-1/2}$ if smaller. By (4) a length-$O(R)$ segment costs $O_p(R^{s'})$ with $s'=\max(1/2,s-(\alpha-2))$. The link remainder $\epsilon^2R^2$ is smaller than $\epsilon\sqrt R$. Thus $s'$ replaces $s$ after each step, reaching $1/2$ after finitely many steps independent of $\beta$. Repeating the segment estimate with $d\le CR$ gives the same $\epsilon\sqrt d$ bound. Use $B=R^{-1/2}$ in (3).

**Improved weighted error.** In (9) the last term can be reduced to $\epsilon^3R^2$. For the derivative of the coefficient this was already the estimate. For the field derivative retain
$$
 O_p\big(\epsilon\sqrt R K(i-j)+\epsilon W_{ji}\big)
$$
by the direct and path parts of (2). The second term costs $O_p(\epsilon^3 R^2)$ using (5). For the first,
$\sum_{ij}|w_i w_j|K(i-j)\le C$
by the two Green envelopes and bounded $K*K*K$ from (5) and $K*J_2$. Averaging the centers with bounded absolute first norms preserves the bound. Hence it costs $O_p(\epsilon^3 R^{3/2})$. This change handles both point and averaged residuals.

For $B=R^{-b}$, $1/2\le b\le3/2$, (8)–(9) now give a point bound $O_p(R^{-b'})$ with $b'=\min(3/2,b+1/2)$. The dyadic change costs $O_p(\epsilon\sqrt R(1+RB))$ and so obeys the same bound. Applying (3) twice therefore permits $B=R^{-3/2}$. It follows that $N_u=O_p(E'_t)$ since $\sum |w_i|^2 d_i\le CRt^{-2}$. For a point with the tree rooted **at that point**, $d_i\le C(1+|i-x|)$ gives $\sum |w_i|^2d_i\le C$ and hence $N_x=O_p(R^{-2})$.

The tree change in §5 has first coefficient $O_p(R^{-2})$ and second bounded by a constant times
$$
 R^{-3}t^{-2}+R^{-9/2}+R^{-7/2}/t\le C(E'_t)^2 .
$$
Thus the same final smooth argument proves (11) with $E'_t$ throughout.

**No long path in the derivative at the mark.** Set the root at the mark. Keep the exact form
$$
 N=\langle dB_0,dF\rangle+\sum_e v_e
                     \big((d^*F)^b_e-\epsilon\partial_{e,b}S\big)
$$
from PS223, where $B_0$ is the compact potential in output color $b$, $v=d^* B_0$ in that color and $D=\epsilon\sum v_e\partial_{e,b}$. The derivative of each component $F_i^b$ has no frame term by (13). In the force, the generator at the tail $z$ of $e$ is $G_z^{-1}e_b G_z$. Its $D$ derivative is **exactly zero** since $DG_z=\epsilon g_z e_b G_z$. Thus $D(\epsilon\partial_{e,b}S)$ uses only the incident raw link derivatives with both generators frozen. In particular there are no path sums in this Hessian.

For detail, traverse an incident plaquette from its base. A derivative inserts a signed generator before a forward link or after an inverse link. Transport it to the base by the corresponding prefix. In the rooted frame at that base each transported generator is a signed $\operatorname{Ad}_Q e_b$ for a bounded product of local rooted links. A second derivative at a different edge inserts the second generator in path order. At the same edge it gives the square of the generator, since its own direction is also fixed under the variation. The prefactor $\beta\epsilon^2$ is one. The negative real part of the resulting product of two unsigned transported generators times the face is $1+O_p(\epsilon^2 d_i)$. Indeed the dot product differs from one by half the squared distance, the cross product costs $O_p(\epsilon\sqrt{d_i})$ against $\epsilon F_i$, and $q_i-1=O_p(\epsilon^2)$. Restoring signs gives the two incidence signs. Summing over the second edge with weights $v$ therefore gives $(d^*dv)_e$ up to $O_p(\epsilon^2 d_i K(i))$ near site $i$, with $d_i=C(1+|i|)$.

This leading incidence term cancels in the force difference by (13), and $d(dv)=0$ cancels the leading term in the cube. Consequently
$$
                    D N=O_p\left(\epsilon^2\sum_i K(i)^2 d_i\right)
                        =O_p(\epsilon^2).
$$
The longitudinal part of (13) gives the same accuracy after removing the deterministic constant from $D(F_{\rm mark}^b+X_{\rm mark})$. This replaces §6 completely. The argument of §7 applies with $E'_t$ and error $O_k(E'_t t^{-4k+2})$. At $\alpha=2$ the initial iteration need no longer improve the segment exponent. This iteration alone does not give the endpoint.

## 9. Reaching the fourth root by starting in smaller charts

The endpoint of §8 is accessible using the initial estimates of §2 on **two** length scales. Take
$$
 R=\lfloor\beta^{1/4}\rfloor,\qquad \epsilon\le R^{-2}.
$$
Then (1) holds with the bracket replaced by $(t/R)^2+R^{-3/2}t$, and (14) and all the ordered scalar space conclusions of §7 hold at this $R$. Constants are uniform over the stated laws with the preceding fixed-order inputs.

Indeed let $d=\lfloor R^{2/3}\rfloor$. Apply §2 first at its original radius $\lfloor\beta^{2/9}\rfloor\gg d$. On a local coordinate tree, each segment of length at most $d$ with deterministic bounded weights has norm $O_p(\sqrt d)$ for its sum of rooted fields. Now fix an arbitrary coordinate tree on the large chart. There $V-1=O_p(\epsilon R)=O_p(R^{-1})$ by the elementary product bound. Split a large segment into blocks of length at most $d$, using a fresh local coordinate tree for each. The change between its frames and the large frames, after one common rotation on that block, is $O_p(d/R)$ per site by telescoping the exact neighboring frame relation of PS223 §3. The corresponding error in the sum of fields is $O_p(d^2/R)=O_p(\sqrt d)$ by Hölder and bounded point moments. Each rotated block sum retains its vector norm. Thus the whole large segment costs $O_p(R/\sqrt d)=O_p(R^{2/3})$, without independence between blocks or any choice of their relative rotations. Equivalently, one can subdivide the unit-width strips of the link-peeling argument, using substrip chord lengths and invariance under conjugation.

The linear rooted link expansion has remainder $O_p(\epsilon^2R^2)$, so we have $V-1=O_p(v)$ for $v=R^{-4/3}$. The crude application of (3) gives $B=R^{-1/3}$. Apply the weighted identity (8) **once before** imposing the square-root segment bound on the large chart. Use just $b_i=O_p(v)$ and $D_j^a b_i=O_p(\epsilon v W_{ij})$ in (7). These estimates follow from its proof with $v$ in place of $\epsilon\sqrt{d_i}$, using $\epsilon\le v$. For any point weights the resulting bounds are
$$
 \begin{split}
 \|L_1\|_p&\le C_p(RvB+R\epsilon v)=O(R^{-2/3}),\\
 \|L_2\|_{p/2}&\le C_p\big(v^2\sum |w_i|^2+R(v^3+\epsilon v^2)\big)
                                      =O(R^{-8/3}).
 \end{split}
$$
For the second line the deterministic derivative uses the bounded operator and $\sum |w_i|^2\le C$. Its error is $O_p(v W_{ji})$ and the differentiated coefficient uses the bound just given. Use (5) before the final first norm sum, exactly as in (9). Hence $N_x=O_p(R^{-2/3})$. The dyadic tree change costs $O_p(v(1+RB))=O_p(R^{-2/3})$, summing $sv(s^{-2}+B)$ over the dyadic scales. Now (3) applies with $B=R^{-2/3}$. For **every** segment length $1\le d'\le CR$, (4) gives $O_p(\sqrt{d'})$ since $d'(B+\sqrt v)\le C\sqrt{d'}$. This restores $V-1=O_p(\epsilon\sqrt{d'})$ whenever the local segment lengths are at most $d'$. All applications use only finitely many changes in the required moment order.

We may now enter §8 at its improved weighted error with $\alpha=2$, $B=R^{-1/2}$. In (9) the new last error $\epsilon^3R^2$ is at most $R^{-4}$. Another way to see the needed field derivative bound is to use the exact disappearance of the frame term in $D_i^a F_j^a$. The remaining longitudinal error there is bounded in every fixed norm by $C_p\epsilon^2 R K(i-j)$ by (13), without needing a special tree for that inequality. Its contribution to (9) is at most $C_p\epsilon^4R^3$ by (5). The two improvements of $B$, the tree transfer, the force Hessian at a mark rooted at itself and the last smooth comparison of §8 all apply. The Hessian error $\epsilon^2$ is also at most $R^{-4}$. This proves the endpoint.

In particular the separated scalar sector at $m=o(\beta^{1/4})$ has nonzero limits with a simple time vacuum and zero centered lower edge on the ordered words. At the same radius the [information consequence of PS223](physical223.md#consequence-for-information-bounds) carries over with the same extra hypotheses by its second-difference argument. At $t=jb$ with $b=\lfloor c_*R\rfloor$ and $j=1,\ldots,5$, the relative errors before invariant subtraction are now $O(c_*^2+R^{-1/2})$. This is a control on a fast running, far from the proposed $\beta_m\asymp\log m$. It neither decides the edge on that tuning nor identifies a total Yang–Mills continuum theory. The longer MC106 result retains its separate assumptions.

**Decision.** The stalled initial exponent at $\alpha=2$ is removed. The term $\epsilon^2$ in the point Hessian and the retained scalar correction can each cost the full smooth square at $t\asymp R$. For a longer comparison estimate their **centered exterior projections** or derive a cancellation between the two before taking absolute norms. In parallel keep the true late-row upper of [GP223](pilot223.md) and the temporal order warning of [FP223](fraction223.md).
