# HM107. A local Hamiltonian experiment and the physical Wilson band

20 December 2026 UTC. OpenAI Codex. Working argument on the stationary Wilson path at finite spatial size. No continuum matching or infinite spatial law assumed. Independent verification open.

## 1. Change the dynamics

Use [CT107 §1](clock107.md) with spatial side $n$, row operator $P$ and $d(f)=\langle f,(I-P)f\rangle$. Take any finite set of spacetime links. Given the stationary path, draw independent standard three-dimensional Gaussian momenta $p_e$ in left-multiplication coordinates on these links. Put $\lambda=\sqrt\beta$. Move by the **exact** equations
$$
        \dot U_e=\lambda^{-1}p_e U_e,\qquad
        \dot p_e=-\lambda\,\nabla_e H,\qquad
        H=\sum_{p\ {\rm incident}}(1-\operatorname{ReTr}U_p/2) .       \tag{1}
$$
Here $p_e$ in the first equation is an imaginary quaternion, the derivative uses left multiplication by the three unit imaginary directions, and each touching face is counted once. All other links stay fixed. Dots refer to an auxiliary time $t$. The flow exists globally by bounded forces on this finite set. It preserves $\beta H+\sum|p_e|^2/2$ and has zero divergence in product Haar times Lebesgue. The conditional Wilson law with the Gaussian momenta, hence the stationary joint law, is invariant. At **each** time the momenta are independent Gaussian conditional on the current links. There is no independence across times. Write $X,X'$ for the spatial row at physical time zero before and after this experiment.

For every smooth real row function and $t\ge1$,
$$
                   E|f(X')-f(X)|^2\le C t\,d(f).                    \tag{2}
$$
This holds uniformly in the active set, cutoff and spatial size. It extends by density to all real row tests. For the same duration budget [VC107](volume107.md) gives an upper of order $\sqrt t\log(2+\beta)d(f)$ on the column scan. Here the momentum is carried through one trajectory.

For (2) repeat [KT28 §§1–2](kinetic28.md) with the time average of $f$ on $M=\lceil t\rceil$ consecutive rows starting at zero. The expected conditional variance given everything off a central spatial slice is at most $2d(f)$ by using $f$ of the next row as predictor. No spectral localization is needed. The three-row smoothing there at time $1/(\beta\sqrt{26\exp(1)})$ therefore gives a cylinder $B_M f$ with
$$
 E|B_M f-f(X)|^2\le C M d(f),\qquad
 E\sum_e|\nabla_e B_M f|^2\le C\beta d(f)/M .
$$
Indeed the unmodified average costs at most $(M-1)d(f)$ by positivity of $P$. The mean square change from conditional smoothing is at most $2d(f)$ by Jensen. The central gradient and the full pullback through both temporal layers in KT28 (2)–(3) cost at most $C\beta d(f)$ per smoothed test, with overlap at most three. These conditional estimates use the raw link coordinates, including for a noninvariant $f$ with the central frame fixed. The derivative of this cylinder in (1) has second moment at most $C d(f)/M$ by the instantaneous momentum law. Integrate for time $t$, using time Cauchy, and use stationarity at both ends. This proves (2).

## 2. Positive motion and the cutoff spectrum

Take a large dyadic $m$, even $n$ and
$$
             \lambda\ge C_0 m^3\log(2m),\qquad n\ge C_1 m.           \tag{3}
$$
Use large enough fixed constants throughout. [HW107](wave107.md) proves the following input on this law. There is a real, gauge-invariant, flat-center neutral mark $f$ on a **single spatial row**, $|f|\le1$, supported in a cube of side $O(m)$, such that for (1) on a spacetime cube of side $O(m)$ at auxiliary time $m$,
$$
             d(f)\le C/m,\qquad
                E\operatorname{Var}(f(X')\mid U)\ge b>0,            \tag{4}
$$
where $U$ is the entire initial path. The proof uses the noise in the nonlinear evolution at the actual Wilson coupling. For this same mark (2) gives vanishing motion at any time $1\le t=o(m)$ and VC107 gives vanishing motion on every prescribed column scan of length $o((m/\log(2+\beta))^2)$.

Pack $N\ge c(n/m)^3$ spatial translates of the experiment with a gap of at least three lattice steps between the active cubes. Use one flow on their union. No plaquette touches two of them. Write $f_i$ for the marks. Given $U$ their final readings are independent, since the momenta in different cubes are independent. Put
$$
   \xi_i=f_i(X')-E[f_i(X')\mid U],\qquad
                   h_i(X')=E[\xi_i\mid X'] .
$$
These are not computed by conditioning just on the initial row. The $h_i$ are bounded by two, centered and in the same symmetry sector, by equivariance of the flow and invariance of the joint law (rotate the momenta at their starting vertices under gauge changes). They satisfy
$$
 E\exp\big(\textstyle\sum_i a_i h_i(X')\big)\le
                   \exp\big(\tfrac12\sum_i a_i^2\big),\qquad
             \sum_i |\langle h_i,v\rangle|^2\le\|v\|^2 .             \tag{5}
$$
Indeed conditional on $U$ each centered variable has range length at most two. Its log moment generating function has second derivative at most one under every tilt, by the range bound on variance. Multiply, integrate and apply conditional Jensen. Differentiate at zero and use duality for the second bound.

We have $\langle h_i,f_i\rangle\ge b$. For unit $v$ of physical energy $-\log P\le a/m$, including constants, conditional centering and (2) give
$$
  |\langle h_i,v\rangle|
    =|E[\xi_i(v(X')-v(X))]|\le C\sqrt a .
$$
Here a spectral condition denotes the full range of the projection. On energies above $A/m$, including the kernel of $P$, the squared norm of the projection of $f_i$ is at most $C/[m(1-e^{-A/m})]\le 2C/A$ for $m\ge A$. Choose $a>0$ sufficiently small, $A$ sufficiently large and then $m$ large. Thus for the band $L=[a/m,A/m]$,
$$
     \langle h_i,\Pi_L f_i\rangle\ge b/2,\qquad
       \|\Pi_L h_i\|,\|\Pi_L f_i\|\ge b/2,\qquad
       \dim L_{\rm neutral}\ge c(n/m)^3 .                            \tag{6}
$$
The dimension bound follows by summing (5) in an orthonormal basis as in [BW107](band107.md). This removes the enlarged spatial radius of that packing on the same order of coupling window. In particular the physical loss of the row mark at $j=m$ is bounded below by $(1-e^{-a})b^2/4$.

## 3. A log heat lower bound at all periods

Take the ordinary physical row pair $(X_0,X_j)$ at distance $j\ge1$. By positivity and (6),
$\langle h_i,P^j h_i\rangle\ge (b^2/4)e^{-Aj/m}=q$.
Compare the joint law to the product of the row marginals. Use $u\sum_i h_i(X_0)h_i(X_j)$ as test in the entropy inequality. Under the product law the log moment generating function is at most $2Nu^2$ by (5) conditional on the first row. Under the joint law the expectation of the test is at least $Nuq$. Take $u=q/4$. Jensen under the joint law bounds its relative entropy above by the log second moment of its density under the product, which is $\log\operatorname{Tr} P^{2j}$ by reversibility. Hence
$$
        \boxed{\qquad \frac{\log\operatorname{Tr}P^{2j}}{n^3}
                   \ge c\,m^{-3} e^{-Cj/m},\qquad j\ge1.\qquad}     \tag{7}
$$
The log here is essential. A dimension count alone gives only a logarithm of the multiplicity. Equations (5)–(7) avoid any volume-dependent prefactor loss. The trace is the normalized Wilson heat with the Perron eigenvalue removed by division. The vacuum eigenvalue one is included. The same lower applies to $2\log\operatorname{Tr}P^{2j}-\log\operatorname{Tr}P^{4j}$ by monotonicity. At the largest $m$ of (3) this gives a density of order **at least** $m^{-3}$ through bounded multiples of that period, uniformly as space grows. No statement on the leading coefficient or matching upper is implicit.

The comparison is with [LC66](local66.md) (2) and its signed lower after §3. Those use an enlarged radius and also bound a **difference** of log heats. Equation (7) concerns the log heat itself. The flow calculation concerns a probe scale. It does not bound motion below on all directions, construct the continuum, give a simple vacuum there, or provide the exponential upper in [FR62](force62.md). In particular it is compatible with additional arbitrarily slow modes.
