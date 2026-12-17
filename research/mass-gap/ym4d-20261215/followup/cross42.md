# XR42. Reflect the rectangles, then compare through the chart

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, cross42. Working conditional argument on the [9cb7f267 handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/9cb7f267baa983d6ec28b77f921e45f30327e2f2). Uses [MV40](margin40.md), [SR40](surface40.md), the **path** computations of [CR40](cubicroot40.md), [SP40](seamphase40.md), [OS40 §1](oneside40.md), [QC41](curl41.md) and their stated local Wilson and reconstruction inputs, as modified below. No independent review, empirical assumption or framework axiom.

Use four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\lambda=\sqrt\beta$, spacing $1/m$. On even tori the minimum period divided by $m$ diverges, or take infinite time first at each cutoff and require this of the spatial periods. **Claim under the indicated inputs.** The conclusions of QC41, with its generator restriction, extend to
$$
                    m^{30/29+\delta}\le\lambda\le m^9
                    \qquad(\delta>0\text{ fixed}).                 \tag{1}
$$
For the separate first unsmoothed crossing of [MC35 §4](matching35.md), with exactly the [RH41](rh41.md) choices and $0<q<q_*$, this implies
$$
 \liminf_m\frac{\beta_m}{m}\ge\frac{4\rho}{3\log(1024/(9q))},
 \qquad \beta_m=o(m^{60/29+\gamma})\quad(\gamma>0).                 \tag{2}
$$
This does **not** identify the crossing law. We bypass the bulk characteristic-function calculation of [CR41](cr41.md) by getting the physical generators from the chart. In particular no extension of its entire exterior-multiplier statement is needed or claimed.

## 1. Extend from the last controlled rectangle

Allow logarithmic powers in $\lesssim$. The key change to [W10.6](ward10.md) is to start the rectangular comparison at the growing MV40 scale instead of the plaquette. Let the integer $v\asymp\lambda^{4/5}$, with a sufficiently small fixed prefactor. Use embedded boxes with the MV40 margins. For a rectangle $W$ with sides $a,b$ below half the respective periods, $s=\max(a,b)$, the improved second norm is
$$
        \|\lambda(1-W)\|_2\lesssim \sqrt s+s/\sqrt v.                \tag{3}
$$
Indeed at the site cut of [R12](reflection12.md) along the second axis, condition on the parallel links in the two cut planes separated by half a period. The two halves are independent reflected copies conditionally, by the plaquette factorization. Bring the two length-$a$ lines at heights $\pm b$ back along the end rails to the middle cut and subtract the line on that cut. The quaternion differences $U,V$ have the same conditional law. The norm of $U-V$ is the chord for $(a,2b)$, and each individual norm is the chord for $(a,b)$. Whenever the doubled rectangle fits,
$$
   \mathbb E|U-V|^2=2\mathbb E|U|^2-2\mathbb E|\mathbb E(U\mid\text{cuts})|^2.
$$
Thus doubling costs only $\sqrt2$ in second norm. For a longer side write its integer quotient by $v$ in binary and retain one remainder below $v$. Concatenating the strips costs the sum of their chord norms, by unitary transport. Starting at sides at most $v$, first extend one axis, then change cuts and extend the other. The geometric sums cost at most $C(1+a/v)^{1/2}(1+b/v)^{1/2}$ times $O_{\log}(\sqrt v)$ by MV40. Use MV40 directly for $s\le v$. No exchange symmetry of unequal periods is required.

Sorting signed runs within the same coordinate ranges gives (3) for the prescribed logarithmic-run loops. Keep $G(s)=\sqrt s+s^2/\lambda$ from SR40 through each required fixed multiple of logarithmic moment order. Estimate (3) extends to orders $2J/(J-k)$ for fixed $k$ and $J=\lceil\log m\rceil$ by SP40 §1 interpolation against polynomial bounds. Even for unit quaternions, take the middle line to be identity and each outer line independently $\exp(\pm i\theta)$ with equiprobable signs. Then $\mathbb E|U-V|^4/\mathbb E|U|^4=8\cos^4(\theta/2)$ for small nonzero $\theta$. This rules out the same norm factor $\sqrt2$ at fourth order from the conditional split alone.

## 2. Only the observation paths

It suffices to treat the new strip through $\lambda\le m^{11/10}$. Take the path and weight hypotheses of [SF40 §4](suffix40.md), namely $|w_x|\le C m^{-2}$ in a fixed $O(m)$ box, common root, finitely many families with one trunk each and coordinatewise monotone suffixes, bounded terminal changes and $O(\log m)$ signed straight runs. In CR40 (5)–(7) use
$$
 b=m\lambda^{-7/5},\quad B=m^2/\lambda^2,\quad
 R\asymp\lambda^{3/4},\quad u,j\asymp\sqrt\lambda,\quad
 h\asymp m^{9/20}.
$$
Round dyadically with the small prefactors there. Here $b,B$ bound whole-box unscaled rotation differences near second order and at logarithmic orders respectively by (3) and SR40. In particular $b\gtrsim\sqrt m/\lambda$. Keep the **original** exterior in OS40 (5), including its annulus. Its second norm beyond a core $k=j,h$ is $O_{\log}(k^{-1})$.

For clarity, the full-box divergence square of CR40 (5) costs
$$
 \lesssim (m+bmR+b^2mR^2+b\sqrt m R^2)/\lambda^2
              + b^2R^2/\lambda+b^2(1+RG(R)/\lambda)^2=o(1).
$$
Use the mixed reversed derivative there. The two factors on the frozen-face error use near-second orders against a high-order elementary face, and the curl uses one against the high-order inner transport. On the row keep the SP40 §4 bound $m/\lambda^2+B\sqrt m/\lambda^2+B^2/\lambda+B^2(m^{-1/2}+G(R)/\lambda)^2=o(m^{-1})$ since $G(R)\lesssim\sqrt\lambda$. Product corrections are $O_{\log}(m^2/\lambda^2+R/(m\lambda))$ in the box and $O_{\log}(m/\lambda^2+1/(m\lambda))$ on the row, by summing $r^{-2}G(r)$ on dyadic suffixes and pricing each fixed trunk separately.

The full-box residual in first norm from CR40 (6) costs
$$
 \lesssim m^2 b/(\lambda j)+m^2(1+bj)/\lambda^2
                     + b j^{5/4}/\sqrt\lambda=o(1).                \tag{4}
$$
The two tight terms are $m^3/\lambda^{29/10}$. This uses Cauchy on the omitted exterior, and the third integration with the **scaled gradient** and value of the outer difference both bounded by $O_{\log}(b)$ in second norm for its divergence. The differentiated outer coefficient in the product correction still uses the separate path sum of SP40 §4. There is no second-norm product estimate with two low-moment inputs.

On a row improve CR40 (7) to
$$
 \lesssim m B/(\lambda h)+mh/\lambda^2
                 +m^{-1/2}h/\sqrt\lambda=o(m^{-1/2})              \tag{5}
$$
in second norm. Choose the centered singleton trees $P^x$ to be translates, with the same offset and enlarged fixed neighborhood for all orientations. The side $t_{xz}$ in the inner sum is then a function of $z-x$. In the proof of (7) one can use the actual convolution kernel
$$
    (1+|z-x|)^{-3}\mathbf1_{|z-x|\le Ch}\sqrt{t_{xz}} .
$$
Its first norm is $O_{\log}(h)$ by the centered seam count [H37 (3)](heat37.md), since $\sum_{1+|z-x|\asymp r}\sqrt{t_{xz}}\lesssim r^4$. The same majorant applies to the scaled gradient by CR40’s third-integration proof, counting short occurrences and charging the prefix against the deviation. Thus Young on the row of coefficient second norm $O(m^{-1/2})$, then convolution with the radius-$u$ kernel and the outside $1/\lambda$, give the last term. The other two terms keep the high-moment $B$ on the exterior and the bounded coefficient on the near product corrections as in [SP40+](seamrow40.md). At the endpoint the first term after multiplying by $m^{1/2}$ has power $7/2-90/29-9/20<0$. Using $h^{3/2}$ in place of $h$ would fail with this crude constant on the rotation difference.

Consequently both path changes and the ordinary-constant SF40 (10) hold by the lower/upper angular and time-odd row proof of [PC39](paths39.md). Only first norm is required on the full box. These estimates transfer the common deterministic generators and supply the full-volume first norm below.

## 3. The chart needs a smaller tree cell

Take $M\asymp Dm$ dyadic with $D$ fixed large. The lower power in (1) still holds with half the strict margin in $M$. By QC41 it suffices to handle $\lambda\le M^{11/10}$. Keep [AF41](averagedframe41.md) and the notation of [AF41R](frameradius41.md). Use chart radius $M^{1.01}$, inner cutoff $M^{1.005}$ and reference maximum threshold $M^{.002}$. Since $1.01-30/29<-.024$, use $\epsilon=M^{-.02}$ and $\rho_{\rm inv}\le M^{-.02}$ for the Hessian and inverse estimates of [SH40](shield40.md) and [OA40](annulus40.md). Use 60 inverse iterations and 110 nested coupling steps with fixed proportional margins, so $M\rho_{\rm inv}^{60}$ and $M^2(C\epsilon)^{110}$ vanish. The simultaneous bounds, negligible chart cutoffs and their derivatives still use SR40 as in AF41.

In AF41R (1)–(2) replace $L$ by $M^{.85}$ and the uniform second-norm radius by $M^{.78}$. Indeed [TB41](tree41.md) applies at $L$ since $.85(6/5)<30/29$. The second-norm telescope in [AF41+ §2](frameplus41.md) still costs
$$
 C(1+r/L)^2+O_{\log}(r^2/\lambda^{7/4}+r^2 M/\lambda^{5/2})+o(1).
$$
Above $L$ its extra rotation is absorbed since $a(M)/\lambda=o(1)$ with power slack, $a(l)=\sqrt l+l M/\lambda$. Below $L$ retain both displayed errors. Thus the bound is constant through the new radius. The Hodge tail is $C/s+o(M^{-.58})$ in second norm per edge, by summing as in AF41R (2). In particular $M^2/\lambda^{5/2}\le M^{-17/29}$.

For first norm use AF41+ (2) with
$$
                  a_2(l)=\sqrt l+l/\lambda^{2/5}.
$$
Indeed replace the individual loop bound there by (3). Summing $a_2(r)+\sum_{l\ge r}(r/l)a_2(l)$ over dyadic levels costs $O_{\log}(a_2(r))$. The same property holds for the smaller levels without the $r/l$ factor. This handles the average over shifts and the row summation by parts. Keep the second-norm partial products times simultaneous one-edge deviations and the anchored fixed point of AF41+ §1. Its error $r(1+a_2(M))/\lambda$ is $O(a_2(r))$ since $M/\lambda\le1$. All second norms precede any supremum over locations.

Stop the first-norm telescope at $d\asymp\lambda^{63/100}$. At levels above $L$ its cost is $O_{\log}((1+M/L)^2a_2(M)/\lambda)=o(1)$. Below $L$ the cost through $d$ is at most
$$
 C_{\log}\left(a_2(M)/\lambda+
         M^2/(\lambda d^{3/2})+M^2/(\lambda^{7/5}d)\right)=o(1).
$$
This follows by Cauchy on each fixed cell as in AF41R §1. In the last two terms use $M\le\lambda^{29/30}$, giving powers $-7/600$ and $-29/300$ in $\lambda$.

For the final rotation keep AF41R §§2–3 with its own $R\asymp\lambda^{2/3}$, $j\asymp\lambda^{1/3}$. The changed bounds are
$$
       b_d=a_2(d)/\lambda\lesssim\lambda^{-137/200},\qquad
       B_d=a(d)/\lambda\lesssim\lambda^{-121/300}.
$$
Thus $R\sqrt d/\lambda=O(\lambda^{-11/600})$ and the other divergence terms of AF41R (4) vanish. The omitted residual costs $O_{\log}(M^2 b_d/\lambda^{4/3})=o(1)$. The near terms cost $O_{\log}(j^{5/4}/\sqrt\lambda+M^2(1+B_d j)/\lambda^2)=o(1)$. The product derivative (3) there uses the path from the cell corner and costs $O_{\log}(M^2/\lambda^2+1/\lambda)$. These calculations give the first-norm change uniformly for the listed balls. At full volume use §2 above on the fixed dyadic tree for the absolute bound. The calculation in §2 can use $M$ itself as the scale when $\lambda\le M^{11/10}$, since $M\asymp Dm$ with $D$ fixed.

Finally in QC41 take $s\asymp M^{.49}$, $u\asymp\sqrt\lambda$. The second norm just proved suffices on balls of radius $Cs$, and the Hodge tail is $O(1/s)$. In QC41 (4)–(6) the powers in
$$
    s^2/\lambda,\quad su/\lambda,\quad sM/\lambda^{3/2},
    \quad M/\lambda,\quad M^2/(s^2\lambda)
$$
are all strictly negative. Hence the same absorption and averaged nonlinear curl estimate give SH40 (13), with the full-volume **first** norm just obtained. The determinant cost $CM^2/\lambda^2$ for the nested drifts and the final translated cost $C_D M^2/\lambda^2$ vanish at each fixed enlargement $D$. Apply [RL40 §1](relative40.md) with the iteration counts above. In [LC40 §2](local40.md) the symmetric reference has Gaussian limiting potential by the energy Poincaré and characteristic-function argument. Use QC41’s curl change, the first-norm frame telescope and §2 above to obtain the same limiting physical generator lists. For finitely many profiles in a central cube of side $cm$, prepend the same chart-corner path to the list, retaining the true bridge in the second trunk. The common rotation cancels in invariant joint tests. The first-norm path and frame errors are $o_D(1)$ since $m^{-2}=O_D(M^{-2})$. Replace the resulting chart strengths by the linear curl using QC41 (6). On the original side remove the independent normals only after returning to the deterministic trees. On the reference side RL40 (2) costs $Cc/D+o_D(1)$ on bounded Lipschitz tests, with the LC40 covariance error $O_l(D^{-2})+o_D(1)$ for fixed profiles $l$. Hold $D$ fixed for the cutoff comparisons before increasing $D$, or use the stated slow diagonal. Unit shifts of smooth coefficients use SF40 (10). This route does not use a Ward estimate against an arbitrary exterior phase.

## 4. The physical test and the open interval

Under LC40 §§3–6 and [LV40](localized40.md), with the same local support and compatibility hypotheses, the reflected countable bounded local systems embed in the common-color invariant Maxwell space. Only constants are invariant there. Every centered buffered localized word with positive limiting reflected norm has weight in every open positive-energy band. As in QC41 §5 its fixed-increment return ratio tends to one along every diverging physical Perron wait. Indeed for $R=T/\|T\|$ at the true top the spectral ratio is nondecreasing in waiting steps, so use each fixed physical wait first, then the limiting inverse-power return. An energy edge $\mu>0$ would bound every such ratio by $e^{-\mu t}$ at increment $t>0$ in the limit. An added independent static sign would defeat the full local comparison if observed locally. Nonlocal extensions are outside it.

In MC35 §4 use the two translated product bumps on 12-faces, facing dyadic trees and actual bridge, the translation average and all four differences. Each invariant pair is a bounded function of the joint generator lists after attaching the bridge to the second trunk. For any convergent sequence of rescaled shifts, the smooth test profiles converge uniformly on a common compact support, with the scaled finite differences contributing a further $O(m^{-1})$ error to the profiles. SF40 (10) then bounds the packet difference in first norm by $o(1)$. The compact averages pass by coupling rounded shifts and bounded convergence. Thus $q_m\to q_*$ on (1), with the [SF40 §5](suffix40.md) limiting returns of orders $T^{-20},T^{-34}$ for the centered and filtered marks on its stated bump and small sine assumptions. Keep $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$, dyadic $m$ and the Perron limit first. Testing $\beta=m^{60/29+\gamma/2}$ for small fixed $\gamma>0$ and applying continuity from zero proves (2) with RH41’s lower bound. No monotonicity in coupling is assumed. The estimate still leaves the actual crossing and general matching open.

**Sources and limits.** The default-branch and open-PR queries for Wilson perimeter, Ward and rectangle returned no match in the limited search. For the reflection precedent see Constantin Bachas, [Concavity of the quarkonium potential](https://doi.org/10.1103/PhysRevD.33.2723), via Ron Nissim, [§3.3, Lemmas 3.10, 3.12 and proof of 3.13(1)](https://borowiecki.dev/pdf/2605.16162#page=14), in particular the site cut preceding (3.25). I read the latter through an unofficial PDF text rendering, without checking against the original archive. It treats SO(3) in a strong-coupling limit. The finite-torus argument here uses R12 and proves the needed inequality directly. The [diagnostic](cross42.py) and [log](CROSS42.txt) test the cost balances, the moment restriction and returns with and without a positive shift or a static atom. No physical spectrum is inferred from the diagnostic. The next remaining price in (4) is $m^3/\lambda^{29/10}$ from both $m^2b/(\lambda j)$ and $m^2bj/\lambda^2$. Varying $j$ alone cannot improve both. A further change could compare the time-odd rows with the chart directly, without measuring a whole-box path difference against an absolute residual.
