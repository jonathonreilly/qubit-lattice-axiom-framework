# DF229. Even one instability away from a slow Wilson update

27 December 2026 UTC. Working argument on the ordinary tori and pinned boxes of [UD229](unstable229.md), four-dimensional isotropic pure Wilson SU(2), probability Haar, unit spheres, $\beta\ge1$, density proportional to $e^{-\beta V}$, $V=\sum(1-\operatorname{Tr}U_p/2)$. Keep all incident faces. At the charged link UD229 still allows one unstable direction. Away from it one can test the **first** eigenvalue in a much larger region. The number of possible locations enters only the exponentially small term.

## 1. Estimate

Let $r\ge2$ be an integer, with torus periods $>2r+2$ when applicable. For each free link $i$ choose any deterministic set $J_i$ of at most $K$ free links at maximum base distance at least $r$ from $i$. Empty sets impose no bad event. Use $g_i=h_i f$, $H=\sum h_i$, $D=\sum_i\|g_i\|^2$ as in [PC227](alternate227.md). For $\|Hf\|^2\le t D$, $0<a\le1$, and $B=\operatorname{Hess}V$, define
$$
 E_i=\left\{\lambda_{\min}(B_{J_i,J_i})\le-a
        \quad\text{or}\quad \max_{j\in J_i}|\nabla_j V|\ge a\right\}.
$$
With absolute constants $C,c$,
$$
 \boxed{\qquad
 \sum_i E\,1_{E_i}|g_i|^2
 \le e^{C a^{-2}\log(C/a)}
       \left(t+r^{-2}+ K e^{-c\beta a^3}\right)D .
 \qquad}                                                         \tag{1}
$$
This includes eigenvectors chosen after seeing the entire field and pins. The allowed link sets are specified in advance. The eigenvector may use **all** allowed links at once. Gauge invariance of $f$, AC228 and WS228 are unnecessary.

For $t=A_0/m^2$ and $\beta\ge b_0\log m$, $b_0>0$, take every free link at distances between $\lceil m^{\kappa/2}\rceil$ and $\lfloor m^\kappa\rfloor$. At each fixed $a$, any $0<\kappa<\min(1,c b_0a^3/5)$ gives $O_a((1+A_0)m^{-\kappa})D$ on the left, by $K=O(m^{4\kappa})$. Removing the outer size cutoff without paying for the possible locations is not justified.

## 2. A downhill rotation

For a set $J$ let $u$ be a smooth scalar and $X$ a deterministic unit direction in the product of invariant link frames supported in $J$. Its flow $\Phi_s$ consists of separate fixed rotations, preserves product Haar and follows unit speed geodesics. The bounds $\|B\|\le24$ and
$$
                 |X^2 V(\Phi_s U)-X^2 V(U)|\le C|s|
$$
are uniform. The latter follows by summing the third derivative bounds $(\sum_{i\in p}|X_i|)^3$ over faces, each link occurring six times and $\sum |X_i|^2=1$.

On $A_X=\{XV\le0,\ X^2 V\le-a/2\}$ at the initial field, the flow through length $l=c_0 a$ with fixed sufficiently small $c_0>0$ satisfies
$$
            V(\Phi_s U)\le V(U)-a s^2/8,\qquad 0\le s\le l .
$$
The same bound holds on $\{XV\le-a/2\}$ without any second derivative condition, using the norm bound and decreasing $c_0$. For either event $A$, change variables at each $s$ and use the fundamental theorem of calculus and Minkowski to obtain
$$
 \|1_A u\|
 \le e^{-\beta a l^2/16}\|u\|
       +\int_0^l e^{-\beta a s^2/16}\,ds\,\|Xu\| .
$$
The integral is at most $C/\sqrt{\beta a}$. Thus
$$
             E\,1_A |u|^2\le C e^{-c\beta a^3}\|u\|^2+
                       \frac{C}{\beta a}\|Xu\|^2 .                 \tag{2}
$$
This extends by approximation at fixed coupling and volume. All densities here are the actual normalized laws.

## 3. Count overlapping derivatives

If $\lambda_{\min}(B_{J,J})\le-a$, localize a lowest vector using the component partition in [NP194 (3)](patch194.md) of radius $L=\lceil C_0/\sqrt a\rceil$. Take the product of four tents over all lattice centers, dividing by the square root of the sum of their squares, constant under translation. Use cyclic distances on a torus and restrict the partition to $J$. Its squared differences summed over centers on a neighboring pair cost $O(L^{-2})$ by the Lipschitz bound and support count, even for short sides. On summing localized forms each off-diagonal coefficient changes by minus half the squared difference sum. Mixed blocks have norm at most one and there are at most 18 per link. Thus one piece has quotient at most $-3a/4$ for large $C_0$. Enlarge its support to $J$ intersected with the radius-$2L$ cube about a link of that piece.

At each possible anchor in $J$ a Euclidean $a/200$-net of the unit sphere of these components, with both signs, has size at most $N_a=\exp(Ca^{-2}\log(C/a))$ by disjoint half-radius ball comparison in dimension at most $C L^4$. Since $\|B\|\le24$, a net direction satisfies $X^2 V\le-a/2$. Choose the sign with $XV\le0$. Add the six signed coordinate directions per anchor for the force event since $1/\sqrt3>1/2$. The list is fixed in advance in invariant frames.

Sum (2) over the list. Each derivative square is bounded by the gradient square on its support. Each link incurs multiplicity at most $CL^4(N_a+6)$. Thus with $A_J=\sum_{j\in J}\nabla_j^*\nabla_j$,
$$
 E\,1_{\rm bad(J)}|u|^2
  \le e^{C a^{-2}\log(C/a)}
        \left(|J|e^{-c\beta a^3}\|u\|^2+\beta^{-1}\langle u,A_Ju\rangle\right).
                                                                    \tag{3}
$$
Only derivatives on $J$ are needed by disintegration. Charging the full derivative at each anchor would put $|J|$ on the second term too.

## 4. The actual update residual

For any $g$ let $u=18\beta(A_J+18\beta)^{-1}g$. By [PC227 §4](alternate227.md), with all other links fixed,
$$
 \|g-u\|^2+(18\beta)^{-1}\langle u,A_J u\rangle
       =\langle g,A_J(A_J+18\beta)^{-1}g\rangle
       \le\sum_{j\in J}\|h_jg\|^2 .
$$
The equality follows by scalar spectral calculus. The comparison uses integration by parts on distinct links and conditional centering, unchanged for any subset. Apply (3) with $g=g_i$, $J=J_i$ and $\|u\|\le\|g_i\|$. Return to $g$ by the squared triangle bound. Summing and applying PC227 (1) at length $r$ costs at most $(t+18\pi^2/(r+1)^2)D$ for the mixed squares. This proves (1).

**Controls.** The derivative term is essential in (2). A nonzero smooth function supported where $XV<-a/2$ has unit fraction on that set even as $\beta$ grows. This open set exists by moving one link in an identity background to angle $\pi/2$ and taking the downhill sign. In the scalar sine comparison PC227 §5 with precision $\beta B_0$ the unscaled Hessian $B_0$ is positive even at mass $m^{-2}$. The force has covariance $B_0/\beta$ at zero pins. Each distant force is independent of the local linear residual by zero covariance. The union tail is at most $2K e^{-\beta a^2/18}$ for both masses when the diagonal is at most nine. The light control still violates the physical interior test. The Wilson control [CL229](cold229.md) likewise prevents an argument by stiffness alone at unrestricted running.

**Decision.** Seek coercivity for the surviving nearly stationary backgrounds with a possible unstable core and stable outer region. Neither a physical rate nor [GA30.5](activation30.md#limits-and-discrimination), vacuum simplicity or a nonzero match follows. Reused NP194, PC227 and the searches in UD229. Main and open PR queries on Wilson gradient instability and Wilson heat bath Hessian and a literature search on Wilson heat-bath updates and negative Hessian modes supplied no additional input. Same-lineage working derivation. No independent or formal verification.
