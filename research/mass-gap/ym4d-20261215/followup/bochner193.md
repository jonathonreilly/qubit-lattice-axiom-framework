# BG193. Even the pointwise inequality on invariant functions fails

Working continuation of [HC193 §2](curvature193.md). Keep (2) there and the period condition for the simultaneous color bounds. Let $\mathscr L=\Delta-\beta\langle\nabla H_d,\nabla\cdot\rangle$ on the product of link spheres, with $\Delta$ nonpositive. Write $\Gamma(F)=|\nabla F|^2$ and $\Gamma_2(F)=\tfrac12\mathscr L\Gamma(F)-\langle\nabla F,\nabla\mathscr LF\rangle$. With probability tending to one at the Wilson configuration $U$,
$$
  \inf_{\substack{F\ {\rm smooth,\ gauge\ invariant}\\ \Gamma(F)(U)>0}}
        \frac{\Gamma_2(F)(U)}{\Gamma(F)(U)}\le -c\beta.              \tag{1}
$$
This concerns a pointwise criterion. The function may depend on the point. For $d=3$ the operator uses just the spatial potential as in HC193.

**The inverse on color.** Write $D\omega=(\omega_x-\operatorname{Ad}(U_{xy})\omega_y)_{xy}$ in left velocities on the positive edges, and $L=D^*D$. On the simultaneous event of HC193, $\lambda=\min\operatorname{spec} L\ge c'/\log N$. For shortest side $n$,
$$
            \max_x\operatorname{Tr}(L^{-1})_{xx}
                       \le C_d(1+n^{-d}/\lambda)=O(1).            \tag{2}
$$
Indeed $e^{-tL}\le e^{-\lambda t/2}e^{-tL/2}$ as operators. The return block of the latter heat factor has norm at most the scalar walk return by the path expansion of CL193 and orthogonal transports. For a cycle of side $l$ that scalar factor is $l^{-1}\sum_{k=0}^{l-1}e^{-2t\sin^2(\pi k/l)}\le l^{-1}+C(1+t)^{-1/2}$, by the chord lower on sine and Gaussian summation. Multiply the $d$ factors, bound by $C_d(n^{-d}+(1+t)^{-d/2})$ and integrate with $e^{-\lambda t/2}$, using $d>2$. This diagonal estimate matters. The inverse operator norm alone can cost order $\log N$.

**Invariant test with controlled Hessian.** For any horizontal tangent $v$ at $U$ there is a smooth invariant $F$ with $\nabla F(U)=v$ and Hessian zero on pairs of horizontal vectors there. In fact the stabilizer consists precisely of the common central signs. A stabilizing vertex field has parallel imaginary parts, which vanish since $L>0$, and the remaining signs agree by connectedness. Divide the compact vertex gauge group by this kernel. For sufficiently small horizontal $z$, use coordinates
$$
                       (g,z)\longmapsto g\cdot\exp_U z .
$$
The differential at $(1,0)$ is invertible by orthogonal splitting. It remains invertible uniformly along $z=0$ by the isometric action and compactness. Injectivity for small $z$ follows too. Otherwise along shrinking radii take relative group elements of two coinciding images. A subsequential limit fixes $U$, hence equals identity in the effective group, contradicting local injectivity. In these coordinates take $\langle v,z\rangle$ times a smooth cutoff supported inside the radius and equal to one near zero, extending by zero. Radial geodesics give the required derivatives by polarization.

Let $\mathcal H$ denote this Hessian at $U$ as an operator. For a fixed infinitesimal gauge $\omega$ the corresponding vector field $K_\omega$ has link component $\omega_x U_e-U_e\omega_y$. Differentiating the identity $\langle\nabla F,K_\omega\rangle=0$ gives
$$
 \langle \mathcal H D\omega,Y\rangle
       =-\langle v,\nabla_Y K_\omega\rangle,\qquad
 |\mathcal H D\omega|^2\le
       2\sum_e |v_e|^2(|\omega_x|^2+|\omega_y|^2).
$$
Use ambient differentiation $\omega_x Y_e-Y_e\omega_y$ followed by tangential projection on each sphere. For an orthonormal basis $b_i$ of all vertex colors put $\omega_i=L^{-1/2}b_i$. The $D\omega_i$ form an orthonormal vertical basis. The horizontal block vanishes, so by symmetry
$$
 \|\mathcal H\|_{\rm HS}^2
 \le 2\sum_i|\mathcal H D\omega_i|^2
 \le 8\max_x\operatorname{Tr}(L^{-1})_{xx}\, |v|^2.               \tag{3}
$$

The Bochner identity gives $\Gamma_2(F)=\|\mathcal H\|_{\rm HS}^2+(\operatorname{Ric}+\beta\operatorname{Hess}H_d)(v,v)$. In a normal orthonormal frame differentiating the squared gradient gives the Hessian square and the trace of the second covariant derivative of the gradient against $v$. Commuting that trace with the gradient adds Ricci, and differentiating the drift leaves just the potential Hessian. Apply (2)–(3) to a negative horizontal direction of HC193 to prove (1). The same argument works on its deterministic field along periods with $n^{-d}/\sin^2\theta$ bounded and $\beta\sin^2\theta\to\infty$, with upper $-c\beta\sin^2\theta$. Neither statement gives one function with negative integrated $\Gamma_2$, nor a failure of a Poincaré inequality. [Finite projection controls](bochner193.py). No independent check.
