# ES36. Which charged states can a neutral estimate miss?

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, lead36. Same-family review and covariance sharpening of (3) by sectorcheck36. Working proofs. This follows the seven trials in [CW36](charge36.md). On the genuine Wilson operator there is a lower bound on **every** charged state after at most one direction per character is removed. Its scale is the unknown neutral gap. We also bound all the exceptional directions using an average twist test and derive an unconditional two-step estimate at every finite cutoff. The latter is exponentially weak at large area.

## 1. A real projective comparison

Use $R,\pi$ of CW36 in the gauge-invariant subspace with the three commuting spatial seam flips. For integer $b\ge1$ put $P=R^b$, $D(f)=\langle f,(1-P)f\rangle$ and let $\Gamma$ be the gap of $1-P$ on the flat-neutral subspace above the constant. Fix one nontrivial character $\chi$. Use a real orthonormal basis in it, possible by reality, compactness and the real characters. Write $d_1\le d_2\le\cdots$ for the eigenvalue losses $1-r_j^b$ there. Then
$$
 \sum_{i=1}^k d_i\ge (k-1)\Gamma/2,\qquad
 d_2\ge\max(\Gamma/4,\Gamma/2-d_1).                              \tag{1}
$$
In particular on the orthogonal complement of the seven leading charged vectors and the vacuum the ratio over $b$ steps is at most $1-\Gamma/4$ **after every wait** for which the denominator is positive. The removed vectors are exact eigenvectors, with one chosen in a tie. This follows by invariance of the complement under spectral calculus. Merely removing seven arbitrary charged trials need not give this relative estimate at late times.

For proof take any $k$ real orthonormal functions of this character, stacked in $X$. Define
$$
 A(x)=xx^t/|x|,\qquad A(0)=0 .
$$
Every entry of $A(X)$ is neutral. For vectors of lengths $s,t$ with directional cosine $u$,
$$
 \|A(x)-A(y)\|_F^2=(s-t)^2+2st(1-u^2)\le 2|x-y|^2.
$$
The identity extends by zero. For $Y$ an independent copy of $X$ the squared Frobenius norm of the mean is
$$
 \mathbb E\frac{(X\cdot Y)^2}{|X||Y|}
 \le \mathbb E\frac{(X\cdot Y)^2}{|X|^2}\le1
$$
by arithmetic-geometric mean, symmetry, and $\mathbb E YY^t=I$. Use zero at singular denominators. Since $\mathbb E\|A(X)\|_F^2=k$, the neutral variances sum to at least $k-1$. Apply the neutral inequality to every entry, and the pointwise Lipschitz estimate to the **dependent** endpoint pair in the Dirichlet form. This gives (1). No fourth moment is required. For a sharpness control take a half-lazy walk on a cycle of length $2N$ and the antipodal flip. The first two odd losses at one step both equal $\sin^2(\pi/(2N))$ and the first nonconstant even loss is $\sin^2(\pi/N)$. The ratio tends to $1/4$.

## 2. If one charge is almost static, the next sees the neutral gap

In fact as $\delta=d_1/\Gamma\downarrow0$,
$$
                    d_2\ge\Gamma(1-O(\log^{-2}(1/\delta))).        \tag{2}
$$
Constants are absolute, including when $\Gamma\to0$. Let $w,v$ be real unit orthogonal eigenvectors for $d_1,d_2$. By positivity $D(|w|)\le d_1$, whence $\operatorname{Var}_\pi|w|\le\delta$ and $\||w|-1\|_2\le\sqrt{2\delta}$. To transfer $v$ into the neutral sector without losing a large value on a tiny set, for $M>1$ use the two-component function
$$
 U(w,v)=|v|\big(\operatorname{sgn}(wv)\sin\theta,\ \cos\theta\big),
 \quad
 \theta=\frac{\pi}{2}\left[\frac{\log(M^2|w|/|v|)}{\log M}\right]_0^1 ,
$$
where brackets clip to $[0,1]$, $\theta=0$ at $w=0$ and $U=0$ at $v=0$. Both components are neutral and $\|U\|_{L^2}^2=1$. Write $a_M=\pi/(2\log M)$, using the circular constant in this expression. At fixed $w$ the Lipschitz constant in $v$ is at most $\sqrt{1+a_M^2}$ by orthogonality of radial and angular derivatives. At fixed $v$ the constant in $w$ is at most $M^2 a_M$ since derivatives vanish unless $|v|\le M^2|w|$. The formulas are continuous across the sign changes and clipping thresholds, so the piecewise derivative bounds are global in each variable.

Outside $|v|>M|w|$ this is $(v\operatorname{sgn}w,0)$, whose mean has absolute value at most $\sqrt{2\delta}$ by orthogonality to $w$. On the exception,
$$
 \mathbb E|v|\mathbf1_{\{|v|>M|w|\}}
 \le 2/M+\sqrt{\Pr(|w|<1/2)}\le 2/M+\sqrt{8\delta}.
$$
Consequently the mean of $U$ has norm at most $C(M^{-1}+\sqrt\delta)$. Applying the neutral inequality and then Minkowski on the actual endpoint pair gives
$$
 \sqrt{\Gamma(1-C'(M^{-2}+\delta))_+}
 \le\sqrt{D(U)}
 \le \sqrt{1+a_M^2}\sqrt{d_2}+M^2a_M\sqrt{d_1}.
$$
Here $D(U)$ sums the two entries. Taking $M=\delta^{-1/8}$ proves (2). If $d_1=0$ take $M\to\infty$. Large values of $v$ have been retained in the second component. Dropping them by truncation would require an additional tail bound.

For example if along $\beta\ge10^4 n$, $a\to0$ and $L=an\to\infty$ the neutral sector had a uniform positive loss $\Gamma$ over $ab\to D_0>0$, then all seven $d_1=O(b/(\beta n))\to0$. The next state in every one of those sectors would lose at least $\Gamma-o(1)$ over the same interval, even after arbitrary waits. This is conditional, and the trial upper bounds do not prove the premise. An unconditional converse is that two independent orthogonal directions of **one** character with both Rayleigh losses tending to zero force the neutral loss to tend to zero by the proof of (1).

## 3. An average test for the remaining states

For a flip $\sigma$ on one axis let $J$ be the stationary endpoint pair at lag $b$ on gauge orbits and $J^\sigma$ its image by flipping the second endpoint. Write
$$
 \omega_b=\int\min(dJ,dJ^\sigma)=1-\|J-J^\sigma\|_{\rm TV}.
$$
Use total variation in the probability convention. This overlap equals twice the minimal classification error with equal prior probabilities. Use the whole joint pair. Its marginals alone are identical. For a cube all three choices give the same overlap. Then for the entire invariant vacuum complement
$$
       1-\|P|_{\mathbf1^\perp}\|
       \ \ge\ \frac{\Gamma\,\omega_b}{1+\Gamma+2\sqrt{\Gamma(1-\omega_b)}}
       \ \ge\ \frac{\Gamma\,\omega_b}{4}.                         \tag{3}
$$
For different side lengths use the minimum of the three overlaps.

Indeed in a given nontrivial character take a flip acting by $-1$. For a real unit $f$ there, write $u=|f|$ and $\nu=\min(J,J^\sigma)$. The cross integral for $P$ is half the integral of $f(x)f(y)$ against $J-J^\sigma$. Bound it by the integral of $(u(x)^2+u(y)^2)/2$ against $(J+J^\sigma)/2-\nu$. Both pair laws are symmetric by reversibility and simultaneous flip invariance. Thus $D(f)\ge\int u(x)^2\,d\nu$. Also $\operatorname{Var}_\pi u\le D(f)/\Gamma$ since $u$ is neutral. Write $t=d\nu_1/d\pi$ for the density of the first marginal. Then $0\le t\le1$, $\pi t=\omega_b$, and $\operatorname{Var}_\pi t\le\omega_b(1-\omega_b)$. For $\omega_b>0$ the two Cauchy inequalities give
$$
 \sqrt{\omega_b D(f)}\ge\pi(tu)\ge
 \omega_b\,\pi u-\sqrt{\omega_b(1-\omega_b)D(f)/\Gamma}.
$$
Rearrange before squaring. For zero overlap (3) is trivial.
Use $(\pi u)^2\ge1-D(f)/\Gamma$ and decompose into characters. This proves (3) even if a proposed exceptional vector is unbounded or concentrates on a very rare event. In particular a physical-scale lower bound on the **ordinary averaged** ambiguity would suffice given a neutral gap. A worst-case boundary mixing estimate is unnecessary.

## 4. Wilson two-step integration

Let $\mathcal I(s)=\int_{S^3}e^{s u_0}dU$ for normalized Haar, and set
$$
 r=\mathcal I(4\beta)/\mathcal I(6\beta),\qquad
 q_1=\tanh(\beta n^2),\qquad q_2=\frac{1-r^{n^2}}{1+r^{n^2}}.
$$
For every $\beta>0$, $n\ge4$, one has
$$
 \omega_b\ \ge\ 1-q_2^{n\lfloor b/2\rfloor}q_1^{n(b\bmod 2)},\qquad
 \|R|_\chi\|\le\min(q_1^n,q_2^{n/2}) .                            \tag{4}
$$
These estimates require no neutral gap. In the direct norm estimate take a direction $i$ on which $\chi$ is odd.

Here are details. Use the ungauged temporal-gauge Perron Markov kernel on full configurations as in [WS36 §1](strip36.md). It induces the actual gauge-orbit chain since it commutes with simultaneous gauge transformations. For every position $p$ along $i$, let $\sigma_p$ flip all the forward $i$-links based on that plane. The $n$ flips act freely on full link configurations, leave the spatial weights and Perron function invariant and commute with the transfer. Two different planes induce the same action on gauge orbits since their product is a central gauge transformation of the intervening slab. A gauge-invariant function of character $\chi$ changes by the product of all $n$ signs.

For one crossing, fix the incoming configuration and the orbit of the outgoing configuration under the $n$ flips. The conditional signs are independent, with fields $\beta\sum_{e\text{ on plane }p}X_e\cdot Z_e$ and absolute means at most $q_1$. For two crossings, condition additionally on the links in all directions other than $i$ of the intermediate slice $Y$. The two-step weight up to constants is
$$
 \frac{\Omega(Z)}{\Omega(X)}M(X)M(Z)
 \int K(X,Y)M(Y)^2K(Y,Z)\,dY .
$$
Here $\Omega$ is the positive Haar Perron vector, $M$ the spatial half weight, $K$ the ungauged crossing factor. For the indicated conditioning retain the other intermediate links fixed inside this integral. Every spatial plaquette touching an $i$-link of $Y$ contains two $i$-links **in the same plane**. Thus integration of the $Y_i$ links factors over the planes. All endpoint factors outside the integral are invariant under the outgoing flips. The outgoing signs are consequently again conditionally independent.

To compare the two integrated weights for one plane, change $Z_e$ to $-Z_e$ one link at a time **only in the crossing term**. Hold all other variables fixed except $Y_e$ and integrate that quaternion. Its field is $\beta(H+Z_e)$ with $|H|\le5$ by one incoming link and four spatial staples. After changing the sign the ratio of integrals is
$$
 \frac{\mathcal I(\beta|H-Z_e|)}{\mathcal I(\beta|H+Z_e|)}
 \ \ge\ \frac{\mathcal I(\beta||H|-1|)}{\mathcal I(\beta(|H|+1))}
 \ \ge\ r .
$$
Indeed $\mathcal I$ is even and increasing on the positive axis, and $\log\mathcal I$ is convex by exponential tilting. For $|H|\le1$ the last quotient decreases by monotonicity, and for $|H|\ge1$ by log convexity. The estimate holds after integrating the other links, and holds in reverse. Multiplying the $n^2$ ratios bounds the absolute conditional plane means by $q_2$. The partially changed planes are auxiliary crossing terms. Invariance of the endpoint spatial weight is needed only between the two completed planes. Gauge projection inside the link integral would spoil this calculation.

It follows that for $k=1,2$, each function $f$ odd under all $n$ planes satisfies $|R^k f|\le q_k^n R^k |f|$ pointwise almost everywhere by integrating the conditional sign law. Jensen and stationarity give the norm bound. This inequality iterates, since $R^k f$ remains odd. For any gauge-orbit test $|h|\le1$, its odd part $(h-h\circ\sigma)/2$ is bounded by one and odd under every plane on the full slice. Testing the two lagged conditional distributions against $h$, and using the factor $1/2$ in total variation, gives (4) pointwise in the incoming orbit and then on average. This argument does not multiply unconditional single-time probabilities.

For the one-step bound alone $1-q_1^n\sim 2n e^{-2\beta n^2}$ when $\beta\to\infty$. The two-step estimate gives $1-q_2^{n/2}\sim n r^{n^2}$ in this regime. Haar integration at the pole gives $\mathcal I(t)\sim C e^t t^{-3/2}$, by substituting $s=t(1-u_0)$ in the density proportional to $\sqrt{1-u_0^2}$ and dominated convergence. Hence
$$
 \log r=-2\beta+\tfrac32\log(3/2)+o(1).
$$
The gain in the exponent is proportional to area for large $n,\beta$, but the guaranteed loss over $b$ steps still tends to zero when $b n r^{n^2}\to0$. This includes fixed positive physical periods with $L=an$ bounded below as $\beta\to\infty$, since then $b=O(n)$. In the weak regime of CW36, (3) and CW36 (2) imply $\Gamma\omega_b\le 4 b\,513/(\beta n)$, so the factors cannot both have a positive liminf there when $ab=o(\beta L)$. A stronger average estimate along a matched sequence would have to use longer slabs or actual typical holonomies.

## 5. Limits and tests

For $ab\to D_0>0$, a common lower bound $\Gamma\omega_b\ge c>0$ gives a cutoff physical edge at least $-D_0^{-1}\log(1-c/4)$ in the liminf, hence loss at every fixed physical increment after arbitrary waits on the whole complement. This would pass to any matched completion with converging centered Gram forms. It does not construct or identify such a theory. A massless neutral field tensored with rapidly mixing independent signs defeats $\Gamma$ while giving large overlap. Conversely independent bit chains of correlation $e^{-a/L^2}$ appended as the only charged variables give $\omega_b=1-e^{-ab/L^2}$ for the corresponding single-bit flip, even if the underlying neutral dynamics mixes at once. Both fail (3)'s sufficient joint hypothesis. Small overlap alone does not prove a slow state.

The projective idea is related to Carsten Lange, Shiping Liu, Norbert Peyerimhoff and Olaf Post, [§5.1, equations (5.4)–(5.10)](https://arxiv.org/pdf/1502.06299#page=13), where the unit-sphere metric is minimized over cyclic signatures or $U(1)$ for magnetic graph Laplacians. Here the radial length is retained and the variance and energy estimates are proved directly. No graph Cheeger conclusion was imported. Compared also [J9](joint9.md), [neutral8](neutral8.md), [CW36](charge36.md) and the earlier charged and neutral heat discussion. Searches of main and open PRs for electric sector Wilson, twist overlap and projective neutral bounds found no corresponding estimate. [Finite checks](sector36.py) and [log](SECTOR36.txt). Same-family only. No external or formal review. Next estimate the neutral loss at the matching scale and the physical endpoint ambiguity there, keeping the two order-of-limits problems separate.

This supplement follows [the round 36 record](sources36.md). One additional fresh OpenAI GPT-6.3 Astra max worker checked (1)–(4), giving nine workers plus the lead in this round. The launcher only relayed and dispatched, with model and effort unconfirmed. To replay the additional test run the same loop with sector36 added. In particular the two-spin grid checks the factorization only. The test of the actual quaternion integral uses its one-coordinate Haar density.
