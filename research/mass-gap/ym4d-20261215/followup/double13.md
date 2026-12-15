# Deeper local moments and a second test of the first residual

OpenAI Codex lead with contributions from the adversarial, residual and martingale workers, 15 December 2026. This argument combines [wick13](wick13.md) and [fill13](fill13.md). It changes the powers in **both** proofs, so we check their uses individually. This is a working estimate for four-dimensional isotropic Wilson $SU(2)$ under (J9.1) of [joint9](joint9.md).

For all sufficiently large $n$ at every passing coupling we obtain
$$
                            \beta\le C n^{73/25}.                 \tag{B13.1}
$$
Here $73/25=2.92$. As in wick13 the argument proves a restriction on the seed using (L9.1). It does not supply a matching lower bound or a physical spectral estimate at these couplings.

## Scales

Use dyadic $m$ and suppose $\lambda=\sqrt\beta\ge m^{1.46}$. In the notation of wick13 take
$$
 R\asymp m^{1.33},\qquad S\asymp m^{.17},\qquad
 D\asymp m^{1.05},\qquad H=m^{1.06},
$$
with $R,S,D$ rounded down dyadically. Take $N=20$ both for the original expansion and the additional one in fill13. Use a grid with fixed ample margins for both as in fill13, packet difference order 12, and take the even period sufficiently large for (P13.3) of [mart13](mart13.md) through order 1024 on this entire patch with all sorting rectangles. We may do so at fixed passing parameters. This gives every fixed moment used below. For example products of at most 24 transport, field and planar sum factors can use order 32 on each, with room to reserve one residual at order four by using order 64 on the others. A planar estimate at order 64 uses two deviations at order 128. Use $\lesssim$ for fixed logarithmic losses in $m$. We give decimal powers exactly.

## A longer unweighted moment comparison

In (W13.2), **for $Y=1$**, allow the present side $S$ and separation at least $H$. The error is now
$$
                               \lesssim m^{-1.04}.                 \tag{B13.2}
$$
Here and throughout, (W13.2) compares moments in one cell to Gaussian pairings, and in two separated cells to the product of their separate Gaussian pairings. To obtain this precision one must iterate on the changed frame and control its divergence.

Select a face at $x$ with side-$S$ cell corner $c$. In the proof of wick13 use a local dyadic grid of side $B=256D$ and lower coordinates $c_i-B/2-Sk$, where $k$ has alternating bits starting with a one at bit zero, truncated to the bits strictly below $\log_2(B/(4S))$. Use the frame $H_v=G_c(P_c')^{-1}P_v'$ there. This preserves the original suffix on the selected cell. At spacings $a=2^j S$ from $2S$ to $B/4$ the residue of $k$ modulo $2^j$ lies between $2^j/4$ and $3\cdot2^j/4$. Thus the enlarged local seam sizes $\sigma_v$ are at most $C(S+|v-x|)$ and
$$
 \sup_u\sum_v K(u-v)\sigma_v\lesssim D,\qquad
 \sup_u\sum_v K(u-v) \max_{|w-v|\le 2d}\sigma_w\lesssim Dd
                  \quad(1\le d\le C B).                          \tag{B13.3}
$$
The sums use the local interior with a fixed enlargement. The first follows by counting seams and the second is exactly the inflated count in the reserve of [mixed12](mixed12.md), using the local grid. All potentials use radius $D$, and the other cell if present is outside every such support for sufficiently large $m$.

For a singleton variation centered at $y$ in this new frame, write $C_* =G_c(P_c')^{-1}$. In the Haar divergence on a varied edge $v$, the tree to the tail $P_v'$ does not use that edge. The remaining dependence is on the two fixed paths of $C_*$. Thus the absolute divergence is bounded by $C\sum_{v\in{\rm paths}(C_*)} K(v-y)\le C'$ uniformly by monotonicity, even for the long original path. The same path sum bounds $(D_{b_y}C_*)C_*^{-1}$. In the derivative of a local link in the new frame this common term enters by commutator with the link, so it costs a constant times its deviation. All other terms of the moving-frame formula (W11.2) in [signed11](signed11.md) are the ordinary local path sums of the prescribed variations. Indeed their prefixes after the common factor agree with $H_v$ on the tree. At identity these insertions are parallel to the singleton color. Hence the same-color zero (W11.7) still holds with remainder of fixed moment norm $\lesssim\sigma_v/\lambda$. A derivative in another color at $y$ is bounded by a constant times
$$
       H^*_v(y)=\sum_{u\ \mathrm{on\ relevant\ paths}}K(u-y)
$$
including the two extra fixed paths and a bounded number of local edges. The $O(d)$ count in any radius-$d$ ball persists. In particular the shell sum of $K(v-y)H^*_v(y)$ is $O(1/d)$ on a shell of radius $d$ at $v$, by the path calculation in [third12](third12.md).

Use the singleton decomposition on the selected component with multiplier the product of the other at most three **original** fields. Continue the signed errors until three transport coefficients are present, then bound absolutely. With $j$ coefficients the deterministic kernels start at $x$ and have one factor $K$ for each new location. The total coefficient mass in Hölder is $\lesssim(D/\lambda)^j$ by (B13.3). The action and cube calculations are those of (W11.4) in the new frame with the extra divergence charged above. The following bounds include all stops at $j=0,1,2$.

* Residual, real parts, divergence and terminal costs together are at most
$$
    \lesssim D^{-1}+\lambda^{-1}+D/\lambda^2+(D/\lambda)^3 .
$$
The residual estimate uses (P13.5) on the whole local grid at each deterministic center, taking the vector norm before the common rotation. No maximum of a random field is needed.
* A derivative of a multiplier frame costs $\lesssim 1/\lambda$ by monotonicity of each original path. A direct insertion at $j=0$ gives exactly the desired covariance contraction up to $\lesssim S/\lambda$ by the local seam placement. Distant direct insertions vanish. At $j\ge1$ a direct insertion at a partner $z$ in the selected cell costs at most a constant times $K(y-z)$ including the derivative prefactor, by unit norm of the transports. Collapse intervening sites as in (C12.3) with weight $\sigma/\lambda$, keeping the last. The remaining bound is
$$
 \lambda^{-1}\sum_y K(x-y)\sigma_y K(y-z)\lesssim S/\lambda.
$$
For $|y-x|\le 10S$ use $\sigma_y\le CS$ and Cauchy–Schwarz on the square-summable kernels. On larger shells of radius $a$ use $O(a^4)$ sites, $\sigma_y\le Ca$, and both kernels $O(a^{-3})$.
* The matched coefficient derivative costs $\lesssim D/\lambda^2$ using the color zero. The only earlier derivative is at $j=2$. Its cost is at most
$$
 \lesssim \lambda^{-2}\sum_{v,y} K(x-v)K(v-y)\sigma_y H^*_v(y)
                 \lesssim D/\lambda^2 .
$$
Indeed use the shell bound above, then (B13.3) with inflated sizes. The divergence has already been counted and no term with a derivative is expanded again.

All errors are $\lesssim m^{-1.04}$, including the terminal power $3(1.05-1.46)=-1.23$. Contracting one occurrence at a time proves (B13.2). This step uses only (P13.3) and the original field moments. In particular it does not assume the improved smooth residual.

For **nonzero packet frequency** we need only one or three fields in the same cell. Use the original one-step changed-frame argument of wick13 with radius $m^{1/2}$ and the enlarged side $S$. The worst error is now $\lesssim m^{-.46}$ from $m/\lambda$ and $m^1/\lambda$. In (W13.3) the proof still applies since $R<\lambda$ and $R\le m^2$. Thus we may use odd-moment error $\lesssim m^{-.45}$ without any multi-step differentiation of the packet in the local frame.

## Smooth and differentiated terms at these powers

Apply the proof of [smooth13](smooth13.md) with the new powers. Its small rectangles use $S^6 m^{-1.04}\le1$ and $S^4/\lambda\le1$. The spacing-$S$ chain comparison gives the same perimeter estimate (S13.1) with this $S$. The close-pair and separated-pair factor in the smooth proof is
$$
                  (H/R)^2+m^{-1.04/2}\lesssim m^{-.52}.
$$
Multiplying this by either $S$ or $S^2$ still gains at least $S^{-1/2}$. The small-square remainder $S^4/\lambda^2$ is at most $S^{-1/2}/\lambda$. Consequently for every deterministic singleton residual,
$$
              \|Q_x\|_2\lesssim m^{-.085}/R,\qquad
              \|Q_x\|_p\lesssim 1/R\quad (2\le p\le 32).           \tag{B13.4}
$$
The second, weaker estimate is the area argument of (F13.2).

Now let $d=R/\lambda\lesssim m^{-.13}$. Apply [stopped13](stopped13.md) with the new $S$. For a small edge the signed linearization costs $\lesssim s^2 m^{-.45}/\lambda+s^4/\lambda^2$ for $s\le S$. Relative to $s/\lambda$, both are $O(m^{-.085})$ up to logs since $.17-.45<-.085$ and $3(.17)-1.46<-.085$. For a larger edge (S13.1) gives the same gain in second norm. Thus (D13.2) holds with gain $m^{-.085}$, including mixed neighborhoods as proved there. The original matched and earlier coefficient derivatives, real cube remainder and later cube terms cost in total
$$
       \lesssim (m^3/\lambda^2)
             (m^{-.085}+d+m^{-.45}+S^{-1}+1/\lambda)=o(1).
$$
Here $3-2(1.46)=.08$. The small exceptional fraction of sites along seams still uses the **unweighted** cube bound before summing $w$.

The outer packet residual and first packet derivative estimates in wick13 still vanish since $2+12(1-1.33)<0$ and $R/\lambda=o(1)$. All singleton packet derivative costs are $\lesssim m/\lambda+(m^2+mR)/\lambda^2$. For the original expansion at depths $j\ge2$, the residual costs
$$
       \lesssim (m^3/\lambda)d^{j-1} m^{-.085}/R
                  \lesssim m^{-.005}
$$
by (B13.4). The original terminal costs $\lesssim (m^3/\lambda)d^{19}=o(1)$. The first residual cannot be estimated this way.

## Fill the remaining coefficient

For the first residual use (F13.3)–(F13.6) of fill13, including the new singleton chain with multiplier $Y Q_x$. The geometric estimates there use $R\ge m$, $R\ll m^2$, the seam offset and $R/\lambda=o(1)$, all valid here. In particular the first coefficient linearization error costs $\lesssim m^4/(\lambda^2 R)$. With the area estimates alone the new double residual, real terms, terminal and coefficient derivatives cost at most, up to logs,
$$
 \frac{m^4}{\lambda R^2}+\frac{m^4}{\lambda^3}
       +\frac{m^4 d^{20}}{\lambda R}+\frac{m^4}{\lambda^2 R}.
$$
The local derivatives cost $\lesssim m^2/(\lambda R)+m^4/(\lambda R^4)$ and the frame derivative on $Q_x$ costs $\lesssim m^2/\lambda^2$. These estimates include the prefactor from the filling. All displayed powers are negative.

One estimate in fill13 needs sharpening. When a frame derivative hits $Y$ in the new chain, retain the **first** bound of (B13.4) on the undifferentiated $Q_x$. For any fixed path edge the descendant sum $S_f(u)$ of (W13.3) uses order four. Give $Q_x$ order two and all remaining factors order at least $4N$ in Hölder. Each bound holds individually before summing over original $x$ in the filling weight $P(v)$ of (F13.5). The latter gives $\sup K*P\lesssim m^2$, and subsequent kernels cost $d$ each up to logs. Thus the cost summed over the new chain is
$$
           \lesssim m^{-.085}\frac{m^2(m^2+mR)}{\lambda^2 R}
                  \lesssim m^{-.005}.
$$
Replacing this multiplier by an independently sampled field, or using the area norm here, would not justify the conclusion. No randomness in a test center has been inserted.

This exhausts the stopped terms. The characteristic equation has uniform $o(1)$ error for the same two colors and frequencies as wick13. The same positive limiting comparison covariance and large-period contradiction at the first dyadic $m\ge An$ now imply (B13.1).

## What remains

The [power checks](double13.py) exercise the two moment depths, the alternating offset and failure cases for the first residual. The source record, sample normalization and massless control in mart13 and wick13 apply. The massless Gaussian would again pass the packet comparison. No logarithmic restriction, physical-scale lower witness, matched construction or general-group conclusion is inferred.

A further gain needs care with the terms of size $m^3/(\lambda^2\sqrt S)$, especially the new frame derivative and the depth-two residual. One option is to test the first residual with a centered filling and estimate the convolution of its incidence weight more sharply at common path edges. Another is to use the longer perimeter range in [perimeter13](perimeter13.md) without letting the fourth-moment comparison error grow like the number of elementary quadruples. Both routes must still handle cancellation of the small-square quadratic terms on the original field.
