# Repo search

Row 2055. Author's research draft at `f5d7648da`. The November 8 search covered main and PRs 10114, 10133, 10134 and 10141. It found ultraviolet estimates on the soft route and copies of hard-route notes. Its search predates this leaf. The target-specific prior note is absent. The open registry lists other purity criteria and identifies no competing owner for this marked-velocity estimate. [Lead's search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** I checked main `8b11ae2bb`, `research/mass-gap/library/gap-skeleton-max.md` 190–196. It asks for uniform hypercontractivity. On PR 10114, `f76f6c649`, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 gives a lower bound for a one-step loop correlation. `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 gives a Doeblin bound with an exponential volume loss. Equation (14) uses that minorization on a marked score.

**CITED.** Row 2033 supplies MET and Corollary PUR. Row 2039 supplies the two-ended marked test and the late-time factor. Row 2050 verifies them at bare \(\beta=1/4\) and uses row 1912 for the early trace. Checks 2052 and 2053 give that scope. Row 2050's one-site comparison requires \(15\beta/4<1\). Row 1912's estimate (19) requires its strong-coupling test (17). GUIDE 2042 left the drift unresolved through 2.30. GUIDE 2038 measured lower bounds on the slab response through 2.60. [2033](gap-direction-1201-fable.md) · [2039](gap-drift-astra62.md) · [2050](gap-driftv-astra62.md) · [1912](gap-irx-dobrushin-astra62.md) · [2052](gap-met-check-astra62.md) · [2053](gap-drift-check-opus.md) · [2042](gap-drift-guide-astra62.md) · [2038](gap-tn-guide-astra62.md)

**CITED.** Fable (2043, §4.2) retains purity as one of three entries and prefers untwisted cubes. Opus (2044, §6) retains purity as an alternative to a flux seed. Astra (2045, final section) asks for ultraviolet control of a face tensor and a separate bound on its low channels. Carbon and Neon (2046, 2047) have briefs only at this pin. Their outputs are also absent from the queued agy branch at `312ce93ed`. [Fable](gap-crux-sketch-fable.md) · [Opus](gap-crux-sketch-opus.md) · [Astra](gap-crux-sketch-astra62.md)

**CITED.** At `31a47c543775`, the outline by Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, proves the gauge projection and trace identity GL8 (2313–2335), where the layer operator is “positive and trace class”, and proves the two-end layer density GL14 (2475–2503). It distinguishes a mass gap from polynomial decay (31871–31882). CA-I 2697–2712 lists the mass gap among the assertions left open. Its coercivity calculation at the identity (47616–47634) concerns another operator. The locators are SA-index chunks 02 and 29, the obligations list and CA-4.12–4.19 chunk 04. Credit Tadeusz Bałaban for the underlying renormalization-group papers. [GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2335) · [GL14](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2475-L2503) · [CA-I scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2697-L2712)

## Choice of attack

Use exact powers of the neutral Wilson transfer and keep all fine links. Differentiate each excited eigenfunction. A count of these gradients can bound the early trace if the mark decays in time and spreads in space. The alternatives in rows 1912 and 2050 require a small bare coupling. Here the extra input (F) concerns low-degree angular moments of the Wilson slab at the actual coupling. The card and the Lean definitions fix the transfer, the time budget and the order of choices. [Crux card](gap-purity-crux-card.md) · [Transfer](../lean/gapchain/GapChain/Transfer.lean#L547) · [Stage0](../lean/gapchain/GapChain/Stage0.lean#L151) · [Purity](../lean/gapchain/GapChain/Purity.lean#L25) · [PurIo](../lean/gapchain/GapChain/PurIo.lean#L25) · [Offset](../lean/gapchain/GapChain/Offset.lean#L701)

## A return bound that counts the neutral states

**PROVED by hand, author only.** Let \(n\) be the cube side, \(d=3n^3\) the number of spatial links, and \(b\ge1\) an integer. Use the smooth symmetric kernel of the exact \(b\)-step transfer, projected on vertex gauges and all eight centre translations. Denote it by \(K\). Use product round metrics and product Haar probability \(\sigma\). Each positive spatial link is one copy of the unit sphere \(S^3\). We use the symmetric Wilson transfer of row 2052. Its positive neutral eigenvalues and multiplicities equal those of the Lean transfer by the \(J^*J,JJ^*\) comparison in that check and the cube relabeling in `Stage3.lean` 3332–3343. We count all momenta.

Let \(H\) be a nonnegative \(d\)-by-\(d\) array. Its column \(i\) corresponds to the pin link and its row \(j\) to the middle link. Assume the bridge identity (1) of row 2039 with \(\|J_{ji}\|\le H_{ji}\) at every pair of pins and every middle field. Use the same envelope when the pins are exchanged. Suppose both the largest row sum and the largest column sum are at most \(a\), with \(0<a<1/2\). For each integer \(m\ge1\), define
$$
 q=\frac{2a}{1+\sqrt{1-4a^2}},\qquad
 D_m=\sum_{\gamma:m\leadsto0} H^{|\gamma|},\qquad
 G_m=3\|D_m\|_{\mathrm F}^2.                                      \tag{1}
$$
The paths take unit steps on the time integers. They stay positive until their first visit to zero. Matrix powers sum over every intermediate spatial link. Write \(\rho_\ell=\lambda_\ell/\lambda_0\) for the ratios in the original one-step positive neutral spectrum. Let \(s(t)=\sum_{\ell>0}\rho_\ell^t\), with multiplicities. Then
$$
 s(2mb)\ \le\ G_m\,\bigl(1+s(2mb)\bigr),\qquad
 \|D_m\|_{\mathrm F}\ \le\ \frac{q^m}{a}\|H\|_{\mathrm F}.
                                                                    \tag{2}
$$
In particular \(G_m<1\) gives an upper bound \(G_m/(1-G_m)\) on the early trace. This estimate uses the same marked current as the late-time bound. It requires a fieldwise spatial envelope. The mean-square bounds of row 2039 alone leave the return factor uncontrolled.

### Transport from a pin to time \(m\)

Let \(\Omega>0\) be the neutral top eigenfunction, with \(\int\Omega^2\,d\sigma=1\). Write \(P(x,dy)=K(x,y)\Omega(y)d\sigma(y)/(\lambda_0^b\Omega(x))\) and \(\nu=\Omega^2\sigma\). For each smooth invariant \(f\),
$$
 |d_i P^m f(x)|\ \le\ \sum_j (D_m)_{ji}\,P^m(|d_j f|)(x).          \tag{3}
$$
Absolute values here are round covector norms. The expectation on the right keeps the output link \(j\).

To prove (3), first fix a right pin \(z\) at time \(R>m\). The interior slices have probability proportional to the product of the \(R\) kernels \(K\). Denote this law by \(\mu\). An update at time \(s\) draws the entire slice from the bridge of its two neighbours. Let \(B_s\) denote this conditional expectation. At a neighbour, differentiating \(B_s F\) gives the conditional mean of the explicit derivative of \(F\) there, plus the bridge derivative acting on \(F\) at time \(s\). At time \(s\) the derivative of \(B_s F\) is zero. At other times only the explicit term remains. This follows by freezing the other coordinates in row 2039 (1). It applies to tests separately invariant in their slices. The updates preserve this class. Link gradient norms are invariant under the linkwise isometries.

Average these inequalities under \(\mu\). Every \(B_s\) preserves \(\mu\). Thus an upper bound for \(\mu|d_{s,j}F|\) moves to either neighbour \(i\) with coefficient \(H_{ji}\) when time \(s\) is updated. Other derivative bounds stay in place. The pin at zero stores each contribution that reaches it. The far pin can be discarded when bounding the left derivative.

More explicitly, put \(B=(R-1)^{-1}\sum_s B_s\). Each interior bound for \(BF\) retains the fraction \(1-1/(R-1)\) of its previous value and receives the transpose-array transfers from its neighbours divided by \(R-1\). The left pin retains all its previous value and receives the transfer from time one divided by \(R-1\). Start with \(F=f(Y_m)\). The only initial bounds are \(\mu|d_j f(Y_m)|\). Sum the contributions of \(B^h\) reaching the left pin by update \(h\). Summing over all possible holding times costs one for each move, since \(\sum_{v\ge0}(1-c)^v c=1\) for \(c=1/(R-1)\). Dropping the upper time barrier gives precisely the upper envelope in (3), with \(\mu\) on its right.

To recover the derivative of the pinned expectation, differentiate \(\mu F=\mu B^hF\) in the pin. The additional term is the covariance of \(B^hF\) with the derivative of \(\log K(x,Y_1)\). This derivative is bounded on each fixed box. The covariance tends to zero. Indeed each time update has a positive density bounded below on the compact slice. In \(R-1\) random updates, one particular ordering of all slices has positive probability. Its joint output dominates a positive constant times product Haar. Subtracting the common part contracts oscillation by a factor strictly below one for each such group of updates. No constant from this limit enters (3).

Now let \(R\) tend to infinity with \(b,n,m\) fixed. The marginal at \(Y_m\) tends to \(P^m(x,\cdot)\). The pinned derivative also converges. For detail, the marginal has the two factors \(K^{[m]}(x,y)K^{[R-m]}(y,z)\), where square brackets mean kernel convolution. The second factor divided by \(\lambda_0^{b(R-m)}\) converges uniformly to \(\Omega(y)\Omega(z)\). Sandwich its middle operator between the two end kernel rows in \(L^2(\sigma)\). Their norms are uniformly bounded on this fixed cube. The operator on the complement of \(\Omega\) has normalized norm strictly below one by compactness and strict positivity (row 2052). This proves the uniform limit. The \(x\) derivative acts only on the first, fixed factor and the normalizer. This proves (3) with its stated quantifiers.

For a scalar weight \(a\), let \(h\) be the sum of the weights of first passages from one to zero. It is finite since \(2a<1\). First passages from \(m\) split uniquely at the first visits to \(m-1,\ldots,0\). Their sum is \(h^m\). Splitting at the first step gives \(h=a+ah^2\). The sum is the smaller root \(q\). For instance the sum with a bounded excursion height starts at \(a\), increases with height, and stays below \(q\) by the recursion \(t\mapsto a/(1-at)\). This recursion counts the successive returns to level one before the last down-step. Both the largest row sum and column sum of \(D_m\) are therefore at most \(q^m\). By weighted Cauchy–Schwarz \(\|H\|_{2\to2}\le a\). Each path of length \(v\ge1\) has \(\|H^v\|_{\mathrm F}\le a^{v-1}\|H\|_{\mathrm F}\). Summing proves the second inequality in (2).

### Counting exact gradients

Write \(p_m(x,y)\) for the density of \(P^m(x,dy)\) relative to \(\nu\). This kernel is symmetric. Its squared integral is \(1+s(2mb)\), by the spectral expansion on the finite cube. The neutral projected kernel annihilates the other sectors. It is Hilbert–Schmidt because its density is continuous and bounded at fixed \(n,b,m\).

Take any finite list of smooth, real, nonconstant positive-eigenvalue modes of \(P\), orthogonal to constants and linearly independent in \(L^2(\nu)\). Use its invariant eigenbasis, with eigenvalues \(\rho_\ell^b\). Smoothness follows by applying the smooth kernel to an eigenfunction and dividing by its nonzero eigenvalue. Their gradients are linearly independent. A combination with zero differential would be constant on the connected product, and its mean is zero. On their gradient span \(V\) define \(A(df)=dP^m f\). Use the ordinary \(L^2(\nu)\) norm of covector fields. Gram–Schmidt on the ordered eigen-gradients makes the matrix of \(A\) triangular with diagonal \(\rho_\ell^{mb}\). Thus \(\sum_\ell\rho_\ell^{2mb}\le\|A\|_{\mathrm{HS}(V)}^2\). No orthogonality of the original gradients is needed.

Fix \(x,i\) and a unit tangent at link \(i\). Evaluation of \(A(df)\) on that tangent is a linear functional on \(V\). By (3) and Cauchy–Schwarz its norm is at most
$$
 \left(\sum_j(D_m)_{ji}^2\right)^{1/2}
 \left(\int p_m(x,y)^2\,d\nu(y)\right)^{1/2}.
$$
For an orthonormal basis of \(V\), the sum of squared evaluations is bounded by its squared norm. Use three orthonormal tangents at each link, sum over \(i\), and integrate \(x\). This gives \(\|A\|_{\mathrm{HS}(V)}^2\le G_m(1+s(2mb))\). Increase the finite list. This proves the first inequality in (2). Exactly one constant mode was removed.

For the late factor, take unit weights and \(p_{ij}=H_{ji}/a\) in row 2039 (5), with the zero convention there. The two sums are at most \(a^2\) because their terms are at most \(aH_{ji}\). Both hold for every drawn-end law. Use the allowed terminal weight \(h=\Omega\) in that row. Its \(Q_1=P\) has base constant at most \(q\) by (3), the \(2\)-norm bound on \(D_1\), and Jensen. Since \(q<1<q_+\), the base is strict. Alternatively (3) gives the spectral rate directly by integration against \(\nu\). The stationary terminal weight changes the proof of the bound only. The final trace is the original periodic neutral trace.

## A physical choice of time and space

**PROVED, conditional.** Fix an admissible \(L\) and its calibrated \(M,g_0\) as in the card. Choose a fixed integer physical slab length \(b_0\ge1\). Set \(b=b_0 L^k\), \(\ell=2^{16}b_0\), \(n=\ell L^k=2^{16}b\) and \(\beta=\mathrm{betaAt}(L,M,k,g_0)\). These choices fix the box and the slab's physical length before selecting cutoffs. Suppose every cube at each of infinitely many such \(k\) has an \(H\) as above with
$$
 \max\{\text{row sums},\text{column sums}\}\le\tfrac14,\qquad
 \max_{ji}H_{ji}\le\frac1{4b^3}.                                     \tag{4}
$$
Then both calibrated inputs hold on those cubes. In fact \(4AB\le1/4\) and \(q=2-\sqrt3<1/2\) works. The column sum and entry bounds give \(\|H\|_{\mathrm F}^2\le d\,a^2/b^3\) with \(a=1/4\). At \(m=32\), \(u_0=64b\), \(u=n/512=128b\), (2) gives
$$
 G_{32}\le 9(n/b)^3 q^{64}\le 9/2^{16}<1/2,\qquad s(u_0)\le9/65527<1.        \tag{5}
$$
Row 2039 (13) now gives \(s(u)\le q^{64}s(u_0)<1/6\). Thus purity is at least \(36/49>457/625\). The quantifier over all cubes at each selected \(k\) gives (PUR-io) by the card and \(\texttt{PurIo.lean}\) 25–27. This uses the exact power of the original transfer. No period comparison or effective spatial action is required. The full condition \(G_m<1\) in (2) permits more concentrated entries if their long-time returns are small.

## An input on ordinary Wilson moments

The following input has finite angular degree at the middle slice. It has no vacuum wave function, prior trace estimate or unknown decay rate. Its coefficients are moments of an open Wilson slab. We give an exact bound for the part removed by the angular projection.

**PROVED, Wilson pin scores.** Let \(p=p_{xz}\) be the middle density of two \(b\)-step slabs with their end orbits fixed. Take \(\beta\ge0\) and use the physical projected kernel from GL8. The projection commutes with the transfer and squares to itself. One can therefore put the gauge and centre averages at the pins and use temporal gauge in the interior, as in row 2050 (5). Positive constants and spatial weights depending only on the pins cancel. A unit change \(v\) of link \(x_i\) then has a score \(S_{i,v}\) before centering. It is the derivative of one hopping exponent. With the sampled vertex gauges and cut sign inserted, it has the form \(\beta\,Y_{1,i}\cdot g(v)_i\). Here \(g\) acts by left and right unit quaternions and possibly a sign. In particular \(|S_{i,v}|\le\beta\). Integrating the interior, or integrating the interior conditional on \(W=w\), gives
$$
 |d_{x_i}p[v]|\le 2\beta p,\qquad |d_{w_j}\log p|\le6\beta.           \tag{6}
$$
For the second bound there are four spatial plaquettes and two temporal hoppings at the middle link. Each derivative has norm at most \(\beta\). The middle normalization is independent of \(w\). This argument includes \(b=1\). It needs distinct plaquette links, which the sides in (4) have.

The six terms also give a ratio at most \(e^{12\beta}\) when just \(w_j\) is replaced by an arbitrary quaternion. This follows before integration, since each term lies in \([-\beta,\beta]\). We use this one-link ratio below.

Take \(s=1+\lceil\beta\rceil+\lceil\log_2 d\rceil\), \(D=2048s\), and \(v_*=D+1\). Let \(\Pi_j\) be the Haar orthogonal projection in link \(j\) onto restrictions of polynomials of real degree at most \(v_*\) on \(S^3\). Set \(\Pi=\prod_j\Pi_j\). Write \(k_*(a,b)\) for the one-link reproducing kernel of this space. Define
$$
 Q=\Pi p,\qquad G_{i,v}=\Pi(d_{x_i}p[v]),\qquad
 K_*(W,w)=\prod_j k_*(W_j,w_j).                                      \tag{7}
$$
Thus \(Q(w)=E_{xz}K_*(W,w)\) and \(G_{i,v}(w)=\operatorname{Cov}_{xz}(K_*(W,w),S_{i,v})\). These are moments of the actual interacting slab, with the pin integrations intact. The projection kernel can change sign. The estimate below proves \(Q>0\).

**Input (F).** There exist a fixed \(b_0\ge1\) and an infinite set of cutoffs at the calibrated \(L,M,g_0\) above such that the following holds on every cube of the prescribed side. Choose a nonnegative array \(h_{ji}\), independent of both pins. Both its largest row sum and its largest column sum are at most \(1/16\). Every entry is at most \(1/(16b^3)\). For the moment polynomials (7), require fluxes \(F_{ji,v}\) with
$$
 -\sum_j \operatorname{div}_{w_j} F_{ji,v}=G_{i,v},\qquad
 |F_{ji,v}(w)|\le h_{ji} Q(w)|v|.                                    \tag{8}
$$
Their coefficients in the left tangent frames are polynomials of degree at most \(v_*\) per middle quaternion. They are linear in \(v\) and measurable in the two pins. Exchanging \(x,z\) gives the reversed test. This finite-degree inequality at each pin pair has only the ordinary Wilson moments in (7) as data. The functions in (8) are tested on the entire middle slice.

The linear equation in (8) always has a solution of the stated degree. Let \(H\) have product Haar law and let \(\ell_j\) be a shortest logarithm of \(H_j\). For a mean-zero density \(G\), the field
$$
 F_j(w)=-\int_0^1 E_H[G(wH^{-t})\,w_j\ell_j]\,dt                    \tag{9}
$$
has negative divergence \(G\). Row 2039 (6) proves this by integrating \(G(y)(f(y)-f(yH))\). Right multiplication by fixed \(H^{-t}\) is linear in each quaternion. Thus (9) preserves degree in the left frames. \(G_{i,v}\) has integral zero by differentiation and projection. One may test (9) itself or add any polynomial flux of zero divergence. The open inequality is relative to \(Q\) at the same middle field.

### Removing all higher angular degrees

**PROVED, every calibrated cube and all pins.** The full density, its moment polynomials, and any solution of the divergence equation in (8) admit a true marked bridge velocity with
$$
 J_{ji}v= F_{ji,v}/p+J^{\rm rem}_{ji}v,\qquad
 \tfrac23p\le Q\le\tfrac43p,\qquad
 \|J^{\rm rem}_{ji}\|\le 1/(128d).                                  \tag{10}
$$
The degree cutoff grows linearly in \(1+\lceil\beta\rceil+\lceil\log_2 d\rceil\). There is no restriction on the slab length \(b\).

Here is the estimate for a single tilt. For \(0\le t\le12\beta\), truncate \(e^t\) after degree \(D\). The positive truncation \(T_D(t)\) satisfies \(0\le e^t-T_D(t)\le 2^{-D}e^t\). Indeed \(D!\ge(D/e)^D\), by integrating \(\log x\) on \([1,D]\) below the sum of the endpoint values. Since \(e<3\) and \(D\ge72\beta\), \(t^D/D!\le2^{-D}\). Subsequent ratios are at most \(1/6\). The omitted series sums to at most one fifth of the degree-\(D\) bound. The inequality \(e<3\) follows by bounding \(1/j!\le2^{1-j}\) for \(j\ge2\), with strict inequality for \(j\ge3\).

Put \(E_j=I-\Pi_j\). Its kernel, including the identity atom, has total variation at most
\(B=1+(D+5)^2\) in its integration variable. In fact the squared \(L^2\) norm of a projection row is its diagonal. The diagonal is constant by transitivity of quaternion translations and equals the dimension by integration. There are at most \((v_*+1)^4\) monomials, since each of four exponents lies between zero and \(v_*\). Apply Cauchy–Schwarz against Haar probability and add one for the identity.

Fix a nonempty set \(S\) of middle links and a unit pin direction. For \(g=d_{x_i}p[v]\) one has
$$
 \left|\prod_{j\in S}E_j\,p\right|\le \alpha^{|S|}p,\qquad
 \left|\prod_{j\in S}E_j\,g\right|\le 2\beta\,\alpha^{|S|}p,\qquad
 \alpha=B e^{12\beta}2^{-D/13}.                                     \tag{11}
$$
To prove it, select \(I\subset S\) with no spatial plaquette containing two links of \(I\). Greedily retaining a link removes at most thirteen candidates, including itself. There are four incident plaquettes with three other links each. Thus \(|I|\ge |S|/13\).

Freeze the hidden variables and all other middle links. The Wilson integrand factors in the selected links as \(\prod_{j\in I} e^{A_j\cdot w_j}\) times a positive common factor. Each \(|A_j|\le6\beta\), by the same count as (6). The integrand for \(g\) has one extra factor \(S_{i,v}-E_{xz} S_{i,v}\), bounded by \(2\beta\). It is independent of the middle at \(b>1\) and has degree at most one per selected link at \(b=1\).

In every selected tilt subtract \(e^{-6\beta}T_D(6\beta+A_j\cdot w_j)\) and keep the product of the remainders. The discarded terms are annihilated by \(\prod_{j\in S}E_j\). Each has a polynomial factor in some \(j\in I\). The remaining tilt factors depend only on other links. Even with the score insertion its degree there is at most \(D+1\). This holds for every value of the unselected links, so the commuting projections in those links cause no problem. After the hidden integrations the remainder has absolute value at most \(2^{-D|I|}p\), times \(2\beta\) for \(g\). To apply the signed kernels \(E_j\), vary all the links in \(S\). The ratio of the resulting \(p\) to its starting value is at most \(e^{12\beta |S|}\) by (6) and its one-link ratio bound. The product total variation costs at most \(B^{|S|}\). This proves (11).

Our choice of degree gives
$$
 2048(1+\beta)d\,e^{12\beta}\alpha\le1.                              \tag{12}
$$
For detail, \(D+5\le2^{12}s\), \(B\le2^{25+2s}\), \(d\le2^s\), \(1+\beta\le2^s\), and \(e^{24\beta}\le2^{48s}\). Here \(s\le2^s\) follows by integer induction. The product \(2048(1+\beta)d B e^{24\beta}\) is at most \(2^{36+52s}\le2^{88s}\). Since \(13\cdot88<2048\), (12) follows.

Expand \(\Pi=\prod_j(I-E_j)\) in (11). Since \(d\alpha\le1/4\),
\(\lvert Q-p\rvert/p\le (1+\alpha)^d-1\le d\alpha/(1-d\alpha)\le1/3\).
The binomial bound here uses \(\binom{d}{t}\le d^t\). Order the links once, and put
\(R_j=E_j\prod_{h<j}\Pi_h\,g\).
The sum of the \(R_j\) is \(g-\Pi g\). Each \(R_j\) has Haar mean zero in its own link. Expanding just the preceding projections gives
\(|R_j|\le 2\beta\alpha(1+\alpha)^{j-1}p\le4\beta\alpha p\).

Apply the one-link version of (9) to \(R_j\) with all other links fixed. This flux corrects its divergence at output \(j\) alone. Along that one Haar arc the density ratio costs at most \(e^{12\beta}\), and the arc length is at most \(\pi<4\). After division by \(p(w)\) the block norm is at most \(4\pi\beta e^{12\beta}\alpha\le1/(128d)\) by (12). The arctangent integral gives \(\pi/4<1\). The construction is linear in \(v\). Adding the fluxes proves (10). The volume enters the angular degree through a logarithm because the correction never divides by a product of conditional densities.

In particular, if a smooth invariant test has \(\Pi f=0\), its entire marked derivative is represented by \(J^{\rm rem}\). Orthogonality gives \(\int f G_{i,v}\,d\sigma=0\). For every pin pair and link,
$$
 |d_{x_i}(b_{xz}f)|\le \frac1{128d}\sum_j b_{xz}|d_j f|.
$$
Both pin orders obey this estimate at the calibrated couplings. The transfer can mix these tests with retained angular modes. The full trace still requires control of the retained modes.

**PROVED, (F) implies (i) and (ii).** Use \(H_{ji}=2h_{ji}+1/(128d)\). Its row and column sums are at most \(17/128\), and each entry is at most \(17/(128b^3)\) since \(b^3\le d\). These are within (4). Equations (8), (10) and integration by parts give the bridge identity for the original Wilson law. If needed, averaging over independent end and middle orbit actions preserves all block bounds by convexity, as in row 2039. Equations (1)–(5) give the base, the strict drift, the early trace and the passing time.

## What the actual early trace loses above the angular cutoff

**PROVED without (F).** Let \(t\ge1\) and let \(K_t\) be the exact neutral symmetric Wilson kernel for \(t\) steps on this cube. Use the projections in (7). Then
$$
 \frac{\operatorname{Tr}[(I-\Pi)K_t^2]}{\operatorname{Tr} K_t^2}
 \le d\,4^{-D}.                                                       \tag{13}
$$
This includes the required early time \(2t=64b\), at the actual \(\beta_k\). More generally (13) works for any integer \(D\ge\max(1,72\beta)\) and the corresponding \(v_*\).

To see this, freeze the hidden variables and all but one link \(w_j\) at the terminal face. The exponent in that link is \(A\cdot w_j\) with \(|A|\le3\beta\). The four spatial plaquettes have half weight and there is one temporal hopping. Gauges and centre signs change the coefficients by isometries. Apply the positive Taylor approximation used in (11), with the same shift \(6\beta\). After the hidden integrations the resulting kernel is polynomial in \(w_j\) of degree at most \(D\). Its pointwise absolute error is at most \(2^{-D}K_t\). Orthogonal projection gives the best approximation in product Haar \(L^2\). Thus \(\|(I-\Pi_j)K_t\|_{\rm HS}^2\le4^{-D}\|K_t\|_{\rm HS}^2\) with the projection acting on the terminal variable. Commuting orthogonal projections satisfy \(I-\prod_j\Pi_j\preceq\sum_j(I-\Pi_j)\), as is seen on their joint zero-one eigenspaces. Summing and using symmetry of the kernel proves (13).

There is also a joint estimate. If no spatial plaquette meets two links of \(I\), the thermal fraction with **all** links of \(I\) above the cutoff is at most \(4^{-D|I|}\). Freeze the remaining variables and use a product of Taylor remainders on \(I\). All discarded terms are killed by at least one of the commuting projections \(I-\Pi_j\). The product remainder is bounded by \(2^{-D|I|}K_t\). Squaring its \(L^2\) bound proves the claim. This calculation uses the interacting Wilson weight at the specified \(\beta\).

For a basis-independent reading of (13), set \(r_0=\operatorname{rank}\Pi\), and order the neutral eigenvalues decreasingly from index zero. The sum after the largest \(r_0\) thermal eigenvalues is at most \(d\,4^{-D}\operatorname{Tr}K_t^2\). Indeed the diagonal weights of \(\Pi\) in an eigenbasis lie in \([0,1]\) and sum to at most \(r_0\) on the positive spectrum. Their weighted sum is maximized by filling the largest \(r_0\) slots. This bound on a fraction of the whole trace leaves the occupation of the retained slots open. In particular it does not count the vacuum component of each angular mode as an excitation.

There is a finite-matrix upper bound that avoids the vacuum function. Put \(C_t=\Pi K_t\Pi\), \(\epsilon=d4^{-D}\). The two omitted Hilbert–Schmidt blocks \((I-\Pi)K_t\) and \(\Pi K_t(I-\Pi)\) are orthogonal and each has squared norm at most \(\epsilon\|K_t\|_{\rm HS}^2\) by (13) and symmetry. The retained block is orthogonal to both. Also \(\|C_t\|_{\rm op}\le\|K_t\|_{\rm op}=\lambda_0^t\) and \(C_t\ne0\), since the positive kernel has positive integral against the constant function. Hence for \(2\epsilon<1\),
$$
 1+s(2t)\le
 \frac{\|C_t\|_{\rm HS}^2}{(1-2\epsilon)\|C_t\|_{\rm op}^2}.
$$
For instance \(\epsilon\le1/8\) and a retained squared-norm ratio at most \(3/2\) give \(s(2t)\le1\). This is an alternative way to test the early trace when only the averaged drift of row 2039 is available. The retained matrix bound is open at calibration.

## Attacking the low-degree inequality

**PROVED, two estimates for its Wilson source.** We derive two bounds for \(g=d_{x_i}p[v]\), with \(|v|=1\). For a pin \(x_c\) gauge equivalent to a configuration of central links, let \(\delta_l=\operatorname{dist}(x_l,(x_c)_l)\). Then at any opposite pin and every \(w\),
$$
 \frac{|g(w)|}{p(w)}
 \le 2\beta\,\min\!\left\{1,\ \delta_i+\beta\sum_l\delta_l,\
                (1-e^{-2\beta d})^{b-1}\right\}.                    \tag{14}
$$
For \(b=1\) the last term is one, including at \(\beta=0\).

For the pin estimate, the first-pin dependence after deleting its outer spatial weight is an exponential of a sum of \(d\) one-hop traces. Each summand has gradient at most \(\beta\) in its own link. On the round sphere its Hessian is minus its value times the metric, since its restriction to every unit-speed great circle has second derivative minus itself. In the log of either the fixed-\(w\) integral or its \(w\)-integral, the mixed Hessian blocks are means of these Hessians plus covariances of two scores. Cauchy–Schwarz bounds each covariance on unit vectors by \(\beta^2\). Subtracting the two log Hessians bounds the \(i,l\) block of \(\nabla_x^2\log p\) by \(2\beta{\bf1}_{i=l}+2\beta^2\).

At a central-link pin, simultaneous constant vertex gauge rotations fix \(x_c\). They conjugate an imaginary tangent quaternion by every unit quaternion. A covector fixed by all those rotations is zero. Separate orbit invariance of the kernel therefore gives \(d_{x_i}p=0\) for every link. Gauge transport gives the same property at the indicated gauge images. Integrate the Hessian bound on link geodesics from \(x_c\) to \(x\), parallel transporting the tested tangent. This proves the middle bound in (14).

For the time estimate, apply the minorization used on PR 10114 to an open bridge. After removing spatial endpoint factors, the one-step hopping integral lies in \([e^{-\beta d},e^{\beta d}]\). At a backward step toward \(x\), all other factors in the next-slice density depend on its argument and on the remaining length. The normalized kernel dominates \(e^{-2\beta d}\) times the corresponding common probability, independent of the slice it starts from. Subtracting the common part contracts the oscillation of a bounded test by \(1-e^{-2\beta d}\). The conditional mean of the first-hop score at \(Y_1\) is bounded by \(\beta\) and depends only on \(x,Y_1\). Moving back from \(w=Y_b\) entails \(b-1\) such steps. Its mean conditional on \(w\) has oscillation at most \(2\beta(1-e^{-2\beta d})^{b-1}\). Centering it under the full bridge gives (14). This is a bound on a marked moment, using the fixed-volume minorization already on file.

These estimates pay the relative flux bound on an explicit subset of pin space. Let \(C_*=(3\pi/2)B^d e^{6\beta d}\), with \(B\) as in (11). The one-link projection has total variation at most \(B\), and \(\sup p/\inf p\le e^{6\beta d}\). For the latter bound compare two middle slices using the full spatial weight (there are \(d\) plaquettes) and the two hopping layers (each has \(d\) terms). Each trace has range two. All remaining positive factors integrate out. From (9), (10) and (14) we get
$$
 \sup_{j,w}|F_{ji,v}(w)|/Q(w)
 \le C_*\,2\beta\,\min\!\left\{1,\ \delta_i+\beta\sum_l\delta_l,\
                              (1-e^{-2\beta d})^{b-1}\right\}.        \tag{15}
$$
Thus every first pin with \(2\beta C_*(\max_i\delta_i+\beta\sum_l\delta_l)\le1/(16d)\) satisfies the marked part of (8) with \(h_{ji}=1/(16d)\), for *every* opposite pin. This includes an open neighbourhood of each indicated pin on each finite calibrated cube. At the central pins all the fluxes are zero. The same assertion applies to the reversed derivative when its varying pin is in this set.

For arbitrary pins the last factor in (15) does not pay (8) at the specified times. For \(\beta\ge1,\ b\le d\), one has \(e^{2\beta d}\ge1+2\beta d\ge2b\), so \((1-e^{-2\beta d})^{b-1}\ge1-(b-1)e^{-2\beta d}\ge1/2\). This compares the sizes of two explicit bounds. It gives no lower bound for the actual current. The missing estimate is propagation of the low-degree force on generic pins with the two sums and the entry bound of (8).

The same symmetry removes two directions at more pins. If a gauge puts all the pin links in one circle subgroup, constant conjugation by that circle fixes the pin. In a left frame it rotates the transverse two-plane. An invariant linear functional vanishes on that plane. Thus both transverse force polynomials in (7) vanish exactly there, even for large Abelian plaquette angles. The axial direction and generic noncommuting pins remain in the test.

### The first surviving moment on a generic pin pair

**CITED and PROVED for (7).** Row 957, Lemma FOREST, gives product Haar marginals on a forest by vertex gauge averaging. Check 958 requires the boundary conditions to preserve those vertex gauges. The two orbit pins here preserve the *independent* middle gauges. Consequently every test supported on a middle forest has pin-independent expectation. Its pairing with \(G_{i,v}\) vanishes, since \(\Pi\) preserves support and the Haar integral. In particular all nonconstant coefficients supported on at most three links vanish. On these large cubic tori any three distinct links form a forest.

Consider a single elementary spatial plaquette \(P\) and write \(f_P(w)=\operatorname{Re}W_P\). In the space of functions homogeneous of degree one in each of its four link quaternions, the gauge-invariant subspace is spanned by \(f_P\). Indeed tree gauge on three edges leaves a single holonomy up to conjugation. Restricting the function to that representative gives a conjugation-invariant linear function of the last quaternion. Only its real part survives. Under product Haar the holonomy is Haar and \(\int f_P^2=1/4\) by coordinate symmetry, as in the PR 10114 loop calculation. Hence the orthogonal component of \(G_{i,v}\) on this invariant line is exactly \(4 c_{iP,v} f_P\), where
$$
 c_{iP,v}=\operatorname{Cov}_{xz}(S_{i,v},f_P(W)),\qquad
 |c_{iP,v}|\le\sum_{j\in P}h_{ji}\le\frac{1}{4b^3}
 \quad\text{if (F) holds}.                                          \tag{16}
$$
In fact \(\Pi f_P=f_P\), and \(\int f_P G_{i,v}=c_{iP,v}\). To get the bound, test (8) with \(f_P\). Each of its four link gradients has norm at most one, and \(\int Q=1\). For a fixed marked pin link and unit direction, the sum of the absolute \(c_{iP,v}\) over all plaquettes is at most \(4\sum_j h_{ji}\le1/4\). The row bound gives the same \(1/4\) after summing over marked pin links for a fixed plaquette, with a unit direction chosen at each link.

This component has an explicit polynomial flux supported on the four links. On each such link take \(c_{iP,v}\nabla_j f_P/3\). The round Laplacian in that link sends \(f_P\) to \(-3f_P\), by tracing its great-circle Hessian in three tangent directions. Thus the four negative divergences sum to \(4c_{iP,v}f_P\). This solves the linear equation for the component. Its cost relative to the full \(Q(w)\), and the physical-size bound in (16) on generic pins, are open. Equation (16) specifies a first low-degree response that could refute (F). Passing it would leave the higher loop coefficients to bound.

### A finite set of pins with a proved error margin

**PROVED.** The low-degree inequality admits the following sufficient test on each fixed calibrated cube. It uses the sum of round link distances over the two pins. Choose a finite net of pin pairs of radius
$$
 \tau=[2^{14}d(1+\beta)^2 B^d e^{6\beta d}]^{-1}.                    \tag{17}
$$
Such a net exists by compactness. Require one array for the *whole* net. Suppose that (8) holds there with both sums at most \(1/64\) and largest entry at most \(1/(64b^3)\). Then (F) holds at all pin pairs on this cube.

Join an arbitrary pair to a net point by shortest link geodesics, of total length at most \(\tau\). Transport the tested unit tangent in parallel along its first-pin link. By (6) at either pin, every density on the path is at most \(e^{2\beta\tau}p\), with \(p\) the starting density. The Hessian estimate in (14) holds along this path. For a move of the opposite pin the bound is \(2\beta^2\), since the mixed second derivative of the unintegrated exponent is zero. Differentiate \(g=p\,d_{x_i}\log p[v]\). Its variation has absolute value at most \((2\beta+6\beta^2)e^{2\beta\tau}\tau p\). The analogous bound for \(p\) itself is \(2\beta e^{2\beta\tau}\tau p\).

Use primed letters at the net point. The total variation of the product projection costs at most \(B^d\). Also \(e^{2\beta\tau}\le2\), since \(2\beta\tau\le1/2\) and \(e<4\). By the ratio bound used in (15) and \(Q\ge2p/3\), we have \(Q'/Q\le2\). More explicitly, \(|Q'-Q|/Q\le 6B^d e^{6\beta d}\beta\tau\le1\). Apply the polynomial flux (9) to \(G-G'\). Its block norm divided by \(Q\) is bounded by
\(96 B^d e^{6\beta d}(1+\beta)^2\tau\le1/(64d)\).
Add this correction to the net-point flux with transported input. The new envelope is \(2h_{ji}^{\rm net}+1/(64d)\). Its sums are at most \(3/64\), and its entries at most \(3/(64b^3)\). Assign the first available nearest net point in a fixed ordering. Since \(\tau<\pi\), parallel transport along each needed shortest arc is unambiguous and the construction is measurable. All terms have the required middle degree. This proves the finite-pin test.

Equation (17) controls interpolation error. Verifying the moment inequalities at the net points, with uniform coverage of infinitely many cutoffs, is still a scientific input. The net can be extremely large.

### Replacing the coefficient integrals with Wilson polynomials

**PROVED.** Even the integrals that define (7) can be removed from the open test with a uniform error allowance. Keep the exact physical times, both pin gauge averages and the neutral signs. Drop both outer spatial factors since they cancel. There are at most \(T=4bd\) factors in the joint density of the \(2b\)-step bridge. Indeed the \(2b-1\) interior spatial slices and the \(2b\) temporal layers each have \(d\) terms. Write each weight as \(e^{-\beta}\exp[\beta(1+u)]\) with \(-1\le u\le1\). Its constant factor cancels. Replace its exponential by the positive Taylor polynomial of degree \(J\). Choose the integer \(J\ge\max(1,12\beta)\) large enough that
$$
 \eta=T2^{-J}\le [2^{15}d(1+\beta) B^d e^{6\beta d}]^{-1}.           \tag{18}
$$
The right side is positive on each cube, so such an integer exists. The one-tilt proof above applies with \(t\le2\beta\). The unnormalized product ratio lies in \([1-\eta,1]\) by the product inequality \((1-a)^T\ge1-Ta\) for \(0\le a\le1\). After normalization the joint law has density ratio in \([1-\eta,(1-\eta)^{-1}]\) relative to the exact law. The absolute change of ratio is at most \(2\eta\).

Denote the resulting expectations by a prime in this paragraph only. Compute \(Q'\) and \(G'\) by replacing the expectations in (7), keeping the exact bounded insertion \(S_{i,v}\). The covariance has zero middle integral because the projection preserves the constant function. The calculation only uses this bounded insertion and the change of measure. The middle marginal changes pointwise by at most \(2\eta p\). Its unprojected centered score density changes pointwise by at most \(6\beta\eta p\). To see the latter bound, in the common joint law write the difference as the change of density ratio times \(S_{i,v}-E' S_{i,v}\), plus the change of its mean. These two costs are at most \(4\beta\eta\) and \(2\beta\eta\), before marginalizing. After projection,
$$
 |Q-Q'|/Q\le3B^d e^{6\beta d}\eta,\qquad
 \pi\,\|G-G'\|_\infty/\inf Q\le36\beta B^d e^{6\beta d}\eta.         \tag{19}
$$
The second estimate uses \(\pi<4\), \(Q\ge2p/3\) and the full middle density ratio. It is at most \(1/(256d)\) by (18). Also \(0<Q'\le2Q\).

Thus one may use the *polynomial* ensemble at every point of the net (17). Require a common array with both sums at most \(1/256\), and entry bound \(1/(256b^3)\), in (8) with \(Q',G'\). Equation (9) corrects the source difference. For the exact moments on the net the array \(2h^{\rm poly}_{ji}+1/(256d)\) meets the \(1/64\) tests. The net extension then gives (F). These margins cover every link and every pin. The cutoffs still require a common physical \(b_0\) and an infinite passing set of estimates.

The coefficients of this last test are rational functions of \(\beta\) and the pin quaternion coordinates. In left input frames every hopping score and every plaquette trace is polynomial in quaternion coordinates. Normalization uses strictly positive partition integrals. A finite sum over signs and product Haar integration complete each coefficient. To see that the Haar arithmetic is rational, take a homogeneous monomial \(P\) of degree \(t>0\) on \(\mathbb R^4\). The radial form of the Euclidean Laplacian on \(r^tP(w)\) gives \(\Delta_{S^3}P=\Delta_{\mathbb R^4}P-t(t+2)P\) on the unit sphere. It follows by differentiating in the metric \(dr^2+r^2 ds_{S^3}^2\), whose volume factor is \(r^3\). Integrate the spherical divergence over the closed sphere. Its mean vanishes, so the Haar moment equals the mean of \(\Delta_{\mathbb R^4}P\) divided by \(t(t+2)\). This reduces to lower degrees and the constant moment one. Finally obtain the kernel \(k_*\) by inverting the Haar Gram matrix in an independent monomial basis. Such a basis can be selected by exact row reduction since all Gram entries are rational. Rational pins are dense by stereographic projection, so a finite net can use them with any prescribed positive radius. A numerical value of \(\beta_k\) is unnecessary for the reduction. No evaluation of these large polynomial inequalities at the calibrated cutoffs was performed.

## Why passing purity does not imply (F)

**PROVED, comparison of implications.** Keep the spatial \(SU(2)\) links, the vertex gauges and all centre cuts. Use a comparison transfer that acts through one fixed elementary plaquette. This dynamics singles out that plaquette. At every cutoff it passes purity. Its marked response violates (4) for every fixed positive physical slab length \(b_0\) at sufficiently late cutoffs.

Put \(m=L^k,\ t=1/(16m)\), \(r=4^{-1/m}\). With \(y=\operatorname{Re}W_P(x)\), set \(f(x)=y/\sqrt{y^2+t^2}\), \(v=\int f^2 d\sigma\). The plaquette is invariant under the gauges and centre cuts. Its Haar real part has density \((2/\pi)\sqrt{1-y^2}\) by polar integration on \(S^3\). Symmetry gives \(\int f=0\). Bounding the density by \(2/\pi\) and integrating \(t^2/(y^2+t^2)\) on the real line gives \(1-v\le2t\). Bernoulli's inequality gives \((1-1/(8m))^m\ge7/8>1/4\), so \(v>r\).

The kernel \(1+(r/v)f(x)f(w)\) is smooth, strictly positive, separately invariant and positive semidefinite. Integration gives its only nonzero eigenvalues \(1,r\). At \(b=b_0m,\ u=128b\) the entire excited sum is \(4^{-128b_0}<1/6\).

Choose both pins with plaquette real part zero. Move a single link \(i\) of the first pinned plaquette in a unit direction with \(|d_i y|=1\). For instance, put three links at the identity and move the fourth on a great circle at angle \(\pi/2\). The \(b\)-step kernel replaces \(r\) by \(r^b\). With the other pin fixed at its zero, the middle mean of \(f\) is exactly \(r^b f(x)\). Its derivative has magnitude \(r^b/t\). The four middle gradients of \(f\) are each at most \(1/t\), and all others vanish. The velocity identity forces \(\sum_{j\in P}H_{ji}\ge4^{-b_0}\). This contradicts the \(1/(4b^3)\) entry bound at late cutoffs. Thus the spatial spread in (F) adds information even in the separately gauge- and centre-invariant class. This example changes the transfer law and gives no counterexample for Wilson.

## Verification and summary

**PROVED by hand, author only.** A pointwise envelope on marked velocities gives the return inequality (2). Its Frobenius norm counts the excited neutral states with multiplicity. On the exact Wilson slab the angular projection (7) removes a current of norm at most \(1/(128d)\) per pair of links, uniformly at the calibrated couplings. All tests orthogonal to the retained angular space already obey this bound. Independently, (13) bounds the fraction of the actual early thermal trace outside that space.

**ARGUED.** The estimate that still needs Wilson dynamics is (8) on low angular modes at generic pins. An open-slab calculation can first test the single plaquette force in (16). Its absolute row sum, column sum and largest entry carry different information. **GUESSED.** At some fixed physical slab length these plaquette coefficients may obey all three bounds uniformly along an infinite set of calibrated cutoffs. This would settle only the first surviving channel.

Lean 4.36.0 checked nine declarations, including uniform degree arithmetic, the time and purity budgets, and the integer recurrence for all even Haar monomial numerators. For half-degrees \(a_j\) of total \(A\), the numerator is \(\prod_j(2a_j-1)!!\) and the denominator is \(\prod_{h=0}^{A-1}(4+2h)\), with empty products one. In the Laplacian recurrence the term with exponent \(2a_j>0\) contributes \(2a_j\) times the full numerator after the lower-degree denominator is factored out. Summing gives \(2A\), proving the formula by induction. Odd-coordinate moments vanish by reflection of the sphere. The replay uses \(\texttt{import Init}\), kernel reduction for the fixed numerical decisions, and at most \(\texttt{propext}\), \(\texttt{Classical.choice}\) and \(\texttt{Quot.sound}\). The analytic transport and trace arguments are written proofs and await independent checking. [Lean source](../ym4d-driftcal/CalibratedDrift.lean) · [Replay script](../ym4d-driftcal/replay.sh)

RESULT: Both calibrated drift-chain inputs follow from the low-degree Wilson flux bound (F). It gives \(4AB\le1/4\) and \(s(64b)\le9/65527\) on the same cubes. The higher angular contributions are bounded at every calibrated coupling. The required low-degree bound at generic pins on infinitely many cutoffs is open. Calibrated (PUR-io) remains unproved.
