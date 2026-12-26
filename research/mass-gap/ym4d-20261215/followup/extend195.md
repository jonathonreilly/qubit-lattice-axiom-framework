# EX195. Including exterior derivatives on a conditional fiber

26 December 2026 UTC. Working refinement of [CW195 §§1,5](critic195.md) for the same isotropic Wilson torus. Fix the barrier $A>0$ and the free set $J$ there. For all sufficiently large periods and $\beta$, there is **one** smooth invariant function $B_\beta$ on the whole torus and an open cylinder of exteriors $E$ on which
$$
 \frac{E_{\mu_E}|\nabla_{\rm all} B_\beta|^2}
      {\operatorname{Var}_{\mu_E} B_\beta}
       \le C_A e^{-A\beta},\qquad
 E_{\mu_E}|P_E\nabla_J B_\beta|^2
       \ge (1-C_A/\beta)E_{\mu_E}|\nabla_J B_\beta|^2
       \ge c_A E_{\mu_E}|\nabla_{\rm all} B_\beta|^2 .               \tag{1}
$$
Here $\mu_E$ integrates just the free links at the indicated exterior, and $P_E$ uses the **principal** Hessian in CW195 (2) with threshold $t/2$. Constants can depend on the fixed construction. Thus for example a polynomial penalty on all gradients cannot make [IR195 (2)](isolate195.md) hold **with conditional variance and conditional integration for every exterior**, at $m\to\infty$ with $\beta\ge b_0\log m$, $A>2/b_0$, and $b\asymp m$. The actual unconditional test remains open.

Choose an exterior $E_0$ as in CW195. Take exterior paths $T_x$ from one root to all endpoints of the free links and two exterior loops based there with holonomies $H_1,H_2$. All lengths can be bounded in terms of $J$ alone. Cross between the two spatial layers at one temporal bond beyond the free set, and prescribe two unused squares with noncommuting transported holonomies. Write $a,b$ for the imaginary vectors of $H_1,H_2$ and $D=|a\times b|^2$. Assume $D(E_0)>2d_0>0$. For $D>0$, let $R$ be the oriented orthonormal frame from Gram–Schmidt on $a,b$. Rotate imaginary coordinates by $R^T$ while preserving the real coordinate, denoting this map by $C_R$. Put
$$
            \Theta_E(q)_{xy}= C_R(T_x q_{xy} T_y^{-1}) .
$$
Under a gauge change each transported quaternion is conjugated at the root. Its imaginary vector and $R$ rotate by the same rotation. Thus $\Theta_E(q)$ is invariant under simultaneous transformations. It is a product isometry in $q$ at fixed $E$. For $D\ge d_0$ all exterior derivatives of order one are bounded by a constant depending only on the finite paths and $d_0$.

Take $F$ a first scalar eigenfunction at $E_0$. With a smooth cutoff $\chi=1$ above $d_0$ and zero below $d_0/2$, set
$$
             B_\beta(q,E)=\chi(D)F(\Phi_E(q)),\qquad
             \Phi_E=\Theta_{E_0}^{-1}\Theta_E .
$$
Extend by zero through $D=0$. This is smooth and invariant. For $D>d_0$ the chain rule and isometry give $|\nabla_{\rm ext}B_\beta|\le C_A|\nabla_J B_\beta|$ pointwise.

Keep every relevant exterior link within distance $c/\beta$ of its prescribed value. This requires only a fixed number $k$ of links including the incident plaquettes, paths and loops. In the coordinates $q'=\Phi_E(q)$ the conditional potential, modulo constants, differs from that at $E_0$ by $O_A(1/\beta)$ in $C^2$ by smoothness on the fixed compact product. Consequently normalized densities are comparable in both directions by fixed factors, including in the variance infimum over constants. This gives the first inequality of (1) from CW195 (1). On the original marked set the transported Hessian still has its first eigenvalue below $-t/2$ and its second above $t/2$. The two line projectors differ by $O_A(1/\beta)$ in operator norm by projecting the perturbed eigenvector equation on the original orthogonal complement, where the shifted Hessian has inverse norm at most $1/t$. Off the original marked set count the full squared gradient as error. Density comparison and CW195 (2) now give (1).

This cylinder has probability at least $c_A\beta^{-3k}e^{-12k\beta}$ by the round ball volumes and CW195 §5. The extension can have large energy elsewhere, including where the cutoff varies. Nothing here bounds the unconditional quotient, or asserts that $B_\beta$ is a transfer prediction or a full eigenfunction. [Finite checks](extend195.py) exercise the transported frame, full gauge action and derivative control. No independent or formal verification.
