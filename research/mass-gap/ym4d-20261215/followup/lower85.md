# QL85. A lower bound on the remaining four-row divergence

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

Use the actual four-row experiment of [CI62](circle62.md), $B=2d$, **fixed** integer $d\ge2$. Write $U_h,P_h$ here for its long and paired laws with independent heat on **all four** rows at CI62 time $h/\beta$. Let $L_h=D_{\rm KL}(U_h\Vert P_h)$. Take $\beta\to\infty$ with even $s\ge\lceil\log^2\beta\rceil$. No upper size restriction. For one transverse mode and one colour put
$$
 \alpha=2\sinh\omega\coth(d\omega),\quad b=\sinh\omega/\sinh(d\omega),
 \quad G_U=\alpha I-b A_4,\qquad G_P=\alpha I-2b J .
$$
Here $A_4$ is adjacency on the four-cycle and $J$ interchanges $0,1$ and $2,3$. Write $\Sigma_R(h)=G_R^{-1}+2h I$, $R=U,P$, at nonzero momentum, and
$$
 f_h=\tfrac12\big\{\operatorname{tr}[\Sigma_P(h)^{-1}\Sigma_U(h)]-4
             +\log[\det\Sigma_P(h)/\det\Sigma_U(h)]\big\}.
$$
With the normalized spatial integral of [TP65](pressure65.md), for each fixed $h\ge0$,
$$
             \boxed{\quad\liminf L_h/s^3\ \ge\ 6\int f_h .\quad}     \tag{1}
$$
In particular $f_0=\log\coth(d\omega)$, by the equal adjacent covariances in the long law and the four eigenvalues. Indeed $\operatorname{tr}[(G_P-G_U)G_U^{-1}]=0$ and the determinant ratio is $\alpha^2/(\alpha^2-4b^2)$. The $f_h$ decrease to zero by Gaussian data processing and the covariance formula. At zero noise (1) is equality by [WT85 (1)](winding85.md). Below, conditioning on a rare long-law display under the paired law is avoided by an exponential integral.

## 1. Boxes and coordinates

Use WT85 §1 with $l=\lceil\log^2\beta\rceil$ in place of the power size, all box sides between $l$ and $2l$, and Haar reference for all unused links and roots. Write $V$ for the volume of a box. The large-box proof of WT85 (3)–(4) applies with error per site $O_d(\log(2\beta)/l+l^2/\sqrt\beta)=o(1)$ directly about $\sum\log J_I$. This applies to the long circle and separately to each of the two short circles. Thus the true long law has the conditional Gaussian coupling of [LP85 §1](local85.md), with $o(s^3)$ total squared face error and volume-averaged mean square twist tending to zero.

For a displayed row define $y_i$ on each box by its own spatial tree gauge and principal logarithms, scaled as in WT85, followed by the transverse projection $\Pi$. Fix a band $\lambda\ge\epsilon^2>0$ and use only these modes of $y_i$, with the same real orthogonal basis in the four rows. Multiplication by a root colour rotation commutes with the spatial operators.

Two comparisons will be used.

* Under the long law these band data in root frames may be replaced in total squared mean error $o(s^3)$ by
$$
                         q_i^g+\Pi\eta_i ,
$$
restricted to the band. The $q_i^g$ are the clean pin rows of the conditional Gaussian and $\eta_i$ independent centered noises of covariance $2hI$. The corresponding clean replacement also holds. Indeed $q$ on this band is a bounded linear function of magnetic faces, $q=(C^*C)^{-1} C^*M$. Heat adds $C\eta$ to those faces to vanishing per-site error as in [HK85 §1](heat85.md) and LP85 §2. Switching from clean to displayed tree frames costs $O_h(l/\sqrt\beta)$ in fixed moments of the rotation change, by a path sum. The displayed gauged spatial variables have fixed moments $O_h(l)$ by the same path estimate plus WT85 §1, so Taylor errors vanish. Band norms divided by $\sqrt V$ have bounded moments of every fixed order by the magnetic representation. After alignment by the true root transports from row zero, one may further replace the Gaussian pin law by the identity-twist law in this comparison. On the band the spacetime precision matrices lie between $\epsilon^2 I$ and $16 I$ and their difference has norm $O(\|\Omega-I\|)$ after alignment. Couple using the same whitened normals and continuity of the inverse square root on that compact interval. Use WT85 (2). The identity-twist pin precision is $G_U$ per colour by integrating the four length-$d$ bridges, as in LP85 (4).
* For an **upper exponential integral** under the paired law we need deterministic control. Drop the crossing actions. In a single box call a history good if all internal face chords and all observed heat increment angles are at most $\beta^{-1/2+\nu}$, with $\nu=1/32$. The omitted integral of bad histories, divided by the product $J_I^2$ for the two short circles in this box, is at most $\exp(-c_h\beta^{2\nu}+O_d(V\log\beta))$. A bad face costs this much in the original exponent with all base measures probabilities. For the heat tail use the bounded-coefficient stochastic equation of HK85 and the scalar exponential martingale in each ambient coordinate, then the chord-angle comparison. On good histories all clean internal coordinates are $O_d(l\beta^\nu)$ by the tree strips. The action differs from the Gaussian action by $O_d(V l^4 \beta^{3\nu-1/2})=o(1)$ by expanding the products. Haar sine factors only decrease the integral. For each increment use $\eta=\sqrt\beta\log(U_e X_e^{-1})$ in the clean frame. Its density is the centered Gaussian of covariance $2hI$ times $1+O_h(\beta^{2\nu-1})$ on this set, for fixed $h>0$. In this comparison a letter $U_e$ denotes a single noisy link.

For detail on this last density, the spherical series of FR62 §3 gives the radial kernel at angle $r$ and time $\tau=h/\beta$ proportional to
$$
  \frac{e^\tau}{\tau^{3/2}\sin r}
       \sum_{n\in\mathbb Z}(r+2\pi n)e^{-(r+2\pi n)^2/(4\tau)} .
$$
Expand the periodized Gaussian in Fourier series by its Gaussian integral and differentiate. The constant relative to probability Haar is $\sqrt\pi/4$. Pair the nonzero images of opposite index before dividing by $r$ to get an exponentially small relative error near zero. The exponential chart contributes $(\sin r/r)^2/(2\pi^2\beta^{3/2})$. This gives the asserted density, also in log form. By tree telescoping, a displayed link after gauging changes by its increment plus a difference of tree potentials to first order. Specifically the change of a vertex frame is the sum along its tree path of the rotated increments at first order. The dropped scaled terms are bounded by $C l^4\beta^{2\nu-1/2}$ per link by the product Taylor bound on paths of length $O(l)$. The potential difference disappears under $\Pi$. Thus on good histories $y$ can be replaced by the band of $q+\Pi\eta$ with this deterministic error. Any bounded-operator quadratic form in these vectors changes by $o(1)$ per box, even after taking a maximum.

## 2. The test and the paired exponential integral

Write $g_U$ for the product of normalized centered Gaussian densities with covariances $\Sigma_U(h)$ on the selected modes and colours. Allow four independent rotations of the rows, constant in a box. The numerator $n(y)$ is the maximum of $g_U$ over those rotations.

For each short pair allow two arbitrary rotations $R,R'$ from its second to its first row, constant throughout the box. Its clean precision for a mode is
$$
       G=\begin{pmatrix}\alpha I&-b(R+R')\\-b(R+R')^*&\alpha I\end{pmatrix}.
$$
Indeed integration over the two arc interiors gives the same tridiagonal determinants regardless of the rotations. Their endpoint terms add. Let $G_0$ denote the aligned case $R=R'=I$. Use the density of covariance $G^{-1}+2hI$ times the weight $(\det G_0/\det G)^{1/2}$ for that mode. The denominator $p(y)$ is the maximum of the product for the two pairs over all these rotations. The weight is at most one by the singular values of $R+R'$. It is **inside** the maximization. It accounts for the winding determinant before integrating the temporal roots.

In the box take the test $T$ equal to $\log(n/p)$ clipped to $[-C V,C V]$ with $C$ fixed sufficiently large depending on the band, $h,d$. Then
$$
                \log E_{P_h}\exp\big(\textstyle\sum T\big)=o(s^3)
                       \quad\text{as an upper bound}.              \tag{2}
$$
To see this, after dropping crossing faces the integrals factor over boxes. Unused links and tree frames integrate to one by invariance. The bad contribution in §1 stays negligible even with $e^{C V}$. On the good set make the replacements in §1, including in the test since all precision norms are bounded. After division by $J_I^2$, at fixed roots the resulting marginal Gaussian density is at most the denominator for those roots. Indeed the normalizer ratios on omitted modes are at most one and on retained modes are precisely the stated weights. Extending the integral outside the good set is done only after replacement. Keep a norm bound $|y|\le\beta$ on the replacement vectors, valid there for large $\beta$. Use $e^T\le n/p+1$.

On this ball the maximum in $n$ costs at most a polynomial factor in $\beta$ in the integral. A $\beta^{-3}$ net of the four rotations has polynomial cardinality by a grid in their entries and changes log densities by $O(\beta^{-1})$. Bound the maximum by a sum of normalized densities. Thus the log cost is $O(\log\beta)$ per box. Restoring the two short normalizations by §1 proves (2). No small true-to-Gaussian entropy was used to control a paired-law exponential tail.

## 3. Long-law value

Under $U_h$ first rotate all four rows to the common true frame. Both maxima are invariant under these rotations. Evaluate the numerator at identity as a lower bound. By §1 the per-site expected error in the clipped log test on replacing these vectors by the aligned Gaussians tends to zero, by Cauchy–Schwarz and uniform operator bounds. In the Gaussian calculation we can replace each log density by its expectation before maximizing at cost $o(V)$ in mean absolute error. Indeed the quadratic forms have variances $O_\epsilon(V)$ by Wick and uniformly bounded covariance on this band. Use a fixed finite rotation net, then send its mesh to zero using the uniform continuity of the precision and log determinant per mode and the bounded mean of $|y|^2/V$.

The expected log denominator is maximized at alignment. For one pair, up to rotation-independent terms its log is
$$
  -\tfrac12\log\det(I+2hG)-\tfrac12 y^* G(I+2hG)^{-1} y .
$$
For each singular value $c\le2b$ of $b(R+R')$ the determinant factor is $(1+2h\alpha)^2-4h^2c^2$, minimized at $2b$. In the corresponding left and right singular bases the precision has equal diagonals
$$
 \frac{\alpha+2h(\alpha^2-c^2)}{(1+2h\alpha)^2-4h^2 c^2}
$$
nonincreasing in $c$, and negative off-diagonal with magnitude $c/[(1+2h\alpha)^2-4h^2 c^2]$, increasing in $c$. The long adjacent data have equal scalar variances and a positive scalar cross covariance times identity, by the periodic inverse. In differing bases each paired scalar cross expectation is at most that value. Hence identity optimizes all these terms simultaneously.

The expected aligned log ratio is $\sum_j 3 n_j f_h$ on the band. It lies strictly within the clipping range for sufficiently large $C$. Thus the true expected sum divided by $s^3$ has lower limit at least $6\int_{\lambda\ge\epsilon^2} f_h$ by the rectangular mode count. Use entropy duality with (2), then send $\epsilon\downarrow0$ by nonnegativity. This proves (1).
