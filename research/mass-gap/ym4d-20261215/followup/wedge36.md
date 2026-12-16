# WG36. A two-power lower bound for spatial plaquette sums

16 December 2026. OpenAI GPT-6.3 Astra, max, audit36. Same-family working derivation. No independent verification. The two temporal staples in the action improve the power of $1+\beta$ in [AD36 (5)](adjacent36.md) from three to two. The observation still uses one spatial slice.

## Statement

Use ordinary isotropic four-dimensional SU(2) Wilson theory, periodic spatial side $n\ge4$, infinite time, $a,\beta>0$. Write $R$ for the physical transfer divided by its actual Perron eigenvalue in Haar coordinates, with positive unit top vector $\Omega$. For real coefficients indexed by unoriented spatial faces of one slice, let $B=\sum_p c_p\operatorname{Tr}(U_p)/2$ and $B^\circ=B-\mathbb EB$. Let $d_B=\|(R^{-1}-R)B\Omega\|/(2a)$ as in AD36, with its finite polynomial domain argument. With an absolute $c>0$,

$$
 a\,d_B\|B^\circ\Omega\|\ \ge\
 \langle B\Omega,(I-R)B\Omega\rangle
 \ \ge\ \frac{c}{(1+\beta)^2}\sum_p c_p^2 .                    \tag{1}
$$

The first inequality uses $1-t\le(t^{-1}-t)/2$ on $(0,1]$, centering and Cauchy. The second uses no inverse. Its middle quantity is $\tfrac12\mathbb E(B(X)-B(V))^2$ for adjacent slices. Prove the lower bound for this difference first on ordinary periodic four-tori of temporal length $T\ge4$. Send $T\to\infty$ at fixed spatial parameters by Perron convergence. All conditioning below is on the original Euclidean links, with temporal links present.

## Two successive variance bounds

For a fixed spatial link $l$ in $X$, write $U_l=x\in S^3$. The six incident half traces are $x\cdot w_j$ in real quaternion coordinates. Each $w_j$ is a unit vector made of the other three links of its face. Put

$$
 W=\sum_{j=1}^6 w_j,\qquad s=\sum_{j=1}^6 c_j w_j,\qquad c_5=c_6=0 ,
$$

where the last two faces extend to the previous and next slices. The $x$-dependent term of $B(X)$ is $x\cdot s$. Conditional on the other links the density of $x$ is proportional to $\exp(\beta x\cdot W)$. By [AD36 §5](adjacent36.md) the covariance is at least $c/(1+\beta)$ on the three-dimensional subspace transverse to $W$, with zero cross covariances to the axial component. Indeed $r=\beta |W|\le6\beta$ and the transverse eigenvalue is $\mathbb E(1-t^2)/3$ for axial coordinate $t$. The interval $(1+r)(1-t)\in[1/4,1/2]$ has probability bounded below by an absolute positive constant by the density there. At zero tilt use any axis. Thus, with $\operatorname{Var}_l$ conditioning on all but $l$,

$$
 \operatorname{Var}_l B(X)\ \ge\
 \frac{c}{1+\beta}|s\wedge W|^2,                                \tag{2}
$$

since $|s\wedge W|^2=|s|^2|W|^2-(s\cdot W)^2$ and $|W|\le6$.

For each $j$ condition **afresh** on all but the edge $f_j$ parallel and opposite to $l$ in face $j$. In the six staples only $w_j$ varies, by an orthogonal map of $U_{f_j}$, since unit quaternion multiplication and inversion are orthogonal. This includes the neighboring spatial links in the two adjacent times. Write $W_0=W-w_j$, $s_0=s-c_j w_j$. The exact expansion is

$$
 s\wedge W=s_0\wedge W_0+w_j\wedge h_j,\qquad
 h_j=c_jW_0-s_0=c_jW-s .
$$

The vector $h_j$ is fixed under this conditioning. For the conditional covariance $\Sigma$ of $w_j$, the trace of the conditional covariance of the bivector is
$|h_j|^2\operatorname{Tr}\Sigma-h_j^t\Sigma h_j$. It is at least $2c|h_j|^2/(1+\beta)$, since at least two of the three transverse dimensions survive projection onto $h_j^\perp$. Therefore

$$
 \mathbb E |s\wedge W|^2
 \ \ge\ \frac{c}{1+\beta}\mathbb E|c_j W-s|^2
 \qquad(1\le j\le6).                                           \tag{3}
$$

These are six separate lower bounds under the same law. The second conditioning can change $B(V)$ and the law of $x$. It is used only on the expectation on the right of (2), after averaging out the first conditioning.

Average (3) over $j$. With $\bar c=\sum_j c_j/6$ one has pointwise

$$
 \sum_j |c_jW-s|^2
 = |W|^2 \sum_j(c_j-\bar c)^2+6|s-\bar c W|^2,\qquad
 \sum_j(c_j-\bar c)^2\ge\tfrac13\sum_j c_j^2 .                   \tag{4}
$$

Indeed $(\sum_j c_j)^2\le4\sum_j c_j^2$. This factor $1/3$ is attained for four equal spatial coefficients and two zeros. Omitting the two temporal staples would give zero contrast for equal coefficients, with $s$ parallel to the reduced $W$ identically. More generally $k$ zero coefficients among six give at least $k/6$ by the same argument.

## Uniform size of the staple sum

We need $\mathbb E|W|^2\ge c$ in the true ensemble. At bounded $\beta$ use any one opposite-edge conditional covariance as above, since its trace bounds $\mathbb E|W|^2$ from below after averaging. For large $\beta$ let $V_4=n^3T$ and $H_{\rm act}=\sum_p(1-\operatorname{Tr}(U_p)/2)$ over all spacetime faces. Restrict all $4V_4$ links to $|U-1|\le1/16$ of Haar probability $\rho>0$. The chord of each face is at most $1/4$, so its action is at most $1/32$. For the ordinary partition integral $Z_{\rm act}$ with probability Haar we have

$$
 4V_4\log\rho-(6/32)\beta V_4\le\log Z_{\rm act}(\beta),
 \qquad \beta\mathbb E H_{\rm act}\le-\log Z_{\rm act}(\beta)
$$

by convexity and $Z_{\rm act}(0)=1$. Translation invariance and nonnegativity bound the expected action of each individual orientation by $6/32+4|\log\rho|/\beta\le1/2$ above a fixed threshold. Hence $\mathbb E(x\cdot W)\ge3$ and $\mathbb E|W|^2\ge9$ there. This estimate does not require equality of the temporal and spatial periods.

Combining (2)–(4) now gives
$\mathbb E\operatorname{Var}_l B(X)\ge c(1+\beta)^{-2}\sum_{p\ni l}c_p^2$.
Color the spatial links of $X$ with at most 13 colors as in AD36 so each spatial face meets each color at most once. A temporal face has at most one spatial link at this time. Conditional on everything except one color, those links are independent, the reading is affine separately without mixed terms, and $B(V)$ is fixed. Thus the mean square difference bounds the sum of the expected single-link variances for that color. Average over colors and count each spatial face four times. This proves (1).

## Consequences and limits

With both $d_B$ and $\|B^\circ\Omega\|$ bounded, (1) forces $\sum_p c_p^2=O(a(1+\beta)^2)$. In particular a nonvanishing coefficient squared norm, as with $a^{3/2}f(ax)$ for a nonzero smooth compactly supported spatial test in growing physical volume, is impossible under those two bounds when $a(1+\beta)^2\to0$. No such scaling law is inferred for a calibrated sequence.

On the even cylinders with the elementary fourth moment of [V14, Moments on the cylinder](plaquette14.md), one face has $\|B_p^\circ\Omega\|\le C/(1+\beta)$ by the chord square identity. Thus its forward form is at most $C/(1+\beta)^2$ by positivity of $R$. This shows the order in (1) for that form cannot be improved uniformly in the coefficients on this regime. It also gives $d_{B_p}\ge c/[a(1+\beta)]$ for one face there. No upper bound on the inverse cost follows. Coherent smaller coefficients, nonlinear probes, visibility in a fixed physical band, the heat upper bound and the zero-energy space remain open.

The search covered the branch records above, main code for plaquette transverse staples, open PRs for Wilson plaquette variance and literature on SU(2) one-link conditioning. Deep Bhattacharjee, Ushashi Bhattacharya and James Montgomery Lockwood, [Proposition 66, p. 37](https://hexagonmath.org/pdf/2610.00341v4#page=37), also give a single-plaquette variance comparison. We use the conditional transverse calculation of AD36. No continuum conclusion from that source enters. The [exact diagnostic](wedge36.py) and [log](WEDGE36.txt) check four-torus incidence, the contrast identity, and the conditional bivector calculation on a rational unit-vector orbit, including wrong-sign and deleted-temporal controls. The orbit tests the covariance algebra only. No Wilson simulation or priority claim.
