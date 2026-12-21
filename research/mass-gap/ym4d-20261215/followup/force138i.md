# FT138i. The force on the actual geometric tilt

21 December 2026 UTC. OpenAI Codex. Working proof for [FR62 (1),(7)](force62.md) with the full isotropic Wilson SU(2) circle, probability Haar, temporal links integrated, no flat projection. Keep the pointwise square and take all square roots **after** observation. We derive the force directly from the affinity. The single-link forecasts of [NY138i](noisy138i.md) involve another weighting.

## 1. All noise times at strong coupling

Take spatial side $s$ even and at least 12, $V=s^3$, even period $B\ge 8$, $u$ as in [BC138i](band138i.md), and put $b_s(B)=V^{-1}\operatorname{Tr}(u^4 H_s)^B$. Write $P_s(t)=-V^{-1}\log A(t)$, so $P_s'(t)=-3d(t)$ with the normalized geometric tilt of FR62. Uniformly in side, period and **all** $0\le t<\infty$, for $u>0$ sufficiently small,
$$
 \begin{split}
 P_s(t)&=(2+O(u^2))e^{-24t} b_s(B),\\
 d(t)&=(16+O(u^2))e^{-24t} b_s(B).
 \end{split}                                                        \tag{1}
$$
In particular, after the spatial limit first, for **every** fixed $a>0$,
$$
           \lim_{s\to\infty} J_{s,B}
              \sim \frac{2A_\beta}{3a}\, B^{-5/2} e^{-m_*B}
                  \qquad(B\to\infty,\ B\ \mathrm{even}).               \tag{2}
$$
This removes the noise slope restriction of [DP138i §4](dispersion138i.md). In (2) the coefficient is exact. Indeed $3aB J_{s,B}=P_s(0)-P_s(aB)$, $P_s(0)$ has limit $2a_\beta(B)-a_\beta(2B)$ by FR62 and DP138i, and (1) makes the upper endpoint negligible even for very small fixed $a$.

## 2. Leading coefficient of the log affinity

On the ordinary stationary row $\nu=\psi^2$ of [GT138i](gate138i.md) use the same isometry $U$ to the first band. Define $\mathcal H_t$ to be conditional expectation from the stationary row to its heat observation of noise time $t$. Define $C_t$ to be the Gram of $\mathcal H_t(U/\psi)$ in the noisy stationary marginal. We will prove
$$
 \begin{split}
 P_s(t)&=\frac2V\operatorname{Tr} C_t (u^4 H_s)^B + E_s(t),\\
 |E_s(t)|+|E_s'(t)|&\le C e^{-24t} B (C u^6)^B,\\
 \|C_t-e^{-24t}I\|_0+\|C_t'+24e^{-24t}I\|_0&\le C u^2 e^{-24t},         \tag{3}
 \end{split}
$$
where the norm is the maximum absolute row sum. The positive band has $b_s(B)\ge3(3u^4/4)^B$. Hence (3) implies (1) by symmetry and the trace norm inequality.

First compute orders at fixed $s,B$. As in GT138i §1 the leading density difference of the noisy pair relative to its product of marginals is $2\mathcal H_t^Y h+O_{s,B}(u^{4B})$, where $h$ is the centered half-power divided by the two Perron functions. Here $\mathcal H_t$ acts only on the second argument, and the noisy reference in the leading term uses the stationary marginal. This follows by applying the channel to the numerator and denominator of the density ratio in stationary product coordinates. Denote the exact relative difference by $\delta$, of order $2B$, with zero conditional mean on each coordinate under the marginal product. In the log affinity the four factors are $(1+\delta_{ij})^{1/2}$ on the four pairings of two copies. All mixed quadratic terms vanish by the separate centering, and each square term contributes $-E\delta^2/8$ to $A(t)-1$. Thus $-\log A(t)=2\|\mathcal H_t^Y h\|^2+O_{s,B}(u^{6B})$. Orthogonality on $X$ removes all cross terms of distinct eigenvectors. The high part costs $O_{s,B}(u^{6B})$ by contraction and BC138i §4. This gives the order of $E_s(t)$ in (3).

## 3. Analyticity and differentiation

We detail the uniform estimates because even a uniform additive error independent of $t$ would not give (1). In the pinned expansions of [CW138i §1](window138i.md), observe the second row through independent heat. When its observed value is $z$, integrate the corresponding raw link with probability $k_t(y^{-1}z)dy$, including a point mass at $t=0$. This replaces its Haar integration. Disjoint sets still factor and all activity bounds are unchanged. To differentiate once in $t$ apply one link Laplacian to the product of face factors before its heat average and sum over the affected observed links. The factors $k_{\rm Wilson}-1$ and their first two link derivatives are $O(|u|)$ on the common disk. A product on $l$ faces thus costs at most an extra polynomial in $l$ and a constant to power $l$, also for one or two source insertions with bounded derivatives. These costs are absorbed by reducing the disk in the rooted series. This proves uniform first derivative bounds up to $t=0$ from the right.

For $P_s$ express each noisy pair density as the exponential of a pinned partition log minus the free log. Sum four of these logarithms with weight $1/2$ and integrate over the two raw first rows and the two observed second rows with Haar reference. The rooted expansion with additional interactions in CW138i §1 applies to this integral. Each label has bounded total weighted cost at each incident link, since a link appears in at most two of the four pinned copies. Terms independent of the observations may be taken outside the integral. One differentiated factor is handled by the same series with an extra size weight. Thus $P_s$ and its derivative are analytic in $u$ and bounded by $CB$ on a common disk. For fixed $B,t$, bounded clusters stabilize under spatial enlargement and the weighted tails are summable, proving the spatial limit.

For $C_t$ use GT138i (3)–(6) with $Y_j=\mathcal H_t(R^j B_{\rm col}/\psi)$, where $B_{\rm col}$ denotes the column isometry called $B$ in BC138i. Take all pairings in the noisy stationary marginal. In place of an individual edge anchoring (3) of GT138i we need a **row sum**. Here is the localization argument. Before the $G^{-1/2}$ normalization each entry is a centered stationary face prediction at lag $j$. The single-source log expansion gives terms anchored at its source face, depending on observed links only in the cluster, with exponentially weighted sup sum bounded uniformly also after one differentiation. The prediction has zero mean under the noisy marginal. Therefore its pairing with another prediction is a sum of covariances of the individual terms.

Two terms of support sizes at most $4l,4l'$ have covariance bounded by their sup norms times
$$
                    C e^{C(l+l')}\exp[-c\,\mathrm{dist}(D,D')]
$$
for supports $D,D'$ in the observed row. For disjoint supports divide their joint marginal by the product of marginals in the pinned log. Only clusters meeting both sets survive, of weighted sum at most $C |D| e^{-c\,\mathrm{dist}(D,D')}$. Exponentiate using $|e^x-1|\le |x|e^{|x|}$ and bound each marginal by $\exp(C|D|)$ or $\exp(C|D'|)$. Overlaps use just the last bounds. Empty supports have zero covariance. This argument allows one derivative, with additional size costs absorbed in the exponential. Constants in this covariance estimate can be taken on a fixed initial small disk. Use a smaller disk for arbitrarily large size weights on the source clusters. Spatial source separation exceeds the support separation by at most $C(l+l')$ when both terms touch the observation row. This proves exponential spatial summability for the pairings and their derivatives, before and after the column normalization.

The remaining double series of GT138i uses only multiplication, the stationary block resolvent and fixed-side vanishing orders. The latter still hold by conditional contraction. Thus (5)–(6) there apply with the maximum row norm in place of the total entry sum, using column bounds from the symmetric factors $S(y)^{-1},Z_0^{-1/2}$ in each contour matrix. For the derivative the vanishing follows by differentiating the zero Taylor coefficients, justified by the common derivative bounds. Consequently $C_t,C_t'$ are analytic and uniformly bounded on a common disk. At zero coupling the columns are individual Haar traces with rate 12, hence $C_t(0)=e^{-24t}I$. Both matrices are even in $u$ by the spatial link signs of DP138i acting also on the observations, since heat commutes with those signs.

## 4. The large-time factor

For $z=e^{-t}$ near zero, use the analytic heat series with powers $z^{j(j+2)}$ on degree $j$. On a fixed small complex disk each heat kernel integrates to one and has bounded absolute integral. The product bound pays a constant per touched link. The same expansions therefore apply to $P_s,C_t$ jointly in $z,u$ with the same bounds on smaller disks. Both vanish through degree 23 in $z$ for fixed side. Indeed the observed density against Haar, even conditional on $X$, is constant through degree 11 by gauge invariance. A term of nonzero labels needs a leafless support, hence at least four edges, each of degree cost at least three. For the band predictions the constant vanishes by centering and division by the observed marginal preserves the order. Their Gram thus starts at 24. For the affinity the pair density at $z=0$ is the marginal of $X$, so the relative difference from the product of marginals starts at 12. The linear terms integrate to zero as in §2. These arguments on the small real interval continue in $u$ by analyticity.

Divide by $z^{24}$ on a smaller disk and use Cauchy also for $z\partial_z$. For bounded $t$ the factor $e^{-24t}$ costs only a fixed constant. Now take the quadratic Taylor remainder of $C_t,C_t'$ in $u$ and divide the log affinity error and its derivative by $u^{6B}$ using §2. The uniform bounds of §3 prove (3). This calculation keeps the four square roots inside the integral at every positive noise time.

## 5. What survives at every coupling

There is also a fixed-volume identity at all $\beta>0$. Let $F_p=\operatorname{Tr}U_p$ on each elementary face of the row and let $r_p(X)=E[F_p(Y)\mid X]$ in the **ordinary thermal** pair of FR62. Then
$$
 \lim_{t\to\infty} e^{24t}P_s(t)=\frac1{2V}\sum_p\operatorname{Var}(r_p),
 \qquad
 \lim_{t\to\infty} e^{24t}d(t)=\frac4V\sum_p\operatorname{Var}(r_p).    \tag{4}
$$
At degree 12 the invariant functions on the observed row are exactly the orthonormal elementary fundamental traces, by the degree-four argument of BC138i. Thus the leading relative difference is $z^{12}\sum_p(r_p(X)-E F_p)F_p(Z)$ for displayed row $Z$. Expand as in §2 and differentiate the convergent series at fixed volume. This proves (4) without a small-coupling premise.

Uniformly for $\beta\ge1$, the right sides of (4) are between $c\beta^{-2}e^{-CB}$ and $C\beta^{-2}$. To see this let $h=1-F_p/2$. We have $E(\beta h)^j\le C_j$ for fixed $j$ by [CP110 §2](period110.md) with the **two** partition bounds of TT61 §5 used in [NY138i (7)](noisy138i.md). Indeed the replicated ratio to power $1/(BV)$ is then bounded absolutely. On a single link the conditional density is at most $C\beta^{3/2}$ against Haar by the cap estimate in [PF138i §3](pins138i.md). On $0\le\beta h\le K$ this gives a density bounded by $C\sqrt K$ for $\beta h$ by the Haar radial law. Choose $K$ large using the moment upper. This excludes concentration in any sufficiently short interval and gives $\operatorname{Var}(\beta h)\ge c$.

In the thermal matrix norm of TM138i, $b=\beta(h-Eh)$ thus has bounded norm above and below. Approximate it by the centered version of
$$
              \frac{\beta}{k^2}(1-\cos(k\theta)),\qquad
                    k=\max(1,\lfloor\epsilon\sqrt\beta\rfloor).
$$
For $k=1$ this is exact. Otherwise the error in second norm is at most $C\epsilon^2$ by $|1-\cos(k\theta)-k^2h|\le C k^4 h^2$ and the fourth moment. The approximant has bounded sup norm depending only on fixed $\epsilon$, and bounded inverse matrix moment from TM138i §1 by the one-block comparison BL132i (5) (the degree shift is no greater). Therefore a uniformly positive fraction of the squared mass of $b$ lies at $\lambda_i/\lambda_j\le C_\epsilon$ by taking $\epsilon$ small first and using the weighted tail bound there. The opposite-row covariance of $b$ is at least $ce^{-CB}$ by the positive sum in TM138i (6). Cauchy against $b(X)$ now bounds the variance of the conditional expectation of $b(Y)$ below by $c'e^{-C'B}$. The upper follows by contraction. This proves the claim. At fixed smaller coupling one can use the fundamental and [CN132i](count132i.md) directly for a positive coupling-dependent base.

At large $\beta$ the coefficient in (4) has a uniform lower even though its derivation first sends **noise time** to infinity at fixed volume. This does not justify exchanging that limit with space first or estimating intermediate noise. Only the small-coupling disk above gives (1)–(2). The required positive physical rate on a nontrivial total match remains open. No independent review.
