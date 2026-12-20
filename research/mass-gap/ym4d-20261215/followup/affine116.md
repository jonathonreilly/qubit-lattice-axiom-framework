# AC116. A smaller observation cost on two separating Wilson slabs

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Joint working argument with the separator probe. Use [SE116 §§1–4](external116.md) on the same isotropic Wilson SU(2) circle with full temporal integrations, Haar probability, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves and actual Perron division. Same-family checks only. No empirical or framework inputs. This improves both endpoints of the signed integral. The middle interval is open.

## 1. A display with priced and unpriced coordinates

Use SE116's $m,s,S,V,T,d,u$ and [RL111 (1)](refine111.md). Take $u=d$ or $T/2$ and $n$ between 2 and $S^3$. Put $b=\log m$. Given fixed $B>0$ take
$$
 H=K[b+\sqrt{\beta b}+\beta b^2/d^2],\qquad
 w=\lceil Jb(1+\sqrt{\beta/H})\rceil.                              \tag{1}
$$
Choose $J$ sufficiently large depending on $B$, then $K$ sufficiently large, so $w\le d/4$ eventually. This permits a separate choice of widths for the two lags. One may replace $d$ throughout (1) by the actual shorter arc $u$. Along $\beta/b\to\infty$ the ratio $H/\beta$ tends to zero. At $\beta=O(b)$ there is no power improvement over SE116. The width cost appears on the middle interval only.

Put a strip of $w$ consecutive spatial layers in the middle of each arc. First read **exactly** every temporal link internal to these strips. With one middle spatial layer chosen as root in each strip, these links form a forest of straight columns. They are independent Haar even given both complete target rows $A,C'$ and both root layers. Indeed vertex rotations away from these four layers can send every column to any desired assignment. Independent Haar rotations at the nonroot vertices make the list product Haar by successive changes of variables outward from each root. This gives joint independence of the list from the designated data. It gives no independence of the remaining spatial links.

Keep these temporal data throughout. Display only the $M=6wV$ spatial links by independent Brownian observations as in SE116. At parameter $0\le h\le H$ use precision $h$ on the $6V$ root links and
$$
              H(h-l)_+/(H-l)
$$
on the other spatial links, with $0\le l\le c_0$ as in SE116. Write $\lambda_e(h)$ for each precision, $L_h,x_e,y_e,z_e$ as there using **all** observations so far. At $h=0$ the deficit is exactly the original raw pair deficit $W_n^u$. For every fixed $\eta>0$,
$$
 \boxed{\quad W_n^u\le
 \int_l^H \sum_e\lambda'_e(h)\, E e^{-L_h/n}
     \left(x_e\cdot y_e-\frac{1-1/n}{2}|z_e|^2\right)dh
      + C_\eta V l^4\beta^{-3+\eta}+O_B(m^{-B}).\quad}              \tag{2}
$$
At $l=0$ the error is nonnegative and at most $O_B(m^{-B})$. All posterior means in this formula use the **original** measure, conditioned only on the indicated observations. For $h\le l$ the temporal links drop out by the forest calculation. Apply SE116 (2)–(6) to just the two middle layers, whose opening and near-component counts are no larger than the counts there with $6V$ in place of the number of strip links. This proves the low-end bound. On $[l,H]$ apply SE116 §2 with quadratic variation $\lambda'_e dh$ in each coordinate. No reweighting of an earlier posterior or independent redraw of its history is allowed.

For finite checks of the normalization, a $w$-layer strip has $(w-1)V$ unpriced temporal links and $3wV$ spatial links. A spatial rung at **both** ends of a pair of adjacent columns closes a square already at $w=2$. Treating those rungs as part of the free forest fails. Indeed their product around that face is invariant and its true half trace tends to one in mean by [LR114i (2)](likelihood114i.md) with [PF115 §2](prefix115.md), whereas four independent Haar links give mean zero.

## 2. A dominating action in small caps

At terminal precision every observed spatial quaternion has display $Y_e=HU_e+\sqrt H G_e$. Put $n_e=Y_e/|Y_e|$ and $\delta=K_0\sqrt{b/H}$, choosing $K_0$ first sufficiently large depending on $B$ and increasing $K$ afterwards so $\delta\le1/10$. With joint probability at least $1-O_B(m^{-2B-90})$ the following all hold.

* $|Y_e|\ge H/2$ and every displayed link lies in its angular cap of radius $\delta$ around $n_e$.
* Every internal plaquette has $|p(U)-1|\le C_B\sqrt{b/\beta}$ in quaternion chord distance.

Use Gaussian tails and LR114i (2) on the original law as in PF115 §2, with a union over at most $O(m^{48})$ tests. **Only** the length test needs to be determined by the display. We do not assume this plaquette bound throughout the product of caps.

Use ball coordinates
$$
 U_e=\sqrt{1-|\xi_e|^2}\,n_e+\xi_e,\qquad \xi_e\perp n_e,\quad |\xi_e|\le\sin\delta .
$$
For an internal face write $p-1=L+R_*$ where $L$ is the affine Taylor polynomial at the origins of the spatial ball coordinates, keeping the observed temporal links fixed. With Euclidean norms on these at most four blocks, $|R_*|\le C\delta^2$, $|DR_*|\le C\delta$, $|D^2R_*|\le C$, $|DL|\le C$ uniformly. Choose small fixed $\kappa>0$ and
$$
        a=C_*[\sqrt{b/\beta}+\delta^2]
$$
with $C_*$ large. Take a smooth cutoff $0\le\chi(L/a)\le1$ equal to one on the unit ball in its argument and zero outside the double ball. In the caps replace the internal face cost divided by $\beta$ by
$$
 \Phi=\chi\, |L+R_*|^2/2+
       (1-\chi)\{(1+\kappa)|L|^2/2+C_1\delta^4/\kappa\}.             \tag{3}
$$
Choose $C_1$ sufficiently large for the second expression to dominate the original by Young's inequality. The two actions agree on the joint good event, since $|L|\le a$ there. Thus one may restrict to the caps and accept with the additional weight $\exp[-\beta\sum(\Phi-|p-1|^2/2)]\le1$. If its total acceptance conditional on the display including temporal links is $\lambda$, then $E(1-\lambda)=O_B(m^{-2B-90})$ including automatic rejection for bad lengths. The original conditional pair and both its marginals dominate $\lambda$ times the accepted ones. Thus their affinity with exponents $1-1/n,1/n,1/n$ dominates the accepted affinity times $\lambda^{1+1/n}$. The original conditional deficit costs at most the accepted one plus $2n(1-\lambda)$. Use the trivial $n$ bound when $\lambda=0$.

**Why the affine term matters.** For any direction $v$ put $u_*=|DL v|$. On $|L|\le2a$, the difference $E_*=L\cdot R_*+|R_*|^2/2$ satisfies
$$
 |E_*|\le C(a\delta^2+\delta^4),\quad
 |DE_*v|\le C[\delta^2u_*+(a+\delta^2)\delta |v|],\quad
 |D^2E_*[v,v]|\le C[\delta u_*|v|+(a+\delta^2)|v|^2].
$$
Cutoff derivatives cost $C u_*/a$ and $C u_*^2/a^2$. Subtract $|L|^2/2$ from (3) and differentiate both pieces. The absolute Hessian error is at most
$$
 C(\kappa+\delta^2/a+\delta^4/(\kappa a^2))u_*^2
 +C\delta u_* |v|+C(a+\delta^2)|v|^2 .
$$
Outside the double ball only the $\kappa u_*^2$ error remains. First fix $\kappa$ small, then choose $C_*$ large, absorb the mixed term by Young. This gives a Hessian lower $-C(a+\delta^2)I$ and norm $O(1)$, since $b/\beta$ is bounded. Directly estimating the curvature on the caps by the variation of the links would have cost order $\beta\delta$ and required the larger precision $\beta^{2/3}b^{1/3}$.

## 3. A bound across the strip

Put the two end spatial layers in the two exterior variables, retaining their caps, and integrate the interior spatial layers. All temporal links in the strip are fixed. Every face meeting a free link is internal. The density on the product of free balls is proportional to $e^{-V_*}$. The display contributes Hessian at least $H/2$, the negative log Haar Jacobian at least $-C$ on each block from $\tfrac12\log(1-|\xi_e|^2)$. Each link is in six faces. Since $\beta(a+\delta^2)\le C(\sqrt{\beta b}+\beta b/H)$, (1) with sufficiently large $K$ yields
$$
       \nabla^2 V_*\ge(H/4)I,\qquad
       |(\nabla^2 V_*)_{ij}|\le C\beta\quad(i\ne j)
$$
with off-diagonal blocks only across a common face. This holds uniformly in every pair of capped end layers.

**Weighted Neumann estimate.** Let $\omega_i=\exp(\gamma t_i)$ for initial time $t_i$ measured from the left layer and $\gamma=c_1\min(1,\sqrt{H/\beta})$ with small absolute $c_1$. Denote the nonnegative weighted Neumann generator by $P=-\Delta+\nabla V_*\cdot\nabla$, $P_i$ its summand in ball $i$. For smooth Neumann $v$, integration by parts gives
$$
 E\left[(Pv)\sum_i\omega_i^2 P_i v\right]
 \ \ge\ E\sum_{i,j}\omega_i^2
 \langle \nabla_i v,(\nabla^2 V_*)_{ij}\nabla_j v\rangle
 \ \ge\ (H/8) E\sum_i\omega_i^2|\nabla_i v|^2 .
$$
For the first step write the left side as $\sum_i\omega_i^2 E\langle\nabla_i v,\nabla_i Pv\rangle$, commute the derivative through $P$ and drop nonnegative squared second derivatives. The boundary term on a different ball is zero by differentiating the Neumann condition tangentially. On its own ball it is nonnegative by convexity, since the outward derivative of $|\nabla_i v|^2$ is nonpositive. For the second step apply the Hessian bound to $\omega_i\nabla_i v$. Symmetrization of the remaining off-diagonal terms costs $\cosh(\gamma(t_i-t_j))-1\le C\gamma^2$ per adjacency, which is absorbed by bounded degree.

This extends to $v=P^{-1}(F-EF)$ on the centered space. At fixed size and display the density is smooth and bounded above and below on the compact product. The inverse exists on centered functions by comparison with the product Poincaré inequality. To justify the integrations, the weak equation gives an unweighted Neumann Laplacian with $L^2$ right side $F-EF-\nabla V_*\cdot\nabla v$ by testing against functions times $e^{V_*}$. Expand in products of ball Neumann eigenfunctions and truncate. Their finite sums are a smooth Neumann core in this graph norm, since the eigenvalues of the unweighted Laplacian add and are nonnegative. Hence the first derivatives and each separate ball Laplacian converge in $L^2$, also with the bounded density. This passes the displayed inequality to $v$. With smooth $F$, integration against the $P_i$ gives
$$
 \|\omega\nabla v\|_2\le (8/H)\|\omega\nabla F\|_2,\qquad
 |\operatorname{Cov}(F,G)|\le(8/H)\|\omega\nabla F\|_2
                                      \|\omega^{-1}\nabla G\|_2 .
$$

Move both end layers along line segments in their ball coordinates. The mixed derivative of the log strip partition is the covariance of the two boundary derivatives because there is no mixed face. Each derivative has free gradient bounded by $C\beta\sqrt V$ supported within one layer of its end. Thus the mixed log oscillation in [SE116 (7)](external116.md) for the restricted law costs at most
$$
             C\beta^2 V H^{-1}\exp(-\gamma(w-4)).
$$
This is $O_B(m^{-B})$ by (1). The two-strip integration from SE116 §4 and the one-sided acceptance comparison give $W_n(H)=O_B(m^{-B})$ as required. The unweighted cap argument alone would give no decay with width. Nothing here proves the required middle estimate.


## 4. Replication and a falsification test

At one parameter of (2) use the **same** realized forest, Brownian display and target rows. Two fresh batches of four conditional draws as in SE116 §5 give an unbiased bracket, with bound $24M$ since $0\le\lambda'_e\le2$. Conditional on the display the true inverse likelihood moment of order $2/n$ is at most one. Thus with exact likelihood and one uniform parameter the weighted estimator of the integral has second moment at most $576 M^2(H-l)^2$. This is a count of ideal conditional draws. Exact temporal columns merely specify conditioning values. The remaining periodic field may be sampled given these column values by Haar rejection on the other links and any pins, at mean proposal count at most
$$
   \exp\{12\beta VT+2\sum_e|Y_e|\},
$$
since the display likelihood up to a constant is $\exp(\sum_e Y_e\cdot U_e)$, and there are $6VT$ faces. This bound concerns the true posterior, with no acceptance from §2 required. It gives no efficient exact numerical access to the likelihood. Independent copies multiply affinity moments as in WT115 §3. Reusing a draw in a squared term adds its noise, including on a posterior with fixed column values.

For the massless oscillator check in SE116 §5, the same early deficit is at least $c(S/\log S)^3-1$. Thus no application of this decomposition establishing negligible endpoints **and** a strictly subcubic middle upper can extend to that comparison. A separate omitted fair static sign contributes a factor $1/\sqrt2$ to the raw half-period affinity, violating the strict test regardless of the other factor. Such a sign outside the two intervening strips also violates the required separation property. A massive comparison with mass $>3/C$ passes the scalar test in CR116. None of these control laws is assumed for Wilson.

**Choice.** Try the middle integral with $l$ set by (2) and split at a fraction of the remaining upper precision (1). Examine the signed cross term together with the negative square on each block of sites. A disproof would be a positive lower of the forbidden order after integration, including the endpoint errors. A pointwise lower at just one precision is insufficient. This is a finite Wilson estimate with the comparisons in SE116, without proof of either physical deficit. The weighted inequality was derived above using product balls. The affine change avoids an unproved concentration assumption for plaquettes on an entire product of caps.
