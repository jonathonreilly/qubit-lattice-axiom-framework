# ET102. A nonvanishing tail of the posterior covariance

20 December 2026 UTC. Same-lineage working argument using [EC102](criticism102.md) and [IT102](tensor102.md). Independent review open. Keep the EC102 **nonlocal** spatial weight, probability Haar, every temporal Wilson face, gauge projection and Gaussian readings at fixed $\beta>0$. The spatial labels below are hidden. This control does not have the ordinary local Wilson spatial action.

For either starting precision $u$ of EC102, there is a single choice of the EC102 weights and a bounded vector of observables in the sense of a uniform bound on each entry, with the IT102 two-reading identities and
$$
 J_0\le C_\beta V,\qquad
 \inf_{1\le T<\infty}\ \liminf_{B\to\infty}\ \liminf_{4\mid s,\ s\to\infty}
                    J_T/V>0 .                                       \tag{1}
$$
Use even $B\ge16$, $V=s^3$, $N=3V$, $Y=Z/\sqrt\beta$, retained set $R$ of density $1-p$, $M=(R,Y_R)$ and
$$
 K_w=\operatorname{Cov}(D\mid U_w,M),\quad
 j_T(p)=\int_u^\beta E\sum_{\lambda_i(K_w)>T}\lambda_i(K_w)^2\,dw,
 \qquad J_T=\int_0^1 j_T(p)\,dp .
$$
The cutoff $T$ stays fixed through both limits.

## Which functions and which posterior

Expand the row weight $\sum_i b_i^2$ at each time, sampling one label conditional on that row with probabilities proportional to $b_i^2$. This is an exact augmentation. Given all raw links the labels are sampled independently. For the density $k_e$ of IT102, fix the labels at the two opposite rows as well as the other raw links and frames, then integrate the two copies of edge $e$ and its reading noise. Besides the three temporal faces the tilt uses at most one active plaquette per copy, each of strength at most $2\beta$. Its oscillation is at most $14\beta$. Thus $e^{-14\beta}\le k_e/k_0\le e^{14\beta}$ with the two-Haar reference of IT102. Take $D_e=k_0(Y_e)/k_e(Y_e)$ on $R$. This uses the label only through the incident plaquette locations and strengths. Those strengths belong to globally constrained arrays. They are **not** functions of the neighboring raw links alone.

In $K_w$ and all predictions integrate over the labels with their full posterior, without replacing them by a decoded value or including them in $M$. In particular for $e,f$ whose two pairs meet no common elementary face, the raw integrations are independent given the remaining links, frames and labels. The other readings do not involve either pair. Given the remaining observations, the joint density $r$ of the two readings is therefore a mixture of products $k_e k_f$. Inserting $D_e D_f$ cancels these two kernels in the mixture, so its conditional mean after the readings is $k_0(Y_e)k_0(Y_f)/r(Y_e,Y_f)$. Inserting just $D_e$ gives $k_0(Y_e)r_f(Y_f)/r(Y_e,Y_f)$, with $r_f$ the marginal. This proves IT102 (4) for the actual augmented posterior and gives $J_0\le C_\beta V$ by its mask differentiation, since only boundedly many neighboring exceptions occur per link.

Write $F_w(p)=I(G;Y\mid U_w,M)$ and put $P_w=\operatorname{Cov}(A\mid U_w,M)$. Single-kernel cancellation and the same starting Brownian isometry as IT102 (3) give
$$
 S_w(p)=E|E[D\mid G,M]-E[D\mid U_w,M]|^2
 \asymp_\beta(1-p)\,\partial_p F_w(p),\qquad
 S_a-S_b=\int_a^b E\|\operatorname{Cov}(D,A\mid U_w,M)\|_{\rm HS}^2\,dw.
$$
The bridge given $G$ is independent also of the labels and $D$. For $u\le a<b\le\beta$, the covariance split of IT102 with $P_w$ itself, $\operatorname{tr}P_w\le4N$ and $\int_u^\beta E\operatorname{tr}P_w^2\,dw\le4N$ yield
$$
            S_a-S_b\le 4NT(b-a)+2\sqrt{N j_T(p)}.                    \tag{2}
$$
No separation including auxiliary labels is needed for (2).

## Crossing in the starting precision

Use EC102's countable code selection also for all rational $0<w<\beta$ and rational retentions, retaining the full-bin tests of [ED102](criticism102-extra.md). For these $w$, EC102 (3) and its derivative argument give, away from equality and at every $0<p<1$, in the stated iterated sense,
$$
 \frac{\partial_p F_w(p)}{V}\ \longrightarrow\
 \frac1{64}\,\partial_q J_w(q)\,1_{\{J_w(q)<r\}},\qquad q=1-p .
$$
Here $J_w(q)$ is the EC102 fair-sign information polynomial, distinct from the cutoff integral $J_T$. The decoding proof also applies if $J_w(0)\ge r$, when the limiting loss is identically zero.

There is a closed interval of positive length inside $0<q<1$ on which $J_u(q)<r<J_\beta(q)$ for both initial $u$, by continuity and $J_\beta(0)=J_0(1)>r$ in the polynomial notation. For every such $q$ the polynomial value increases strictly and continuously with $w$. Indeed conditional on the retained experiment both signs remain possible. The positive-precision starting laws distinguish them by NL99 §3. Degrading a higher precision by the Gaussian bridge strictly loses information since a nonconstant posterior cannot be measurable in both the input and the output of an everywhere-positive channel. Continuity follows from the Gaussian laws in noise units with bounded signals and bounded binary entropy. Also $\partial_q J_w(q)$ is uniformly positive on this compact interval for $0\le w\le\beta$. All subset gains are nonnegative and their sum along a full reveal is positive since the two opposite laws differ and both signs remain possible given the starting reading. The derivative is a positive weighted sum there and continuous in $w,q$.

Fix any such $p=1-q$. Rational $a,b$ may bracket its unique crossing precision arbitrarily closely. The limits above and the comparison for $S$ give
$\liminf_B\liminf_s(S_a-S_b)/V\ge c>0$
with $c$ independent of $p,a,b,T$. For each fixed $T$ choose $b-a<c/(24T)$. By (2) the iterated lower limit of $j_T(p)/V$ is then at least $c^2/48$. Apply Fatou twice on the interval to obtain (1). This is a failure of uniform integrability despite the integrated second-moment bound. It uses no empirical assumption. The finite EC102 checks concern mask and geometry identities only. The posterior and limiting steps are unverified independently.
