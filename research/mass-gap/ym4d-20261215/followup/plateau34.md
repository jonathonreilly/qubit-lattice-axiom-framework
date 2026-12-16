# PL34. A sharp matrix test for the fine spatial constant

16 December 2026 UTC. Same-family exploratory control. The question is whether local cube covariances, spatial Fourier monotonicity, a saturated alternating spatial action and a score calculation force a positive norm for the zero-momentum four-cube prediction. The following covariance models allow that norm to vanish. They change the dynamics. There is no counterexample here to a Wilson estimate using its full measure.

## One transverse oscillator

Use a real stationary Gaussian oscillator $X_j$ with covariance $g r^{|l|}$ at lag $l$, where
$$
 q>0,\qquad q+2=r+r^{-1},\quad 0<r<1,\qquad
 g=1/\sqrt{q(q+4)}=r/(1-r^2).
$$
Write all quadratic marks below centered. The spatial energy is $b_{\rm sp}=qX^2/2$. Use the rescaled test $b=(q+2)X^2/2$ and the slab action
$$
 F_{j+1/2}=(X_{j+1}-X_j)^2/2+q(X_j^2+X_{j+1}^2)/4.
$$
For temporal frequency $\omega\in[-\pi,\pi]$ center the Fourier phases at each mark's own location, including the half step. Write $z=\cos^2(\omega/2)$, $t=r^2$, $a=4t/(1+t)^2$, $B=(q+2)g/2$, $c=1/2$. The joint transform in the order $(F,b)$ is
$$
 C_a(\omega)=
 \begin{pmatrix}
 c-B(1-a)(1-z)/(1-az) & \sqrt z\, B(1-a)/(1-az)\\
 \sqrt z\, B(1-a)/(1-az)& B/(1-az)
 \end{pmatrix}.                                                   \tag{1}
$$
Indeed the slice covariance is $(q+2)^2g^2t^{|l|}/2$ by Wick's formula. The centered score
$$
 S_j=\tfrac12 X_j((q+2)X_j-X_{j+1}-X_{j-1})-\tfrac12
 = b_j-\tfrac14(b_{j-1}+2b_j+b_{j+1})
        +\tfrac12(F_{j-1/2}+F_{j+1/2})
$$
has multiplier row $(\sqrt z,1-z)$. Gaussian integration by parts against the tridiagonal precision gives $C_{Sb}=B$, $C_{SF}=\sqrt z\,c$. For the second identity each of the two endpoint pairings is $1/4$ since $(q+2)g-2rg=1$. Together with the slice transform these identities give (1), by continuity also at $\pi$. In particular
$$
 C_{SS}=(1-z)B+zc,\quad C_{FF}(0)=c,\quad C_{bb}(\pi)=B .         \tag{2}
$$
The actual temporal transfer on $b$ has eigenvalue $t$, and the squared norm of the conditional prediction of the slab from the endpoint is its lag-one covariance. The Fourier transform convention is the sum over lags with no division by period.

## Why the determinant can be tight

For any slice test on a positive stationary transfer, let $d\kappa=(1-s)(1+s)^{-1}d\nu_b(s)$, where $\nu_b$ is its centered spectral measure. Its temporal covariance at frequency $\omega$ equals $\int [1-4sz/(1+s)^2]^{-1}d\kappa$. Thus if the alternating value is $B$, its upper envelope is $B/(1-z)$ for $z<1$. Consider the putative flattened covariance with constant $FF=c$, zero mixed entry and the slice upper envelope. Against (1) the diagonal excesses at $z\downarrow0$ have leading terms $\Delta=B(1-a)$ and $z D=zB(1-a)$, while the missing mixed entry has magnitude $\sqrt z\,S_*+O(z^{3/2})$ with $S_*=B(1-a)$. Consequently $S_*^2=\Delta D$. For $b_{\rm sp}$ instead of $b$, multiply $D$ by $[q/(q+2)]^2$ and $S_*$ by $q/(q+2)$. The rescaling in $b$ aligns the determinant equalities for different $q$ when the matrices are summed. This last observation is algebraic. It does not assert that the rescaled test has a finite local spatial support.

There is an exact finite version at **every** frequency. For $t<t'<1$, set $a'=4t'/(1+t')^2$ and keep $B,c$ fixed. Then
$$
 C_{a'}-C_a=\frac{B(a'-a)}{(1-az)(1-a'z)}
  \binom{1-z}{-\sqrt z}\begin{pmatrix}1-z&-\sqrt z\end{pmatrix}
 \succeq0 .                                                       \tag{3}
$$
It has rank one and is annihilated by the score row. Thus all of (2) and both mixed score identities persist exactly.

Realize the new slice $b'_j$ by a Gaussian autoregression of parameter $t'$ with stationary variance $B(1+t')/(1-t')$. Use
$$
 F'_{j+1/2}=\tfrac{1-a'}2(b'_j+b'_{j+1})+
                 \varepsilon_{j+1/2},
 \qquad \operatorname{Var}\varepsilon=c-B(1-a').
$$
The noises are independent and refreshed, independent of the slice chain. Their variance is positive since $B(1-a)=\sqrt{1-a}/2<c$. Direct transformation gives exactly $C_{a'}$. Define $S'$ by the same linear combination of $b',F'$ as above. The score statements retained are the specified two-point identities. No Haar adjoint or nonlinear integration-by-parts identity is imposed. The centered slab is symmetric at the two endpoints. Its conditional prediction from either endpoint has squared norm
$$
 \frac{B(1-t')^3}{4(1+t')}\ \longrightarrow\ 0 .                  \tag{4}
$$
Meanwhile the alternating norm of $b'$ is unchanged and its one-step loss is $B(1+t')$. Its hard-end moment $\int(s^{-1}-s)\,d\nu_{b'}=4B/a'$ is no greater than the original $4B/a$. This is a comparison of spectral numbers only. It does not realize the polynomial derivative formula of [FK34](fock34.md) or its hypotheses. The slab inverse moment contributed by (4) is its displayed value divided by $1-t'$.

## A spatial two-point model with the Maxwell comparison

Here one can additionally impose spatial monotonicity and local covariance approximation for the two original scalar marks. Start from the three-color exact-form Gaussian on $\mathbb Z\times(\mathbb Z/n)^3$ with even $n$. Its face field has covariance $dd^*\Delta^{-1}$ per color at nonzero four-momentum, using continuous temporal frequency. A face action is half the squared three-color field, centered. Use $F$ equal to one quarter of the sum on the 24 faces of a four-cube as in [SC33](scalar33.md), and $b_{\rm sp}$ equal to one half of the sum on the six faces of a spatial cube. At spatial momentum zero each spatial face then counts once in the slice sum and with half weight at each end of the slab. Use spatial Fourier normalization $n^{-3/2}$.

For clarity, the following facts about this reference justify the comparison.

* It can be obtained by starting with independent real colors on links, weight proportional to $\exp[-(\|dA\|^2+\mu^2\|A\|^2)/2]$ on finite circles. Take the time limit first and then $\mu\downarrow0$ for the curl. The bounded covariance multipliers converge almost everywhere to the stated projection. Reading any axis as time, the integral over crossing potentials gives a positive convolution kernel in the difference of the two transverse configurations, since integrating a Gaussian in $Y-X-d_{\perp}A_0$ against a massive Gaussian produces a Gaussian convolution. Include the two transverse half weights. Reversal preserves each real cube mark when this axis is spatial. Hence the argument of S18 gives matrix monotonicity in each spatial cosine, by testing every linear combination at fixed other frequencies. The complex relative phase for a time half-step is fixed during this test. Equivalently use the nonnegative lag trace in that spatial axis and its finite cosine sum. The positive matrix inequalities pass to the limit against continuous nonnegative temporal test functions by convergence of finite lag covariances, then pointwise by continuity. For fixed $n$ the limiting correlations have summable time tails by the modes below.
* In each nonzero spatial momentum the spatial link space splits into the two directions perpendicular to the gradient and one parallel direction. The perpendicular coordinate has quadratic action $\sum_j[(X_{j+1}-X_j)^2+qX_j^2]/2$, $q=4\sum_{i=1}^3\sin^2(p_i/2)$. The time-like curvature on the parallel component is white with variance one, since the temporal potential removes the parallel spatial gradient from the curl energy (or use the exact projection on that component). At spatial momentum zero the three time-like components are white and spatial curvature vanishes. These independent real coordinates follow also by choosing a real orthonormal spatial basis, pairing conjugate momenta. At external spatial momentum zero Parseval thus gives $n^{-3}$ times a sum of independent oscillator covariance matrices for $(F,b_{\rm sp})$, using (1) with $b$ multiplied by $q/(q+2)$. Each white curvature contributes only $c$ in the $FF$ slot. There are three real components per spatial site per color counting the oscillators and white curvatures together, so the susceptibility is $9/2$.
* At bounded or growing lags with spatial displacement $|x|_\infty\le n/4$, the face covariance differs from the infinite-lattice one by $O(n^{-4})$. Indeed sum its spatial aliases using the [W10](ward10.md) bound $C(1+|(l,x)|)^{-4}$ for the infinite-lattice Green differences. This absolutely convergent spatial series gives the periodic sampling also at spatial frequency zero, since the temporal Fourier coefficient of the projection is continuous in spatial momentum by bounded convergence in temporal frequency. Wick's formula gives the same error for the two cube covariances, with the margin reduced by a fixed number of links if necessary.

Keep all nonzero external spatial frequencies unchanged. At external spatial zero replace every transverse oscillator as above with $1-t'=(1-t)/n$, leaving the white channels unchanged. Equation (3), conjugated by the diagonal spatial rescaling and summed, adds a positive semidefinite matrix at spatial zero at every temporal frequency. Thus the joint spatial monotonicity remains true. This is a stationary two-point model. For example one can retain the nonzero spatial Fourier series of the original centered marks and use an independent replacement at zero. Their cross covariances vanish by spatial translation symmetry. At zero the replacement has its own explicit positive transfer and symmetric slab construction. No identification of these new marks as local functions of the old field is made.

The local covariance perturbation is $O(n^{-2})$ uniformly in the time lag. To see this, write $w=q/(q+2)$. The unmodified slice variance per transverse coordinate is $w^2 B(1+t)/(1-t)=q/[2(q+4)]$, bounded uniformly. The new variance is at most $2n$ times this. The $FF$ variance is bounded by $c$ in either case, since (1) has that frequency maximum. Cauchy bounds the mixed entries as well. Summing the $O(n^3)$ internal coordinates with factor $n^{-3}$ leaves at most $O(n)$ at the modified spatial frequency. Spatial Fourier inversion at that one frequency supplies a further factor $n^{-3}$. In particular this change is within $O(\lambda^{-5/4})$ at $n\ge1024\lambda^{5/8}$, including the comparison radius of DA33. The alternating slice covariance is unchanged at every spatial frequency. The susceptibility remains exactly $9/2$. By (4) the cut norm squared of the fine constant of $F'$ is $O(n^{-3})$ since $B(1-t)^3$ is bounded uniformly. White terms have zero cut prediction.

This last example imposes two scalar covariance comparisons and spatial matrix monotonicity. It does not impose the Wilson conditional laws, estimates on arbitrary products or an actual pressure derivative, and gives no counterexample to the Wilson cut-floor question. The microscopic Gaussian was used for second moments and for the unmodified Fourier components only. The [finite diagnostic](plateau34.py) checks the determinant, independent autoregressive realization, score equations, hard end and decay. Run `python3 -E plateau34.py`. Source scope is the [current cycle](sources34.md), SC33, [AP34](alternating34.md) and FK34. No independent or formal verification.

Separate reader and integrating lead, both OpenAI GPT-6.3 Astra at max. The lead examined the determinant and zero-momentum calculation and reran the finite diagnostic.
