# Repo search

**CITED.** Row 2100, research at `fde015dc2`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). Terms included `two.direction return`, `645.vector`, `vacuum.subtracted return`, `empty electric support`, `1/5041`, four-link support, plaquette covariance, trial vacuum, Schur complement and one-plaquette lower bound. The return-specific search had zero hits on those refs. I also searched the pinned worktree outside the lane. The item has no separate repo-prior lines. Its named prior packet is absent.

- On main, `research/mass-gap/library/gap-crux-restate.md` §3.4 gives $S(2h,4h)\le[(1+S(h,2h))^{64}-1]^2$. Row 699 extends the conclusion to every spatial side at least $2h$ from one strict seed. Row 1508 identifies the spectral power sum with the cyclic integral. Row 1525 joins it to the Wilson partition function. See [the physical seed definition](../lean/gapchain/GapChain/TheoremS.lean#L531) and [the join](../lean/gapchain/RECEIPT-1f.md).
- The 8 November search record, §11, points to `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`, (11), identical on PRs 10114 and 10133. It bounds one centered elementary-loop correlation below by $e^{-68\beta}/[16(1+1/(4r^4))]$. The seed needs an upper bound over excited states. [Search record](prior/repo-search-2026-11-08.md)
- On main, `docs/GAUGE_TEMPORAL_GAUGE_MIXED_KERNEL_SPATIAL_LINK_FACTORIZATION_NARROW_THEOREM_NOTE_2026-05-10.md` gives the product of electric multipliers on marked links. The magnetic weights and the vacuum enter the present return. The “Rings” paragraph of `docs/DYNAMICS_CLAUSE_AN_EXACT_GAUSS_LAW_FREEZES_THE_LINK_FIELD_UNDER_EVERY_TWO_SITE_GENERATOR_THE_FIELD_MOVES_BY_RINGS_AND_HOPS_INSIDE_ONE_NEIGHBOURHOOD_BOUNDED_THEOREM_NOTE_2026-09-24.md` identifies the four-link cycles on these tori as plaquette boundaries. We use that graph fact below.
- In this lane, row 1942, Theorems SO and DR, identifies the Schur complement at the electric constant with spin-weighted covariance in the spatial Wilson measure. Its proposed numerical inputs are open, on $4^3$ at $4/5$. Row 867 gives the conditional one-link integral. Rows 1348 (17) and 1499 give the marked-plaquette mean bound from increasing electric multipliers. Row 2098 (3)–(4) specifies the two invariant vectors. Its 645 tests use translation differences in magnetic coordinates. [1942](gap-k3-tool-fable.md) · [867](gap-sep-opus.md) · [1348](gap-blockstep3-astra62.md) · [1499](gap-k2-interface-join-astra62.md) · [2098](gap-ecut-time-astra62.md)
- [Row 2096](gap-newmech-astra62.md), (2)–(5), gives the marked sum below $761/1000$ for $10000(g-1)\le m$ on a free cut. [Check 2099](gap-newmech-check-opus.md) holds on that domain. Row 2097 owns the high-rank sum, with budget $239/1000$. The pin has its brief. Its completed result and check became available during this run and are cited under “Large components” below. The [registry](open-registry.md) assigns the neutral purity transport at moving couplings to other rows. It has no owner for this fixed-aspect return.
- Ethan Sussman and Levent Alpoge, with Claude and Codex, give the Wilson half-trace, spin multipliers and positive gauge-projected transfer in `YM4_sketch_500.tex`, 238–271, 2195–2257, 2313–2335. At 588–599 and 31871–31882 they distinguish polynomial decay from a spectral gap. CA-I 2705–2710 puts a mass gap under “Not asserted”. CA-III 108223–108252 takes a gap as a hypothesis for reflected decay. Source revision `31a47c543775`. The [outline index](sa-index/README.md), chunks 01, 02, 29, [obligations](sa-index/obligations.md) and the CA index give these locations. Balaban's papers on background regularity and propagators are credited in the [local literature record](lit-balaban.md), §0.

## Falsifier

**GUESSED (named inequality).** On the gauge-invariant spatial slice of the untwisted $(\mathbb Z/2h)^3\times\mathbb Z/h$ Wilson torus, let $\lambda_0>\lambda_1\ge\cdots$ be the transfer eigenvalues with multiplicity. At $\beta=4/5$ the target is $S(h,2h)=\sum_{j>0}(\lambda_j/\lambda_0)^h<1/5041$ for one $h\ge3$.

**Test fixed before calculation.** At Wilson coupling $\beta=4/5$, start with the two-direction return of row 2098, equation (4), on the untwisted $6^3\times3$ torus. Check its normalization and compare the resulting certified bound with $1/5041$. Next include small electric supports, state the cutoff, and bound the omitted terms in the same normalization. An upper bound on one test alone does not pass. A lower bound on the physical excited trace above threshold rules out that side. Follow a certified excess at $h=3$ to $h=4,5$. Stop if no certified neutral upper bound below threshold is obtained for $3\le h\le6$. Record the term and the numbers that bind.

For the second test, take every endpoint component with at most four edges, including any number of disjoint squares. Retain at most 128 squares and representation degrees $k=2j\le7$. Require an absolute tail below $10^{-6}$ for all four sides. Keep every intermediate cut in the return. A bound on a one-step covariance, or on a transfer compressed on every cut, cannot reject the physical seed.

**PROVED (first enclosure, by hand).** On the requested $6^3\times3$ torus, the true two-direction return $R_2$ of (4) satisfies

$$
 (25736\,3^{648})^{-3}<R_2
 \le 1+(1+2592(15/77)^6)^{-1}<1.9 .
$$

This interval crosses $1/5041$. The first run returned the upper endpoint $1.875919786$, rounded up. The one-step covariance in the same two directions exceeds $1/4300$.

Write $b=3(2h)^3$, $W_p=\operatorname{tr}(U_p)/2$, $X=\sum_p W_p$, $Z=\int e^{\beta X}\,dU$ and $d\mu=e^{\beta X}\,dU/Z$. Here $Z$ is a *spatial* partition function. Use $A=K^{1/2}e^{\beta X}K^{1/2}$ in the gauge-invariant space and $U=A/\lambda_0$. Set $H_h=U^h-|\omega\rangle\langle\omega|$, where $\omega$ is the unit top state. Thus $0\le H_h\le U\le I$ and $\operatorname{Tr}H_h=S(h,2h)$. All spatial and temporal plaquettes are present. Row 2098 gives the orthonormal $\xi_0=1$, $\xi_1=2X/\sqrt b$ with $K^{1/2}\xi_1=r^2\xi_1$, where $r=I_2(4/5)/I_1(4/5)$. Let $P$ project on this pair. Then $R_2=\operatorname{Tr}(P H_h)$.

The matrix of $PAP/Z$ on the pair has rows $(1,a)$ and $(a,a^2+d)$, where

$$
 a=\frac{2r^2}{\sqrt b}\mathbb E_\mu X,\qquad
 d=\frac{4r^4}{b}\operatorname{Var}_\mu X .
$$

This is row 1942's covariance formula on the indicated directions. Write $r_k(t)=I_{k+1}(t)/I_1(t)$, with the continuous limits at zero. Suppress the argument at $t=4/5$.

**PROVED (one spatial slice).** The marked mean is at least $r$ in each plaquette. To apply rows 1348 and 1499 in three dimensions, take a direction in the plaquette as time. Vary the common temporal coupling $u$ only. After division by its scalar factor $c_0(u)$ per temporal plaquette, the mass is a constant times the trace of the $2h$-th power of the positive two-dimensional-slice transfer. Here $c_0(u)=2I_1(u)/u$. In a neighborhood of $4/5$ every nonconstant normalized electric multiplier $I_{k+1}(u)/I_1(u)$ increases. Its logarithmic derivative is $k/u+I_{k+2}/I_{k+1}-I_2/I_1>0$ by GL3–GL4, for $k\ge1$. Congruence by the spatial half-weight preserves operator order. The min–max principle then orders the trace of the power. Differentiating the scalar factor gives $c_0'/c_0=r$ at this coupling. Symmetry identifies the average of the temporal plaquettes with each one. Hence $a\ge2\sqrt b\,r^3$.

For the variance, condition on all links except one. Identify $\mathrm{SU}(2)$ with the unit sphere in $\mathbb R^4$. The four incident plaquettes contribute $R Y$ to $X$, where $0\le R\le4$ and $Y$ is a unit coordinate of the remaining link. Indeed each half-trace is a real linear functional with unit coefficient vector. The conditional tilt is $e^{sY}$ with $s=\beta R\le16/5$. Its normalizer is $c_0(s)$ with $c_0(0)=1$.

We need $\operatorname{Var}_s Y\ge1/16$ for every such $s$. Let $Y,Y'$ be independent Haar coordinates. Sign symmetry gives

$$
 c_0(s)^2\operatorname{Var}_s Y
 =\tfrac12\mathbb E[(Y-Y')^2\cosh(s(Y+Y'))]
 \ge \tfrac14+s^2/32 .
$$

The Haar moments $1/4$ and $1/8$ of orders two and four follow from the GL3 series for $c_0$. At $s=16/5$ this series has terms $x^n/[n!(n+1)!]$, $x=64/25$. After $1+x/2$, term two is below $11/20$, term three is below $3/25$, and subsequent ratios are below $1/7$. Hence $c_0(16/5)<3$. Convexity in $s^2$ gives $c_0(s)\le 1+2y$ for $y=(5s/16)^2$. The concave polynomial $4+(128/25)y-(1+2y)^2$ is positive at both ends of $[0,1]$. This proves the variance bound.

Partition the links into six classes by direction $i$ and the parity of $\sum_{j\ne i}x_j$ at their base. No plaquette contains two links of a class. Given the exterior, the links of that class are independent, and each staple length $R_e$ is fixed. Total variance gives $6\operatorname{Var}_\mu X\ge\sum_e\mathbb E_\mu R_e^2/16$. Also, summing the four-link incidences gives

$$
 4\mathbb E_\mu X
 =\sum_e\mathbb E_\mu[R_e\,r_1(\beta R_e)]
 \le(\beta/4)\sum_e\mathbb E_\mu R_e^2 .
$$

The last bound is GL4, including the zero-field limit. Thus $\operatorname{Var}_\mu X/b\ge r/(6\beta)$. In particular, on **each** of the four boxes,

$$
 d\ge(5/6)r^5>(5/6)(15/77)^5>1/4300>1/5041 .
$$

The simpler hand comparison $(5/6)(19/100)^5>1/5000$ already suffices, since $19^5=2476099$. The one-step term $d$ subtracts the electric constant by a Schur complement and uses $Z$ as unit. The requested trace subtracts the physical vacuum after $h$ steps and uses $\lambda_0^h$ as unit.

**PROVED (passage to the first enclosure).** The matrix is the sum of $(1,a)(1,a)^*$ and $\operatorname{diag}(0,d)$. Hence $\lambda_0/Z\ge1+a^2$. In the two diagonal entries of $P H_h P$ use $H_h\le U$ on $\xi_0$ and $H_h\le I$ on $\xi_1$. This proves the upper bound. For the lower bound take a unit vector in the pair perpendicular to $\omega$. Its $h$-th moment is at least its first moment to the power $h$ by scalar Jensen. The smaller eigenvalue of $PAP/Z$ is at least determinant over trace, hence at least $d/(1+4br^4)$. Here $|X|\le b$. Jensen gives $Z\ge1$, and $\lambda_0\le e^{\beta b}<3^b$. With $r<1/5$ and $b=648$, $5000(1+4b/625)=25736$. This proves the stated enclosure with the actual vacuum.

For the support test use total square-count cutoffs $24,48,80,128$ at $h=3,4,5,6$, respectively. These are fixed before its run.

## Small electric components on the physical torus

**PROVED (split and truncation).** Split $\operatorname{Tr}H_h$ by the electric basis at one cut. Put an endpoint in the small part if *every* connected component of its occupied edge graph has at most four edges. Put the rest in the large part. The two projected traces add exactly and are positive. Centre-neutral states occur in both. All subsequent cuts are integrated in each diagonal entry.

An occupied vertex has degree at least two. On a cubic torus of side at least six, the only cycle of at most four edges is an elementary square. Indeed a four-step closed walk lifts to a closed walk in the cover. A simple such walk uses opposite steps in two axes. Thus the small supports consist of vertex-disjoint squares. On each square the common positive degree $k$ is fixed by invariance at its degree-two vertices. Schur orthogonality gives its single unit vector $\chi_k(U_p)$. Products of these characters form an orthonormal basis on disjoint squares. Distinct edge labels are orthogonal by Peter–Weyl. Include the constant for the empty support.

Put $V=U-|\omega\rangle\langle\omega|$. Then $0\le V\le I$ and $V^h=H_h$. Let $x=Z/\lambda_0$ and $x_*=(1+4b(15/77)^6)^{-1}$, so $x\le x_*$. For a nonempty basis state $s$ with degrees $k_i$,

$$
 0\le\langle s,H_hs\rangle\le\langle s,Us\rangle
 =x\,\prod_i r_{k_i}^4\,\mathbb E_\mu\prod_i|\chi_{k_i}(U_{p_i})|^2
 \le x\prod_i w_{k_i}.
$$

Take $w_1=(9/5)r^4$ and $w_k=(k+1)^2r_k^4$ for $k\ge2$. To prove the improved fundamental factor, integrate one link of its square, given all other links. The $\mathrm{SU}(2)$ identity $\chi_1^2=1+\chi_2$ and the translated central density give conditional expectation at most $1+3r_2(s')$ for the squared character, with $0\le s'\le16/5$. The other square factors do not depend on this link. Repeating the conditional inequality bounds the product.

Here $r_2=I_3/I_1$. For $t=(s')^2>0$, the Bessel recurrence gives $r_2=y/(4+y)$ with $y=s'I_3/I_2$. Two more recurrence steps and GL4 give

$$
 y\le[6/t+1/(8+t/10)]^{-1}.
$$

The right side increases with $t$. At $t=256/25$ it is less than $16/11$, giving $r_2<4/15$ and $1+3r_2<9/5$. The zero-field case follows by continuity. For the other degrees use $|\chi_k|\le k+1$. GL4 gives $r_2(4/5)<13/500$ and ratios of successive $(k+1)^2r_k^4$ at most $(9/4)(2/15)^4<1/1000$. Consequently

$$
 w=\sum_{k\ge1}w_k<
 (9/5)(39/200)^4+\frac{9(13/500)^4}{1-1/1000}
 <261/100000<1/380 .
$$

For the endpoint tail drop the disjointness restriction in the count of distinct square locations. Write $M=b/380$, $N$ for the square-count cutoff. The price of more than $N$ squares is at most

$$
 \frac{M^{N+1}}{(N+1)!}\frac1{1-M/(N+2)} .
$$

The price of at least one degree $k\ge8$ is at most $b\,e^M w_{\ge8}$ by marking that square. Here $w_{\ge8}\le81[(2/5)^8/9!]^4/(1-1/1000)$ by GL4. These two estimates control the full $h$-step diagonal trace of all discarded endpoints. In particular they allow transitions to arbitrary spin and geometry between the endpoints. For a hand check, $9b<380(N+1)$ in all four cases. Use $n!\ge(n/e)^n$ by integrating $\log t$ on $[1,n]$, and $e<3$. The count tail is below $(9/8)3^{-25}$. For the spin tail use $b\le5184$, $e^M<3^{14}$ and $(2/5)^8/9!<1/(5\cdot10^8)$. The sum is below $2\cdot10^{-12}$.

**PROVED (a contribution below threshold with changes of spin and position).** In each coordinate plane tile the elementary squares by $2\times2$ squares, using the even bases. The four plaquettes of one tile share a vertex. A small support can occupy at most one. For a fixed nonempty set $J$ of occupied tiles let $P_J$ include every compatible choice of plaquettes within those tiles and every positive degree. Put $B_J=P_J V P_J$ on $P_J\mathcal H$. There are $b/4$ tiles. The one-step bound above gives $\operatorname{Tr}B_J\le x(4w)^{|J|}$. Summing the positive compressed powers gives

$$
 \sum_{J\ne\varnothing}\operatorname{Tr}B_J^h
 \le x_*^h\big[(1+(4w)^h)^{b/4}-1\big]
 <x_*^h\,\frac{z_h}{1-z_h},\qquad z_h=\frac{b}{4\,95^h}.
$$

We used $\operatorname{Tr}B_J^h\le(\operatorname{Tr}B_J)^h$ and the geometric series. This prices the part that keeps the same nonempty set of tiles at all cuts. Each square can move between four plaquettes, and the spins can change at each cut. Vacuum subtraction uses the physical projector throughout. At $h=3$, even dropping $x_*^3$ gives $162/(95^3-162)<1/5041$, since $162\cdot5041=816642<857213$. The ratio $z_{h+1}/z_h\le(4/3)^3/95<1$. Thus this part passes at every tested side.

To locate the rest, scalar Jensen on an eigenbasis of $B_J$ gives
$\Delta_J(h)=\operatorname{Tr}(P_J V^h P_J)-\operatorname{Tr}B_J^h\ge0$. For $h=3$ the two lost terms are explicit. Set $C_J=(I-P_J)VP_J$ and $D_J=(I-P_J)V(I-P_J)$. Block multiplication gives

$$
 \Delta_J(3)=2\operatorname{Tr}(B_J C_J^* C_J)
                  +\operatorname{Tr}(C_J^*D_J C_J).
$$

Both terms are nonnegative. Thus the unpaid neutral weight is the true empty-direction return $\langle1,V^h1\rangle$ and the sum of the $\Delta_J(h)$. This treatment does not assume that individual electric histories have a sign.

## Size of the unpaid terms

**PROVED (a specific return lost at the empty cut).** In the spatial units $A/Z$, the squared matrix elements from $1$ to states on just *two* disjoint fundamental squares already sum to more than $1/2000$ at $h=3$. This is before subtraction of the physical vacuum. Here is a lower bound that needs no sign for correlations of distinct squares.

Partition the plaquettes into 12 families by orientation and the two base-coordinate parities in their plane. In each family the $n=b/12$ plaquettes have disjoint vertices. Put $Y_p=\chi_1(U_p)$. We have $\mathbb E_\mu Y_p\ge2r$ and $\mathbb E_\mu Y_p^2\le9/5$. Jensen on $(\sum Y_p)^2$ gives a lower bound $m=(4nr^2-9/5)/(n-1)$ for the average of $\mathbb E_\mu Y_pY_q$ over distinct pairs in the family. The state $Y_pY_q$ is a Haar unit vector. Its matrix element against $(A/Z)1$ is $r^4\mathbb E_\mu Y_pY_q$. The indicated pair states are orthogonal. Cauchy–Schwarz across pairs now gives the squared price

$$
 J_2\ \ge\ 12\binom n2\,r^8 m^2 .
$$

On side six there are 17172 such pairs. With $r>15/77>7/36$ one has $m>191/1590>3/25$ and $r^4>1/700$. Thus $J_2>17172(3/25)^2/700^2>1/2000$. This is an actual term in the second moment of the empty vector. In the third moment write $B=A/Z$, $v=(I-|1\rangle\langle1|)B1$. Then $\langle1,B^3 1\rangle=1+2\|v\|^2+\langle v,Bv\rangle$. The two placements in the middle term contribute at least $2J_2$. In $\langle1,V^3 1\rangle$ the raw moment has the extra factor $x^3$ and the subtracted term is $|\langle1,\omega\rangle|^2$. The estimate for $J_2$ does not determine their difference. Charging this excursion in absolute spatial units loses more than the whole budget.

**PROVED (price of dropping the extra time steps).** Consider the allowable upper estimate $\langle f,V^h f\rangle\le\langle f,U f\rangle$ with $x$ bounded by $x_*$. Within each tile pair off its four plaquettes. The resulting $b/2$ vectors $f=(Y_p-Y_q)/\sqrt2$ are orthonormal. Translation invariance of the physical vacuum gives $\langle f,\omega\rangle=0$. The positive magnetic-coordinate vacuum is translation invariant by simplicity, and the map to electric coordinates commutes with translations. Thus these directions have no vacuum term even before the estimate.

Under the one-link tilt with vector field $v_0$, the covariance matrix of the unit quaternion is the Hessian of $\log c_0(|v_0|)$. Its radial eigenvalue is $r_1'(s)=\operatorname{Var}_s Y\ge1/16$, $s=|v_0|$. Its transverse eigenvalues are $r_1(s)/s\ge1/16$ by integration from zero. At zero the Haar covariance is $I/4$. Choose an edge of $p$ outside $q$. Conditional on its exterior, $Y_p$ is twice a unit coordinate and $Y_q$ is fixed. Hence $\mathbb E_\mu |f|^2\ge1/8$. The bound using one step and $x_*$ costs at least

$$
 L_h=x_*\,b(15/77)^4/16
$$

on these directions alone. This is a lower bound on the **price of this upper estimate**. The selected directions belong to the retained degree-one sector. They show why exact control of the spin tail cannot fix the time estimate. The factor $x_*$ bounds $x$ from above. $L_h$ gives no lower bound of this size on the physical $h$-step trace.

**ARGUED (numerical sizes of the hand bounds).** The table uses outward rational arithmetic. For the finite test replace each $P_J$ by its subprojection on retained endpoints. The same bound holds for its compressed power. Add the endpoint tail once. The last column bounds the **whole** neutral contribution, including the empty direction, by $x_*(96/95)^{b/4}$ from its one-step trace. It is the column to compare with $1/5041$ for a full upper-bound decision.

| $h$ | Maximum retained edges | Discarded endpoint trace, upper | Fixed nonempty tiles, upper | One-step price $L_h$, lower | Whole small-component trace, upper |
|---:|---:|---:|---:|---:|---:|
| 3 | 96 | $4.302\,10^{-20}$ | $1.271\,10^{-4}$ | $0.051088$ | $4.778$ |
| 4 | 192 | $3.219\,10^{-28}$ | $1.481\,10^{-6}$ | $0.103499$ | $41.741$ |
| 5 | 320 | $1.698\,10^{-26}$ | $7.788\,10^{-9}$ | $0.163076$ | $1554.920$ |
| 6 | 512 | $2.139\,10^{-23}$ | $1.871\,10^{-11}$ | $0.218727$ | $367013.893$ |

At $h=3$ the fixed-tile estimate and the endpoint tail leave more than $7.1\,10^{-5}$ for the empty return and changes of occupied tiles. The lower bound on the absolute two-square price in spatial units is $0.000518830$ there. Its bounds at $h=4,5,6$ are $0.003898185$, $0.016326394$, $0.050731337$. These numbers concern the unsubtracted squared amplitudes $J_2$. No physical lower endpoint crossed the threshold. The extra sides test the stopping rule.

**CITED (large components).** The large part is $\operatorname{Tr}[(I-P_{\rm small})H_h]$. Row 2096's (E) compares a rooted occupied component with its erased version at one reflection cut. Row 2097, `library/gap-ecut-rank-astra62.md` at `c1cb2d6cb`, proves a marked sum below $31/200$ for **all** ranks on a free reflection cut. It sums closed walks with a per-strand factor $4/25$. Row 2101 reports that all six steps hold in `library/gap-ecut-rank-check-opus.md` at `bb7114bc8`. Its tail for a component through one specified edge is $(31/200)(100/101)^m$ for size at least $m$. The gain from integrating a class of links needs the insertion to permit that integration. These later files were read separately from the pinned checkout. Row 2102 owns the charged conditional estimate across cuts. No periodic or multi-cut extension is assumed here. Even granting the one-cut bound on periodic tori would leave the empty return and the changes of occupied tiles in this calculation.

**Verification.** The [exact script](../ym4d-neutral-seed/neutral_test.py) runs the three tests in the order `pair`, `supports`, `excursions`. The [scalar output](../ym4d-neutral-seed/results.txt) records rounded rational bounds. Each run took under one second with one BLAS thread. The threshold decisions have hand proofs above. [NeutralArithmetic.lean](../ym4d-neutral-seed/NeutralArithmetic.lean) specifies integer comparisons for the two-direction enclosure, the variance and spin constants, the uniform endpoint tail, the four fixed-tile budgets, the one-step prices and the two-square count. Its intended trusted base is the ordinary Lean 4.36.0 kernel with Init and `decide`. There was no Lean executable on the worker's path. Local kernel replay was skipped. The transfer estimates are hand arguments and have not had a cross-provider check.

**Yardstick.** The wide-family strong endpoint is $123/250=0.492$ (rows 2016–2017). This row gives no gap at $4/5$. Research text only.

RESULT: Killed by the rule at $\beta=4/5$. The two-direction test at $h=3$ straddles $1/5041$. The certified endpoint tail and the returns within fixed nonempty tiles fit the budget. The physical vacuum subtraction at the empty cut and the returns that leave an occupied tile set keep the full neutral upper bound above threshold at $h=3,4,5,6$. The named seed is neither proved nor refuted.
