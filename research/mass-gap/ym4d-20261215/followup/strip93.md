# OS93. A single displayed row with the opposite row unavailable

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [ER93](rate93.md) 3a23e16eb, [HS89](join89.md) and [QR88](rate88.md). Independent verification open.

Use the ordinary isotropic four-dimensional SU(2) Wilson circle in ER93. Fix $0<\beta<\infty$, even spatial side at least eight, period $4d$, opposite spatial rows $J=(X,Z)$ and **only the heat display $U$ of $X$** at duration $t$ with unit-sphere generator. All forces, outputs and derivatives below are at $X$, and squares divide by $N$, the number of spatial links on that row. Write $a,c$ for the two half forces there, $F=a+c$, $m=E[a\mid J]$, $\Sigma=\operatorname{Cov}(a\mid J)$, $\sigma=\|\Sigma\|^2$. The target is
$$
                    z(t)=\|m-E[m\mid U]\|^2.
$$
In particular $Z$ is used in defining the target but is unavailable to the predictor. By [BX88 (4)](boxes88.md) with one tile,
$$
                 z(t)\le C_\beta(t+d^{-1/2})\quad(0\le t\le1).   \tag{1}
$$

Take a comparison $g(X,A),v(X)$ from earlier scales, $g$ the $X$ outputs of a convex average in ER93 §§1–3 with its largest hidden depth $k<d$, $A$ the forward strip through the terminal at depth $k$. Each $g$ uses only that strip and $X$ since the terminal is revealed. Allow any plane comparison $v$ with the derivative and support bounds of HS89 using only $X$. Use $B$ for the incidence bound there, through order five, $\|Dv\|\le C_\beta$. Put
$$
 u=g-v,\qquad \Gamma=\operatorname{Cov}(g,a\mid J),\qquad
 e=\|u\|^2+\|Du\|^2+(\Gamma,\Sigma).
$$
Here $E[g\mid J]=m$, $0\preceq\Gamma\preceq\Sigma$. For $0<t\le1$, $d\ge t^{-4}$, we claim
$$
 \boxed{\quad z(t)\le 2t\big(\|Dm\|^2+C_\beta(e+B^{30}t^{1/4})\big)
                                  + C_\beta k/(dt).\quad}        \tag{2}
$$
The cost of a cut is essential. There is no assumption of independent strips given $X$ alone.

## 1. Reference for the entropy inequality

Use the full symmetric Wilson transfer $R$ divided by its norm and $G_j=\log\operatorname{Tr}R^j$ as in [CP75](period75.md). Let $P_0$ be the true clean strip from $-k$ to $k$, keeping all time links within it, with sides $C,A$ and common row $X$. For a reference $Q$ use the product of the $2k$ one-step weights in these same units, with spatial halves, multiplied at each terminal by the square root of the true one-row marginal density $\pi$. Normalize by $\langle\sqrt\pi,R^{2k}\sqrt\pi\rangle\le1$. Conditional on the central row this reference factors across the two sides. As in the strip comparison in [PL75](plane75.md), there is a price for changing the law. On the actual finite torus it satisfies
$$
           D(P_0\Vert Q)\le G_{4d-2k}-G_{4d}\le C_\beta Nk/d.      \tag{3}
$$
Indeed the missing return factor is $R^{4d-2k}(x_-,x_+)\exp(-G_{4d})$. Bound its kernel by the geometric mean of the two diagonal entries by positivity, then average the log diagonal divided by $\pi$ under $\pi$ and use Jensen. For the last step use convexity of $G_j$ and $0\le G_j\le C_\beta N$ at integers $j\ge2$, the latter from $G_2$ by the bounded Wilson weight and a constant trial function. The interval starts beyond $2d$, so the relevant decreasing slopes have magnitude at most $C_\beta N/d$ for $d\ge2$ by the chord from $d$ to $2d$.

Both clean strip laws have **exactly** the same score $F$ at the varied row, since their density ratio uses only the terminals. Let $P$ heat that row in $P_0$ and let $R_*$ retain the two single-side marginals with the display, making the sides independent given the display. Use the same coordinates under all four laws. Then
$$
 D(R_*\Vert Q)+I_P(A;C\mid U)=D(P\Vert Q)
    \le C_\beta Nk/d+\tfrac12 t^2 E_{P_0} S^2+C_\beta Nt^3,
       \qquad S=\operatorname{div}F+|F|^2.                       \tag{4}
$$
The equality uses the factorization of $Q$. For the upper bound the derivative in heat time is the heated mean of $S$ minus relative Fisher information. At zero the mean vanishes and its derivative is $E_{P_0}S^2$ by integration by parts using the common pin score. Two Laplacians of $S$ cost $C_\beta N$ by locality. All quadratic coefficients below are computed under **$P_0$**, even though the entropy comparison uses $Q$.

## 2. Block and prediction estimates with the missing pin

Use the common deterministic forward exterior of the comparison, restricted to the strip including its terminal. Use its reflected version on $C$. Conditional on both exteriors and the clean $X$, the interior block laws in $P_0$ and $Q$ agree, since the exterior includes both terminals. The laws are unchanged if $Z$ is also fixed under the true law. In particular the two exteriors need not be independent given $X$. Use $b,V$ for the conditional force mean and covariance in the forward blocks, $b_C,V_C$ for the other side, and
$$
 K_*=(a-b)\cdot(c-b_C),\quad
 L=E[V\mid J]=\Sigma-\Gamma_*,\quad \Gamma_*=\operatorname{Cov}(b\mid J).
$$
As in [GS89 §1](subtract89.md), $0\preceq\Gamma_*\preceq\Gamma$ by nesting. The **true** strips are independent copies given $J$, also on the finite torus. Hence
$$
 E_{P_0}\operatorname{tr}(V V_C)/N=\|L\|^2,\quad
 0\le\sigma-\|L\|^2\le2e,\quad
 \|Dm-Dv\|^2\le 2\|Du\|^2+2e .                                   \tag{5}
$$
The last relation uses $E[Dg\mid J]=Dm-\Gamma$. In the expectations on the left, whenever $J$ is needed extend $P_0$ by its actual continuation.

Set $\mathcal E=e+B^{30}t^{1/4}$. We detail the replacements in HS89 needed for this display.

1. The clean means given $J$ of any fixed component of $a$, of a first component derivative, of a product of two entries or of a derivative entry times a force entry, have conditional prediction errors given $U$ of order $C_\beta t^{1/4}$ in scalar second norm. For a force entry the order is $\sqrt t$ by (1), spatial symmetry and $d\ge t^{-4}$. For a first component derivative use the singleton radial comparison of [QP93 §2](quaternion93.md) as in HS89 §1. More explicitly, take two conditionally independent draws of $J$ given $U$. Hold the inverse heat rotations and both values of $Z$ fixed and vary the common displayed link. The joint density with the display is the product of two clean joint pin densities times the heat factors divided by the one-row displayed density. Its conditional one-link log derivative is bounded and the density is bounded above and below in that link, by bounded pin scores and convolution. Rotate both transports to that link frame and remove the spatial term. The difference of tangent means has second norm $O_\beta(\sqrt t)$ by the force estimate and heat displacement. The radial comparison allows arbitrary other pins in each mixing measure, so this controls the full transport difference as well. Restoring the frames costs $O_\beta(\sqrt t)$. For products differentiate the difference of the two predicted entries with respect to a common displayed link. The derivative square is bounded by $C_\beta\sqrt t$ by one integration by parts against the bounded second derivatives and bounded conditional score. Replace the rotated directions at cost $O_\beta(\sqrt t)$ in second norm. Conditional differentiation inserts the centered half force and a direct derivative, yielding the product assertion, as in HS89 §1. Direct second derivatives of the force require only the same transport comparison. In particular, with $L_U=E[L\mid U]$,
$$
            \|L-L_U\|^2\le C_\beta\mathcal E .
$$
   Use $Dv(U)-E[Da\mid U]$ as trial predictor, (5), the bounded incidence of $Da$, displacement in $Dv$ and $\|\Gamma_*\|^2\le e$.
2. In HS89 §2 first condition on the two deterministic exteriors. Then the same block proof gives
$$
              I_P(A;C\mid U)/N\ge 2t^2\sigma-C_\beta t^2\mathcal E . \tag{6}
$$
   Indeed the chain rule bounds the information below by the sum of the paired block informations given these exteriors and earlier paired blocks. At fixed clean input and this list the current blocks are independent on the two sides. The posterior of the clean row has inverse heat weights times a tilt with bounded single-link log derivatives, by conditioning the full law. The first moment of each imaginary displacement is $O_\beta(t)$ and the pair second moments are $2t\delta_{ij}+O_\beta(t^{3/2})$ by the one- or two-link Taylor expansion. Test with twice $t$ times the block of $K_*$ evaluated at the display. The first derivatives of the two centered conditional means with respect to the clean input there are $V,V_C$. Hence the paired mean of the block product is $2t\operatorname{tr}(VV_C)$ on the block up to $O_\beta(B^8t^{3/2})$. Under the product of the conditional marginals the mean is $O_\beta(B^8 t^2)$ and the second moment is the same trace up to $O_\beta(B^9\sqrt t)$, by independence and expansion of the block second moments. Each block variable is bounded by $C_\beta B$, so the log normalizer remainder is $O_\beta(B^3t^3)$. Sum, return the coefficient to the clean inputs and use (5). This argument does not condition the **observer** on $Z$.
3. Write $\Delta H=(E_P-E_{R_*})H$ for any scalar test. With
$$
 H=\operatorname{div}u+F\cdot u,\quad
 p_a=E[a(U,A)\mid J,U],\qquad z_a=\|p_a-E[p_a\mid U]\|^2,
$$
   we have
$$
 \begin{split}
 z_a&=z(t)+2t(\sigma-\|Dm\|^2)+O_\beta(t^{3/2}),\\
 \Delta S/N&=2z_a,\qquad
 \Delta H/N=z_a-2t\sigma+O_\beta(t\mathcal E).                     \tag{7}
 \end{split}
$$
   In fact for $w=a,g$, the mixed difference for $w\cdot c$ divided by $N$ is the centered pairing of $p_w,p_a$ given $U$ by conditional independence at $J$. The plane test $v(U)$ drops out. Apply [QR88 (5)](rate88.md) with the projection onto $U$ alone. The expansion is $z(t)+2t\{(B_w,B_a)-(Dm,B_w+B_a)\}+O_\beta(B^4t^{3/2})$ with $B_w=E[Dw\mid J]$. In that proof the conditional noise mean is obtained by first fixing **all** links off the heated row. The subsequent replacement of the displayed prediction of $m$ by $m$ costs $\sqrt{z(t)}\le C_\beta\sqrt t$ by (1), so no displayed or exact $Z$ is needed. For $a$ use the local incidence bound. Substitute $B_g=Dm-\Gamma$, $B_a=Dm-\Sigma$.

## 3. The reverse cost

For clarity write $\langle B_1,B_2\rangle=E_{P_0}B_1B_2/N$ on scalar extensive tests. Flow the displayed row with velocity $w=F-4u$ and put $Z_0=S-4H$. Use the entropy test of HS89 §3 against $Q$, namely the log density and Jacobian change at time $t$, plus $-2t K_*$ at the moved point with the conditional log normalizer there subtracted. The exponential integrates to one by substitution because the block laws under $Q$ are the indicated conditional product laws. Expanding as in HS89 (5) gives
$$
 \frac{D(R_*\Vert Q)}N\ge
 \frac tN E_{R_*}(Z_0-2K_*)+
 \frac{t^2}N E_{R_*}
 \left(\tfrac12 w\cdot DZ_0-2w\cdot D K_*
                                    -2\operatorname{tr}(V V_C)\right)
                     -C_\beta B^{10}t^3 .                        \tag{8}
$$
The second-order flow term differentiates the same $Z_0$ since the reference score at the movable row is $F$. The block variances in the normalizer sum to the trace in (8). The third cumulants per block cost $C_\beta B^3$, and the Taylor errors for the moved quantities have at most the bounded-incidence sums of HS89 (5).

Here are the corresponding replacements, in each case keeping $P_0$ for the final clean expectation.

* $E_{R_*}K_*/N=O_\beta(B^8t^2)$ by the two independent sides at the display and the centered block means from §2. Also $E_{R_*}\operatorname{tr}(V V_C)/N=\|L_U\|^2+O_\beta(B^5\sqrt t)=\sigma+O_\beta(\mathcal E)$. Each single-side marginal includes the actual strip terminal.
* The expectation of $w\cdot D Z_0$ divided by $N$ is $-\langle Z_0,Z_0\rangle+O_\beta(\mathcal E)$. For a mixed product, first attach the two separate underlying clean inputs in $R_*$ and replace the displayed arguments there, by displacement. Its difference from the clean expectation is then a conditional covariance of the two single-side conditional means given $J$ with respect to $J$ given $U$. The second-side factor uses at most a force, its derivatives through order two, a product of forces or a first derivative times a force. Its prediction error from §2 suffices against a bounded first-side factor, with $O(B^3)$ terms per output. Purely single-side terms need only displacement. Finally integrate by parts **under $P_0$**.
* The expectation of $w\cdot D K_*$ divided by $N$ is $-2\sigma+O_\beta(\mathcal E)$. Return the arguments as before. Given $U$ the predicted residuals $a-b,c-b_C$ vanish, the predicted derivatives of residuals are $-L_U$, and the prediction of $(a-b)a^\top$ is $L_U$. That of $(a-b)u^\top$ is $E[\Gamma-\Gamma_*\mid U]$ by nesting. Thus the leading quantity is $-2\|L_U\|^2+4(L_U,E[\Gamma-\Gamma_*\mid U])$. The last pairing is $O_\beta(\mathcal E)$ by (5), $\|\Gamma-\Gamma_*\|^2\le e$ and the squared prediction bound on $L$.
* $E_P Z_0/N=t\langle S,Z_0\rangle+O_\beta(B^6t^2)$ by the heat expansion through two Laplacians with the individual derivative bounds through order five. Also $\langle H,H\rangle\le C_\beta e$ by the full clean divergence estimate in DS93 §3. In (7) we have $\Delta Z_0/N=-2z_a+8t\sigma+O_\beta(t\mathcal E)$.

Combining, using $\langle S,Z_0\rangle-\langle Z_0,Z_0\rangle/2=\langle S,S\rangle/2-8\langle H,H\rangle$, gives
$$
       D(R_*\Vert Q)/N\ge
        t^2\{\langle S,S\rangle/2-6\sigma-C_\beta\mathcal E\}+2t z_a .
$$
By (4) and (6) this yields $z_a\le 2t\sigma+C_\beta(t\mathcal E+k/(dt))$. Equation (7) proves (2).

## 4. Remote readings against this single display

Let $D_*$ consist of other **exact** rows at distance at least $b$ from $X$, $2\le b\le d$. Then
$$
 N^{-1} E|E[F\mid U,D_*]-E[F\mid U]|^2
      \le C_\beta\left(b^{-1/2}+t(e+B^{30}t^{1/4})+k/(dt)\right)
                      \qquad (d\ge t^{-4}).                       \tag{9}
$$
Indeed add $Z$ to the list by projection. Put $m'=E[F/2\mid J,D_*]$ and $z'=\|m'-E[m'\mid U,Z,D_*]\|^2$. The left side after adding $Z$ equals $4(\|m'-m\|^2+z(t)-z')$ by nested prediction. The initial change is bounded by $C_\beta/\sqrt b$ by the closest labels and BX88 (3) as in IT89 §1. If $z'\le z(t)$ use the derivative square lower test of IT89 §1 against $Dv$ at the display. In detail the conditional score is $2E[m'\mid U,Z,D_*]$. Integration by parts on the display in the cross term and return to the clean inputs cost $C_\beta B^5\sqrt t$ uniformly through the interval by $z'\le C_\beta t$ and monotonicity. The derivative at zero averaged at $J$ is $Dm-2\operatorname{Cov}(m'\mid J)$, by the conditional label score $2(m'-m)$. This last covariance is between zero and $\Sigma/2$, by conditioning the sum of the two forces at $J$. Its pairing with $Dv$ costs at most $C_\beta(\sqrt e\,\|\operatorname{Cov}(m'\mid J)\|+B/\sqrt b)$ by (5) and splitting at $L$. In particular one can use the simpler bound $C_\beta B/\sqrt b$ directly by trace and the operator bound on $Dv$. Thus
$$
 z'/(2t)\ge \|Dm\|^2-C_\beta(e+B^5\sqrt t+B/\sqrt b).
$$
Use (2), and for (9) take $t B\le1$ or absorb the product in $t B^{30} t^{1/4}$ if $tB>1$. For $z'>z(t)$ the initial term already suffices. The crude upper at every duration through one is $C_\beta(b^{-1/2}+t)$ by (1).

The sharper estimates require a comparison with $v$ reading only $X$. Feeding the opposite pin into that comparison would invalidate the rejoined-law calculation in (7).
