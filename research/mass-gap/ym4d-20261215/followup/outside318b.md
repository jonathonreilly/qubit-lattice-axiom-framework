# SH318b. An inverse square root bound on the Wilson exchange cost up to logarithms

31 December 2026 UTC. Supplement to [SH318](outside318.md). [Exact finite checks](outside318b.py). Use the notation and numbering of that note, including its ordinary normalized isotropic four-dimensional SU(2) transfer, probability Haar, both spatial halves and integrated time links. Take stationarity in time first. Keep the full invariant row space. In particular $V=s^3$, $n=j+1$ and $[\cdot]_p$ includes the full weight $w=|f(X_0)-f(Y_0)|^2/2$ of two independent starts for every real centered unit in $P\ge1-\beta^{-12}$. The symbol $\lesssim_*$ allows fixed powers of $1+\log\beta$. The argument depends on the proofs used in SH318 as specified there, with the scale changes justified below.

## 7. Reaching every exponent below one half

On the same assumptions, now using [PR176i (1)](perimeter176i.md) through order 32, replace the scales by
$$
 k=\lfloor\beta^{1/4}\rfloor,\qquad W=\lceil\sqrt k\rceil,\qquad
 L=2^{\lceil\log_2\sqrt{\beta k}\rceil},\qquad s\ge128 L
$$
and still take even $s$. For sufficiently large $\beta$ and absolute $C,D$,
$$
          1-\rho_1\ge\exp[-CV(1+\log\beta)^D/\sqrt\beta].               \tag{8}
$$
This bound transfers to normalized centered survivors after every wait as in SH318 §1. In particular it applies at $\beta\asymp\log m$ on all sufficiently late even physical seed sides. It still vanishes in the spatial limit. Here are the changes to §§2–5.

### A common frame with eighth moments

Use the same [SG296 §2](shift296.md) patches, bumps $\eta_i$ and locally normalized frames $B_i(x)$ as in [CF300 §1](frame300.md), with PR176i through order 32. For a spatial rectangle with longer side $a\le16L$ and chord $D_0$, choose an even separation $l$ just above $\sqrt{16L}$ with a fixed margin. As in SG296 §1 the thickened rectangles are disjoint and
$$
 \frac{\operatorname{Tr}[(D_0^{16}P^lD_0^{16})^N]}{\operatorname{Tr}(P^{lN})}
       \le [C(a/\beta)^{16}]^N.
$$
Take $N$th roots and $N\to\infty$ at fixed parameters. Invert $P^{l/2}$ on the band at bounded cost since $l\beta^{-12}=o(1)$. This gives $\|D_0\|_{32}\le C\sqrt{a/\beta}$ under every such squared unit. The alternating time-by-run tests in SH318 §2 still use the shorter prescribed moments. For a straight run $P$ of length $R\le k$ from $u$ to $v$ inside a patch,
$$
 \|B_i(u)P-B_i(v)\|_8\lesssim_* \sqrt{R/\beta}.
$$
Indeed CF300's sorting argument works in order 32 before local normalization. The exception at either endpoint costs probability $O_*((L/\beta)^{16})=O_*(\beta^{-6})$ and the chord is bounded. For any coordinate-order run of total length $O(L)$ in a patch, the probability of exceeding any fixed tolerance in this comparison is likewise $O_*(\beta^{-6})$ by comparison through the common root. Use the vacuum or the squared band unit throughout.

Change the final combination of patches. With $Z_i$ in the unit four-ball set $M_x=\sum_i\eta_i(x)Z_i B_i(x)$. Choose a small fixed $u_0>0$ and a maximal set of vertices separated by $\epsilon u_0 L$ in maximum distance with fixed sufficiently small $\epsilon>0$. This is a net of covering radius at most $\epsilon u_0 L$. Use independent uniform $Z_i$ first. At a net point the probability that $|M_x|\le4u_0$ is at most $(4u_0)^4$ conditionally on the field by the coefficient one. Each event shares variables with at most $C(\epsilon u_0)^{-3}$ others. Indeed the net points sharing any of these variables are within $O(L)$ and the packing bound is three-dimensional. With $\Delta_0$ the degree bound and $z=1/(2(\Delta_0+1))$, $(4u_0)^4\le z(1-\Delta_0 z)\le z(1-z)^{\Delta_0}$ for sufficiently small $u_0$. The Erdős–Lovász local lemma as proved in [GB296 §2](glue296.md) gives coefficients avoiding all these events. Select the first rational tuple in a fixed enumeration in the open balls meeting the strict inequalities, a measurable choice from the initial row.

At an arbitrary fixed vertex $x$ compare to a nearest net point by its coordinate-order transport. The change of the bumps sums to at most $C\epsilon u_0$, including one-sided bumps. For terms with both bumps positive the path is in the patch. The remaining cost is at most a sum of boundedly many local chord discrepancies above because $|Z_i|\le1$. Take $\epsilon$ small enough for the bump cost to be below $u_0$. Thus $|M_x|<u_0$ has probability $O_*(\beta^{-6})$. No union over the whole row is taken. Normalize $M$ pointwise, using the identity at zeros. The choice uses only the initial row. It need not be equivariant, since each frozen frame acts by an exact gauge on the entire path and the readings are pointwise invariant. On each straight run the endpoint discrepancy has eighth norm $O_*(\sqrt{R/\beta})$ by the same local estimate, the bump cost $O(R/L)$ and Lipschitz normalization outside the two exceptions. This also applies in the paired weighted norm by domination.

### Smoothed shifts

Let $A$ denote the uncorrected initial imaginary field in the new frame. The preceding argument gives $[1-U]_8\lesssim_*1/\sqrt\beta$ for those initial links $U$, and hence
$[U_R A]_4\lesssim_*1/\sqrt{R\beta}$ for $R\le k$ by CF300 (3) with eighth moments. The potential correction in CF300 (4)–(5) keeps the same initial eighth bound up to logs and has fourth-norm linearization error $O_*(k/\beta)$. In particular $[U_R A_0]_4\lesssim_*1/\sqrt{R\beta}$ also holds after correction, by commuting the averaging convolution with $I-P_L(I-S_k)$ of fourth-norm operator bound $O(\log(2k))$ and adding $O_*(k/\beta)$. The estimates of §2 still hold with logarithms allowed throughout, including (3) since $k^4\le\beta$. In (3) use the improved estimate for the correction before projecting, as in SH318 §2. The potential there has second norm $O_*(\sqrt{k/\beta})$, so the error in the initial linearization has $L^{4/3}$ norm $O_*(\sqrt{k}/\beta)$.

We claim
$$
     [h_j]_4\lesssim_*1/\sqrt{n\beta},\qquad
     [\nabla_{\rm sp} h_j]_2+[\nabla_{\rm sp}Q A_0]_2
           \lesssim_*1/(n\sqrt\beta),                              \tag{9}
$$
with $\nabla_{\rm sp}$ any unit spatial difference. For the first bound set $Q_k=P_L(I-S_k)$. The leading frame term is $(I-Q_k)A=S_k A+(I-P_L)(I-S_k)A$. After applying $H_j$, the first part costs $O_*(1/\sqrt{k\beta})$, and this also bounds the propagated error by the logarithmic norm of $H_j$. On the second use the scalar heat in the walk representation and the $O(\log(2k))$ projection bound. The same recurrence as in §3 with $U_R A$ in place of the square average gives
$[e^{-u\Delta} A]_4\lesssim_*\beta^{-1/2}((1+u)^{-1/4}+k^{-1/2})$.
Indeed telescope the averaging displacements of length at most $3R$ after half the heat time, choosing $R$ a small multiple of $\sqrt u$ up to $k$. Apply the exit estimate of §2 at $p=1/4$, whose integral proof is unchanged. For the second bound of (9), a spatial derivative on the transverse part is controlled in second norm by the full curl. The longitudinal initial term has multiplier $P_L S_k$ before the error, and a derivative on $S_k$ costs $C/k$ by telescoping an average. The error $O_*(k/\beta)$ fits $O_*(1/(k\sqrt\beta))$, since $k^2\le\sqrt\beta$. These bounds apply also to $Q A_0$ since $Q$ kills the transverse part and contracts in second norm.

All corrected framed links through time $k$ have eighth-norm chord to one $O_*(\sqrt{k/\beta})$. Thus $[U_W A_j]_4\lesssim_*\beta^{-1/2}$ by the corrected initial average, temporal product change $O(\sqrt{k/\beta})$ and per-link linearization error $O_*(Wk/\beta)$. It follows that $[\nabla_{\rm sp}S_W A_j]_4\lesssim_*\beta^{-1/2}/W$. For $1\le R\le W$ we also have
$$
 [e^{-R^2\Delta}B A_j]_4\lesssim_*\beta^{-1/2} R^{-1/2},\qquad
 [B A_j]_4\lesssim_*\beta^{-1/2}.
$$
Indeed repeat the last bullet of §3 now in order four. The square error is $O_*(k/\beta)$ by eighth moments, giving an additive cost $O_*(W k/\beta)$ which fits even at $R=W$. The unsmoothed estimate follows from the same integral starting at zero. In particular $[(I-Q)A_j]_4\lesssim_*\beta^{-1/2}$ since $I-Q=B+S_W$. The middle line of SH318 (4) is no longer needed.

### Paying the signed remainder

In §4 all direct costs fit $O_*(\beta^{-1/2})$ using (9) on the two shift factors in $|F|D_h^2$. In fact $\beta[F]_2[D_h]_4^2\lesssim_*1/(n\sqrt\beta)$, and $k^2/\beta\le\beta^{-1/2}$. For each type $[G_j]_2\lesssim_*1/(\beta\sqrt n)$ by (2), (9) and the earlier fourth moments. In WT300 (7) keep the same test $\chi$ for **all** $t<j$. The differentiated-test estimate $O_*(W k^{3/2}/\beta)$ already fits. For the tangent error, sum over $t$ before taking absolute values. This is possible because $G_j$ uses the later row $j$ and both starts, with no dependence on the index $t$ of the variation. Each component pairs $\chi$ against a fixed bilinear expression in
$$
              \sum_{t<j}(x_{t+1}-x_t)\otimes(x_{t+1}-1).
$$
Its second norm is $O_*(n/\beta)$. Indeed on any interval $[a,b]$ subtract $x_a$ in the second factor. On splitting the interval at $c$ the difference from the sum of the two smaller expressions is exactly $(x_b-x_c)\otimes(x_c-x_a)$. Each increment has fourth norm $O_*(\sqrt{(b-a)/\beta})$ by shifting the squared band weight to the earlier row as for the temporal differences in §2. Indeed the increment norm is unchanged by a common frame, and the error in the bounded fourth moment is $O(\sqrt k\,\beta^{-6})$ by Cauchy before applying the unprojected increment estimate of [HS300 §2](switch300.md). Bisect to singletons, paying $O_*(n/\beta)$ at each depth and the same on all singletons. Reinstating $x_0-1$ costs $O_*(\sqrt n/\beta)$. Thus the tangent cost is $O_*(W k^{3/2}/\beta)$ by $[\chi]_2\lesssim_*W/(\beta\sqrt n)$ and fits (8). The remaining type I estimate is unchanged.

In type II first pair with $R_j=S_W A_j+Q A_0$. Replace $\operatorname{Im}F$ by $d A_j$ at total cost $O_*(k^2/\beta)$ by orders $2,4,4$ on the local squared chords, shift and $R_j$. Since $dA_j=d(I-Q)A_j$, move the unit difference onto the product of the shift and $R_j$. A derivative on the shift or $Q A_0$ costs $O_*(1/(n\sqrt\beta))$ by (9) and orders $2,4,4$, with the undifferentiated factors bounded in fourth norm by $O_*(\beta^{-1/2})$. On $S_W A_j$ use its fourth-norm derivative bound and $[h_j]_2$ at cost $O_*(\sqrt{k/\beta}/W)$.

For the $B A_j$ pairing at $1\le j<k$ use (6) with $r$ replaced by $R=\min(j,k-j)^{1/4}$. There is no shifted spatial face at the unchanged time zero. A single endpoint term, if included, costs $O_*(1/\sqrt\beta)$ by the fourth norms. The time weight on all noninterior indices in the integral is $O(e^{-cR^2})$ by the jump count for large $R$, trivial at bounded $R$. Since $[B A_i]_4\lesssim_*\beta^{-1/2}$ uniformly after zero extension, this part costs at most $C_*\beta^{-1/2}\sum_j R^2 e^{-cR^2}/\sqrt n$. This sum is bounded uniformly in $k$ by summing separately on either half. The interior action error costs at most $C_*\sum_j R^2 k/(\beta\sqrt n)\le C_*\sqrt k\, k^{3/2}/\beta$ by the new $[G_j]_2$ and the old $[E_i]_2\lesssim_* k/\beta$. The differentiated contribution of SH318 (7) costs $O_*(\sqrt k\, k/\beta)$.

In the first term of (6) again replace $\operatorname{Im}F$ by $d A_j$ at cost $O_*(k^2/\beta)$. The $dS_W A_j$ part fits by its derivative bound as before. For each time $i$ in the heat average it remains to pair
$$
           h_j\, \nabla_{\rm sp} Z_j\quad\text{against}\quad K^2 Z_i,
 \qquad Z_i=B A_i,\qquad K=e^{-R^2\Delta/2}
$$
componentwise with possible fixed local translations. Move one $K$ to the first factor by self-adjointness. Its main term $h_j \nabla_{\rm sp}K Z_j$ costs after action scaling and pairing with $K Z_i$ at most $C_*/(\sqrt{n\beta} R^2)$ by (9), the $R^{-1/2}$ bound on both smoothed links and $C/R$ for one derivative after splitting the heat once more. At bounded $R$ the unsmoothed fourth bound suffices. The total is $O_*(\beta^{-1/2})$, since $\sum_{1\le j<k} (n\min(j,k-j))^{-1/2}\le C\log(2k)$. With $h_j$ acting by multiplication the commutator satisfies
$$
 [[K,h_j]\nabla_{\rm sp} Z_j]_{4/3}
       \le C [\nabla_{\rm sp} h_j]_2[Z_j]_4
$$
using the sum over all three first differences on the right.
Indeed the convolution kernel has factor $h_j(y)-h_j(x)$. Sum by parts in $y$, moving the derivative from $Z_j$ onto this product with the kernel. A difference of $h_j$ costs its second norm by Hölder and translation invariance of the **summed** norm. For a difference of the kernel, telescope the other factor over the displacement. The kernel of $K$ lifted to the infinite lattice has first differences of bounded weighted first norm with weight $1+|y-x|_1$. To see this, write its displacement as the difference of two independent triples of Poisson counts of parameter $u=R^2/2$. Shifting one count changes its mass by the factor $N/u-1$ up to sign. Apply Cauchy, using $E(N/u-1)^2=1/u$ and second moment $O(1+u)$ for the weight. Projection to the torus cannot increase this cost. This proves the commutator bound, whose pairing with $K Z_i$ costs $O_*(\beta^{-1/2})$ after summing by (9). Fixed translations commute with the heat and do not change any of these estimates.

### Result and cost

Combining gives $E_w J/V\lesssim_*\beta^{-1/2}$. By HS300 (8) the one-step loss is at least $(2k)^{-1}\exp(-E_w J)$ on the indicated band. Its complement already loses at least $\beta^{-12}$. The side bound absorbs both polynomial costs in the exponential. This proves (8) and excludes $g=\exp(-V\beta^{-a})$ for every fixed $a<1/2$. The sign with $a=1/2$ still fits, as do the gapped sign and massless oscillator of §6. The volume factor remains unchanged. In particular the oscillator with ratio $e^{-2\pi/s}$ has norm ratio tending to one after $M/m\to A>0$ when $s/m\to\infty$, whereas the ratio $e^{-1/m}$ gives $e^{-A}$ in the same test.

**Decision.** The test now excludes $g=\exp(-V\beta^{-.49})$ but does not give a positive physical edge. A further gain needs the signed terminal pairing at longer scales and control of the total cost after irrelevant terminal data are integrated out. The unselected vacuum and nontrivial interacting identification remain open. Method references are those in SH318 §1 and GB296 §2. Main and open PR searches for Wilson dyadic area, heat commutator Wilson and Lovasz frame denominator found no matching result. The diagnostic exercises the discrete summation by parts, the dyadic identity, the power balances and local lemma parameters. Neither the imported steps nor the supplement have independent verification.
