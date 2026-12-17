# OS40. Differentiate one shell in the Wilson pressure comparison

17 December 2026 UTC. Working argument by dtaudit40, OpenAI GPT-6.3 Astra at max. Based on [HP40](heat40.md) and its local Wilson inputs, including [H37](heat37.md), [CW40](carry40.md) and [SR40](surface40.md). No independent or formal verification. The main step is §2. Replace only the inner shell by a divergence and differentiate the **actual outer shell**. The sum over the four links of a face must retain its orientation. In the far shells both auxiliary radii now depend on the shell.

Use ordinary isotropic pure four-dimensional Wilson SU(2) at $\beta=\lambda^2\ge2$ with density proportional to $\exp(-\lambda^2 H_W)$ in probability Haar, $H_W=\sum_p(1-\operatorname{Re}U_p)$ and half trace. Write $\lesssim$ up to constants and fixed powers of $\log(2\lambda)$. For any two tori with even periods of minimum at least $w\ge4$, and $B_p=\lambda^2(1-\operatorname{Re} U_p)$ in the same orientation, the claim is
$$
  |\mathbb E_1 B_p-\mathbb E_2 B_p|\lesssim w^{-4}+\lambda^{-3}. \tag{1}
$$
In particular, for even spatial side $n\ge4$ and even time $u\ge4$, with $\mathcal R$ the physical transfer divided by its true Perron top,
$$
 \log\operatorname{Tr}\mathcal R^u\lesssim
   \left(\frac n{\min(n,u,\beta^{3/8})}\right)^3,\qquad
 0\le S^4(p_S-p_*(n))\lesssim 1+S^3/\beta^{9/8}
 \quad(16\le S\le n\text{ even}).                                    \tag{2}
$$
Here $p_S$ is ordinary cube log partition per site and $p_*(n)$ is the logarithm of the actual Perron top divided by $n^3$, at the same coupling with the same face normalization. The log-heat bound applies also to the flat-neutral trace by commutation and positivity. No heat, matching or phase hypothesis enters (1).

## 1. Setup and one-shell norms

By HP40 (1) it suffices to treat $\lambda^{11/16}\le w\le\lambda^{3/4}$, capping $w$ at the upper endpoint, for large $\lambda$. Work on a common lift with dyadic $R\asymp c w$ and $L\asymp\sqrt\lambda$, with fixed prefactors and $c$ small enough to fit all enlarged patches and time-odd arcs. Use the centered outer tree $G$ at the mark $p$ and HP40 (3), suppressing bounded multiplicities and taking one color at a time,
$$
 \lambda A=\lambda N+\sum_{r\le CR}U_r,
 \qquad
 U_r=\sum_{x\in\mathcal S_r}w_x(C_x\cdot F_x+E_x).
                                                                    \tag{3}
$$
Here $\mathcal S_r$ is a dyadic shell $1+|x-p|\asymp r$, $|w_x|\lesssim r^{-3}$, $A$ is the centered singleton discrepancy and $N$ its cutoff annulus. The rooted face is $F_x=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_x$, and $C_x=\lambda b_x$ is one of the two local word coefficients of [W11.4](signed11.md). The $E_x$ terms denote the real product errors there, with their own weights of the same size, $\|E_x\|_2\lesssim1/\lambda$. In particular $\lambda$ has already been applied to the entire discrepancy. All paths of $U_r$ avoid edges within $\kappa r$ of the mark for large $r$, by the centered bit argument following H37 (11).

Let $s_x$ be the first common dyadic side for the fixed neighborhood of $x$, $g(s)=\sqrt{s}+s^2/\lambda$, $K_j(y)=(1+|y|)^{-j}$. The SR40 and centered-grid estimates give $s_x\lesssim r$, $\|C_x\|_q\lesssim g(s_x)$ at fixed and required logarithmic orders. The following bounds hold for $f_r=1_{\mathcal S_r}|w|g(s)$:
$$
 \sum_{\mathcal S_r}|w_x|s_x\lesssim r,\qquad
 H_r(y):=(K_3*f_r)(y)\lesssim(r+|y-p|)^{-2},\qquad
 \|f_r\|_{\ell^2}\lesssim r^{-1}+\sqrt r/\lambda .                  \tag{4}
$$
Indeed $g(s)\lesssim s$ here. For $l\le Cr$ the shell sites in any ball of radius $l$ have sum of $s_x$ at most $C_{\log}(l^4+rl^3)$ by counting seams. This proves the convolution estimate by dyadic summation and the first norm in the far tail. The square sum uses $O(r^4/s)$ sites per dyadic scale $s\le Cr$.

The needed norms are
$$
 \|U_r\|_2\lesssim r^{-1}+\lambda^{-1/2},\qquad
 \|\lambda N\|_2\lesssim \lambda R^{-2}.                         \tag{5}
$$
Here are details of the enlargement of HP40 §§1–2. At $r\le\sqrt\lambda$ its first calculation already gives (5). In the remaining range take
$$
 d=r/\sqrt\lambda,\qquad S_0=d^2,\qquad T\asymp\sqrt{r\sqrt\lambda}.
$$
Use adjacent dyadic scales where required. Thus $1\le d\lesssim\lambda^{1/4}$, $\sqrt\lambda\lesssim T\lesssim\lambda^{5/8}$, $T\lesssim r$ and $d,S_0\lesssim\sqrt\lambda$. For $r\asymp\sqrt\lambda$ the first calculation works with any fixed enlargement, so the far argument can start at a sufficiently large fixed multiple of $\sqrt\lambda$. Choose the constant in $T$ so that the boxes of radius $O(T)$ fit inside the allowed enlargement and $T$ is in H37's range there.

Use a centered singleton score at $x$ of radius $T$, and denote the divergence part of $U_r$ by $\delta a_r$ as in HP40. Its estimate (5) there remains $\|\delta a_r\|_2\lesssim r^{-1}+\lambda^{-1/2}$. In the exact square the short–short, mixed and long–long reversed derivatives cost $r^{-2},1/(\lambda r),R/\lambda^2$ respectively, by (4) and the path sums in HP40 §1. The bracket and final face cost $1/\lambda$, using $\|H_r\|_{\ell^2}\lesssim1$ on the finite lift. The transported curl costs $\|f_r\|_{\ell^2}+\sqrt T/\lambda$ in norm, since $T\lesssim\lambda^{2/3}$.

For the other terms remove their factor $r/\lambda$ as in HP40 §2. With $b_*=g(CR)/\lambda\lesssim\lambda^{-1/2}$ the second-norm bounds up to logs are as follows.

| Term | Bound after removing $r/\lambda$ |
| --- | --- |
| Inner residual outside $d$ | $d^{-1}+\lambda^{-1/3}+T/\lambda+\lambda/T^2$ |
| Inner residual through $d$ | $r^{-4/3}d^{3/2}+d/r+b_*+d^{3/2}/\lambda+r^{-2}d^2$ |
| Differentiated coefficient on $s_x>S_0$ | $S_0^{-1/2}+r/\lambda$ |
| Retained derivative | $b_*+S_0^{3/2}/\lambda+r^{-2}S_0^2+S_0/\lambda$ |
| Real terms | $r^{-1}+b_*$ |

These are the finite estimates in CW40 (1), (3), (4), §3 and H37 (5)–(7), (11), with HP40 §2's second-norm argument. To make the range explicit, $g(l)\lesssim\sqrt l+l^2 r^{-4/3}$ for $l\le Cr$ since $r\lesssim\lambda^{3/4}$. Thus the $\gamma=2/3$ seam sums of CW40 apply. Its additional singleton radii $\asymp\sqrt\lambda$ and $\asymp\sqrt r$ fit, and $d\lesssim\sqrt r$. The large prefix extending to $O(R)$ costs $b_*$ on rotation resets and $\sqrt R/\lambda$ on scaled raw gradients, with $R\lesssim\lambda$. The divergence estimates in CW40 already use second norms. For product errors double the fixed moment orders in Hölder and use logarithmic orders on coefficients multiplying a residual. Interpolating that residual between second norm and its polynomial pointwise bound to order $2J/(J-4)$, $J=\lceil\log\lambda\rceil$, preserves the power. These proofs use no upper restriction $\lambda\le r^{1.499}$ or strict $\lambda>r^{4/3+\epsilon}$ for the displayed **finite** bounds. The latter margin was for a vanishing packet error. Every entry is $\lesssim d^{-1}$ since $r=\sqrt\lambda\,d$ and $d^4\lesssim\lambda$. This suffices for (5).

For $N$, rescale its $O(R^{-4})$ weights to $O(R^{-2})$ before applying CW40 (2) and the time-odd argument in its §4. The path-change cost is $\lesssim b_*+\sqrt{R/\lambda}+b_*R^2/\lambda\lesssim1$ on the box and $\lesssim R^{-1/2}(b_*+\sqrt{R/\lambda})+b_*R/\lambda\lesssim R^{-1/2}$ per row. [AN34 (5), (7)](scalar34.md) then sums squared row costs up to constants. At the endpoint only bounds up to logarithms are asserted. Restoring $\lambda/R^2$ gives (5).

## 2. One divergence against the original word

For dyadic $i\le r<L$, we claim
$$
           |(\mathbb E_1-\mathbb E_2)U_i U_r|\lesssim\lambda^{-1}. \tag{6}
$$
For $z\in\mathcal S_i$ use a centered inner tree $P^z$ at $t\asymp c'\sqrt\lambda$ and cutoff potential $h_z$ with $|h_z|\lesssim K_3(\cdot-z)$, $|dh_z|\lesssim K_4(\cdot-z)$. Here $d$ in $dh_z$ denotes lattice curl. Its derivative $D^z_\alpha$ inserts $h_z(y)\operatorname{Ad}_{(P_y^z)^{-1}} e_\alpha$ at positive tail $y$. Write $R_y^z=\operatorname{Ad}_{G_y(P_y^z)^{-1}}$ and $c_{z\alpha}=C_z\cdot R_z^z e_\alpha$. By [PC39 (3)](paths39.md), H37 (6) and (4),
$$
 \left\|U_i-\delta a_i\right\|_2\lesssim i/\lambda,\qquad
 \mathbb E[(\delta a_i) U_r]
  =\sum_{z,\alpha} w_z\mathbb E[c_{z\alpha}D^z_\alpha U_r/\lambda].
                                                                    \tag{7}
$$
Here $a_i$ is the sum of the score fields with coefficients $w_z c_{z\alpha}$, $\delta a_i=\lambda^{-1}\sum_j X_j^*(a_i)_j$ with $X_j$ the raw invariant link-color derivatives and adjoints in the normalized Wilson law. The first estimate includes the product-rule correction, real errors and the $O_{L^2,\log}(1/\lambda)$ singleton residual at $t$. By (5) it costs $\lesssim i/(\lambda r)$ in the pairing. Replacing the larger shell as well by the same approximation would cost $r/(\lambda i)$ by this calculation.

Use the following local version of H37 (14), componentwise,
$$
 \begin{aligned}
 |(\mathbb E_1-\mathbb E_2) C_z C_x|
   &\lesssim\lambda^{-1}(s_z^{5/2}\sqrt{s_x}+s_z^2\sqrt r),\\
 |(\mathbb E_1-\mathbb E_2) C_z F_x|&\lesssim\sqrt r/\lambda,
            \qquad x\in\mathcal S_r.                            \tag{8}
 \end{aligned}
$$
For the first line expand only $C_z$ by the signed swaps in H37 (14), with $O_{L^2,\log}(s_z^{5/2}/\lambda)$ error and total absolute weight $\lesssim s_z^2$. Pair each resulting elementary face with the unexpanded $C_x$. For the second line start directly with the elementary $F_x$. In either case apply the elementary face score at $t$, restoring the chosen outer color. The residual times the other coefficient costs $\lesssim\sqrt r/\lambda$ by Cauchy. The derivative of the color rotation has the same bound after the $1/\lambda$ and multiplication by the coefficient, by summability of $K_3$ along each path. For a derivative on the coefficient, common prefixes act by commutators with deviations. The remaining insertions lie in a common outer cell of side $O(r)$ with the scored face by centering at $p$. Where $h\ne0$ their inner paths also share a prefix down to a cell of side $O(r)$ by centering at that face. Thus the relative color rotation differs from identity by $\lesssim\sqrt r/\lambda$ in fixed norms. Resetting the undifferentiated rooted links has this same cost. Each absolute path sum is bounded up to logs and the deterministic derivative left over is identical for both periods. This proves (8), also for individual scaled imaginary rooted links. The bound uses $r$ even if $t$ is larger. If $t$ is smaller, a zero potential simply contributes zero.

We now differentiate (3) in (7). The following bookkeeping avoids any differentiability hypothesis for a changed probability law. For each generator inserted at $y$, the absolute incoming sum over $z,\alpha$, including $w_z c_{z\alpha}h_z(y)$, has fixed-order norms $\lesssim H_i(y)$ by (4). Whenever $y$ lies on an outer path in $U_r$, $H_i(y)\lesssim r^{-2}$ by the avoidance in §1. Moreover its sum on each such path is $\lesssim1/r$ by counting $O(l)$ occurrences at distance at most $l$ and summing $l^{-1}$ on dyadic scales from $\kappa r$. Bounded radii obey the same bounds with changed constants.

* **Long prefixes and real errors.** A prefix derivative on $F_x$ acts by conjugation and costs $O_{L^q}(1/\lambda)$ per insertion after scaling. On $C_x$ each common prefix acts on local $V_e=G_yU_eG_{y+\hat j}^{-1}$ by a commutator with $V_e-1$, costing $\lesssim\sqrt{s_x}/\lambda$ in fixed norms after scaling. Thus with the other factor included the total is $\lesssim\sum_{\mathcal S_r}|w_x|\sqrt{s_x}/(\lambda r)\lesssim1/\lambda$. For the real errors use the exact $\lambda^2(\operatorname{Re}U-1)\operatorname{Im}Q'$ and the term with $U,Q'$ interchanged in W11.4. Both are products of boundedly many conjugated elementary faces at the marked neighborhood. A scaled raw derivative costs $\lesssim1/\lambda$ per occurrence. Indeed $|1-U|,|1-Q'|$ have fixed norms $O(1/\lambda)$ by [H17.3](heat17.md), and differentiating $1-\operatorname{Re}U=|1-U|^2/2$ leaves one such factor. Products with outer rotations obey the same bound. The path sum above applies again.
* **Suffix derivatives of $C_x$.** There are $O(s_x)$ remaining entries including direct insertions. For each, reset the local words to identity in the derivative of $b_x$ and replace $R_y^z$ by $R_z^z$ on the support of $h_z(y)$. Indeed the prefix formula [W11.2](signed11.md) writes the generator in the outer frame as $R_y^z e_\alpha$. The common cell argument of (8) applies since these suffixes stay at distance $O(r)$ from $p$. This also handles inverse occurrences using the positive tail. The errors per insertion cost $\lesssim\sqrt r/\lambda$ in fixed norms before multiplying by $|h_z(y)|$ and the incoming coefficient. Now $\sum_\alpha c_{z\alpha} R_z^z e_\alpha=C_z$. Each surviving term is a deterministic contraction of $C_z F_x$, to which the second line of (8) applies. In both bounds we may use $H_i$ since $g(s_z)\ge1$. Thus the total errors and two-period difference cost at most
$$
   C_{\log}\frac{\sqrt r}{\lambda}\,r^{-2}
             \sum_{\mathcal S_r}|w_x|s_x\lesssim\lambda^{-1}.
$$
* **Direct derivative of $F_x$.** The four signed terms, including negative traversals, have precisely the same reset cost with $s_x$ in the last sum replaced by $\sqrt{s_x}$. After the color sum the directed boundary gives $(dh_z)(x) C_z$, paired with $C_x$. Its two-period difference by (8) is bounded by
$$
 \frac{C_{\log}}{\lambda}\sum_{z,x}|w_z w_x|K_4(x-z)
     (s_z^{5/2}\sqrt{s_x}+s_z^2\sqrt r)
 \lesssim \frac1\lambda\left(\frac i r+\sqrt{\frac i r}\right).
$$
Indeed $K_4$ restricted to the lift has logarithmic first norm. On shell $j$ the $\ell^2$ norms of $|w| s^{5/2},|w|s^2,|w|\sqrt s,|w|$ are $\lesssim j,\sqrt j,1/j,1/j$ respectively by seam counting. Apply Young and Cauchy. Using $K_3$ for each insertion separately here would lose a power on comparable shells.

This proves (6), including coincident indices. Only a first raw derivative acts on the larger shell. The signed four-link sum and the derivative on its moving coefficient are both necessary.

## 3. From shell pairs to ordinary pressure

Set $U=\sum_{r<L} U_r$, $V=\lambda A-U$. By (5), $\|V\|_2\lesssim L^{-1}+\lambda/R^2$. As in HP40 (6), for $r<c'' L$ with $c''$ small replace $U_r$ by its divergence at radius a sufficiently small fixed multiple of $L$. Its varied edges miss $V$, so their pairing is zero by (7). The summed error is $\lesssim L/\lambda\lesssim L^{-1}$, and the comparable shells left over have that same norm by (5). Hence
$$
 \mathbb E(\lambda A)^2=\mathbb E U^2+
      O_{\log}(\lambda^{-1}+\lambda^2/R^4).
$$
Apply (6) to all core pairs. In [H37 (15)](heat37.md) the $\lambda^2 D$ term has boundedly many local terms per site of weight $O(r^{-6})$ and a marked contribution, by [QW21.9–10](matching21.md). Its tail from $L$ costs $\lesssim L^{-2}+R/\lambda^2\lesssim1/\lambda$ by the seam sums for $g(s)^2$. Inside, the cubic Taylor remainder has total cost $\lesssim1/\lambda$ as in H37. For the retained scaled imaginary-link pairs apply (8) on **that shell**, giving
$$
 \lambda^{-1}r^{-6}\sum_{x\in\mathcal S_r}(s_x^3+\sqrt r\,s_x^2)
   \lesssim\lambda^{-1}(1+r^{-1/2}).
$$
The fixed-face fourth moment comparison in H37 §5 costs $\lesssim1/\lambda$ and the deterministic cutoff cancels. H37 (15) now gives (1) on dividing by $\lambda^2$.

For (2) repeat the fixed-period integration in HP40 §4 with the largest even $v\le\min(n,u,\lambda^{3/4})$, handling $v<\sqrt\lambda$ or bounded cases by [CT34 (0)](collar34.md) and H37. For $\lambda\le z\le v^2$ one has $z^{-3}\le v^{-4}$. Thus at coupling $z^2$, the derivative in $\log(z^2)$ of $\log\mathcal Z_v-q^{-1}\log\mathcal Z_{qv}$ on side $n$ costs $\lesssim n^3/v^3$, from the six orientations of (1), uniformly for all integers $q\ge1$. At $z=v^2$ apply CT34 (0). Let $q\to\infty$ at fixed cutoff for the actual top subtraction, then use monotonicity in time. The ordinary secant sum in [TH39 §3](theta39.md) now has summands $\lesssim s^{-2}\min(s,\beta^{3/8})^{-3}$. Summing with its terminal term and multiplying by $S^4$ proves the remaining bound.

## 4. Mean coefficient, physical limits and checks

The two local conclusions of H37 §6 also sharpen. On even periods with minimum $w\ge4$,
$$
 \mathbb E B_p=3/4+d_p/\beta+O_{\log}(w^{-4}+\beta^{-3/2}).        \tag{9}
$$
Here $d_p$ is the orientation coefficient of H37 (17). For $w\ge\lambda^{11/16}$ use $R$ comparable to a small fixed multiple of $\min(w,\lambda^{3/4})$. Write $\mathcal E$ for the links outside a fixed sufficiently large multiple of $R$ about $p$, leaving all boxes embedded. Then
$$
 \|\mathbb E[B_p\mid\mathcal E]-\mathbb E B_p\|_1
       \lesssim w^{-4}+\beta^{-3/2}.                              \tag{10}
$$

To verify (9) at large periods, take $R$ a power of four, $L$ dyadic with prefactor small enough that all surviving core suffixes, contacts and elementary swaps are within each relevant $t$-plateau. As in H37 §6 the centered lower corner $-\lfloor64R/3\rfloor$ has common residues at every fixed smaller dyadic side. In (7)–(8) the only contributions retained after resetting colors are sums of deterministic derivatives on short suffixes and direct edges, with uncut Green potentials. All prefixes with derivatives outside that region were charged as errors. The surviving weights in (3), Hessian Taylor coefficients and fixed-face contractions are also unchanged at fixed core. The deterministic $\lambda^2 a_R$ of H37 (15) is $O(\lambda^2 R^{-4})$. Thus the deterministic approximation to $\lambda^2(\mathbb E B_p-3/4)$ depends only on $L$ and the orientation, up to $O_{\log}(\lambda^{-1}+\lambda^2R^{-4})$. At $\lambda=(L/c_0)^2$, $c_0>0$ sufficiently small, compare core sizes $L,2L$ on the same large torus with $R\asymp c\lambda^{3/4}$. The proofs permit both constant choices. The difference is $O_{\log}(L^{-2})$, so dyadic summation gives a limit with the same error. By uniqueness it is H37's coefficient. For shorter periods compare to the large torus by (1). For (10) insert an arbitrary $\mathcal E$-measurable multiplier of modulus at most one throughout the large-period comparison, taking $R$ as specified. Every varied edge misses it, and norm estimates on products now bound their expectation against that multiplier. Deterministic terms acquire its mean. Subtract the unweighted calculation times that mean and use duality. This gives no uniform conclusion at exceptional prescribed boundaries.

For illustration let $a=1/m$, $L_{\rm phys}=n/m=m^{\ell+o(1)}$ with $\ell>0$, $\beta=m^{b+o(1)}$ and $S\sim m L_{\rm phys}^{\sigma}$ even, $0<\sigma<1$. Then (2) gives a power saving below $aS$ for the defect in [DT40 (7)](diagonal40.md) whenever $3+2\ell\sigma<9b/8$. But the resulting range $8/3<b<20$ within the [SF40](suffix40.md) comparison is adverse to a positive edge. At $2u/m\sim C\log L_{\rm phys}$, $C>0$, [HI39](heat39.md) with SF40's exterior input gives the neutral lower bound $c(n/u)^3$ as in HP40 §5. Our upper bound is then of that order up to logarithms. This comparison requires the specific packet and its full local inputs. The new pressure bound still gives no such saving at the [AR39](arms39.md) crossing on the improved SF40 range. It gives no physical log-heat exponent strictly below three even when $u$ is the active cutoff.

Independent field copies add their log costs. The integrations and multiple shell tests use only one ordinary law at a time. A massless free control with zero mode omitted has log heat of order $(n/u)^3$ for $1\ll u\ll n$ by H37 §7. A unit mass in physical units can suppress it at $C\log L_{\rm phys}$ as in HI39. A separate level of energy $1/L_{\rm phys}$ adds at most $\log2$ to log heat and can dominate a normalized return after a long wait despite polynomially small weight. Thus (2) alone controls neither long-wait contraction nor invisible invariants. An open next step is to get a cancellation beyond first order in (7)–(8), particularly the derivative of the moving coefficient after resetting relative colors, and to seek a heat estimate that actually distinguishes the massless control on a nontrivial matching.

**Reading and scope.** A targeted main and open-PR search for Wilson pressure and Ward shells found no matching calculation. The finite argument grew from the branch's score identities. For comparison, Robert E. Gaunt, Frédéric Ouimet and Donald Richards, [proof around (39), pp. 17–18](https://arxiv.org/pdf/2601.11422), expand a drift against one test derivative and evaluate a covariance contraction, keeping two remainders. Their removal of a summand uses independence. Here (7) follows by the raw adjoint on a single coupled field. Paul Dario, [§§1.1.1 and 4.7](https://arxiv.org/pdf/2302.00547), integrates a parabolic heat kernel against the stationary Langevin environment for convex gradient interfaces. That kernel does not give the physical Wilson transfer. In the [simultaneous adelic comparison source at d8a83e95, lines 892–1010](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L892-L1010), the two orders of exterior multiplication and contraction have different endpoint costs. Selecting different computations in the two summands is what permits the midpoint iteration there. Compare also Levent Alpöge's [outline with Claude, p. 1](https://alpo.ge/remark.pdf) on multiplicity from a chain of lifts, distinct from the [later collaborative work](reading-alpoge.md). These are source comparisons only. No arithmetic estimate, convexity premise for Wilson links or free sampling law is imported.

[Finite diagnostic](oneside40.py) and [output](ONESIDE40.txt) test the power ranges, oriented derivative, product correction and a late return control. No Wilson simulation or proof of the analytic estimates by computation.
