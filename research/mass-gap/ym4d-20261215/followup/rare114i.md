# RR114i. Uniform likelihood and vanishing rare return in a short window

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [PC114i (1)](patch114i.md) 44fb6e626 and [LR114i (1)](likelihood114i.md) 86a5664b4. Independent verification open.

## 1. A whole exterior

Use precisely the Wilson laws and scales of PC114i, with $m\to\infty$, $m\le\beta^{1/22}$ and $r=\lceil m^{4/3}\log(2m)\rceil$. All constants implicit in fixed multiples of $m$ may depend on those multiples. Write $P$ for the joint law of all links in the closed cube of radius $m$ and **all** links on or beyond the concentric surface of radius $Dm$, and $Q$ for the product of those marginals. Take integer $D$. Then for every fixed $1<p<\infty$,
$$
 \sup_{D\ge D_p}\|dP/dQ\|_{L^p(Q)}\le C_p                              \tag{1}
$$
for large $m$, uniformly in the cutoff. Moreover for every sufficiently large fixed $D$,
$$
                 \limsup_{m\to\infty}\int (dP/dQ-1)^2\,dQ\le C D^{-8}. \tag{2}
$$
These are estimates on the actual links. In particular (1) has no growing prefactor or additive error in probability.

It suffices to prove each bound for the inner cube and just the outer surface links. Indeed a plaquette cannot contain both a strictly interior and a strictly exterior vertex. By the Wilson conditional rule the rest of the exterior is then a common probability kernel given the surface. Passing to any smaller record decreases likelihood moments by conditional Jensen. Thus in (1) we only need the result for a single sufficiently large **fixed** $D$ per $p$.

## 2. Two lists in one gauge

Prescribe separate trees of depth $O_D(m)$ on the cube and the surface. Incorporate both in a tree of an enclosing cube of radius $2Dm$ by the contraction procedure of PC114i §3. Use its common patch gauge. In each record the links off its tree have logs given by **linear** circulation around that chord and its tree path, applied to the additive potential of PC114i. Equivalently sum the additive curls over a filling in the enclosing cube. Exponentiate after dividing by $\lambda=\sqrt\beta$. This recovers the exact tree-fixed links under the Wilson law. Apply independent Haar rotations at all vertices of the two records. This returns the raw joint Wilson law by local gauge invariance, since for each realization the fixed record is related to the original by vertex rotations. No relative frame has to be estimated. Invariance under a finite vertex gauge follows by conditioning outside all its incident links.

Write $P_*,Q_*$ for the comparison joint and product laws on links obtained with the same prescription from the infinite Gaussian of PC114i. The comparison in (1) there passes through the Haar randomization by concavity. It holds for each marginal separately. Also the two joint laws and the two product laws respectively have total variation distances tending to zero at each fixed $D$.

For one Gaussian color, the covariance on each list and between the lists is the pairing of the cycle currents $j$ with kernel $G=(-\Delta)^{-1}$ acting separately on the four edge directions. Indeed each circulation is $d^* f$ for a filling $f$, so this follows by Fourier projection as in [IR111i §3](return111i.md). Each directional component sums to zero. Use positive edge bases, with signs in the coefficients. The within-list covariance is positive definite on independent cycles by the Fourier formula. Remove redundant coordinates if present.

Let $B$ be the cross covariance after whitening both lists, repeated for three colors. For large $D$ its Hilbert–Schmidt norm satisfies
$$
                            \|B\|_{\rm HS}\le C D^{-2}.            \tag{3}
$$
For a proof set $L=Dm$. Use a cutoff $\chi$ equal to one on the inner bases, supported in radius $2m$, and $\psi$ equal to one on the surface bases, supported between radii $L/2$ and $2L$, with slopes $C/m,C/L$. On each component the matrix
$$
                A(x,y)=\chi(x)[G(x-y)-G(-y)]\psi(y)
$$
gives the same bilinear form on the currents. The subtraction uses the inner zero sum. Its mixed first differences in $x,y$ are bounded by $C L^{-4}$. Indeed the bracket and its $y$ difference are bounded by $Cm L^{-3}$ and $Cm L^{-4}$ by telescoping along $x$, and its $x$ and mixed differences by $C L^{-3}, C L^{-4}$, respectively, using IR111i (5). Apply the product difference rule. The whitened matrix is a compression of $(-\Delta)^{1/2}A(-\Delta)^{1/2}$ via the isometries $j\mapsto G^{1/2}j$ from the current norms. The Fourier multipliers cancel on the finite currents, which belong to the domain of $G^{1/2}$ in dimension four. By Parseval the squared Hilbert–Schmidt norm before compression equals the sum of squared mixed differences, at most $C m^4 L^4 L^{-8}$. This proves (3) without multiplying a worst correlation by the size of a list.

## 3. Two probability ranges

For the unrotated Gaussian lists let $Z$ be the density of the joint law relative to the product. If $\rho_i$ are the singular values of $B$, singular value decomposition gives independent standard pairs of correlations $\rho_i$ under the joint law, with independent remaining coordinates. For fixed $q>1$ and $D$ large enough that $q\max\rho_i<1/2$,
$$
 E_{\rm prod} Z^q =
 \prod_i (1-\rho_i^2)^{(1-q)/2}
                  (1-(q-1)^2\rho_i^2)^{-1/2}\le C_q .              \tag{4}
$$
This follows by rotating a pair to variances $1\pm\rho_i$ and integrating against the two standard normals, then using (3). Conditional expectation on the two output records can only improve this bound.

Fix $0<\theta<1$. We first show $P(A)\le C Q(A)^\theta$ for **every** pair event at a sufficiently large fixed $D$. With $\alpha<1$ arbitrarily near one, PC114i gives
$$
 P(A)\le C P_*(A)^\alpha+e^{-c r^4},\qquad
 Q_*(A)\le C Q(A)^{\alpha^2}+C e^{-c' r^4}.
$$
For the latter apply the reverse comparison to each section of $A$ in the second record, integrate over the first comparison marginal and use concavity. Apply the reverse comparison in the first record to the resulting $[0,1]$-valued section probability by averaging thresholds. Hölder in (4) now gives
$$
                    P(A)\le C Q(A)^\theta+ C e^{-c'' r^4}
$$
by taking $\alpha^3(1-1/q)>\theta$. Choose $\theta'$ strictly between $\theta$ and one, taking $D$ also sufficiently large for LR114i (1) with $p'=1/(1-\theta')$. Thus $P(A)\le e^{C m^4} Q(A)^{\theta'}$. For $Q(A)\le e^{-c''r^4}$ this absorbs the full cost into $Q(A)^\theta$ eventually since $r^4/m^4\to\infty$. Above that threshold the preceding additive error is harmless. This step is the reason for keeping the annulus argument even after proving local total variation convergence.

Choose $\theta>1-1/p$. Applying the error-free bound to $\{dP/dQ>u\}$ gives a $Q$-tail at most $(C/u)^{1/(1-\theta)}$, proving (1).

For (2), in (4) at $q=2$ the squared norm of $Z-1$ equals $\prod_i(1-\rho_i^2)^{-1}-1$. Its projection onto products of linear coordinates from the two whitened lists has squared norm $\sum_i\rho_i^2$, by the definition of the cross covariance. The conditional expectation of each such product given the two records under the product sampling is zero. Indeed on either list any common color rotation is absorbed by the Haar vertex rotations, so each conditional first moment is zero. Thus the squared norm of the output likelihood minus one is at most the difference, $O((\sum_i\rho_i^2)^2)=O(D^{-8})$.

To transport this last assertion to the changing Wilson marginals, for the surface pair truncate the variational formula
$$
 \int (dP/dQ-1)^2\,dQ=\sup_f\big\{2(P-Q)f-Q(f^2)\big\}
$$
to $|f|\le H$. Completing the square bounds the loss by $O(1/H)$ for $H\ge2$ using (1) with $p=3$, and likewise by (4) for the comparison. At fixed $H,D$ the restricted suprema differ by $o(1)$ by total variation. Send $H$ to infinity after the cutoff. Restore the exterior as in §1. This proves (2) with $D$ fixed first, with no assertion of a uniform rate for the comparison errors as $D$ grows.

## 4. Positive gaps, rare sets and local dimension

In [LR114i §§2–3](likelihood114i.md) use (1) here with $p=4$ on a containing cube of radius $\lceil A+2\rceil m$ (apply the proof with this fixed enlargement at the same $m,r$). All exponential prefactors in LR114i (6),(7) can now be replaced by constants. Explicitly for any $A,b>0$, any gauge-invariant event of mass $a>0$ in a box of widths $\le Am$ and its reflection across $n\ge bm$ empty steps, the joint probability $u_n$ satisfies
$$
 \frac{u_n}{a}\le C_{A,b}\,a^\sigma,\qquad
 \big\|R^{n/2}[F1_{\{|F|>H\}}]\big\|^2\le C_{A,b} H^{-2\sigma}         \tag{5}
$$
for some $\sigma>0$, every raw unit local reading $F$ and $H\ge1$. Here and below readings are gauge invariant. Indeed interpolate the $a^{3/2}$ bound at $Tm$ by positive time transfer, then sum dyadic tail norms as in LR114i. This includes arbitrary sequences of unbounded tests. For the artificial chain of [CR60 §2](critic60.md) with the records at this scale and $n=m$, every $c_j=0$ by positive contraction. The small-set norm $s$ there is zero as well, either by CR60 or by taking $H=a^{-1/4}$ in (5) for a unit vector supported on this event and bounding the remaining squared raw norm by $H^2a$. This conclusion does not use convergence to a crossing.

There is also a bound on the number of orthogonal signals. Write $K_n=J^*R^n J$ on the raw local record space with $J$ its contraction to reflected space. For $T$ fixed as above, $K_{Tm}$ has Hilbert–Schmidt norm $\le C_A$ by (1) and marginalization. For $bm\le n\le Tm$ and any raw unit $f$,
$$
       \langle f,K_n f\rangle \le \langle f,K_{Tm} f\rangle^{n/(Tm)} .
$$
On the complement of the first $j-1$ eigenvectors of $K_{Tm}$ this is bounded by its $j$-th eigenvalue to that power. By the spectral theorem $K_n$ is compact and $\operatorname{tr}K_n^{\,2T/b}\le C_A^2$, also for later $n$ by monotonicity. Here choose $T>b$. This controls each fixed positive buffer, with no finite cutoff on the space of readings.

All bounds in §§1–4 are local to the stated scaling window. They do not place a last crossing there or yield exponential decay at physical time.
