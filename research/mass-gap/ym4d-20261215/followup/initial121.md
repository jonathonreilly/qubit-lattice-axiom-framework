# IR121. Charging a positive moment of all unpinned row forecasts

20 December 2026 UTC. Same-family working proof. Take [UP121](paired121.md)'s four-dimensional Wilson SU(2) circle with probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ per face and the top-normalized transfer with both halves. Use all time links and, for the neutral version, all center averages. Use the same version at every length.

## A squared change of reference

Write $J_i$ for the true law of $(Y,R_i)$, $\mu,\pi_i$ for its marginals, $r_i=dJ_i/d(\mu\otimes\pi_i)$ and
$$
 D_{q,i}=\frac{\log E_{J_i}r_i^{q-1}}{q-1}.
$$
For $1<q\le4/3$ we obtain
$$
 G_L\le I(Y;R_n)\le D_{q,n}\le D_{q,0}
 \le B:=2G_{2d}+G_{2L-4d}-2G_L
 \le 2G_{2d}-G_L.                                             \tag{1}
$$
The second inequality is Jensen. The third follows by conditional expectation under the product law, since the updates never consult $Y$. The last inequality uses the positive transfer spectrum and $L\ge4d$.

For the costly step it suffices to keep $H=(U,V)$, the rows immediately to either side of $Y$ at distance $d$. The other retained rows are conditionally independent of $Y$ given $H$. On the three rows let $p=K_d(u,y)K_d(y,v)K_{L-2d}(u,v)/Z_L$ and let $\pi$ be its $H$ marginal. Change **both** reference laws, to
$$
 w(y)=K_{2d}(y,y)/Z_{2d},\qquad v_*(u,v)=K_{L-2d}(u,v)^2/Z_{2L-4d}.
$$
These are probability densities. The latter is the antipodal pair on the longer circle. There is an exact cancellation
$$
 E_p\frac{p}{w v_*}=\frac{Z_{2L-4d}}{Z_L^2}
 \int\frac{K_{2d}(y,y)^2}{w(y)}\,dy=e^B.
$$
Returning to the true marginals costs two factors. Apply Hölder under $p$ with three equal exponents to the cube root of the product of $p/(wv_*)$, $w/\mu$, $v_*/\pi$. The last two have mean one. This proves (1) at $q=4/3$, and the smaller orders follow by concavity. Keeping $w$ instead of $\mu$ needs only two factors and gives order $3/2$ against $w\otimes\pi_0$. That is a different reference.

In fact the normalized measure used to evaluate the square, $e^{-B}p^2/(wv_*)$, is $w(y)$ followed by two independent draws from $K_d(y,\cdot)^2/K_{2d}(y,y)$. Each is the conditional antipode of the **shorter** circle. Under the independent reference, the unbiased estimator for $e^B$ is $(p/(wv_*))^2$. Its relative second moment is $\int p^4/(wv_*)^3\,e^{-2B}$, with no bound from (1) alone. Two samples sharing $y$ in the changed measure do not count as two independent repetitions. The equality is analytic and supplies no free likelihood evaluations.

## The unpinned loss

For $0<\alpha\le1/3$ put $q=1+\alpha$ and $\gamma=q/2$. Denote the conditional expectation from old rows to new rows given a fixed independent label by $P_i$. Then $r_{i+1}=P_i r_i$. Write
$$
 B_i=E(P_i r_i^\gamma)^2,\qquad
 D_{q,i+1}\le(1-\alpha) D_{q,i}+\log B_i.                       \tag{2}
$$
Indeed conditional Hölder bounds $P_i r_i$ by $(P_i r_i^\gamma)^{2\alpha/q}(P_i r_i^q)^{(1-\alpha)/q}$. Raise to $q$, average and apply Hölder with weights $\alpha,1-\alpha$. This proves (2) without additive constants. It uses the particular joint law, with no optimization over other initial messages or ordered bits. [CM121](moment121.md) gives two gapped products on which the bitwise or a pointwise criterion overcharges the surviving information while (2) suffices.

Take $d=m$, $s=m^{12}$, $S=s/m$, $L/m\sim C\log S$ with rounding as in UP121. Suppose $B\le S^b$ for fixed $b$, available at polynomial coupling by the elementary action bound or [RC113](robust113.md). A sufficient estimate is $\log B_i\le S^{\delta+o(1)}$ on a fixed fraction $\rho>0$ of $0\le i<n$, for fixed $0\le\delta<1$. Use data processing otherwise. If $b+(\rho C/2)\log(1-\alpha)<\delta$, iteration gives $G_L\le S^{\delta+o(1)}$. This estimate is open. The positive-time massless gas violates the conclusion by [GA30](activation30.md#limits-and-discrimination). A single hidden zero mode in a finite two-state factor can still pass. Keep a separate late estimate in the same sector as in [NZ119](neutral119.md).

## What the loss test can ignore

For $0<\alpha<1/3$ and two draws $R_i,R_i'$ conditionally independent given $R_{i+1}$ in the unpinned stationary update, take $y$ independently with law $\mu$. Put $Z=r_i(y,R_i)$ and $Z'=r_i(y,R_i')$. For $t\ge0$,
$$
 E[\min(Z,Z')^{1+\alpha}\,1_{\{\min(Z,Z')>e^t\}}]
   \le \exp\{B/3-(1/3-\alpha)t\}.                               \tag{3}
$$
This follows from (1) at order $4/3$ on either one of the two draws. For the geometric moment $E(ZZ')^{(1+\alpha)/2}$, the part where either exceeds $e^t$ is at most $2\exp\{B/3-(1/3-\alpha)t/2\}$ by Cauchy. In particular the extreme tail in either test can be discarded to any fixed inverse power of $S$ with $t=O_\alpha(B+\log S)$, changing its constant according to the desired power. This is a cutoff in **log likelihood**, not a polynomial sample count. Neither bound controls the likelihoods below this cutoff.

[Finite tests](initial121.py) check the exact normalization, the two-copy law, both changes of reference and a false replacement of $2d$ by $4d$. See [UP121](paired121.md) for the positive-mass and massless controls. No physical contraction, interacting matching or independent verification follows.
