# VC45. Projecting a spatial cut and retaining small overlaps

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, vhcheck45. Same-family probe of [VH45 §§1–4](visible45.md) under its hypotheses. No independent verification. I use the ordinary isotropic pure Wilson SU(2) law, probability Haar, half trace, finite positive coupling, an even spatial cube of side $n$ and stationary time taken infinite first. See [TR42 §1](tensor42.md), [GA30.3](activation30.md) and [LC43 §1](liftcheck43.md) for the inputs.

Use VH45's spacing $1/m$, $L=n/m$, $u\ge1$ integral, $T=2u/m$, $Q=\max(1,L/(1+T))$, $E\ge0$, $h=\log\operatorname{Tr}\Pi_0 R^{2u}$ and $W=\|1_{[0,E]}(-m\log R)g\|^2$. All heat powers in the twist comparisons are positive integers. With the same support margins $L\ge C_A$, the second inequality of VH45 (3) improves to
$$
 LW^{5/4}\le C_A\left[h+\frac{\log4}{Q}
                             +\frac{e^{TE}h}{Q^2}\right].             \tag{1}
$$
Here the bounded gauge-invariant signs have means from a single normalized second difference, with the local supports of VH45. If the mark has the three normalized spatial second differences $G=\Delta F$, $|F|\le1$, as in the calibration, the following two estimates hold even at arbitrarily small $W$:
$$
 h\ge\log(1+c_A L^3 W e^{-TE}),\qquad
 h\ge c_A L W^{5/4}\min(1,Q^2e^{-TE}).                              \tag{2}
$$
All three bounds hold with VH45 (4) in place of $W$. The single difference condition alone is used in (1).

## 1. A price per split instead of per gap

Use the sign record in VH45 (5) in an original time slab of width $w<n/2$. A common time translation of the whole record is free. For a split into $p\ge2$ successive slabs perpendicular to $x$, leave at least $2u$ empty steps in every gap. In original time write $P_x=(1+S_x)/2$ for projection onto even parity under the flat $x$ flip. Write $Z'=\operatorname{Tr}P_xR^n$. Use the auxiliary probability on the slab given by the normalized $P_x$ trace, with both closures away from the record. The two positive Wilson integrals have respective coefficients $1/2$ before normalization.

Let $P$ be the actual stationary law and $Q'$ this auxiliary marginal. For any bounded real gauge-invariant and flat-invariant slab reading $f$ and its normalized insertion $K_f$,
$$
 |Pf|^2\le\|K_f R^{n/2-w}P_x\|_{\rm HS}^2
          =Z' Q'_{\rm full}(f\,\theta f)\le Z' Q'(f^2).
$$
The vacuum is in the projection. The square places the two copies on opposite halves reflected about their shared endpoint, with the flip at the far seam. The reversed copy has the same square integral by reflection, using $P_x^2=P_x$ and commutation with the insertion. Each local reading is invariant under a flat sign in its box because the restricted sign is a vertex gauge there. Products retain invariance even when their union spans a cycle. Use strictly interior supports by increasing the slab width within the available margin. For the induced sign laws, the squared density integral is at most $Z'$ by duality and conditional contraction for private coins. Hence $D(P_{\rm signs}\Vert Q'_{\rm signs})\le\log Z'$.

Rotate the ordinary four-cube so $x$ becomes time. For each prescribed word $a$ let $K_i(a_i)$ be the group insertions of its conditional probabilities, with kernels relative to the ordinary Perron probability and normalized by the ordinary top to the group width. They are pointwise nonnegative and sum over $a_i$ to $R^{\ell_i}$ for width $\ell_i$. The rotated transfer is the same up to relabeling. Put
$$
 B(a)=\prod_{i=1}^p K_i(a_i)R^{g_i},\qquad g_i\ge2u .
$$
For each of the three transverse flips the group kernels commute with it. Indeed simultaneous application at both ends is a change of variables by the flat sign throughout the slab, which acts as gauge on each individual local mark. This includes the former time direction, since all supports have small temporal width. The $0x$ twist is unchanged by exchanging the two axes. Choose its $x$ seam in an empty group gap and the other seam outside the original time record. These two choices specify the same plane of negatively signed mixed plaquettes in either orientation. With $S'_0$ now the flip in the former time axis,
$$
 Z'Q'_{\rm signs}(a)=\tfrac12\operatorname{Tr}[(1+S'_0)B(a)]
             \le 4\operatorname{Tr}[\Pi'_0B(a)] .                   \tag{3}
$$
Indeed the two terms on the left occur among eight nonnegative closure integrals in the full neutral projection on the right. The factor four is paid once. All unmarked Perron powers multiply to the same power $n$ in both orientations.

Now insert $\Pi'_0$ at every gap by commutation and idempotence. On the flat quotient the gap kernels are nonnegative with respect to the image of the stationary probability. Denote that transfer by $R_0$. Cauchy on its first and last $u$ steps bounds each kernel by $d(v)d(v')$, where $d(v)^2=R_0^{2u}(v,v)$ and $\|d\|^2=e^h$. Thus (3) is at most $4\prod_i\langle d,K_i(a_i)d\rangle$ on the quotient. Each factor sums to $t_i=\langle d,R_0^{\ell_i}d\rangle\le e^h$. Dividing each by its positive $t_i$ gives product probabilities. The $\log Z'$ comparison cancels the denominator in (3), and replacing the product factors by the true marginals can only decrease divergence. Thus the split costs at most $ph+\log4$, zero for a singleton group.

Apply this once along $x$, then along $y$ separately to each unconditional $x$ marginal. In VH45 (8) the cost becomes
$$
 C_A N(m/s)^4+(q_x+q_xq_y)h+(1+q_x)\log4 .
$$
With $q_x,q_y\asymp_A Q$, choose the row separation of VH45 §2, taking the zero row deficit when $k=1$. Absorb the row term in (6) there and multiply the squared estimate by $k\gtrsim_A LW^{1/4}$. This proves (1), including $W=0$ trivially. A sufficiently large $LQW^{5/4}$ now suffices for the second lower bound in (2) even for one difference.

## 2. Three differences and the trace of a translated family

For $G=\Delta F$ use the grid of translations with coordinates $0,m,\ldots,(\lfloor L\rfloor-1)m$. For two translates at maximum cyclic coordinate separation $r$ in links,
$$
 |\langle g_i,g_j\rangle|
   =|P[(J_0G_i)G_j]|\le C_A(1+r/m)^{-4}.
$$
Indeed for $r\ge C'_A m$ use the axis realizing the maximum. The two slabs have both cyclic spacings at least $r$. On a finite temporal circle use GA30.3 in that axis with the remaining two filters inside each slab. The two displacements of radius $r/4$ preserve the padding margin. Taking a second difference at each site costs $(C m/r)^4$ by Cauchy on discs of radius $r/8$ along the real shifts. Original time reflection commutes with those displacements. The transverse partition cancels before taking stationary time. At smaller $r$ use contraction. This gives a constant absolute row sum since shell $j\le r/m<j+1$ has at most $C(1+j)^2$ sites by the grid spacing, including wrap.

Consequently $\sum_i |g_i\rangle\langle g_i|\le C_A I$ by the Gram bound. All $g_i$ lie in the neutral vacuum complement by the spatial differences and local support. Their low projections have equal squared norm $W$ by translation symmetry. Taking the trace against the neutral low projection with the vacuum removed gives rank at least $c_A L^3 W$. Every such mode contributes at least $e^{-TE}$ to the heat in addition to the vacuum. This proves the first part of (2). When $LW^{5/4}$ exceeds a sufficiently large constant use (1) for the second. Otherwise $LW^{5/4}\min(1,Q^2e^{-TE})\le C_A\min(1,L^3 W e^{-TE})$ because $Q\le L$ and $W\le1$. The first part suffices. No independent spatial samples are supplied by these translations.

## 3. Adverse cases and scope

For the finite algebra in (3), the identity transfer on eight flat labels gives partial trace four and full neutral trace one. Thus deleting the factor four from that comparison fails even with unit positive insertions. This limiting matrix is not a Wilson counterexample. A single filtered axis permits an abstract array identical in the other two directions. Its translated Gram rank can grow only linearly. The summability proof in §2 uses all three filters. Neither bound excludes invisible invariant factors.

I found no failing finite step in VH45 (1)–(11). For its spatial reserve, grouping the two ordered transfer eigenvalue pairs gives exactly the factor $x^{jm-\ell}(1-x^m)(1-x^{n-(2j+1)m})$ after scaling. The unshifted raw spans are at most $2m+b_m+O(1)$ and $m+O(1)$ before averaging, so the stated margins persist. The conditional innovation uses the quotient at both endpoints, whereas the split in VH45 itself uses ordinary heat. At equality in its logarithmic exponent, a subpower error in the waiting period must also be retained. These arguments give no upper bound at the positive stationary crossing. The remaining test is a sublinear upper estimate on the original neutral log heat at an admissible logarithmic time, with the undifferenced zero space separate.

[Finite diagnostic](vhcheck45.py) checks the projections, a noncommuting insertion example and rank controls. Search and primary inputs as in the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) and VH45. No empirical assumptions or new standing.
