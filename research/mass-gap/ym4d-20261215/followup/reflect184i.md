# RT184i. Reflected Wilson boxes and the missing transverse directions

23 December 2026 UTC. OpenAI Codex. Working proof. The price of deleting every spatial crossing in [FT183i](fourth183i.md) is too large for a short erasure. We keep all crossings. The small loss below counts two-dimensional boundary data **only at the frequencies being tested**. Both its sign and the cost of a temporal twist matter.

Use the ordinary isotropic Wilson SU(2) integral of [LA184i](aspect184i.md), with $t\asymp n$, $n\to\infty$,
$$
 \beta\ge n^{26+\epsilon},\quad
 L=\lceil n^3 J^2\rceil,\quad V=L^3,\quad M=8tV,\quad
 R=L/n,\quad N=R^3,\quad J=\log(2\beta),\quad\lambda=\sqrt\beta          \tag{1}
$$
for any fixed $\epsilon>0$. Use the ordered tree, scaled spatial logs $a$, transverse projection $\Pi$, free spatial modes and temporal root rotations of [RP183i §§2–3](pins183i.md). A box has $L$ **sites** in each spatial direction and a full time circle. Its row readings are $u=\Pi a$. Write $\mu=4\sinh^2(\omega/2)$ for a spatial eigenvalue, with $p=\pi d/L$, $0\le d_j<L$ and $m_d=(\#\{d_j>0\}-1)_+$ transverse polarizations before the three colours. Use one ordered orientation of the box, including the placement of its tree, then alternate mirror images in each direction.

## 1. A periodic comparison with no crossing price

For any bounded real mark $W$ on the internal links of one box, use its reflected copies, inverting reversed links. With $E$ the ordinary probability expectation,
$$
  \limsup_{s\to\infty}\frac{V}{s^3}\log E_{s,t}e^{\sum W}
          \le \tfrac18\log E_{2L,t}e^{\sum_{1}^{8}W}+O(J).            \tag{2}
$$
This also holds on every spatial side divisible by $2L$. For the raw integral on multiples, in one spatial direction group the marked slab between its first and last site planes into a kernel $B$ with half the ordinary plane weights at each end. Include its marks in full. Adjacent slabs are joined by the ordinary positive one-step transfer $T$ with the remaining half weights. Reversal gives $B^*$. For $2r$ slabs the trace is $\operatorname{Tr}(A A^*)^r$ with $A=T^{1/2}BT^{1/2}$, at most $(\operatorname{Tr} A A^*)^r$ by the eigenvalues. The kernels are bounded at fixed parameters. Repeat in each spatial direction. For a general side retain an even number of boxes per axis, leaving a fringe of width less than $2L$. Closing the core periodically and integrating the unused links changes log integral by $O_{\beta,n,L}(s^2)$, since only that many bounded faces are changed or added and Haar is probability. For the denominator use LA (4) on both sizes, valid by (1). This proves (2). No factor depending on the supremum of the mark enters the displayed error.

## 2. Row approximation on the small torus

Use the LA chart (7) on the $2L$ torus. Only marks invariant under vertex gauges and central wrap flips are used below. A central flip on a spatial cut is a vertex sign change inside each free box. A temporal flip disappears in the adjoint. Work in the chart gauge and put
$$
 z=\lambda Y,\quad X=\|z\|_\infty,\quad T_0=\lambda\|F^0\|_2,\quad
 \delta=(T_0/(\lambda\sqrt M))^{1/2}.
$$
Write $q$ for the constant links, $q^c$ for the commuting projection in LA, at per-link distance $\le C\delta$. In each box undo $q^c$ spatially by tree transport with root identity. Let $Pz$ denote the projection by $\Pi$ of the spatial part of $z$ in this flat frame. On reversed edges use the derivative of inversion, namely minus the inverse adjoint on left increments. The flat temporal root is $O=\operatorname{Ad}q^c_4$. For the transverse rows write
$$
  \|v\|_E^2=\sum_{\rm boxes,time}
   (\|\operatorname{curl}v_t\|^2+\|v_t-O v_{t+1}\|^2).
$$
The sum includes no crossings. For all eight boxes together, with $u^0$ the actual readings on the constant links alone,
$$
 \begin{split}
 u&=Pz+u^0+D,\qquad \|u^0\|_E\le C T_0,\\
 \|D\|_2^2&\le C\left[L^2\delta^2\|z\|_2^2+
                     \frac{L^5 M J}{\lambda^2} X^2\right].           \tag{3}
 \end{split}
$$
For a segment of rows transported into its starting frame along root links, use the corresponding flat powers of $O$ on both terms of the approximation and add $C n^2 L^2\delta^2 T_0^2$ to the squared error. One can use a fixed number of segments separately.

Here are details. A spatial tree loop for a single edge at $q$ encloses at most $CL$ faces. The temporal difference from the root, after spatial tree transport, uses the same number. Thus all corresponding scaled logs at $q$ are at most $CL T_0/\sqrt M$. In the linear curl and mixed differences at these roots the error from the actual scaled plaquettes has total norm at most $CL^2 T_0^2/(\lambda\sqrt M)$ by the product Taylor bound. Project the mixed difference to remove the temporal gradient. Replacing the constant root by $O$ adds at most $CL\delta T_0$. This proves the first bound, and also $\|u^0\|_2\le CL T_0$.

Interpolate the links by $\exp(\tau z/\lambda)q$, $0\le\tau\le1$. Throughout, the scaled face norm is $O(\sqrt{M J})$ by LA (7) and the same Taylor remainder used there. The spatial tree logs satisfy $\|a(\tau)\|_2\le C L^{3/2}\sqrt{M J}$ and $\max |a(\tau)|\le C\sqrt{L M J}$ by FT (2), summing the first bound over boxes. The rooted tree products $G_x$ are within $CL(\delta+X/\lambda)$ of the flat products, and $p_x=\lambda\dot G_x G_x^{-1}$ has length at most $CL X$. For an internal edge from $x$ to $y$ with tree value $U^g$ the scaled left derivative is
$$
          p_x+\operatorname{Ad}_{G_x}z_{\rm edge}
                     -\operatorname{Ad}_{U^g}p_y .
$$
For a reversed edge the increment uses its actual inverse adjoint, differing from the flat convention by $O((\delta+X/\lambda)|z_{\rm edge}|)$. In differentiating the scaled log and replacing the last adjoint by identity, the error per edge is at most $C|a(\tau)| L X/\lambda$. The gradient $p_x-p_y$ vanishes under $\Pi$. Integrating in $\tau$ costs in norm at most
$$
 C L(\delta+X/\lambda)\|z\|_2+C L^{5/2}\sqrt{MJ}\,X/\lambda .
$$
Use $\|z\|_2\le C L\sqrt{M J}$ for its second part. In transported coordinates root products differ from their flat values by $Cn(\delta+X/\lambda)$. Apply this to $Pz$ to get costs already included. For $u^0$ the extra cost is $C n L(\delta+X/\lambda)T_0$. The part involving $X$ is already covered. The additional term is $o(1)T_0^2$ even after multiplication by any fixed log power. In particular the transported form of (3) with flat transport is understood with this additional term.

A useful integration bound is as follows. Put $G_q$ for the normalized centered Gaussian on $S$ of precision $\|L_q z\|^2$ in LA. Under this law, or a centered Gaussian with at least a fixed positive multiple of its precision, the exponential of any fixed log power times the right side of the error estimate in (3), restricted to the chart, has integral at most
$$
                        \exp(o(1)(1+T_0^2)).                        \tag{4}
$$
This includes the additional transport term and the absolute action error in LA §3. Indeed $L^5 M J/\lambda^2$ beats inverse log powers, so use the Gaussian maximum tail there. For the other term the covariance has norm $O(L^2)$ and trace $O(M)$ by LA §2. The relative operator cost $C L^4\delta^2$ is at most $C L^4\sqrt J/\lambda$. The trace cost is at most $C L^2\sqrt M T_0/\lambda$. Both have power slack, the latter after extracting $T_0$. Use the Gaussian square integral and Cauchy. For a shifted Gaussian with mean of precision norm $O(T_0)$ the same assertion follows by splitting off the mean. Its maximum is $O(T_0)$ by LA (6). For this use the bounds are integrated on the original chart and only the dominating expressions extended.

## 3. Comparing the transverse covariances

Write $C$ for the covariance of $Pz$ at $q^c$, $C_f$ for the independent free boxes with precision $\|\cdot\|_E^2$, and $C_q$ for the covariance of $Pz$ at $q$. Then
$$
       (1-\eta)C\le C_q\le (1+\eta)C,\qquad
       0\le C\le C_f,\qquad \eta=C' L\delta .                         \tag{5}
$$
The first assertion follows by the symbol difference $O(\delta)$ and the singular value lower $c/L$. For the second, the flat curl energy dominates the box energy after dropping crossing faces and projecting off the temporal gradient. Apply the variational formula for the inverse quadratic form. The covariance $C$ may be singular.

Whiten by the free precision, so that $B=C_f^{-1/2} C C_f^{-1/2}\le I$. In each temporal Fourier component, in a common colour eigenbasis of $O$ and the spatial twists, the compression of $I-B$ to spatial modes $n\omega\le x$ has trace at most
$$
                             C'(1+Rx)^2 .                            \tag{6}
$$
Indeed impose zero tangential edges on the six exterior vertex planes in every box on this subspace of transverse fields. Each face restriction is a combination of at most $C'(1+Rx)^2$ transverse frequency pairs by the tensor sine and cosine bases of RP. For clarity, the two tangential indices remain unchanged upon restricting the normal coordinate. The constraints include every edge in a crossing plaquette internal to its own box. Extend by zero on crossing edges with zero temporal component. Undo the flat frames. Require also zero global mean for the links after undoing the frames, at bounded additional codimension. The flat full energy of this extension equals the box energy exactly, since all crossing curls vanish. Project the extension along flat covariant gradients onto the ordinary slice $S$ by solving the nonzero-frequency equation $d^*D_{q^c}\phi=d^*z$ from LA §2. This does not change any projected reading or the flat curvature. The operations preserve the temporal component in Fourier space and the colour eigenline. Thus the box vectors with these constraints lift without loss, and after free whitening their images saturate the contraction. Explicitly, if the contraction from full unit energy to free unit energy is $A$, a vector $y=A v$ with $\|v\|=\|y\|$ satisfies $A^*A v=v$, hence $B y=AA^*y=y$. Whitening maps the constrained subspace into the same frequency range with unchanged dimension. This proves (6). Spectral projection on a spatial band alone would give a volume bound here.

We record two trace consequences. Let $\mathcal W$ be the positive weight on a fixed number of specified rows, with scalar mode weights
$$
               C' k n^{-2}(1+n\omega)^a e^{-c n\omega}
$$
for fixed $a,c>0$. Using whitening to evaluate the traces,
$$
 \operatorname{Tr}\mathcal W C_f\le C'(k/n)N,\qquad
 \operatorname{Tr}\mathcal W(C_f-C)\le C'(k/n)R^2\log(2L).           \tag{7}
$$
Indeed at a dyadic band $x/2<n\omega\le x$ with $x\gtrsim1/R$ each temporal frequency contributes its inverse eigenvalue divided by $t$. Their sum, taking band suprema first, is at most $C'n(1+x^{-2})$ by summing $(x^2+j^2)^{-1}$ at the shifted integers, with the closest treated separately. Use the dimension $O((Rx)^3)$ or (6) respectively and sum, using the exponential at large $x$. The time Fourier blocks of $C$ are diagonal in these indices. The second bound loses a logarithm only below $x=1$.

For fixed $0<d<b$ on $d\le n\omega\le b$ the analogous bounds are $O(N)$ and $O(R^2)$ for squared norms of combinations of a bounded number of the following readings in the flat transported frame,
$$
      u_r/\sqrt n,\qquad
      (u_0-u_h)/\sqrt h,\qquad
      \sqrt h\,\mu\sum_{r<h} c_r u_r,
            \quad |c_r|\le 1,\quad 1\le h\le t.                     \tag{8}
$$
For the difference the sum of squared Fourier weights times inverse eigenvalues is bounded by $C'(n/h)\sum_{j\ge0}\min(1,h^2(1+j)^2/n^2)/(1+j^2)\le C'$. For the last expression it is at most $C'h^3/n^3$. These estimates also give bounded covariance norm by mode orthogonality. Arbitrary bounded matrices on the output of these readings preserve the trace bounds for their squares.

## 4. Paying for the twist

The Gaussian integration in LA supplies the factor $K(a^c)$ of CT (8), up to $\exp(o(1))$. With $J_t(O)$ the one-box normalization in RP,
$$
           K(a^c)\le C'\left(J_t(O)/J_t(I)\right)^8,\qquad
           K(a^c)\le C'\exp(-c N\|O^t-I\|_{\rm F}^2).                \tag{9}
$$
To verify this, remove the three spatial twists in the primed scalar determinant at log cost $O(1)$. Use the one-axis product in CT §3 as in AX (5). The temporal phase is fixed with absolute value at most $\pi+1/5$. For a nonzero transverse tuple the product change is bounded in log by $C'/(\cosh(c|j_\perp|)-1)$ since the spatial length is comparable to or larger than every other length and the twists stay uniformly inside $(-2\pi,2\pi)$. For the transverse zero tuple with the full zero index removed use the bounded second derivative sum over nonzero axial integers in CT. With just the time twist left, the zero spatial triple costs $O(1)$ by the same deleted-axis bound.

At any other spatial frequency on the periodic grid the negative log of the determinant ratio $K$ contributes
$$
             2\log\left(1+\frac{1-\cos\theta}{\cosh(t\omega)-1}\right),
$$
where $\theta$ is the adjoint winding angle. In the free box the corresponding negative log of $J_t(O)/J_t(I)$ has multiplier $m_d$ in place of 2. This follows by multiplying the three colour eigenvalues around the time circle, with a half power for the Gaussian density. The positive octant grid agrees **exactly** for side $2L$. If three entries of $d$ are positive, the eight sign choices pay $16=8m_d$. For two positive entries the four choices pay $8=8m_d$. For one the box costs zero. Frequencies with a Nyquist coordinate in the full grid only help. This proves the first bound. The modes on any fixed annulus of positive thickness give the second.

**Inputs and checks.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md). Also screened the lane and main plain research, open PRs and literature for reflected Gaussian comparisons, temporal holonomy and pressure. The reflected reduction is in the spirit of [Marek Biskup, §5.3](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf#page=44). All estimates here use the ordinary Wilson weight. Finite tests and independent review pending.
