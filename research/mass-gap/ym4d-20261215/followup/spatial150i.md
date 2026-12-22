# SP150i. Uniform spectral estimates for spatial sums on the infinite lattice

22 December 2026 UTC. OpenAI Codex. Working argument. In addition to [CS150i](sum150i.md), [LC150i](cut150i.md) and [BH150i](beyond150i.md), use the local reflection result [QR129i (1)](rigidity129i.md) and the finite factorial estimate [IM148i §3](moment148i.md). Independent review of these inputs and this argument is open.

## 1. Statement and limits

Take any fixed $\beta\ge1$. On spatial cubes $s\to\infty$ take the ordinary projected Wilson **ground law** on infinite lattice time. Pass to any subsequential limit on all local links. The order is ground state first, spatial limit second, and only then allow $\beta$ to change. Put $P_p=\beta(1-\operatorname{ReTr} U_p/2)$ and
$$
 F=a_0+\sum_p a_pP_p,\qquad W=\sum_p|a_p|^2,\qquad
                    d(x)=(1-x^2)^4.
$$
Use arbitrary finite complex sums of distinct positive spatial plaquettes. Write $\mu_F$ for the positive measure with
$$
         \int e^{-lu}d\mu_F=E[\overline{F(X_0)}F(X_l)]\qquad(l=0,1,\ldots).
$$
Indeed at finite side this is the vacuum column of LC, with $R=T/\lambda_0$ and $e^{-u}$ its spectral variable. Push forward to $[0,1]$ and use convergence of polynomial moments including order zero. The estimates below exclude mass at $x=0$ ($u=+\infty$). No uniqueness of the infinite-volume state or its vacuum is assumed.

With absolute constants $c,\theta>0$, $D>4$ sufficiently large and $K<\infty$, uniformly over **all** supports and coefficients,
$$
 \boxed{\begin{split}
 \int_{0\le u\le c\beta} d(e^{-u})^2 e^{2u}\,d\mu_F
       +\int d(e^{-u})^2 e^{(1+\theta)u}\,d\mu_F &\le K W,\\
 \int d(e^{-u})^2 e^{2a u}\,d\mu_F &\le e^{K_a\beta}W\qquad(0\le a<5/4),\\
 \int_{[4\beta,D\beta]}e^{2u}\,d\mu_F &\ge e^{(8-o(1))\beta} W
                            \qquad(\beta\to\infty).
 \end{split}}                                                               \tag{1}
$$
The filter in the first two lines is bounded below by a positive constant at $u\ge1$. It can be omitted on replacing $W$ there by $E|F|^2$ and changing constants, by §5. The estimates apply, for example, to unit Euclidean norm Fourier sums in boxes increasing arbitrarily fast with $\beta$. The lower in CS on a finite band required a bound on the count. Here that restriction disappears in this order of limits.

## 2. A summable bound for time differences

The limiting law is stationary and reflection positive across all integer translates of the planes $x_j\pm t=0$. In fact each finite-side ground law on a bounded window is a limit of ordinary tori by positivity and compactness of the transfer with simple top. Approximate increasing windows along the subsequence by taking the time period arbitrarily large after fixing the side. QR129i (1) on the resulting ordinary tori, first for any fixed window and then increasing its approximation radius, gives the reflection statements. Use the signed coordinate permutations of the Wilson model and the same theorem in each orientation. This is a use of the **local** assertion of QR. A diagonal cut on a finite ordinary torus need not close without translation.

Here is the consequence we need. For bounded local functions $f,g$ each supported within a fixed radius of its indicated center, with spatial separation $r$ in maximum norm and central time displacement of bounded size, write $\tau_v$ for translation of the second function by $v$. Then
$$
 \left|E\,\overline f (I-\tau_{2e_t})^8 g\right|
          \le C(1+r)^{-4}\|f\|_2\|g\|_2 .                                     \tag{2}
$$
The constant can depend on the support radius and time bound. To prove this choose the signed spatial axis $e_j$ in the direction of a largest displacement. Write $\tau_{2e_t}=UV$ with $U=\tau_{e_t+e_j}$ and $V=\tau_{e_t-e_j}$. Expand by $I-UV=(I-U)+U(I-V)$. In each term keep at least four differences of one kind and expand the other factors as bounded translations. Reverse a negative spatial direction by $I-V=-V(I-V^{-1})$. The retained differences now move normally to a diagonal plane separating the supports with distance at least $c_1r$ to spare, for $r$ large.

For clarity, in the reflection inner product $E\,\overline{\Theta f}\,g$ on a positive half, a translation $S$ by the integer inward normal (one step on both axes) is a positive self-adjoint contraction. Symmetry follows by reflection. The form at one step is nonnegative by reflection about the next integer plane, applied to the translated function. The seminorm of each inward translate is at most the raw second norm by Cauchy. Iterating $\|S h\|^2\le\|h\|\|S^2 h\|$ gives contraction, including preservation of nulls. Complete after quotienting. In the pairing in (2) reflect the first function and take out $l\ge c_2r$ inward normal steps from the second, leaving its support inside the half. Bound the intervening operator by
$\sup_{0\le z\le1} z^l(1-z)^4\le C(1+l)^{-4}$.
Cauchy handles bounded $r$. This proves (2) using only **one** diagonal normal at a time.

Use the following application with fixed finite coefficient support as $s\to\infty$. Let $Q_p$ be a local row operator preserving vertex invariance, and $\Omega$ the finite unit ground vector. Suppose
$$
       \|Q_p\Omega\|\le M
$$
and for sufficiently separated patches the pairing
$\langle Q_p\Omega,R^l Q_q\Omega\rangle$ for $l=0,2,\ldots,16$ is a ground-law expectation of two fixed local crossing functions of second norms at most $M$, the second translated in time by $l$. Their orientations are fixed throughout. Then
$$
 \limsup_{s\to\infty}
 \left\|d(R)\sum_p a_p Q_p\Omega\right\|^2\le C M^2 W                           \tag{3}
$$
along this limit. Indeed expand $d(R)^2$ for each separated pair and use (2) in the limit. Only a bounded number of pairs per row require the original norm bound. Sum by $2|a_pa_q|\le |a_p|^2+|a_q|^2$ since $(1+r)^{-4}$ is summable on the spatial lattice. This step incurs no volume factor. All crossing functions used below are continuous and bounded at fixed parameters.

Two conventions for obtaining the crossing functions will be useful. Ratios are to the original one-step kernel with the temporal links gauged to identity on that step. Restoring the temporal links by transport gives a function of the local links. The remaining powers carry the vertex projection. One may verify both conventions with the long-circle trace
$\operatorname{Tr}(Q_p^* T^l Q_q T^{t-l})/\operatorname{Tr}T^t$
and then take $t\to\infty$ at fixed side.

* With **inside** crossings use the ratios from $Q_p^*T$ on $(0,1)$ and $T Q_q$ on $(l-1,l)$. At $l=0$ commute $Q_p^*$ past $Q_q$ on disjoint supports. The same two functions then occur on $(0,1)$ and $(-1,0)$. This follows by inserting the two adjacent steps from the complement on either side of $Q_q Q_p^*$.
* With **outside** crossings use $TQ_p^*$ on $(-1,0)$ and $Q_q T$ on $(l,l+1)$. This works also at zero without commuting, since the complement contains both steps.

The two designated temporal edges per site form a forest on a sufficiently long circle. All operators here have smooth kernels after the indicated composition, or act on the smooth transfer vectors as in LC. Taking the trace limit in these formulas is justified by factoring smoothing steps from the long side and isolating the simple top. In the first convention at zero use commutation only for the separated terms.

## 3. Uniform bounds on a low band and beyond a half step

Write $B_p=T^{-1}P_pT$ and split it on the output row into $Q_p=\chi_p B_p$ and $J_p=\zeta_p B_p$ as in LC. For $Q_p$, the inside ratio of $TQ_p$ equals the uncut $P_p$ on the opposite end minus the exceptional crossing of LC (8). It has second norm at most $C$. The exceptional ratio itself has second norm at most $C e^{-\sigma\beta}$ with some $\sigma>0$. Indeed square LC (8), use a sufficiently small positive exponential of the marked costs to bound the indicator, then take $\varepsilon$ small before applying TM138. These estimates concern the actual unmodified Wilson law. The single-vector bound for $Q_p$ is LC (2), and that for $J_p$ follows from BH (2) at one.

Apply (3) first to $Q_p$, then to $J_p$. For $R^{1/2}J_p$ use instead the pairings at lags $1,3,\ldots,17$. At lag one both adjoints act on one crossing. For disjoint and sufficiently separated supports the crossing ratio is the product of the two single exceptional ratios by tensor factorization, exactly as in BH §3 but with the two actions on **different** patches. The two functions are still the same translated ones. For nearby pairs use BH (2) at a half step. Thus, writing $Q=\sum a_p Q_p$ and $J=\sum a_p J_p$,
$$
 \begin{split}
 \limsup\|d(R)Q\Omega\|^2&\le C W,\\
 \limsup\|d(R)J\Omega\|^2&\le C e^{26\beta}W,\\
 \limsup\|R^{1/2}d(R)J\Omega\|^2&\le C e^{-\sigma'\beta}W .
 \end{split}                                                                 \tag{4}
$$
At each side $d(R)F\Omega=R d(R)(Q+J)\Omega$. On $u<c_3\beta$ the second squared contribution to the full inverse is bounded using the last line times $e^{c_3\beta}$. Take $0<c_3<\sigma'$. For the uncut estimate interpolate the last two lines on $J$ as in BH §4 and use contraction on $Q$. Pass by nonnegative lower semicontinuity, shrinking $c_3$ to obtain a closed cut. This proves the first line of (1).

## 4. Removing the count restriction on the upper tail

We give the additional argument since Cauchy over the individual plaquettes would lose the support size. On the fixed set $S_p$ of all links in the thirteen faces let $C_*$ be the product convolution. Use the local operator
$$
     E_p=D^{-2}G_p D^2,\qquad B_p=D E_p D^{-1}
$$
as in IM §2 with the scaled cost in place of the half trace. All faces missing the four marked links cancel. Decompose $E_p$ into blocks $E_{ij}$ between product harmonic labels $j$ on $S_p$ and $i$ there. These labels include the degrees on each link, with the whole corresponding harmonic spaces retained. Write $c_i,c_j$ for the positive product convolution eigenvalues and $b_{ij}=\|E_{ij}\|$. For a fixed orientation use the same label order at every translate. One can treat the three orientations separately and then use Cauchy. Normalized Haar is used everywhere.

For each block put
$$
 U_p=D E_{ij}D^{-1},\qquad
 V_p=D^{-1}(c_j/c_i)E_{ij}D,\qquad
              U_p T=T V_p=D E_{ij} C D .                                       \tag{5}
$$
Here $V_p$ denotes an operator only in this section. The multipliers involving $D$ cancel outside a fixed enlargement of $S_p$. All maps preserve gauge invariance because the projections to whole harmonic spaces commute with both left and right translations. The common crossing ratio in (5) has sup norm at most
$$
       M_{ij}=e^{C\beta}(1+|i|+|j|)^k b_{ij} c_j .                               \tag{6}
$$
Indeed the kernel of the block is bounded by its norm times the square roots of the two harmonic dimensions, by the constant diagonal of each projector. The dimensions are polynomial in the total degrees $|i|,|j|$. Divide only by $C_*$, whose minimum is at least $e^{-C\beta}$. Since $\Omega>0$, the outside formula $U_p\Omega=\lambda_0^{-1}U_p T\Omega$ gives $|U_p\Omega|\le M_{ij}\Omega$ pointwise. For $V_p$ the operator norm is at most $M_{ij}/c_i$, increasing $C$ by a fixed amount for the bounded patch weights.

Use (3) on $U_p$ with outside crossings and on $V_p$ with inside crossings. The bound $M_{ij}/c_i$ covers the common ratio too. Since $U_p\Omega=R V_p\Omega$, spectral interpolation gives, for $0\le\alpha<1/4$,
$$
  \limsup_s \left\| R^{-\alpha} d(R)\sum_p a_p U_p\Omega\right\|
                     \le C M_{ij} c_i^{-\alpha}\sqrt W .                         \tag{7}
$$
Both endpoint norms are for the same sum. Individual labels and coefficients stay fixed in (7).

Here $\sum_{ij} M_{ij}c_i^{-\alpha}\le e^{C_\alpha\beta}$. In detail, use [IM (6)–(7)](moment148i.md) with input degree $d_0=|j|$ and combined Taylor order $r$ from the two local exponentials. The identity term of $G_p$ is easier and the extra $\beta$ is absorbed. Output degree is at most $d_0+4r+4$. The shift and Taylor bound before convolution powers is $e^{C\beta} C^{d_0+r+1}\beta^r/r!$. Since $c_j\le c_j^{\alpha+1/4}$, the sum at these orders including all block counts, kernel dimensions and $c_i^{-\alpha}$ is bounded by
$$
      e^{C\beta} C_\alpha^{d_0+r+1}
      (\beta^{d_0}/d_0!)^{1/4}(\beta^r/r!)^{1-4\alpha}.
$$
All counts are polynomial at fixed patch size. Sum as in IM. At each side the expansion on $\Omega$ gives $B_p\Omega$ by applying $B_p T=D E_p C D$ to $\Omega$ and dividing by $\lambda_0$. Convergence also follows by (6) and the convergence of the smooth expansions on the finite box. For the passage through the limsup, tails for the fixed finite coefficient support are bounded at **every** side by $\sum_p|a_p|$ times the summable block tail, using the individual vector bounds before (7) and interpolation. Take the label truncation to infinity after applying (7) on finite lists. Closedness of the inverse or finite spectral testing justifies the resulting norm estimate. Thus
$$
        \limsup_s\|R^{-1-\alpha}d(R)F\Omega\|^2
                             \le e^{C_\alpha\beta} W .                           \tag{8}
$$
Lower semicontinuity proves the second line of (1), using monotonicity for the remaining powers.

Finally at each **finite** side the signed second difference of CS §2 is at least $e^{(8-o(1))\beta}W$. The contribution through $4\beta$ costs at most $C e^{4\beta}W$ by CS §4. On $u>D\beta$ charge (8) at $\alpha=1/8$, where the filter is bounded below, to get a limsup at most $C e^{(C_{1/8}-D/4)\beta}W$. Fix $D$ sufficiently large, independent of support. The integral on the closed remaining band with the bounded weight there is upper semicontinuous under convergence of the measures, so its **lower** passes to the limit. This proves (1).

## 5. Normalization by the actual variance

For completeness there is an absolute $c_4>0$ such that
$$
             E|F-EF|^2\ge c_4 W .                                               \tag{9}
$$
This holds even on the ordinary finite circles of CS. Color the spatial plaquettes by a bounded number of colors so each class has disjoint active sets with no face meeting two in links. Greedy coloring suffices by bounded incidence. Choose a class carrying at least a fixed fraction of $W$. Condition on the exterior of all its active four-link sets. The conditional law factors over these sets. Other spatial plaquettes each use at most one link of one set. Thus in each conditional summand the only term involving two different active variables is $a_p P_p$.

For that patch use two adjacent edges in the oriented plaquette product. Change the first by right multiplication by $q=\exp(\mathbf i b/\sqrt\beta)$ and the next by left multiplication by the same $q$, where $\mathbf i$ is a unit imaginary quaternion and $b>0$ is a small fixed constant. Use inverses accordingly on stored links. In the mixed difference using both changes, each single change and neither, the middle insertion in the product is
$(q-1)^2=-4\sin^2(b/(2\sqrt\beta))q$.
On the event that all six incident face costs on each of these two links are at most $K_0/\beta$, the real part of the original product is at least $1-K_0/\beta$. The insertion of one $q$ changes it by at most $b/\sqrt\beta$. For fixed sufficiently large $K_0$ the event has probability at least $1/2$ by TM, and for sufficiently large $\beta$ the mixed difference has absolute value at least $c_b |a_p|$. Each of the changes preserves row Haar and the exterior. On this event the full action changes by at most an absolute constant, by the chord triangle inequality on the incident faces. Consequently the integrated squared difference on the event is at most a constant times the expected conditional variance of this patch summand. Indeed subtract its common conditional mean at all four evaluations, apply Cauchy and change variables back in each integral. For $\beta$ in the remaining compact interval use instead an event with original marked half trace at least $3/4$. It has uniformly positive probability by conditional Haar comparison on one link, and the cost of each change is bounded on the whole space. This proves (9) by summing conditional variances and taking limits.

For $0\le u<1$ bound the unfiltered integrals directly by the raw norm times an absolute constant for the indicated range of powers. Elsewhere use (1) and (9). The relative estimates concern one lattice-time move. Arbitrary weights on elementary spatial plaquettes still span only a part of the row space. Neither (9) nor the positive high band excludes additional spectrum arbitrarily close to zero.
