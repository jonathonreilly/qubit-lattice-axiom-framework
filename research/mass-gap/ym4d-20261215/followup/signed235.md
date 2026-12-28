# SC235. Signed response through the Wilson plaquette derivative

28 December 2026 UTC. Use the supplied isotropic four-dimensional pure Wilson SU(2) law with probability Haar and $V=\sum_p(1-\operatorname{Tr}U_p/2)$. Work on the logarithmic sequences of [HH234](horizontal234.md), with its small deficit, interior share, fields, unit quaternion metric and $W$. Norms include expectation. Use all four choices of base corner for each elementary face, one traversal per corner. In the real quaternion embedding define
$$
 h_{p,c}=(U_{p,c}-1)/2,\qquad J=dh,\qquad Z=\nabla^2h[v,v].
$$
Reversing traversal at a given base is a fixed orthogonal conjugation of quaternion coordinates. Then $V=|h|^2/2$, $\nabla V=J^*h$, and exactly
$$
 B[v,v]=|Jv|^2+\langle h,Z\rangle.
$$
Put $p_N(s)=\sum_{j=0}^{N-1}(1-s/32)^j/32$, $P_N=Jp_N(J^*J)J^*$. One has $0\le P_N\le1$ since $|dU_p[y]|\le\sum_{i\in p}|y_i|$ and each link occurs in six faces, so $\|J\|_{\rm op}^2\le24$.

On **every** subsequence with $\|L\|^2/W=O(1)$, where $L=\nabla v$,
$$
 \liminf_m \beta\|Jv\|^2/W\ge 3+8I,\qquad
 \lim_{N\to\infty}\lim_{m\to\infty}
 \beta E\langle h,P_N Z\rangle/W=-(3+32I).                 \tag{1}
$$
Thus even on the physical sequence the part of the signed term tested by this local operator supplies the entire threshold for cancellation. On **all** sequences of HH234,
$$
 \limsup_{N\to\infty}\limsup_m
  \beta E\langle h,(1-P_N)Z\rangle/W\le0.                  \tag{2}
$$
The bound decreases by $\epsilon$ if either $\liminf\|L\|^2/W\ge24I-2+\epsilon$ or $\liminf\beta\|Jv\|^2/W\ge3+8I+\epsilon$. These are necessary conditions. The remaining quadratic form includes the kernel of $J^*$ and the part with small singular values. There is no interchange of $m,N$.

## 1. A weak derivative rule

Normalize $W=1$ in the bounded-cost case. For a fixed-range smooth gauge-equivariant matrix $Y$ linear in nearby $v$ with bounded local coefficients and multiplicities, suppose its flat constant-velocity symbol satisfies
$$
 (1-H)Y(z)(1-H)=0,\qquad H=1-gg^*/d,\quad
 g_\mu=1-e^{ik_\mu},\quad d=g^*g.
$$
Use [HH234 (4)](horizontal234.md) on $\Phi=p_j(\mathcal S)Y$ where $\mathcal S K=B K+K B$. This determines $\langle L,Y\rangle$ up to $o(1)$ by the frozen pairing with
$$
 M=(Cg^*+g C^*-S\mathbf1)/d,\quad
 C_\mu=(1+e^{ik_\mu})C_{z_\mu},\quad C_z r=r\times z,\quad
 S=2i\sum\sin k_\mu C_{z_\mu}.
$$
Indeed $Y-\mathcal S\Phi$ has limiting squared norm computed by [GF233 §2](green233.md) on flat identity links and constant $z_\mu=v_{x,\mu}$, summing normalized Fourier integrals over bases with expectation. On the nonzero blocks of $Y$ the multipliers are $(1-d/32)^j$ or $(1-2d/32)^j$. The residual tends to zero in this norm by dominated convergence, uniformly on the unit sphere of $z$ by finite dimensionality. Pair it against the bounded $L$. The right side of HH234 (4) freezes by the same local rule and gives the pairing with $\mathcal S M$ by HH234 (7). Use $|M|\le C|z|/\sqrt d$ to pass $j\to\infty$. This proves the rule for the original fields since the truncation in HH234 changes $v,L$ by $o(1)$ in second norm. The rule applies also if the forbidden block only vanishes after freezing. All local sums in this argument are supported inside the free region eventually at each fixed degree.

## 2. Two integrations by parts on the actual measure

Use $X=Jv$ with ordinary real output coordinates and a fixed-range smooth test $\Psi$ from link tangents to the same output, linear in nearby $v$. Denote the Wilson divergence adjoint row by row by $\delta\Psi=\beta\Psi\nabla V-\operatorname{div}\Psi$. Then
$$
 \beta\|X\|^2\ge 2\langle dX,\Psi\rangle-
      \beta^{-1}\|\delta\Psi\|^2,
 \qquad
 \beta^{-1}\|\delta\Psi\|^2=\langle\Psi,\Psi B\rangle+o(1).
                                                               \tag{3}
$$
Complete the square with $\delta\Psi/\beta$. For the second equality apply the one-form identity in RG233 §3 row by row. For each covector row $\xi$ the weighted Weitzenböck identity reads $\|\delta \xi\|^2=\|\nabla \xi\|^2+2\|\xi\|^2+\beta\langle\xi,B\xi\rangle-\|d\xi\|^2$. This follows by expanding the two derivative squares and commuting the covariant derivatives, with Ricci $2$ on each sphere, and commuting the drift gives $\beta B$. Since $\|d\xi\|^2\le2\|\nabla\xi\|^2$, the other terms are bounded by $C(\|\Psi\|^2+\|\nabla\Psi\|^2)/\beta=o(1)$ because $\|L\|$ is bounded and the local multiplicities are fixed. The term $J L$ in $dX$ tests $L$ against $J^*\Psi$, horizontal on the left at flat fields. Thus (3) evaluates by §1 using $L=M$ inside the pairing.

For the signed part put $Q=p_N(J^*J)J^*$. Ordinary unweighted divergence on link tangents satisfies
$$
 \beta E\langle h,P_N Z\rangle=E\operatorname{div}(QZ).         \tag{4}
$$
This follows from $\nabla V=J^* h$. Every term in the divergence is local, either quadratic in $v$ or linear in $L$ times a nearby $v$. In the latter terms the input slot of $L$ contracts with the output of $Q$, horizontal at flat fields since $Jg=0$ there. Apply §1. On the right the derivative of $Q$ multiplies $Z$ evaluated at flat constant velocities. This term vanishes for velocities in a single direction. It suffices to evaluate those velocities. Indeed the summed frozen quadratic coefficients in (3) at the optimum below and in (4) are invariant under global color rotations and signed permutations of directions. For (4) this follows from the product isometries, all four base corners, and covariance of the frozen solution in the tested blocks. Equivalently the solution there is unique from $\mathcal S M=-\nabla_z B$. The same applies to $JM$ in (3). Thus each coefficient is scalar times $\sum_\mu|z_\mu|^2$. Without the corner average reflection requires changing the base.

For explicit evaluation suppress the corner factor $1/2$ and compute at the lower corner in positive directions. All four contributions give the same integrated diagonal coefficient by reflections, each with squared factor $1/4$. Write $T$ for $J$ at flat links with this convention, $T_{\mu\nu}y=g_\nu y_\mu-g_\mu y_\nu$ in the imaginary output. Write $D$ for the frozen $dX$ with $L=M$. The real output of $D$ is zero since the velocity of each plaquette at the flat point is zero. In (3) take finite polynomials approximating $D/d$ on the horizontal input, as justified below. In (4) the derivative of $Q$ now drops out, and $Q$ contracts the derivative of $Z$ with multiplier $p_N(d)T^*$. The target integral coefficients are therefore
$$
 \int |DH|_{\rm F}^2/d,\qquad
 \int \operatorname{Re}\operatorname{Tr}((dZ)T^*)/d .             \tag{5}
$$
All integrals use normalized torus measure. Smooth approximants in (3) can use $p_j(d)D H$ with the occurrences of $1/d$ in $M,H$ replaced by $p_j(d)$ as well. These are real finite-range kernels. Use $v$ at the face base for $z$ and transport the input color there by a fixed shortest path, with the imaginary output at that base. Each approximation has bounded multiplicity and bounded smooth local coefficients. At the frozen field $D$ is bounded by $C|z|$ since $T=O(\sqrt d)$ and $M=O(|z|/\sqrt d)$, also for the indicated approximants. The integrands in (3) are dominated by $C|z|^2/d$ using $B=dH$ there. This proves the first test in (5) after taking $m$ first. For the second, $dZ$ is $O(|z|^2(1+d^{-1/2}))$, also sufficient. No inverse of a field-dependent matrix is needed.

## 3. Fourier computation of the two terms

Put $z_1$ a unit imaginary quaternion, other $z_\mu=0$, $A=C_{z_1}$, $e=e^{ik_1}$, $a=1-e$, $u=|a|^2$, $b_j=g_j$ for $j>1$, $w=d-u$, $s=e-\bar e$, $r=s/d$. Let $R$ have rows only on faces $1j$, given by $R_{1j}y=b_jy_1+2e y_j$. Then
$$
 D=TM-A R,\qquad dZ=2A^2 R-2A R M.                               \tag{6}
$$
To verify, move the background in left velocity $y$. The ordinary derivative of the left velocity coordinates of $v$ is $l=My+\mathbf1_{\mu=1}A y_1$, since projecting $vU$ adds $v\times y$ to the ordinary derivative. For fixed velocities, a $1j$ face along their geodesic has word
$\exp(t z_1)U_1 U'_j (U'_1)^{-1}\exp(-t z_1)U_j^{-1}$.
Moving the first three links inserts $b_jy_1+e y_j$ inside the conjugation. The first two $t$ derivatives give $-2A$ and $4A^2$ applied to that insertion. The velocity change adds $T l$ to the first and $-2A(b_j l_1+2e l_j)$ to the second, by expanding the four exponentials at identity in traversal order. Other faces contribute only $T l$ to the first. This gives (6).

On $H$ one has $TMH=-r A T$, $R g=(1+e)b$, and
$R M H=-A[(4-u)b E_1/d+rR]H$ where $E_1 y=y_1$.
Using $\|A\|_{\rm F}^2=2$, $|s|^2=u(4-u)$ and $\operatorname{Tr} A^2=-2$ gives
$$
 \begin{aligned}
 |D H|_{\rm F}^2/2
 &= w+12-3|s|^2/d-(4-u)w/d=d+8-2|s|^2/d,\\
 \operatorname{Re}\operatorname{Tr}((dZ)T^*)/(-4)
 &=\operatorname{Re}[(1+r)(w+6a)]+(4-u)w/d
 =d+4+u+2|s|^2/d .
 \end{aligned}
$$
For the first line expand $|(rT+R)H|^2$ using $|T|^2=3d$ in direction coordinates and $\operatorname{Tr}(RT^*)=w+6a$. Now $\int u/d=1/4$, $\int |s|^2/d^2=2I-1/4$ by GF233 §2. This gives (1).

## 4. Scope

Subtract (1) and [HH234 (1)](horizontal234.md) from $\beta EB[v,v]=-2W-\|L\|^2+o(W)$ of RG233. For unbounded costs use (4) first at each fixed $N$, which gives $|\beta E\langle h,P_N Z\rangle|\le C_N(W+\sqrt W\|L\|)$ without any bounded-cost assumption. Hence subsequences with $\|L\|^2/W\to\infty$ give minus infinity in (2) at that $N$. Every finite limsup is captured on a bounded-cost subsequence and the coefficients in (1) at fixed $N$ are independent of that bound. This proves (2).

**Decision.** A strict negative deficit cannot be inferred by ignoring the locally projected term. Seek a positive lower for the residual in (2), or a quantitative estimate linking it to the excess squares in §3 and HH234. The positive color bound CF234 (5) on vertex fields does not give invertibility on face arrays. TC234 only concerns the reversed scales. These tests of the update resolvent do not bound physical transfer heat [GA30.5](activation30.md), establish vacuum uniqueness or construct a nonzero matched theory.

[Finite controls](signed235.py) differentiate the four-link product by truncated quaternion multiplication and solve the horizontal equation from the varied curl. Dropping the connection or the velocity response fails the comparisons. Same-family working argument and hostile reading only. No independent check, formal verification or empirical input. Searches for Wilson covariant variation and Wilson Hessian curvature on main found no matching code. Open PR search found #10114 on a distinct construction. A targeted search on Wilson lattice Hessian, plaquette signed curvature and covariant curl supplied no external premise.
