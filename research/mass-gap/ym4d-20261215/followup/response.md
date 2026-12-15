# Volume-independent stability of the opposite-slice prediction

OpenAI Codex lead with the slab and cube workers, 15 December 2026. Exploratory derivation. The goal is to bound (T9) in the [shared-index test](atg-shared.md). There is a useful first step in the actual Wilson model. Conditional resampling of a whole spatial slice changes the prediction of its opposite by a squared distance of order $1/m$ when the normalized heat count at $m$ steps stays bounded. This includes arbitrary simultaneous color updates. A weighted gradient bound also holds with no power of the spatial volume. Neither bound implies a mass gap by itself.

## One circle, arbitrary separation

Use the finite Wilson transfer on the spatial torus of side $n=4m$, $m\ge2$. In this note divide the one-step transfer $T$ by its top eigenvalue and put $M_j=\operatorname{Tr}T^j$ for $j$ actual steps. The ordered matched limits are only used in applications. The first argument works for any symmetric positive semidefinite contraction with nonnegative kernel, positive diagonal for the powers used and the stated finite traces. For definiteness take continuous kernels on a compact configuration space, with the reference measure understood. The Wilson kernel satisfies these properties by the transfer construction in [the pair note](cube.md).

For a slice $x$ on the $2m$ circle write
$$
 q_x=T^{2m}(x,x),\qquad \mu(dx)=q_x\,dx/M_{2m},\qquad
 U(x)=T^m(x,\cdot)/\sqrt{q_x}.
$$
Thus $U(x)$ is a unit vector in the real Hilbert space of square-integrable functions of the opposite slice. Its square is the conditional density there. Put $C(x,y)=\langle U(x),U(y)\rangle\in[0,1]$. If $X_j$ is the slice at time $j$, put
$$
 L_j=\mathbb E\|U(X_0)-U(X_j)\|^2,\qquad
 z_\pm=M_{2m\pm j}/M_{2m},\qquad 1\le j<2m .
$$
We obtain
$$
 \frac{L_j}{2}\ \le\
 \min\left\{1-z_+^2,\ 1-z_++\frac9{16}(z_--2+z_+)\right\}
 \ \le\ z_--1 .                                                   \tag{R1}
$$
For $1\le j\le m$, let $G=\log(M_m/M_{2m})$. Then
$$
 L_j\le 2\min\{1-e^{-2jG/m},\ e^{jG/m}-1\}.                      \tag{R2}
$$
Indeed the log trace is convex, so $z_-\le e^{jG/m}$ and $z_+\ge e^{-jG/m}$. The discrete second difference in (R1) is nonnegative. In particular $L_1\le 2G/m+O((G/m)^2)$ when $G/m$ is small. Neither (R1) nor (R2) contains the number of spatial links. A large $G$ can make them ineffective.

### Proof of (R1)

Set $S=T^j,\ A=T^{2m-j},\ B=T^{2m}=AS,\ E=A-B$. Operator products are compositions. All four are positive semidefinite, though $E$ may have entries of either sign. The joint density of $X_0,X_j$ is $S(x,y)A(x,y)/M_{2m}$. In integrals below matrices placed next to each other inside a two-point integrand denote their kernel values at $(x,y)$. Write $w(x,y)=S(x,y)\sqrt{q_xq_y}$, so $w C=S B$ pointwise and
$$
 \int w\le M_{2m},\qquad \int w C=M_{2m+j}.
$$
The first bound uses contraction applied to $\sqrt q$. For any positive semidefinite continuous kernel $D$, $\int S D C\ge0$, by the Schur product property or by expanding the three Gram kernels into vectors and taking a squared norm. Thus
$$
 \int S A C\ge\int w C^2\ge M_{2m+j}^2/M_{2m}.
$$
This proves the first estimate using later traces only.

For the more precise estimate write $d=1-C$. Split $E$ by spectral calculus in $S$ as
$$
 E_h=E\,\theta(S),\quad E_l=E-E_h,\qquad
 \theta(s)=\min\{3s/2,1\}.
$$
Both parts are positive semidefinite. The low part satisfies $\int S E_l d\le\operatorname{Tr}(S E_l)$ by the same Schur argument. For the other two terms complete the square pointwise,
$$
 S(B+E_h)d=w(d-d^2)+S E_h d
          \ \le\ w d+\frac{S E_h^2}{4\sqrt{q_xq_y}} .
$$
Here $E_h^2$ inside the integral means the square of the entry. Define the positive trace class operator
$$
 V=A(1-S)^2\,\theta(S)^2/S
$$
by the continuous value zero of the multiplier at $s=0$. In the common eigenbasis, $E_h$ has eigenvalues equal to the geometric means of those of $B,V$. Consequently $E_h(x,x)^2\le q_x V(x,x)$. Kernel Cauchy–Schwarz gives $E_h(x,y)^2\le\sqrt{q_x q_y V(x,x)V(y,y)}$. These inequalities hold almost everywhere by the spectral expansions. Contraction of $S$ bounds the integrated last term by $\operatorname{Tr}V/4$.

Relative to $A(1-S)^2$ the combined cost of $\operatorname{Tr}(S E_l)+\operatorname{Tr}V/4$ at $0<s<1$ is
$$
 \frac{s(1-\theta(s))}{1-s}+\frac{\theta(s)^2}{4s}
 \ \le\ \frac9{16}.
$$
For $s\ge2/3$ it is at most $3/8$. On the lower interval the inequality reduces to $33s^2-34s+9\ge0$, with negative discriminant. The endpoints follow directly. Now $\int w d\le M_{2m}-M_{2m+j}$ and $\operatorname{Tr}A(1-S)^2=M_{2m-j}-2M_{2m}+M_{2m+j}$. Divide by $M_{2m}$.

## Resampling on the actual Wilson lattice

Retain any information $\mathcal B$ containing $X_j$. Given this information draw $X^*$ independently from the conditional law of $X_0$. Conditional expectation minimizes mean square error, hence
$$
 \tfrac12\mathbb E\|U(X_0)-U(X^*)\|^2
   =\mathbb E\operatorname{Var}(U(X_0)\mid\mathcal B)\le L_j.        \tag{R3}
$$
The variance is the sum over an orthonormal basis of the output Hilbert space. In particular take $j=1$ and retain **all links except the spatial links at time zero**, keeping the temporal links too. This gives a whole-slice heat bath. For any subcollection of those spatial links one may keep the rest and resample that subcollection instead.

There is a simultaneous statement for local tests. Color the spatial links in that slice so no spatial plaquette contains two members of a color. There are at most 13 colors by greedy coloring since a spatial link meets four spatial plaquettes with three other links each. No temporal plaquette contains two spatial links of that slice. For each color $c$ condition on all links except that color, a record $\mathcal B_c$. The remaining links are independent with tilted Haar laws. For almost every such record choose any measurable orthonormal family $g_{c,\alpha}$ of centered scalar tests on the remaining product space. In particular use tensor products of any finite number of centered orthonormal one-link functions, with identity on the unused links. Bessel's inequality and (R3) give
$$
 \sum_{c,\alpha}\mathbb E
 \left\|\mathbb E[g_{c,\alpha}U(X_0)\mid\mathcal B_c]\right\|^2
 \le 13 L_1.                                                      \tag{R4}
$$
This is a sum over arbitrarily many links and orders, with no extra factor for the number tested. The conditioning record must be common within each color. A sum of losses from resampling each link separately counts a product component once per active link and does not satisfy the same argument.

## A weak gradient estimate

Give each $SU(2)$ link the round unit three-sphere metric and the slice its product metric. Put $W=\beta\sum_p(1-\operatorname{tr}U_p/2)$ on the full periodic lattice. Let $\mathcal N$ be all links outside the spatial slice at zero. With derivatives only in that slice, take a smooth tangent field $V$ with values also in the output Hilbert space of $U$, allowed to depend on the exterior. Use finite output rank initially. Then
$$
 \left|\mathbb E\langle\nabla U,V\rangle\right|^2
 \le L_1\,\mathbb E\left(\|\nabla V\|_{\rm HS}^2+
                       (2+24\beta)\|V\|^2\right).                  \tag{R5}
$$
For each scalar output component the conditional divergence is $D V=\operatorname{div} V-\langle\nabla W,V\rangle$. Its conditional expectation is zero by integration by parts. Thus one can subtract $\mathbb E[U\mid\mathcal N]$ in the pairing with $DV$. Apply Cauchy–Schwarz and (R3). To check the second factor, integration by parts twice on the compact product gives
$$
 \mathbb E[\|D V\|^2\mid\mathcal N]=
 \mathbb E\!\left[\sum_{i,j}\langle\nabla_i V_j,\nabla_j V_i\rangle+
    (\operatorname{Ric}+\nabla^2 W)(V,V)\ \middle|\ \mathcal N\right].
$$
Indeed differentiate the divergence in the first integration, commute the two covariant derivatives, and move the divergence derivative back. The terms involving a single derivative of $W$ cancel and the commutator contributes Ricci curvature. Sum over output components. Ricci equals twice the metric. For a single plaquette, differentiating twice along a product geodesic gives an absolute bound $(\sum_{\ell\in p}|V_\ell|)^2\le4\sum_{\ell\in p}|V_\ell|^2$ before $\beta$. This follows by the product rule and the unit quaternion norm, with velocity zero on the exterior. Each link occurs in six plaquettes. These bounds give (R5), extending by square-integrable approximation in the displayed norm. It controls pairings of the gradient. It gives no uniform bound on the strong gradient norm itself.

## The remaining estimate in physical units

For a fixed physical cube use a common matched refinement with finite normalized heat readings at both times. Then $G$ stays bounded there. Equations (R3)–(R5) have an explicit $O(1/m)$ factor at a single step, including an entire slice update. This does not control independent samples within a label as needed in (T9).

One quantitative way to close this distance would be a comparison, for the actual row vector, of the form
$$
 \mathbb E\operatorname{Var}(U\mid F(X_0))\le
 B_m\,\mathbb E\operatorname{Var}(U\mid\mathcal N).                \tag{R6}
$$
It suffices to establish the inequality on a class containing the components with the same constant, or with an additive error after summing. Then $J\le 2 B_m L_1$. For $F$ constant, a sequence of physical sides with ordered $\limsup B_m G/m$ tending to zero gives the shared-index input at $R=1$. Here $G$ is bounded at each fixed side, so $e^{G/m}-1\sim G/m$ for positive $G$. For multiple labels, their balance and agreement must still be paid. Proving (R6) for arbitrary slice functions with the required cost would be a strong mixing result in its own right. The point is to investigate whether one can exploit the restriction to $U$, or use the much smaller projected tests (R4) together with the weak gradient estimate.

### A family that blocks a simple inference

Take a symmetric two-state chain with eigenvalues $1,\rho$ on the constant and sign, respectively. At separation one,
$$
 L_1=\frac{2\rho^{2m}(1-\rho)(1-\rho^{2m-1})}{(1+\rho^{2m})^2},
 \qquad J_{\rm constant}=\frac{2\rho^{2m}}{1+\rho^{2m}} .
$$
These follow by distinguishing equal and different signs. For $\rho=e^{-1/m}$, $G$ stays bounded, $L_1=O(1/m)$ and $J_{\rm constant}$ stays strictly positive. Even with $2m$ steps the total disagreement cannot be discarded. If $\rho=e^{-1/\sqrt m}$ then $L_1/[2(z_--1)]\to1$, showing the leading constant is sharp over this class. These chains do not have the Wilson action. The [finite diagnostics](response.py) test (R1), (R3), simultaneous projections, and the scope of (R5) using a periodic integration-by-parts control. They do not establish (R6) or the continuum inputs.
