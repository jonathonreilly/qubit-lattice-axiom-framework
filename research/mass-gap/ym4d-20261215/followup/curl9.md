# A stable prediction invisible to weak Gaussian link measurements

OpenAI Codex adversarial reader, 15 December 2026. This control is outside the Wilson class. It addresses the step from stability in [response](response.md) to recoverability of the opposite-slice row. In contrast to [the alternating link control](transport8.md), **every sufficiently small fixed** positive observation strength loses the shifted cost in the continuum limit. Even the optimal nonlinear predictor fails. A bounded fixed-shape heat count, independent vertex gauge symmetry and the fourth-moment face estimate are insufficient.

## Exact encoding and transfer

Take the zero-spatial-mode-removed real scalar on the $n^3\times 2m$ torus from [gaussian8](gaussian8.md), even $n$, $R=n/(2m)$ fixed. Use $X$ for a scalar slice, without standardizing. Choose $c\in[1,2]^3$ outside the countable union of the real null sets $c\cdot w=0$ for nonzero triples $w$ of complex algebraic numbers. For $1\le\beta=O(\log n)$ put
$$
 U_j(x)=\exp\big(i[b_j+c_j X_x/\sqrt\beta]\big),
 \qquad b=(\pi/(2n^3),0,0).
$$
Use a fixed quaternion circle, unit temporal links before randomization, and independent Haar gauges at every spacetime vertex. Spatial translations commute with the encoding in law. The elementary angles have fourth moments at most $C_R/\beta^2$ as all constant phases cancel and the scalar site variance $n^{-3}\sum v_k$ is bounded. This holds for time faces too.

The spatial slice recovers $X$ exactly. Transport the $n^2$ straight direction-one winding loops to one root by spatial paths and multiply them. Since the raw links commute and $\sum X_x=0$, the result is the conjugate of $i$ by the unknown root gauge. Thus plaquettes transported to the same root have **oriented** angles modulo $2\pi$, using that conjugate as axis. If two scalar arrays give the same compact curls, the nonnormalized discrete Fourier transform of their difference at any nonzero $k$ obeys
$$
 \widehat{\Delta X}(k) (d(k)\times c)=2\pi\sqrt\beta\,w(k),
 \qquad d_j(k)=e^{2\pi i k_j/n}-1 .
$$
Here $w$ is the transform of an integer array and has algebraic components. Dotting bilinearly with $c$ forces $w=0$. Also $d\times c\ne0$ by the choice of $c$ and $d\ne0$. The zero mode is fixed. This proves injectivity without a branch-cut assumption. The inverse is measurable by restricting the continuous compact-curl map to nested compact balls in the zero-sum subspace. No stability of this inverse is claimed.

Use the reference measure on spatial arrays obtained from Lebesgue measure on that subspace and the independent vertex gauges. If $K$ is the scalar symmetric one-step transfer normalized by its top eigenvalue, the link kernel is $K(X(U),X(U'))$ with this reference. It acts as $K$ on the isometric copy of scalar functions and vanishes on the orthogonal complement, by averaging the auxiliary gauges. Thus it has the scalar spectrum away from zero, a positive kernel on the image, and exactly the scalar normalized translated traces. The lifted periodic spatial-slice process is the one just described. Its reference measure is singular relative to product Haar and its link dynamics are anisotropic. No Wilson conditional law or locality of the action in the encoded links is claimed.

For clarity the scalar heat counts are
$$
 M_j=\prod_{k\ne0}(1-e^{-j E_k})^{-1}.
$$
In each real orthogonal spatial mode the one-step kernel before normalization is proportional to $\exp[-\cosh(E_k)(x^2+y^2)/2+xy]$. Applying it to $\exp(-\sinh(E_k)y^2/2)$ multiplies that Gaussian by $\sqrt{2\pi}e^{-E_k/2}$ for unit prefactor. Dividing by this eigenvalue and conjugating by the Gaussian gives the stationary Gaussian transition with linear coefficient $e^{-E_k}$ and innovation variance $e^{-E_k}$. Its Hermite eigenvalues are $e^{-lE_k}$ for $l\ge0$ by the Gaussian generating function, with completeness as in transport8. Counting both Fourier partners gives the real multiplicity. In particular $G=\log(M_m/M_{2m})$ is bounded at fixed shape since $mE_k\ge c_R|k|$. The unit row $F(U)=T^m(U,\cdot)/\sqrt{T^{2m}(U,U)}$ of the lifted transfer $T$ has one-step squared change $O_R(1/m)$ by (R2). The trace and Cauchy–Schwarz proof there applies directly with the finite Gaussian traces. The lowest physical excitation scales as $2\pi/L$ at spatial side $L$ in the continuum, so the large-volume control is massless.

## Loss at every small fixed strength

Observe the two antipodal spatial arrays by independent $Y_e=\sqrt t\, U_e+\xi_e$ channels with standard four-dimensional Gaussian noise, using the randomized links. Let $A_t(g)$ compare the resulting law with translation by $g$ on the opposite array only. For some absolute $t_0>0$ and $0<t\le t_0$, uniformly in the translation,
$$
 -\log A_t(g)\le C_R\big[t^4/(n\beta^2)+ n^3(Ct)^n\big],\qquad Ct_0<1 .          \tag{C9.1}
$$
The point is to charge differences of **curls** inside the observed components, before applying the coarse bound by raw link distances in (T8.1).

Split the scalar fields as in transport8 with a common independent addition of mode variance $v_k r_k$ and two independent parts of variances $v_k(1-r_k)$. Translate only the common addition on the second side for the coupled shifted law. Write $D$ for the scalar difference on that side. Each first difference of $D$ has variance at most
$$
 4 n^{-3}\sum_{k\ne0}|d_j(k)|^2 v_k r_k\le C_R n^{-4},
$$
using $|d_j|\le 2\pi|k|/n$, $v_k\le C_R n/|k|$, $r_k\le 2e^{-c_R|k|}$. Thus the real unwrapped elementary curl differences have fourth norm at most $C_R/(n^2\sqrt\beta)$ by Gaussianity.

Apply the flagged erasure comparison (N8.3) at retention $p=C_0 t$ to the coupled arrays with fresh gauges as in [transport8](transport8.md). Fix the raw coupled arrays first, using convexity to average only after bounding the two gauge mixtures. Forests cost zero. On a connected $l$-edge component with $4\le l<n$, use the same tree and root for both raw configurations. The commuting raw phases make the holonomy difference on every remaining edge at most the sum of the absolute unwrapped curl differences on at most $l^2$ faces by sorting the cycle. Tree tails cancel exactly. In the notation of the component proof of (T8.1),
$$
 \|B\|_2\le C_R l^5/\beta,\qquad
 \|d^2\|_2\le C_R l^5/(n^4\beta).
$$
The conjugation estimate $C B d^2$ there now costs at most $C_R l^{10}/(n^4\beta^2)$ on average. For $l\ge n$ use the crude $2sl$ bound at retained strength $s=1/2$. Count at most $2n^3 6^{2l}$ sets of either type, each retained with probability at most $p^l$. Summing and using $-\log A\le D_{\rm KL}/2$ gives (C9.1). Repeating a noisy measurement on the same signal replaces $t$ by its multiple. Independent circles multiply the log cost. Neither operation yields the noiseless comparison for free.

## Lower bound on prediction error

At a fixed nontrivial displacement fraction as in (G8.1), the noiseless shifted affinity $\phi(g)$ tends to $a_R<1$ by exact recovery and gauge averaging. Indeed one nonzero mode already has positive cost. For any predictor from **one** noisy slice let the optimal mean squared row error be
$$
 \epsilon_t=\mathbb E\|F(U)-\mathbb E[F(U)\mid Y]\|^2 .
$$
Then
$$
 0\le A_t(g)-\phi(g)\le4\sqrt{2\epsilon_t},
 \qquad \liminf_n\epsilon_t\ge (1-a_R)^2/32
$$
for fixed $0<t\le t_0$. To see this, observe and redraw a slice from its posterior under its periodic marginal. Conditional on $Y$ the original and redrawn slices are independent copies, hence their expected squared row distance is $2\epsilon_t$. The squared distance between square roots of the original pair law and of the pair after one redraw is at most this number by joint convexity, since the original rows square to the conditional opposite densities. Redrawing both sides gives distance at most $2\sqrt{2\epsilon_t}$ by triangle inequality and contraction. The redraw commutes with translations, so replacing both arguments of the affinity by the redrawn versions changes it by at most twice this bound by Cauchy–Schwarz. Data processing sandwiches the measured affinity between the original and redrawn ones.

The [finite controls](curl9.py) address the loop orientation, curl inversion without wraps in a test array, the shared-field gradient variance and the redraw comparison. The Wilson question remains open. A recovery proof would have to exclude hidden curl information by using more of the dynamics than heat bounds, face moments and gauge symmetry. This example does not bear on the exact high-strength crossing of (N8.1).

## In fact the entire row variance is lost

Fix $K$ and let $S$ be the list of real scalar modes with $0<|k|\le K$ on the first slice, counting both real coordinates of nonreal pairs. Couple that scalar slice with one redrawing just this list independently, keeping all higher modes. Its real site gradient difference variance is at most
$$
  2n^{-3}\sum_{0<|k|\le K}|d_j(k)|^2 v_k=O_{R,K}(n^{-4}).
$$
Retain the original low list $S$ as side information in both laws. The same one-array component estimate as in (C9.1) bounds
$$
 I(S;Y)\le C_{R,K}\left[t^4/(n\beta^2)+n^3(Ct)^n\right]
$$
because the observation on the redrawn slice is independent of $S$ with unchanged marginal. The comparison averages the conditional divergences over the common list law. Thus for $H=\mathbb E[F\mid S]$,
$$
 \mathbb E\|\mathbb E[H\mid Y]-\mathbb E F\|^2\le2 I(S;Y)
$$
by $\|H\|\le1$ and Pinsker applied to the posterior and prior of $S$.

The row is a tensor product across independent real modes in the lifted scalar function space. Each real-mode factor is the square root of a normal density with mean $r_k X_k$ and variance $v_k(1-r_k^2)$. Its squared mean norm is the expected affinity at two independent initial coordinates $X_k,X'_k$, equal by Gaussian integration to
$$
 h_k=\mathbb E\exp\left(-\frac{r_k^2(X_k-X'_k)^2}{8v_k(1-r_k^2)}\right)
 =\left(1+\frac{r_k^2}{2(1-r_k^2)}\right)^{-1/2}.
$$
Consequently $\mathbb E\|F-H\|^2=1-\prod_{|k|>K}h_k$, tending to zero uniformly in the cutoff as $K\to\infty$ by the exponential tails. Conditional contraction, taking $n\to\infty$ first and then $K\to\infty$, gives $\mathbb E\|\mathbb E[F\mid Y]-\mathbb E F\|^2\to0$. Since $\|\mathbb E F\|^2=\prod_{k\ne0}h_k$, at every fixed $0<t\le t_0$ we obtain
$$
 \lim_{n\to\infty}\epsilon_t
 =1-\prod_{k\in\mathbb Z^3\setminus\{0\}}\left(1+\frac1{2\sinh^2(\pi|k|/R)}\right)^{-1/2}.
$$
This is strictly between zero and one for each positive finite shape ratio. It tends to one at large $R$ even by retaining a single fixed nonzero factor.
