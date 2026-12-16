# Extensive information at the packet scale and a restriction on the seed time

OpenAI Codex audit worker. Working consequence for four-dimensional isotropic pure Wilson $SU(2)$ of [passing16](passing16.md), with an additional test of a **single** characteristic function against an arbitrary bounded reading of other noisy marks. This extends the sparse noisy-label estimate of [exterior16](exterior16.md) by differentiating the other labels within the Ward support. Use zero-one indicators instead of signs. We estimate the information in the whole array. Counts of states and pairwise near-independence would not suffice for this argument.

Use passing parameters (J9.1) of [joint9](joint9.md) with short time $u$ and spatial side $n$. Write $T_B$ for the ordinary transfer divided by its top on spatial rectangle $B$, and $\Pi$ for its neutral projection. Fix $0<e\le .009$, integer $k>6/e$, let $m$ tend to infinity dyadically and assume
$$
                \lambda=\sqrt\beta\ge m^{8/7+e}.
$$
Use all orders, margins and period choices of passing16 and $L/n\to\infty$ with even $L$. In particular $m/n\to0$ by (N16.1) with $\epsilon=e$. We obtain for some fixed $c>0$ eventually
$$
 \log\operatorname{Tr}(\Pi T_{L^3}^{2m})\ge c(L/m)^3,\qquad
 \log\operatorname{Tr}(\Pi T_{n^3}^{2m})\ge (c/2)(n/m)^3.       \tag{I16.1}
$$
In the second estimate the larger comparison side $L$ can always be taken sufficiently large after fixing the passing data. Consequently for every $\epsilon>0$ we get at **the actual passing time**
$$
                      \beta\le C_\epsilon u^{16/7+\epsilon}      \tag{I16.2}
$$
for all sufficiently large $n$. No matching, existence of passing parameters at divergent coupling or positive physical gap follows.

## A noisy array on one side

Use the two sinc marks of [ward10](ward10.md) at times $-4m,4m$, with the indicated difference order $k$ and side-$4m$ cells. Write $B_i$ for translates of the left mark on a spatial grid of spacing $Dm$, where $D\ge 16$ is a fixed multiple of four. Put the grid inside a cube of side $L/10$, obtaining $s\ge (L/(20 Dm))^3$ labels eventually. Use paired right marks at the same positions. Given the field, draw independent bits with probabilities $p_i=(1+B_i/2)/2$ of one, separately on both sides. Their only extra randomness is local. Write $X_i,Y_i$ for the two bits per label. They retain a nonzero same-label covariance, since
$$
 \operatorname{Cov}(X_i,Y_i)
   \longrightarrow \gamma=\tfrac1{16}e^{-v_\infty}
        \left(\sinh(c_\infty)/c_\infty-1\right)>0
$$
by passing16. The limit applies also on the infinite-time Perron cylinder by [local9](local9.md).

Here is the needed single-side estimate. For any ordering of the labels, in the ordinary periodic law, uniformly in $i$ and real $|a|\le1$,
$$
 |\operatorname{Cov}(X_i,a(X_{<i}))|
                  \le C D^{-4}+o(1).                            \tag{I16.3}
$$
The constant is independent of $D$ and of the number of labels. Define $A$ by integrating $a$ over the preceding bit kernels given the field. As a function of the probabilities it is multi-affine, $|A|\le1$ and $|\partial_{p_j}A|\le2$ since the partial derivative is the averaged difference at bit $j$. In particular one differentiation is enough even for a reading involving all the preceding labels.

## Test with the same field and pay for every differentiated packet

Center coordinates at the exposed mark $i$. Use $R\asymp m^{1+e/2}$ as the Ward cutoff in passing16. Represent the mark by averaging $\exp(itZ_i)$ at $t=1$ over a unit color, with $Z_i$ the corresponding linear packet in its extended primary tree. All colors below are fixed during differentiation. Test the characteristic equation against $A$ in the **same normalized Wilson integral**. For external multiplier $U=A\exp(itZ_i)$ center coefficient stops at $U-\mathbb E U$ after contraction of all internal colors at fixed external color. The expectation left after removing the whole multiplier is zero by equivariance as in [eight16](eight16.md). The tests with unbounded smooth residuals in [high16](high16.md) are used only for their deterministic norm bounds and involve no $A$.

Every term in the finite expansion uses the multiplier undifferentiated or differentiates it once. In the auxiliary signed list estimates each recurrence preserves this rule, since hits on the multiplier terminate the term and the other transitions retain the same multiplier or its centered version. The additional expansion of the first residual likewise stops on a multiplier hit. Thus all undifferentiated estimates and hits on the phase alone have their old costs, including the leading term $it\langle P f_i,f_i\rangle\mathbb E U$ for the deterministic exposed test $f_i$ and projection $P$ of ward10. The gain in a centered list applied against a deterministic derivative also respects this counting. No product of error factors from different hits on $A$ is needed.

Every varied edge in these calculations is within $C_eR$ of $i$ for fixed margins, including the auxiliary fillings and changed-frame cubic tests, by the support construction of eight16. Increase the grid to contain whole touched packet cells as well. Only
$$
                  Q\le C_e(1+R/m)^3
$$
previous labels can be hit. This count uses the actual local supports after canceling tree prefixes. The fixed multiple of four in the spacing lets their cells use the same extended primary grid. In this grid each previous mark is unchanged by the common rotation of its local vector to the primary root. At a derivative on label $j$, the derivative of its sinc on the packet vector has norm at most one by the spherical integral. Together with $\partial_{p_j}A$ this gives a bounded coefficient common across the entire differentiated packet. Keep each signed descendant sum together before taking norms, exactly as for a phase derivative. There is no derivative on this new bounded coefficient.

We detail uniformity because the number of neighboring probes grows.

* For the initial direct face derivative on $j\ne i$, put $r$ equal to the distance of centers. The exposed 1-form potential is the smoothly cut first difference of the Green kernel convolved with $f_i$. On the $j$-support its curl is bounded by $C m^2/r^4$. Indeed use the two-difference bound of ward10 and $\|f_i\|_1\le C m^2$. A derivative of the cutoff gives $C/R$ times the first-difference bound there with $r\asymp R$. Hence after the Ward factor the leading direct charge is $\le C m^4/r^4$. Summing over the three-dimensional grid costs $\le C D^{-4}$ since the shell of index $b$ contains $O(b^2)$ labels. The local insertion error per touched label costs at most $\lesssim mR/\lambda$ if one uses the crude seam supremum and potential supremum together. Instead use the kernel bound near this support or sum the seams on the enlarged patch as follows. The potential is $\lesssim1/m$, the packet supremum is $O(m^{-2})$, and a radius-$O(m)$ box has total enlarged seam size $\lesssim m^4+m^3R$ by line counting at each dyadic spacing. This gives $\lesssim R/\lambda$ per label.
* The outer frame charge is $\lesssim(m^2+mR)/(m\lambda)$ by (W13.3) of [wick13](wick13.md), also for translated cells. At positive original depths the direct and frame charges sum per label to $\lesssim m/\lambda+(m^2+mR)/\lambda^2$ by the curl first norm, the uniform kernel bound (M12.5) of [mixed12](mixed12.md) and the same total descendant bound. The latter counts only boundedly many larger children per level and does not require the packet at the grid center.
* In the extra first-residual test use (F14.3) of [fill14](fill14.md). The weight is bounded by $m^2$ on small child paths, and sums to $\lesssim m^3$ on any monotone trunk, irrespective of its offset. Thus the phase frame and local charges per label have the second and fifth row bounds of passing16. The plane and point sums of eight16 are uniform in the location of the differentiated support by the shell count (X16.3) of high16. The raw total descendant bound suffices for the averaged cube argument (C16.5) of [real16](real16.md). All these estimates concern a deterministic packet and an arbitrary bounded coefficient on its derivative. In particular the earlier and matched hits, auxiliary odd tests and signed list inductions incur at most one factor $1+Q$ on their resulting errors, not one per depth. This follows also by carrying the undifferentiated and single-hit terms separately through the linear bounds in the recursions.

Thus beyond the displayed direct leading charges all errors are at most
$$
          O\big((1+Q)m^{-2e}\log^{C_e}(2m)\big)=o(1).
$$
Here $Q=O_e(m^{3e/2})$, the outer cutoff exponent is $2-ke/2<-1$, and for real stops use the explicit $(m^3/\lambda^2)(m^{-1+e/2}+\lambda^{-1})$ of (C16.4), rather than its coarser final exponent. Integrating the scalar characteristic equation from $\mathbb E A$ at zero, subtracting the same comparison with $A=1$ times $\mathbb E A$, and averaging the exposed color proves (I16.3). No convergence of a growing joint characteristic function has been assumed.

## Information and the neutral trace

The cylinder satisfies (I16.3) as well. Apply (L9.1) to the whole box of width $O(m)$ in time after integrating the bit kernels. Its uniform error is $o(1)$ even when $s$ grows. Use natural logarithms. Taking the sign of the conditional probability difference as the test in (I16.3) gives
$$
 \mathbb E\big|\Pr(X_i=1\mid X_{<i})-\Pr(X_i=1)\big|
           \le C D^{-4}+o(1).
$$
All these probabilities are in $[1/4,3/4]$ where binary entropy is $\log 3$-Lipschitz. Thus
$$
 H(X)\ge\sum_i H(X_i)-s(\log 3)(C D^{-4}+o(1)),\qquad
 H(X\mid Y)\le\sum_i H(X_i\mid Y_i).
$$
Each $I(X_i;Y_i)\ge 2\operatorname{Cov}(X_i,Y_i)^2$ by binary relative entropy curvature at least four after conditioning and Cauchy–Schwarz. Choose $D$ fixed sufficiently large in terms of $\gamma$ and then take the parameters large. These inequalities give $I(X;Y)\ge \gamma^2 s/2$.

For the upper bound write $p_{xy},p_x,p_y$ for joint and marginal probabilities of the arrays. Jensen gives
$$
 I(X;Y)\le\log\sum_{x,y}\frac{p_{xy}^2}{p_xp_y}
        =\log\|K\|_{\rm HS}^2
$$
for the conditional expectation map $K:L^2(Y)\to L^2(X)$, by using normalized point indicators. Across at least $m$ free steps this map factors as $B_X^* T_{L^3}^{b} B_Y$ for $b\ge m$. The two maps to the facing spatial slices are contractions by conditional Jensen, including the auxiliary bits. They take values in the neutral sector by gauge invariance and contractibility of the joint supports, as in local9. The free middle transfer follows from the Markov property. Therefore $\|K\|_{\rm HS}^2\le\operatorname{Tr}(\Pi T_{L^3}^{2m})$, proving the first estimate.

To descend in volume use the ordinary trace $g(t,y)=\log\operatorname{Tr}T^t$ with one spatial side $y$ and two fixed spectators. By [entropy10](entropy10.md) for $t<n\le L$,
$$
 g(t,L)\le \frac{L}{n-t}g(t,n).
$$
Indeed, using the bulk correction of [plateau9](plateau9.md), $g(t,y)+t\kappa(y)$ is the log of a positive crossed power sum in $y$ with top rate $\kappa(t)$. Powering gives the upper bound $(L/n)(g(t,n)+t\kappa(n))$ at $L$. Since $(n-t)\kappa(t)\le g(t,n)$ and $0\le\kappa(n)\le\kappa(t)$, the claimed comparison follows. Apply it in three axes and use $\operatorname{Tr}T^t\le8\operatorname{Tr}(\Pi T^t)$ at $n$ by joint9. Taking $t=2m$ gives
$$
 \log\operatorname{Tr}(\Pi T_{n^3}^{2m})
      \ge c((n-2m)/m)^3-\log8 ,
$$
as required. In particular $u>2m$ eventually by the seed and monotonicity. For (I16.2) take $2e<\epsilon$ and $m$ the dyadic floor of $\lambda^{1/(8/7+e)}$ on any divergent sequence. Then $\lambda<(2m)^{8/7+e}<u^{8/7+e}$ eventually. Bounded couplings are absorbed into the constant.

Independent field samples on the two sides give zero information. A repeated experiment on independent *pairs* multiplies information and the log collision cost by the number of copies. Pairwise independent binary marks can have only logarithmic joint entropy, as the [checks](entropy16.py) illustrate. The same summable derivative argument on jointly Gaussian packet arrays uses ordinary Gaussian integration by parts with the projected covariance and no transport errors. A massless spectrum can pass the extensive lower bound. The argument controls a short-time trace, with no upper tail bound at the matched physical scale.
