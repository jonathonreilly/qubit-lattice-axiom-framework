# Repo search

**CITED.** The lane is at `a10e3f1fc19e`. The row-specific prior note is absent. I searched `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`) for a moderate floor or threshold, an explicit weak-coupling block step, FL3b, a constrained or background-field determinant, and a polynomial truncation of a ghost determinant. Paths starting with `library/` in this note are relative to the lane.

- `pr/10114`, `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md`, 1741–1752, makes the soft-scheme flow (F) open. Its estimate on the plaquette mean also assumes a moderate-threshold small-field bound. Copies occur on `pr/10133`. The soft-scheme constants remain open.
- `pr/10114`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md`, 459–470, keeps the full determinant and gets $b_N=N^2 C_L(\kappa)-B_L(\kappa)$. It bounds $B_L$ for small positive $\kappa$. The charged term, each net sign and the repeated flow stay open. I keep all those terms in the proposed test.
- `origin/main`, `research/ym4d/library/out-gw.md`, 53–59, proves local Wilson estimates using Bałaban's plaquette expansion. Its comparison retains the account's current and kernel terms. Its scope excludes a general-field response identification. `library/prior/repo-search-2026-11-08.md`, 401–421, distinguishes agreement of flat fibre minima from matching the completed physical Hessian and its boundary terms. A search for a Chebyshev estimate of the gauge determinant hit an unrelated chirality note on the five refs and a strong-side methods list in `library/gap-blockstep3-check-opus.md`.
- On main, `research/mass-gap/library/gap-skeleton.md`, line 125, lists Bałaban’s UV stability result on tori. The source note `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/nonidentity-compact-prior-art-20261109.md`, 26–31, records the regular fixed-average minimizer up to gauge and Dimock’s Abelian quadratic comparison. The compact Wilson return requires a further estimate. Searches for axial or block-average coercivity near a floor constant and for a nonlinear Faddeev–Popov chart radius returned no specific match on the five refs.
- The relevant registry entries include `C-one-loop` (the account's odd-scale finite-part bound), `B3-NONLINEAR` (the account's two nonlinear errors), and `OL-TRANSFER` (the whole-lattice Hessian of its repaired localization). Those have their own sources and owners. This row builds a determinant bound for gauge transformations fixed at a period-two or period-three set of roots. The proposed Wilson step has scale three.

## Plan

1. Read the goal, row rules, prior search, index, registry and ladder entries. Check the specified refs for the statement and the method. Record the closest results here.
2. Select an uncovered weak-step component. Specify each input, output, constant, cost and outstanding proof obligation. Test the proposed floor against the ledger.
3. Build the first component by a proof or an exact small instance. Give its U(1), five-dimensional SU(2) and K7 readings. Check the scope of the result and update the ladder in this file.

## Starting point

**CITED.** Rows 1841, 1846, 1847, 1850 and 1855 leave distinct gaps. The first proves a gain on a fixed pair of meshes. Its hypothesis on the mesh fails along a fixed physical box. The second controls the prescribed tents in a free field and leaves the interacting connected covariance open. The third and its Grok check put a necessary condition $x>2^{2881}$ on the release's five-term locality estimate, even with the stated margins removed. With the release margins the condition is $x>2^{8089}$. Row 1850 returns a cut at two lengths, without a signed change for the retained masses. Row 1855 gives $L_c^{d-4}y$ on closed tree flux for both blocks. Its local change of coarse coordinates shifts the *full* transverse Hessian while preserving the one-cell pin. These results leave the repeat floor open. [Fixed meshes](gap-weak-edge-astra62.md) · [Tents](gap-weak-cumulant-astra62.md) · [Release and Grok check](gap-weak-step-fable-check-grok.md) · [Cuts](gap-weak-new-astra62.md) · [Closed flux and Hessian](gap-weak-smeared-astra62.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of the text, use Tadeusz Bałaban's background-field method. At source revision $\mathtt{31a47c543775}$, outline QC3 defines a transported average, B3 asks for the lattice coefficient and two nonlinear errors, and Theorem 2.11 assumes a tube and coupling ceiling before returning its class. RF11a needs the response to the actual coarse background. RF12 includes both saddle determinants. The change of gauge must carry the coarse gauge displacement, the off-shell current and the second derivative of the constraint. CA-I 3807–3832 takes the whole-lattice Hessian moment. CA-I 3898–3932 cites a bounded *cumulative* one-loop error. CA-II 27042–27060 and 27108–27118 proves the cumulative comparison under its flow and one-loop hypotheses and reserves the sign of each increment. CA-III 36809–36860 gives convergence of individual Gaussian coefficients under stationarity and the offset assumptions. CA-I 4136–4161 and 4190–4208 cites CMP 109, Theorem 3, and CMP 116, (2.31), with the coupling ceiling chosen last. CMP 122b, Theorem 1, also assumes small couplings in the quoted record. The original Bałaban pages and an explicit numerical threshold for a new block are **UNVERIFIED**. [Outline index and source lines 3986–4004, 7976–7987](sa-index/README.md) · [19435–19443](sa-index/chunk-17.md) · [20348–20412, 21100–21122](sa-index/chunk-19.md) · [Obligations](sa-index/obligations.md) · [CA-I, one-step theorem](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4161) · [CA-II, scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27108-L27118) · [CA-III, convergence](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L36809-L36860) · [Bałaban quotations](lit-balaban.md)

**ARGUED.** I selected a gauge that fixes transformations at coarse roots. A second search for “Dirichlet ghost”, root-fixed or killed gauge determinants, magnetic killed walks and dyadic roots returned no matching theorem on the five refs. I also checked the lane registry and nearby core entries. The first component expresses the magnetic Hessian of this site determinant as a sum over closed walks and bounds its tail. A factor of three fits a selectable odd release scale. I include the dyadic case for comparison with FLOOR. The hand construction also gives a radius for invertibility of the real gauge Jacobian and a covariance ceiling for the bare constrained Wilson Gaussian. The working floor estimate is $313600$ in bare Wilson units, or $102400$ if the wider chart passes. The complete Gaussian increment and the interacting return are open at both values.

## The ternary Wilson block

Take $b=3$ and retain the root sites $R=3\mathbb Z^d$ modulo the periods. Partition the torus into $C_y=y+\{-1,0,1\}^d$, $y\in R$. For a positive coarse bond $c=(y,y+3e_\mu)$, choose $t$ uniformly in that cube of offsets, then order its nonzero signed coordinate steps uniformly. Take the path from $y$ to $y+t$, the three straight $\mu$-steps, and the reverse of the translated first path back to the far root. Average the resulting unit quaternions with those weights. Normalize the sum to length one. At a zero sum, use the straight coarse transport. Reverse a negative bond. Use complex numbers in U(1). The centered stencil has at most $3^d d!$ paths per coarse bond. It is fixed before choosing any coupling, volume or source.

**PROVED.** Left and right multiplication by unit quaternions preserve both the norm and addition. Telescoping along each path therefore makes this Borel map equivariant at the two roots, including at its fallback. At the identity its derivative is the weighted path sum, since normalization acts as the identity on imaginary tangent vectors there. For each twist and each period, integrate the constant function one against the pushforward. This gives its original unnormalized mass, including with sources held in the fine weight. Equality of the finite-volume source functions also preserves their derivatives wherever they exist. Bundle transitions are used on paths that cross a seam. Thus the twist sum can be taken *after* this identity. This is the exact-marginal carry of CONT CT4 in a specified block. Densities, their differentiability near flat coarse fields and a common local representation require separate proofs. For K7 the same pushforward uses its two plaquette couplings. It works also in U(1) and on the five-dimensional lattice.

## What the complete step must certify

**ARGUED design.** Start from one bare Wilson measure with $y_0=\beta=4/g_{\rm std}^2$. At depth $j$ integrate its exact $j$-fold marginal. On the untwisted torus let $\Gamma_{j,\Lambda}$ be its negative log density against product Haar on coarse bonds, wherever the density is smooth near the identity. Fix the additive constant there for differentiation. Keep the original unnormalized mass in each sector. In current lattice units use the two probes $h_c(x,2)=T\cos(p x_1)$ and $h_s(x,2)=T\sin(p x_1)$, zero on other bonds, with $T=i\sigma_3$. Define

$$
 {\cal B}(\Gamma_j)=\lim_{p\to0}\lim_{\Lambda\nearrow\mathbb Z^4}
 \frac{\sum_{h\in\{h_c,h_s\}}\left.\partial_t^2\Gamma_{j,\Lambda}(\exp(th))\right|_{t=0}}
 {|\Lambda|\,|e^{ip}-1|^2},\qquad y_j={\cal B}(\Gamma_j).
$$

Use compatible periodic boxes at each fixed nonzero wave number. The two probes have unit combined curl energy after this division. Existence of the limit is required at every reached depth. Evaluating the coarse action on these backgrounds fixes the readout. Integrating over the coarse field would instead preserve the entire sourced mass.

Fix the block, the gauge, the normalization and all budgets before the torus, the cutoff $K$ and the depth $j$. For every rectangular torus that admits the next step, each twist, and both time periods, require a common construction on the actions actually reached from Wilson. Include every prefix with $y_j\ge Y_w$. The output is the exact child and enough data to apply the same tests once more if $y_{j+1}\ge Y_w$. The first child below $Y_w$ also needs its data and masses. Use periods divisible by three and at least nine on every input mesh for the bare estimates below. The magnetic readout uses increasing tori. The 4D SU(2) target in ledger units is

$$
 c=\frac{11\log3}{3\pi^2},\qquad
        y_j-\delta_+\le y_{j+1}\le y_j-\delta_-,
   \qquad \delta_\pm=c\pm5/32 .                                             \tag{W}
$$

The wider-chart variant below also tests a smaller positive decrement. Here $\delta_-=c-5/32>0$, since $\log3>1$ and $\pi^2<10$. The following budgets are choices for a proof attempt. An open budget is **UNVERIFIED** even when its number is explicit.

Start with $A_0=\sum_p(1-\tfrac12\operatorname{tr}U_p)$. On each regular branch set $A_{j+1}(V)$ to the constrained minimum of the full $A_j(U)$ at the specified block value $M(U)=V$. Retain its full Gaussian action as a second function. Obtain the latter by Gaussian integration in the actual tangent fibre at the minimizing background, with the previous Gaussian term pulled back to that background. Include the Haar, fibre, site and coarse Jacobians. Subtract the flat value in each logarithm. Compute the Gaussian decrement $b_j^0$ as the parent minus child ${\cal B}$ of these Gaussian actions. The classical contribution must have unit tree stiffness at every depth in 4D. Assign a new mark to a failed chart or an additional competing branch, as well as to a large fluctuation. Integrate such labels in the *same* sector law. Record the remaining regular and marked contributions to $y_j-y_{j+1}$ as $r_j$ and $l_j$. Their sum must come from the exact logarithms.

Use $H=98$ and the real chart radius $r=1/28$ for the first design budget. For a grouped, gauge-invariant regular remainder $E_X$ supported on a connected set of links $X$, use

$$
  N_j=\sqrt{y_j}\sup_e\sum_{X\ni e}e^{|X|/(4H)}
       \sup_{B,z}|E_X(B e^z)| .
$$

The inner supremum is on the admitted real regular branch and its complex link ball $\max\|z_e\|_{\rm op}\le\min\{r/4,1/(16H)\}$, after the stored vacuum, classical, Gaussian and extracted marginal terms have been removed. Keep their exact normalizers. For a family of marked terms, use the larger of two costs. The first is the supremum over links $e$ of the sum of their normalized integrated total variations for $X\ni e$, with weights $2^{|X|}$. Normalize by the zero-source mass in that twist and on that torus. Integrate the exterior in the reached law, including any conditional normalizer. The second is the absolute magnetic cost. In the two-probe definition of ${\cal B}$, sum the absolute second derivatives of the connected local logarithm terms before taking the volume average and the $\limsup$ in box size and then $p\to0$. Use total variation for any labels still stored. Use gauge-invariant groups of terms before taking absolute values. Call this maximum $z_j$. A representation must exhibit its groups and give both costs. Taking an absolute value only after a sum over labels would miss this condition.

| Link | Input and required output | Standing and cost |
|---|---|---|
| Exact block and bare entry | Wilson weight with its twists and time periods. Carry each mass and its fine sources by the normalized path mean. Start with $N_0=z_0=0$ for *old* remainders. Keep all of the bare compact integral. | **PROVED** for the measure map and its flat differential. At most $3^d d!$ paths per coarse bond. The law after one step includes interactions on many bonds. |
| Regular background and gauge | On each admitted chart construct the actual stationary point and the tangent constraints, including their second derivatives. Require ${\cal B}(A_j)=1$ for the unit classical action $A_j$ in 4D, and $y_j C_j\le16I$ for the regular Gaussian covariance. Use $r=1/28$. Account for the gauge volume on every chart and for chart overlaps. | **ADAPT** Bałaban's construction. (1), (4) and (5) give the real site margin and $v\le15$ at flat bare entry. The corresponding form bounds on curved backgrounds, analytic continuation of the full chart and the same 16 at later depths are **UNVERIFIED**. A patch of $P$ sites has up to $3dP$ real link components. A dense Hessian solve costs order $(3dP)^3$ arithmetic operations per background, in addition to proving the infinite-volume tail. |
| Complete Gaussian response | From those charts, compute both form traces, the site term, Haar and constraint Jacobians, the current paired with the curvature of the constraint, and the derivative of the saddle with the coarse wave. Show $\vert b_j^0-c\vert \le1/16$ at *each* reached depth. Require a convergent infinite-volume coefficient with the given order of limits. | **ADAPT** RF11–12 for the new block and gauge. (2) provides a site enclosure of width below $1/1024$. Charge the other truncation errors inside the $1/16$. First test the entire $j=0$ Gaussian increment. A result outside this budget rejects this choice even at arbitrarily large $y$. A bounded cumulative law would require separate treatment of finite prefixes. The vector, current and coarse Jacobian estimates are **UNVERIFIED**. |
| Regular interaction | From the actual local Taylor expansion with its Gaussian measure and $N_j\le1$, group the connected regular logarithms. Require $\vert r_j\vert \le32/\sqrt{y_j}$ and $N_{j+1}\le 3N_j/4+1/4$ after marginal extraction, with a nonzero complex normalizer on the stated ball. Retain sources that contribute only a vacuum term. | **INVENT** the numerical estimates. The account's B3 has logarithmic factors and a different step. A proof needs the signed differentiated integral and a summable absolute tail in support size at the same radius. Finite Taylor coefficients alone omit that tail. The coefficient 32 is a design target. |
| Large fields and old histories | Integrate all births, overlapping charts, additional wells and old marks in each reached exterior law. Require $z_{j+1}\le z_j/2+B(s_j)$, $\vert l_j\vert \le z_{j+1}$, $s_j=y_jr^2/16$. The bound has to cover the log normalizer, both probe derivatives and the change of variables. | **INVENT** the interacting domination and the factor $1/2$ on old labels. (6) prices new Gaussian marks including the proposed spare $2^k$. The elementary enumeration costs at most $20^{2(k-1)}$ connected supports of $k$ links per root. A proof must pay the conversion of real failed charts and their histories to such supports. Fine frustrated-plaquette weight alone leaves other wells. [SU2 SW-c and SW-e](ladders/SU2.md) |
| Return and physical use | Produce the exact decomposition $y_j-y_{j+1}=b_j^0+r_j+l_j$, exhibit child charts with the same constants and carry the two sector sums on the target rectangles. Bound the first-passage depth at the calibrated bare coupling. | **PROVED** arithmetic below, conditional on the preceding outputs. **ADAPT/INVENT** the uniform formation, source matching and passage comparison. Exact pushforward prices zero loss of mass. It gives no payment toward the purity budget. The strong-side exit on a ball of effective actions also remains open. [Band ledger, §§1, 4.3](gap-band-ledger-opus.md) |

The full physical logarithm must include every fine field and orbit with its proper measure. The sign of (3) alone cannot settle its sign. Calibrating an arbitrary coarse change of variables by the observed decrement would change the tool. The admissions above concern reached actions. They avoid the failed claim of a sign throughout an unrestricted rooted $C^2$ ball. [Earlier FLOOR exclusions](ladders/FLOOR.md)

## The site determinant on one scale

**PROVED by hand, author only.** Take $b=2$ or $3$, $d=4$ or $5$. Work in lattice units. Retain the sites $R=b\mathbb Z^d$. In a box set fields to zero outside. On a torus take every period divisible by $b$. Set site gauge parameters to zero on $R$. Write $F=R^c$. Use the unit quaternion metric for SU(2), $T=i\sigma_3$, $|T|=1$, and real adjoint colour of dimension $m=3$. For U(1), use $m=1$. Count each positive bond once. For any real link background $B$, put

$$
 D_Bw(e)=w_x-\operatorname{Ad}_{B_e}w_{x+e_\mu},\qquad
 A_B=(D_B|_F)^*(D_B|_F)=2d(I-P_B).
$$

In a box the diagonal still counts bonds incident to its exterior. $P_B$ is nearest-neighbour transport with weight $1/(2d)$, stopped on the roots or outside. A block bond that transforms at its two roots is fixed by the corresponding compact subgroup $g|_R=1$. In the background gauge $D_B^*\operatorname{Im}(U_e B_e^{-1})|_F=0$, its infinitesimal gauge derivative at $U=B$ is $A_B$, up to the choice of sign of the gauge condition. Thus $-\log\det A_B$ is the site contribution to the **negative** logarithm of the local gauge-fixed weight. The nonlinear orbit count, the form integral and the change of coarse variables still belong to the full step.

**PROVED, gauge measure convention.** At a regular real point let the linear coarse constraint be onto. Its tangent fibre contains $\operatorname{im}D$, $D=D_B|_F$, because root-fixed gauge transformations keep the coarse bond fixed. The columns of $D A_B^{-1/2}$ give orthonormal coordinates on that orbit tangent. In these coordinates the derivative of the gauge condition along the orbit is $A_B^{1/2}$. Integrating the delta function for the real slice therefore gives $(\det A_B)^{-1/2}$. Together with the Faddeev–Popov factor $\det A_B$, the orbit contributes $(\det A_B)^{1/2}$ if the remaining integral uses orthonormal horizontal volume. Consequently the site term in that horizontal convention has magnetic coefficient $G/2$, with $G$ defined below. A gauge-fixed full-form determinant uses the unsplit ghost factor and carries the compensating piece in the form integral. Use one convention throughout. Coarea for the coarse constraint and its field dependence are additional factors. The square-root identity holds in all three twins on the same regularity hypotheses.

### Escape to a root

Let $k$ be the number of nonzero coordinates of a site modulo $b$. Let $h_0=0$. Choose $h_k$ from the following differences $\Delta_k=h_k-h_{k-1}$, listed in increasing order of $k$. Put $H=h_d$, $C=H/h_1$, $\rho=1-1/H$.

| $b,d$ | $\Delta_1,\ldots,\Delta_d$ | $H$ |
|---|---|---|
| $2,4$ | $15,11/3,5/3,1$ | $64/3$ |
| $3,4$ | $80,12,4,2$ | $98$ |
| $2,5$ | $31,13/2,8/3,3/2,1$ | $128/3$ |
| $3,5$ | $242,29,8,7/2,2$ | $569/2$ |

**Proof.** A step from a zero coordinate always makes it nonzero. A step in a nonzero coordinate makes it zero with probability $1/(b-1)$. Thus the scalar stopped transition $P$ has $Ph=h-1$ if

$$
 k\Delta_k-(b-1)(d-k)\Delta_{k+1}=d(b-1),\quad 1\le k\le d .
$$

The last difference is $b-1$. The recurrence gives the other entries in descending order of $k$. Killing at an exterior only decreases $Ph$. Hence $Ph\le\rho h$ and $P^n{\bf1}\le C\rho^n{\bf1}$. Along every path, real adjoint transport has norm one. The row sum of the norms of the blocks of $P_B^n$ is at most $C\rho^n$. Its column sum has the same bound by reversal. The elementary row and column sum bound on the Hilbert-space norm, followed by $n$-th roots for the self-adjoint $P_B$, gives $\|P_B\|\le\rho$. In particular, uniformly in the volume and the real background,

$$
                  A_B\ \ge\ (2d/H) I .                                      \tag{1}
$$

The same argument on finite support gives the infinite-volume bound. This proof uses only the displayed recurrence and the unitarity of the transport. It applies with composable twist transports wherever they define the adjoint bundle.

### The magnetic response and its truncation

**PROVED.** On the cover take $B_2(x)=\exp(s x_1T)$ and $B_\mu=1$ otherwise. Use Dirichlet boxes growing in every direction, or average the infinite-lattice diagonal over one root cell. Subtract the value at $s=0$. Write $G$ for the second derivative of the negative site log determinant per *fine* site at zero. For an ordinary nearest-neighbour walk starting at $x$, let $S_n$ be its position, $\tau$ its first root visit (including time zero), and $A(\gamma)=\sum_{\pm 2\ {\rm steps}}\pm (S_j-x)_1$ its signed projected area on return. Put $\overline{\mathbb E}=b^{-d}\sum_{x\ {\rm mod}\ b}\mathbb E_x$. Then for SU(2)

$$
 \begin{split}
  G&=-8\sum_{n\ge1}\frac1n\,\overline{\mathbb E}
          [A(\gamma)^2\,{\bf1}_{S_n=x,\ \tau>n}],\\
  0&\le G_M-G\le\frac{C}{32}\sum_{n>M} n^3\rho^n
       \le\frac{6C}{32}\frac{\rho^{(M+1)/2}}{(1-\sqrt{\rho})^4}.
 \end{split}\tag{2}
$$

$G_M$ uses lengths through $M$. It is an exact rational number. The bound holds at every inverse coupling because the constant scalar multiplier of a Gaussian operator drops out of this normalized magnetic derivative.

Indeed, $-\log\det(I-P_B)=\sum_{n\ge1}\operatorname{Tr}P_B^n/n$ in each finite box by (1). Each trace sums closed surviving walks. The colour trace is $1+2\cos(2sA)$, since adjoint transport rotates the two root colours through twice the class angle. Both charged colours have the same second derivative. If $h$ and $v$ count all steps in directions 1 and 2, the horizontal span is at most $h/2$, and there are $v/2$ positive vertical steps. Pair them with the negative vertical steps. This gives $|A|\le hv/4\le n^2/16$. The return probability is at most the survival bound above. This proves uniform absolute convergence of twice differentiated terms, including on Dirichlet boxes. For fixed $n$ only a boundary strip of width $n$ sees the box wall. Its fractional size tends to zero. Summing the uniform bound justifies the limit and proves (2). The last bound follows from $\sum n^3 z^n=z(1+4z+z^2)/(1-z)^4$ for $0\le z<1$. The undifferentiated density at any real background has omitted absolute tail at most $m C\rho^{M+1}/[(M+1)(1-\rho)]$ before the flat subtraction, twice that bound after it.

**PROVED, locality in a complex neighbourhood.** On any real background replace each link by $B_e\exp z_e$ with $\|z_e\|_{\rm op}\le1/(16H)$. Continue the reverse transport by the group inverse. On the complexified adjoint space a forward or reverse step has norm at most $\exp(2\|z_e\|_{\rm op})$, by left and right multiplication in the Hilbert–Schmidt norm. The absolute length-$n$ walk bound is now $mC(\rho e^{1/(8H)})^n$ per start. Even after a weight $e^{n/(4H)}$ the ratio is at most $e^{-5/(8H)}<1$. Thus the trace-log series gives a single holomorphic branch continuing the real determinant logarithm. Counting walks whose support contains a fixed link costs at most $2n$ re-rootings at its ends. Rotate the closed word to a visit and apply the survival bound there. A walk has at most $n$ distinct links. This supplies exponential support summability for the site factor with weight $e^{|X|/(4H)}$, with explicit tail $\sum_{n>M}2mC e^{-5n/(8H)}$ per link for the log series. Flat subtraction doubles this bound. The only group input here is the adjoint transport bound. It is constant in U(1), uses the tabulated $H$ in 5D and has the same value at K7.

This derivative also has a transverse-wave definition on ordinary tori. Use both real bond probes $\cos(p x_1)T$ and $\sin(p x_1)T$ in direction 2. Sum their two Hessians and divide by the fine volume and $|e^{ip}-1|^2$. This normalization gives $y$ on the bare Wilson action. For a fixed nonzero compatible $p$, take the large-torus limit first. Short paths lift and the numerator from a winding loop is at most $n^2$ before the fixed division. The exponential tail then controls all winding paths. In the lifted sum the paired vertical steps give

$$
 \frac{|\sum_{\pm 2}\pm e^{ip(S_j-x)_1}|}{|e^{ip}-1|}\le hv/4 .
$$

This uses $|e^{ipj}-e^{ipk}|\le |j-k|\,|e^{ip}-1|$. The square of the quotient tends to $A^2$. The same summable bound as in (2) allows $p\to0$. This proves the match for the site term on prescribed fine backgrounds. The full step also needs its pullback by the actual stationary background selected by a coarse wave.

For an explicit range in 4D use $M=1024$ at $b=2$, or $M=8192$ at $b=3$. Each gives error below $1/1024$. For $b=2$, $C<3/2$, $(1-\sqrt{\rho})^{-1}<48$, and $\rho^{512}\le e^{-24}<2^{-32}$. The prefactor is below $2^{21}$. For $b=3$, $C<5/4$, $(1-\sqrt{\rho})^{-1}<196$, and $\rho^{4096}\le e^{-4096/98}<2^{-55}$. The prefactor is below $2^{29}$. Here $\log 2<3/4$ follows from the exponential series. Formula (2) gives the range at any other tolerance, also in 5D. These are sufficient walk lengths, independent of the cutoff, the number of RG steps and $y$. They are lengths for this site factor alone.

### A hand instance and the cost to go further

Lengths below four have zero area. At length four a unit $12$-square is the only walk with nonzero projected area. It has eight oriented starts. Four unit squares in this plane meet each coarse root. Each such square contains exactly one root, so the fraction retained is $1-4/b^d$. Thus

$$
          G_4=-\frac{16}{(2d)^4}\left(1-\frac4{b^d}\right).                 \tag{3}
$$

It equals $-77/20736$ for $b=3,d=4$ and $-3/1024$ for $b=2,d=4$. Every longer term has the same weak sign. Formula (3) gives a strict sign for this entire ghost response. Division by the length four in the logarithm leaves two directions of traversal per unoriented face.

**PROVED, an exact finite determinant.** Keep just the four vertices of one surviving unit square, with Dirichlet data elsewhere. Write $a=2d$ for its fixed diagonal. Unitary conjugation puts all the holonomy on one edge of the cycle. In either charged colour the determinant is $a^4-4a^2+2-2\cos(2s)$. In the permutation expansion the identity gives $a^4$, the four single transpositions give $-4a^2$, the two pairs give 2, and the two full cycles give the cosine term. The neutral determinant is constant. The second derivative of the *whole* negative site log determinant on this patch is therefore $-16/(a^4-4a^2)$, exactly $-1/240$ in 4D and $-1/600$ in 5D. Each nonzero-area walk confined to a unit square visits its four vertices. Two different squares cannot count that walk. The sign in (2) therefore gives the stronger full-lattice bound $G\le -(1-4/b^d)/240$ in 4D and the same bound with 600 in 5D. At $b=3,d=4$ it is $G\le-77/19440$. U(1) gives zero on the patch, and K7 gives the same $-1/240$ at the same 4D background. This calculation uses a four-vertex determinant and ordinary differentiation.

For an exact larger instance store, for each start residue and displacement $z$, the count, the sum of areas and the sum of squared areas. Start at a nonroot with $(1,0,0)$. On a step $e$, discard a root arrival and add $(u,v+a u,w+2a v+a^2u)$ at $z+e$ for input $(u,v,w)$, where $a=z_1 e^{(2)}$ and $e^{(2)}$ is the second component of the step. Read $w$ at displacement zero after every length. Divide the sums by $n b^d(2d)^n$ and multiply by $-8$. This costs $O(b^d d M(2M+1)^d)$ integer updates. Two time layers for one residue need $O((2M+1)^d)$ triples of $O(M\log(2d)+\log M)$-bit integers. The displayed worst-case length would make this direct array impractical on the laptop. The evaluated instances are (3) and the full four-vertex determinant. Any future computed enclosure needs a kernel-checked recurrence and rational tail certificate. The proofs here use ordinary finite sums, calculus and inequalities, with no evaluator or added axiom.

**Twins for (1)–(3).** In U(1) the adjoint walk is the same scalar walk at every background. Its magnetic Hessian vanishes to every length. In 5D SU(2) use the two $d=5$ rows of the table. Formula (3) gives $-239/151875$ at $b=3$ and $-7/5000$ at $b=2$, in fine units. Rescaling the tree coefficient multiplies it by $b^{d-4}=b$ in 5D. At K7 the site subgroup and its derivative depend on gauge transformations alone. At a fixed background its determinant is exactly the 4D SU(2) determinant for all $(\beta_F,\beta_A)$. K7 can therefore pass this component. The mixed Wilson action must be tested in the form and large-field integrals.

### How much real fluctuation the gauge chart admits

**PROVED.** Keep the same roots and real $B$. Let $V_e=U_eB_e^{-1}$. On all bonds impose the Euclidean chord bound $|V_e-1|\le r$. For the site gauge derivative $J$ of the displayed gauge condition, with $B$ fixed, one has

$$
 \|A_B^{-1/2}(J-A_B)A_B^{-1/2}\|\le\sqrt{2H}\,r .                       \tag{4}
$$

This includes noncommuting links at arbitrary values of the action gradient. If the right side is at most $\eta<1$, $J$ has positive real determinant, its relative inverse has norm at most $1/(1-\eta)$, and

$$
  |\log\det J-\log\det A_B|\le m |F|\log[1/(1-\eta)] .
$$

These are local chart estimates. Multiple orbit intersections outside the chart still require exact accounting.

In fact an infinitesimal root-fixed rotation gives
$\dot V_e=w_x V_e-V_e\operatorname{Ad}_{B_e}w_{x+e_\mu}$.
Taking imaginary parts and subtracting $D_B w$ leaves an error $Ew$ of size at most $r(|w_x|+|w_{x+e_\mu}|)$ on each edge. Squaring and summing gives $\|E\|\le 2\sqrt d\,r$. With $D=D_B|_F$, $J-A_B=D^*E$ and $DA_B^{-1/2}$ is an isometry. Inequality (1) proves (4). All singular values of $A_B^{-1/2}J A_B^{-1/2}$ lie in $[1-\eta,1+\eta]$. The segment from the identity to that real matrix stays invertible. This proves the determinant claims and their sign. In particular the ternary 4D gauge Jacobian admits $r=1/28$ with relative inverse norm at most two, at every $y$.

The inverse margin has a cost in derivatives. At fixed $B$, on a twice differentiable path of $V$'s in this chart, put $u_i=\max_e|\partial_t^i V_e|$, $i=1,2$. The map from $V$ to $J$ is real linear. The same edge estimate used for (4) bounds the two relative derivatives by $\sqrt{2H}\,u_i$. Differentiate the log determinant twice to get

$$
 \frac{|\partial_t^2\log\det J|}{m|F|}
 \le \frac{\sqrt{2H}\,u_2}{1-\eta}
      +\frac{2H u_1^2}{(1-\eta)^2}.
$$

This estimate prices a wider gauge chart. A varying minimizing background adds derivatives of $D_B$ as well.

**Twins.** For circle phases $J=D^*\operatorname{diag}(\cos(\arg V_e))D$. Its relative defect is at most $r^2/2$, so $r=1$ already gives the half margin. In 5D SU(2) the ternary factor in (4) is $\sqrt{569}$, so $r=1/48$ suffices at the half margin. At K7 the identical gauge derivative gives $r=1/28$ in 4D. Positivity of this determinant says nothing about the stiffness of either K7 well.

## A bound for the bare Gaussian integral

**CITED.** The account has its own flat precision gap $c(L)>0$ for its soft contour gauge, by compact Bloch minimization in CF17–18. Its PX110–112 uses local means and bounded overlap for a weighted Feynman form. Lemma 4 of FP1 gives a curvature comparison with factor 256. Its proof supplies the telescoping identity and the hat-function interpolation used here. The following estimate is in the root-fixed orthogonal slice of this particular ternary block. [CF17–18, outline 8399–8411 and 8705–8731](sa-index/chunk-08.md) · [PX110–112, 11286–11303](sa-index/chunk-10.md) · [FP1, Lemma 4](fp1.md)

### The flat Wilson covariance in this block

**PROVED.** Let $Q$ be the derivative of this block. Use $d_0$ for the flat forward site difference, $d_1$ for curl, $d_c$ for the coarse forward difference, all in lattice units. On each periodic torus with periods divisible by three and at least nine, the bare quadratic Wilson integral on $Qa=0,\ (d_0|_F)^*a=0$ has covariance at most $15 I/y$ in 4D. Here and in the Gaussian probability below, $I$ uses ordinary counting measure on link coordinates. In 5D the covariance is at most $16 I/y$.

In the proof, divide each squared norm by the number of sites on its own lattice. Write $\sigma(a)(y)$ for the average inside-path sum from $y$ and $S$ for the average of the three straight $\mu$-steps over $t$. Then $Q=S-d_c\sigma$ and $Qd_0\phi=d_c(\phi|_R)$. Jensen and the partition into translates give $\|S\|\le3$. Write the orthogonal Fourier decomposition $a=u+d_0\phi$, with $d_0^*u=0$, keeping the constant part in $u$. Thus $S u=-d_c\psi$ for $\psi=\phi|_R-\sigma(u)$.

First, $\|u\|\le(5/3)\|d_1a\|$. To see this, group the fine Fourier modes by coarse momentum $p\in[-\pi,\pi)^d$, set $k=p/3$, and write $\widehat k_i=2\sin(k_i/2)$. Each other alias has at least one absolute frequency $|2\sin(k'_i/2)|\ge1$. The transverse curl energy of each mode $u(k')$ is $|\widehat k'|^2 |u(k')|^2$, by expanding the squared exterior product and using $d_0^*u=0$. If $|\widehat k|>3/5$, all modes in this group already obey the claimed bound. Otherwise the low-mode diagonal multiplier of $S$ has entries

$$
 \prod_i(1-\widehat k_i^2/3)\ e^{ik_\mu}(3-\widehat k_\mu^2).
$$

This is the product of the centered three-site means and the straight three-step sum. Its least singular value is at least $(22/25)(66/25)$, since $\prod(1-a_i)\ge1-\sum a_i$ for these nonnegative $a_i$. It maps the fine gradient line onto the coarse gradient line by telescoping the straight segment and taking the common site mean. Both lines are zero at $p=0$. Hence the distance of the low transverse image from the coarse gradient space is at least this singular value times $|u(k)|$. The other aliases must cancel that distance because $Su$ is a coarse gradient. Their image has norm at most three times their joint norm, using the site-normalized Fourier isometries. So $|u(k)|\le(625/484)\|u_{\rm other}\|<(4/3)\|u_{\rm other}\|$ when the latter norm is positive. This gives $1+(4/3)^2=25/9$ times their curl energy. Zero other norm forces zero low transverse mode in this case.

Next extend $\psi$ by multilinear interpolation $I\psi$, and extend $\sigma(u)$ by $J_0\sigma(u)$ equal to zero off the roots. The interpolated fine difference in direction $\mu$ is $1/3$ times a convex average of the coarse $\mu$-differences, linear in each transverse coordinate. Jensen and summation of translates give $\|d_0 I\psi\|\le\|d_c\psi\|/3\le\|u\|$. Each root has $2d$ incident bonds and no two roots are neighbours.

For the second extension, let $N_j={d\choose j}2^j$, $E_j=2(d-j)N_j$, and $f_j=3^{-d}\sum_{i>j}N_i$. Between internal shells $j$ and $j+1$, a fraction $f_j$ of paths crosses. Signed coordinate permutations make the absolute coefficient of every one of the $E_j$ edges equal to $f_j/E_j$. Thus the sum of squared coefficients of $\sigma$ on a cell is $w^2=\sum_{j=0}^{d-1}f_j^2/E_j$. Cauchy–Schwarz on the disjoint cells gives $\|d_0 J_0\sigma(u)\|\le\sqrt{2d}\,w\|u\|$ in the fine norm. In 4D the numerators $81 f_j$ are $80,72,48,16$ and $E_j=8,48,96,64$, giving $w^2=936/81^2$ and $\sqrt{8}\,w<13/12$. In 5D, $f_j\le1$ and $E_j=10,80,240,320,160$ give $\sqrt{10}\,w<9/8$.

The extension $I\psi+J_0\sigma(u)$ agrees with $\phi$ at every root. The prescribed slice makes $a$ the minimum-norm representative under root-fixed gradients. Also $u$ is orthogonal to every gradient. It follows that

$$
 \|a\|^2\le (1+(1+\sqrt{2d}\,w)^2)\,(25/9)\|d_1a\|^2 .                 \tag{5}
$$

The constant is below 15 in 4D and below 16 in 5D. Multiplying both fine norms by the same site count gives the counting-measure inequality. The Wilson quadratic action is $y\|d_1a\|^2_{\rm count}/2$. Diagonalizing it on the slice and extending the covariance by zero proves the claim, including all principal submatrices. This is the full flat fibre at identity at the first step.

**Twins of (5).** Each flat colour obeys the same linear algebra. U(1) has one colour and the bound $15/y$. Five-dimensional SU(2) has three colours and $16/y$. At K7 put $q=1-\tfrac12\operatorname{tr}U_p$, $Y=\beta_F+8\beta_A/3$. Its action measured from the identity is $Yq-(4\beta_A/3)q^2$. For $Y>0$ the flat covariance bound is $15/Y$. The quartic term survives in the interacting integral.

### The cost of marking a Gaussian fluctuation

**PROVED.** Suppose a centered real Gaussian has $m$ coordinates per link and covariance at most $v I/y$ as an operator. A mark means $|a_e|\ge r$ in Lie algebra units. Outside the marks, the chord in (4) is at most $r$, since $|\exp a-1|\le |a|$. Set $s=yr^2/v$. For $s>m$, put

$$
       \xi_m(s)=(s/m)^{m/2}\exp[-(s-m)/2] .
$$

The joint probability of marks on any $k$ different links is at most $\xi_m(s)^k$. Independence among links is unnecessary. Diagonalize their $mk$-dimensional covariance. For $0<\lambda<1/2$, the moment of $\exp[(\lambda y/v)\sum |a_e|^2]$ is bounded by $(1-2\lambda)^{-mk/2}$, also for zero eigenvalues. Apply Markov's inequality with $\lambda=(1-m/s)/2$. This proves the bound and shows it decreases with $s>m$.

Join distinct links if they share a vertex or a unit plaquette. Their maximum degree is $D=6d-4$, since at most $4d-2$ links share a vertex and at most $2(d-1)$ further links lie opposite. At most $D^{2(k-1)}$ connected sets of $k$ links contain a specified link. Choose an ordered spanning tree for each such set. Its depth-first tour has $2(k-1)$ neighbour choices and recovers its visited set. With weight $2^k$, the sum per root for the Gaussian is at most $2\xi/(1-2D^2\xi)$, where $\xi=\xi_m(s)$ and the denominator must be positive. Allow a further factor $2^k$ as a *design budget* for new interacting marks and their magnetic derivatives. The numerical bound to test becomes

$$
                    B(s)=\frac{4\xi_m(s)}{1-4D^2\xi_m(s)}.                 \tag{6}
$$

It is at most $1/64$ if $\xi_m(s)\le [4(D^2+64)]^{-1}$. The Gaussian proof establishes (6) for the priced Gaussian sum. Domination of integrated Wilson histories by that sum is an open, stronger assertion.

In 4D SU(2), $D=20,\ m=3$. The optimal $s_*$ in *this* Chernoff and counting estimate solves $\xi_3(s_*)=1/1856$, and $24<s_*<25$. For $s=25$, $(25/3)^{3/2}<25$ and $e^{11}>(27/10)^{11}>25\cdot1856$. At 24, $e^{21/2}<(11/4)^{10}(5/3)<158^2(5/3)<1856\cdot8\sqrt{8}$, using $\sqrt{8}>45/16$. The elementary bounds $27/10<e<11/4$ follow by summing the series through $1/4!$ and bounding the remaining tail by a geometric series. Thus with $r=1/28$, (5) pays this **bare Gaussian** budget at $y=25\cdot15\cdot28^2=294000$ and above. The enlarged covariance ceiling $v_*=16$ proposed for a repeat would pay it at $313600=560^2$. Neither number bounds an interacting Wilson history.

**Twins of (6).** In U(1) take $m=1,\ D=20,\ v=15$. The real derivative calculation allows $r=1$ if this is the only chart condition. In 5D SU(2) use $m=3,\ D=26,\ v=16,\ r=1/48$ at bare Gaussian entry. Equation (6) then asks for $\xi_3(s)\le1/2960$. K7 has exactly the 4D Gaussian test with $y=Y$. At the ladder's guide point $(3/2,9/10)$ it has $Y=39/10$, while the cost of $U_p=-1$ is only $2\beta_F=3$. At that same $Y$ Wilson costs $2Y=39/5$. The ratio of those plaquette weights relative to their respective values at the identity is $e^{24/5}$. Near the other center point, write $U_p=-\exp(tT)$. Its action is $2\beta_F+(8\beta_A/3-\beta_F)t^2/2+O(t^4)$, so the guide pair has a second local plaquette minimum. Its weight enters the mark test. The site and flat Gaussian estimates cannot price it. The reported location of the mixed-action transition is a guide in the ladder, **UNVERIFIED** here. [K7 test](ladders/README.md)

## Floor estimate in bare Wilson units

**PROVED conditional arithmetic.** At $y_j\ge313600$, the price (6) with the design variance $16$ is at most $1/64$. Thus $z_j\le1/32$ implies $z_{j+1}\le1/32$, and the regular return preserves $N_j\le1$. Also $32/\sqrt{y_j}\le1/16$. The three signed errors against $c$ total at most $1/16+1/16+1/32=5/32$. This proves (W) if the listed links hold. On a mesh long enough to keep stepping, a start $y_0\ge Y_w$ then exits below $Y_w$ in at most $\lfloor(y_0-Y_w)/\delta_-\rfloor+1$ steps, with $y_{\rm exit}\ge Y_w-\delta_+$. This implication uses no series for the physical running coupling.

**GUESSED floor for the interacting tool.** The design point $Y_w=313600$ would work if all links pass with their displayed constants. It is a price for an explicit set of tests. At the half margin the sharp cutoff from (6) with $v_*=16$ lies between $301056$ and $313600$. In this budget the interacting marked return and its covariance ceiling set the price. The regular error would need $y\ge512^2=262144$. To see how low this proof could go, let $\eta$ vary in (4), write $v$ for the verified returned variance and $A$ for the regular coefficient. For the same $1/16$ error allowance and the same birth payment, the priced threshold is

$$
    \max\left\{Y_{\rm form},\, (16A)^2,\, 196\,v\,s_*/\eta^2\right\}.         \tag{8}
$$

Here $Y_{\rm form}$ includes the actual Gaussian sign, chart return and all other admission constants. At $\eta=3/4$ the verified relative inverse bound becomes four. *If* $v=16,A=32$ and $Y_{\rm form}\le262144$ still suffice, $262144$ is the price and the regular remainder sets it. Even $\eta\uparrow1$ leaves the reference mark test above $196\cdot16\cdot24=75264$ for that variance budget. The inverse cost then diverges. These are limits of the chosen estimates. A smaller certified covariance, another mark bound or weaker required sign margins change them. The Wilson values of $A,v,Y_{\rm form}$ on the repeated flow are unknown. In particular, a failed Gaussian sign or failed large-field return can prevent any finite floor for this scheme.

A smaller *positive* decrement costs less. Allow the regular error $1/8$ and keep the Gaussian and marked budgets. Then the decrement lies in $[c-7/32,c+7/32]$, still strictly positive. With $\eta=7/8$, (4) gives $r=1/16$, relative inverse norm eight, and the mark test with $v=16$ passes at $y=25\cdot16\cdot16^2=102400$. There $32/\sqrt y=1/10<1/8$. This is a second **GUESSED** Wilson floor. It needs the same returned covariance and regular coefficient on the wider chart, and $Y_{\rm form}\le102400$. At fixed $A=32$ the regular cutoff for this looser test is 65536. Thus, if formation continued to cost no more, its infimum over $\eta<1$ would be $3136s_*$, strictly between 75264 and 78400. The limiting chart has no finite inverse bound. The second-derivative loss in (4) explains why the limiting price is particularly uncertain. Improving this price requires either a new bound on $v$, fewer marked supports, or a different way of integrating failed charts.

**Three readings of the full step.** In 4D U(1), (1), (4)–(6) still apply with the changes above, and the charged ghost contribution is exactly zero. The free Maxwell Gaussian is background independent. A test of the whole compact Wilson flow must count its compact defects and lattice interactions. The Gaussian mark estimate alone is compatible with zero running. In 5D SU(2) a flux $s$ per fine plaquette becomes $b^2s$ per coarse plaquette with $b^5$ fine sites per coarse site. Its tree weight in coarse units is $b y$. The tree decrement is $-2y$ at $b=3$ and dominates any bounded shell correction at large $y$. At K7 the same site component and flat tree Hessian read $Y$. For $\beta_A>0$ the weight relative to Wilson at matched $Y$ is exactly $\exp[(4\beta_A/3)q^2]$ per plaquette. This factor must enter the interaction and mark tests on every support. A comparison that uses only $Y$ discards it. None of the three cost implications gives a purity statement for K7. [Tree-flux result](gap-weak-smeared-astra62.md) · [Twin rule](ladders/README.md)

**CITED and ARGUED, interface to the ledger.** Choose the release side $L=3^q$ above its odd-side existence threshold. This choice is allowed by the quantifier in the on-file consumer. At fixed $\ell=1024\cdot5\cdot3^a$, the time period $u=\ell L^K/512$ and the spatial side admit $qK+a$ ternary divisions, with the shortest final period at least ten. This avoids a fixed dyadic divisibility limit. At both proposed floors the release range $\lceil y^{1/100}\rceil$ equals two. The walk length 8192 is the cost of enclosing an infinite-lattice coefficient offline. The proposed induction keeps the exact, exponentially summable site density on the rectangle, including walks that wind. Installing the offline length as the release range would fail its admission test. The interacting density must still acquire a summable local representation, with finite-torus winding and the same sources, for this replacement to work.

A successful physical bridge must still bound the first passage by that available depth for one $a$ fixed before $K$, and match the reached action at the same calibrated $\beta_K$. The release slope alone cannot give this bound to an additive constant. If the release's terminal two-source calibration is used, row 1846 requires a further bound $|x^2 S-\alpha_K^2 F_h|\le D x^{-1/100}$, with $|\alpha_K-1|\le c_s/\sqrt{x}$ and an explicit passage threshold $G_I$. Its (7) gives the separate sufficient pair floor $\max\{2^{18},G_I,(9c_s)^2,[4(2^{16}D+1/12)]^{100}\}$. These are 4D Wilson requirements. The exact integer divisibility applies in all twins. Each twin needs its own running and source estimates. [PurIo, odd-side quantifier and coupling_limits_at_offset](../lean/gapchain/GapChain/PurIo.lean) · [Terminal pair, (6)–(8)](gap-weak-cumulant-astra62.md)

## Ladder update

**FLOOR FL2/FL3b, SU2 S3, CONT CT4.** The new supporting rung is the root-fixed site determinant and its chart bound (1)–(4). On one four-vertex square the negative log site determinant has second derivative exactly $-1/240$. The ternary block also has the explicit bare flat covariance (5) and the Gaussian mark price (6). These are hand proofs by the author. No independent check or Lean run was made. The next deciding calculation is the *complete* bare Gaussian increment against $c\pm1/16$, with the minimizing response and both Jacobians. Passing it would leave the interacting regular and marked returns open. This research note grants no status. [FLOOR](ladders/FLOOR.md) · [SU2](ladders/SU2.md) · [CONT](ladders/CONT.md)

**Both bare Wilson band endpoints moved by zero.** At this pin the checked untwisted strong endpoint is $88/201$. The weak endpoint $y_F$ is finite and existential with $y_F>2^{2800}$. The $2^{2881}$ obstruction applies to the release's specified step form. The walk bound uses a different locality estimate. The number 294000 prices the bare Gaussian at the half margin. The two proposed repeat floors remain conditional. [Ledger, final update](gap-band-ledger-opus.md) · [Strong-end check](gap-strong-edge-astra62-check-opus.md)

RESULT: The ternary gauge determinant, its transverse Hessian tail, the gauge-Jacobian bound at radius $1/28$, and the bare Gaussian covariance and mark budget are proved by hand. The design prices a repeat floor at $313600$, or $102400$ with a wider chart and a smaller guaranteed decrement, conditional on the complete Gaussian response and the interacting return. The weak endpoint moved by zero.
