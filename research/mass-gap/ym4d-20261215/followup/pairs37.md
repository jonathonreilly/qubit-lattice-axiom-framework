# PA37. A cubic lower bound on the coupling for the normalized packet

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, thetacheck37. Same-family working argument for a variant of [TH37](theta37.md) §4. No independent check. The conclusion restricts this calibration of noisy observables on the supplied isotropic four-dimensional pure SU(2) Wilson law. It puts no restriction on the physical coupling of an arbitrary continuum theory.

## Variant and conclusion

Keep the two spatial cells, bump $B$, face type 12, bridge of $b=\lceil\log(m+16)\rceil$ links, spatial average, $\eta,\kappa>0$, $\lambda=\sqrt\beta$, $a=1/m$, $z=\beta/m$, and actual normalized transfer $R$ of TH37. Use the monotone dyadic tree of [signed11](signed11.md) in each cell as in TH36. The finite bound (P1) alone works for any fixed spanning tree. The tree is deterministic and fixed before observing any noise. At every link in a packet as well as the bridge use
$$
 q_e=\frac{\sqrt z\,U_e+G_e}{|\sqrt z\,U_e+G_e|},
$$
with independent standard four-dimensional Gaussians and one draw per link reused throughout a reading. Use the inverse for a reversed link. The null event at zero is immaterial. This changes only the extension near zero inside the packets. Write $A_m^\circ,F_m^\circ,Q_m^\circ$ for the corresponding scalar, spatial average and filtered squared norm of TH37 §4. Each scalar and average is still a gauge-invariant reading of TH37 §1 bounded by one. All bounds of TH37 §§1–3 and 5 apply, with the same restriction on disjoint copies. This variant has its **own** first crossing.

There is a constant $c>0$ depending on the fixed bump and $\eta$ such that, uniformly in the input field, for $z\ge1$ and all sufficiently large $m$,
$$
 \|A_m^\circ\|_\infty\le s_z^b e^{-2c m^3/\beta},\qquad
 Q_m^\circ=\|R^m(1-R^m)F_m^\circ\|_\pi^2
      \le s_z^{2b} e^{-4c m^3/\beta}.                         \tag{P1}
$$
Here $s_z$ is the single-link mean adjoint multiplier of TH37. The packet estimate below is conditional on an arbitrary fixed Wilson slice. It uses independence of the auxiliary noises alone.

## Selecting two links at a time

The coefficients $f_x=m^2\nabla_3^3 B(x/m)$ satisfy $c_0/m\le |f_x|\le C_0/m$ on a cube of $r^3$ basepoints with $r\asymp m$ strictly inside each cell. Indeed $mf_x$ converges uniformly to the third derivative up to the difference convention, and a nonzero smooth compactly supported bump has a nonzero such derivative somewhere. All these faces lie in a cube of at most $(r+1)^3$ vertices. The tree induces a forest there, and each tree edge is on at most two of the selected 12-faces. Consequently at least
$$
 r^3-\tfrac23(r+1)^3
$$
of those faces contain at least two edges outside the tree. Keep a largest class modulo three in each coordinate, losing at most a factor 27, and choose two such edges on every retained face. There are at least $c_1m^3$ pairs for large $m$. No 12-face touches links of two different pairs. The two links of a pair occur together in exactly their chosen face. All paths to basepoints avoid all chosen links.

For any fixed $p\in S^2$, condition on all packet noises except the chosen pairs. The exponent $\eta p\cdot X_m(q)$, with $X_m$ as in [TH36](theta36.md) §3, is a constant plus a sum of functions of independent pairs. For a given pair its function is
$$
 L(q)+L'(q')+a_x q^{\mathsf T}Oq',\qquad a_x=\eta\lambda f_x,
$$
where $O$ is a real orthogonal four-by-four matrix. Indeed all paths and the other two factors of this face are fixed unit quaternions. The scalar with $p$ is the real Euclidean pairing with a unit imaginary quaternion rotated by the transport. Quaternion multiplication by a unit on either side and conjugation are orthogonal, so the coefficient of $q$ is an orthogonal image of $q'$. Other faces may contribute arbitrary one-link terms. This is the reason to keep two edges per face.

## Mixed differences

Let $\phi$ be the characteristic mean of this pair phase at frequency one. Apply Cauchy first in $q$ to remove $L$, expanding the squared conditional mean with an independent copy of $q'$. Apply Cauchy again in $(q',\bar q')$ to remove $L'$, where bars in this paragraph denote independent copies. Writing $\Delta q=q-\bar q$ and $\Delta q'=q'-\bar q'$, this gives
$$
 |\phi|^4\le\mathbb E\cos(a_x D),\qquad D=(\Delta q)^{\mathsf T}O\Delta q'. \tag{P2}
$$
For a unit input $U$ and the projection $P_U$ onto its three-dimensional tangent space, rotational symmetry and the formula for $s_z$ give
$$
 \mathbb E[\Delta q\,\Delta q^{\mathsf T}]
       \succeq (1-s_z)P_U/2,\qquad
 1-s_z=2\int_0^1 v e^{-z(1-v)/2}dv\ge 2(1-e^{-1/4})/z\quad(z\ge1).
$$
In fact the variance in each tangent direction of $q$ is $(1-s_z)/4$. The second inequality uses $v\ge1/2$. Two three-planes in four-space intersect in at least two dimensions, so $\operatorname{tr}(P_U O P_{U'}O^{\mathsf T})\ge2$. Thus $\mathbb E D^2\ge c_2/z^2$. Also $|q-U|\le2|G|/\sqrt z$ by the reverse triangle inequality, so $\mathbb E D^4\le C_2/z^4$ by independence. Using $\cos t\le1-t^2/2+t^4/24$ in (P2), and
$$
 a_x^2/z^2=\eta^2 m^2 f_x^2/\beta\asymp1/\beta,
$$
gives $|\phi|^4\le1-c_3/\beta$ uniformly, since $\beta\ge m$. The fourth moment costs $O(\beta^{-2})$. Multiply over the disjoint pairs, then integrate out the other noises and use the imaginary part and the sphere integral defining $v(X_m)$. Each mean vector has norm at most $\exp(-c m^3/\beta)$. The two packets and bridge have disjoint link sets. Taking their conditional means and applying the norm contraction of the filter proves (P1).

## Crossing and spectral scope

For $z<1$ the bridge alone bounds $Q_m^\circ$ by $s_1^{2b}=o(1)$. At the opposite endpoint the probability that $|U_e+G_e/\sqrt z|<3/4$ is at most $\mathbb P(|G|\ge\sqrt z/4)\le4e^{-z/64}$. Thus uniformly in the Wilson field the two bounded mean readings differ from the corresponding TH37 smooth-extension readings by at most $C m^3e^{-z/64}$. Spatial averaging costs no further factor. In particular their filtered squared norms have the same high-end limit
$$
 Q_{\rm hi}=e^{-2\eta^2D_*}Q_{*,\kappa}>0
$$
under the TH37 §4 inputs and $\lambda\ge m^9$, for sufficiently small fixed $\eta,\kappa$. This uses dyadic $m$, even $n$ with $n/m^2\to\infty$, and the TH36 equal-time Gaussian comparison, including its translated version. The same gapless Gaussian control at high coupling and the same lower exponent three for log heat and paired information at logarithmic periods follow on those inputs, since the stationary norm discrepancy tends to zero.

For each $0<q<Q_{\rm hi}$ continuity on $\beta>0$ now gives a first crossing with
$$
 Q_m^\circ(\beta_m^\circ)=q,\qquad
 c_q m^3\le\beta_m^\circ\le m^{18}.                              \tag{P3}
$$
The discontinuity of normalization at zero lies on a Gaussian null set at every positive coupling. Dominated convergence and the simple Perron top give the asserted continuity. Under the explicit $O(m^8/\lambda)$ errors of TH37 §4 the upper bound can be sharpened to $O_q(m^{16})$, since along any subsequence with $\lambda/m^8\to\infty$ the same endpoint comparison would give $Q_m^\circ\to Q_{\rm hi}\ne q$.

The filter retains squared weight at least $q/2$ in some fixed $[d,E]\subset(0,\infty)$ as in TH37 §4. Thus for $N\asymp L^3$ disjoint translates at this crossing the unattenuated paired signs cost $I\ge c'_q L^3 e^{-2auE}$ for each integer $u\ge1$. At any Gram-convergent subsequence containing these readings the corresponding complement of the zero space is nonempty. The conditional exclusion, zero-space tests and limitations on the time-translation span in TH37 §3 apply on this same subsequence. No heat upper bound, vacuum simplicity, full matching or gap is inferred from (P3). Nothing here requires the original and variant crossings to coincide.

### Option for the original radial extension

One can retain TH37's smooth radial $\rho$ throughout with a choice of bump and tree. Put $B$ strictly inside the half with second coordinate above $1/2$, and take direction 2 first, increasing, in both dyadic trees. Every active path then shares the same initial $m/2$ links in its own cell, and these links appear in no active plaquette or remaining suffix. Condition on their noisy radii and the remaining noises. The common prefix multiplies the whole field by a nonnegative scalar and a single rotation. By equivariance of $v$ one can average that rotation first. Given radius $r$ of $\sqrt z U+G$, the direction in the $U=1$ frame has density proportional to $\exp(\sqrt z\,r q_0)$ on the unit sphere. Its adjoint mean is $\alpha(r)I$ with $\alpha(r)=(4\mathbb E[q_0^2\mid r]-1)/3\ge0$. Indeed for even moments the tilt is $\cosh(\sqrt z\,r |q_0|)$, increasing in $|q_0|$, so the second moment is at least its uniform value $1/4$. The unconditional mean of $\alpha$ is $s_z$. Each bounded mean packet therefore costs at most $s_z^{m/2}$. The original crossing requires $q\le s_z^{2(m+b)}$, hence $z\gtrsim_q m$. At this coupling $Cm^3e^{-z/64}=o(1)$, and comparison with the unit variant in (P1) forces the same cubic lower bound. This additional argument uses the specified common prefix and makes no assertion for arbitrary smooth radial packets.

[Finite diagnostic](pairs37.py) and [output](PAIRS37.txt) test the tree selection, quaternion coefficients, tangent-plane bound and (P2) on finite non-Gaussian direction laws. They do not test the Wilson limit.
