# AN215. Direct compactness and the cost of losing signs

27 December 2026 UTC. Working arguments with the ordinary isotropic Wilson SU(2) law of [LN215](line215.md). Use [MC214](match214.md)'s same-phase reflection, cone, permutation and ergodicity assumptions, including [AZ212c (1)](shell212c.md). Additional microscopic and pressure inputs are specified below. The normalized signed upper at the proposed calibration is open.

## 1. Direct compactness under the array bound

Take any bounded-at-each-cutoff real axially even scalar $g_m$, with support radius $o(m)$ and centered on the chosen law. Assume LN215 (5). No uniform raw cap is required for this implication. Write $P,U$ for the time transfer and spatial translations on that phase. For an ordered moment of $k$ marks, fix $d=\lfloor bm\rfloor$ with $2b$ below every physical time gap. On the mesh the moment is
$$
 \left\langle\Omega,A_d
      \prod_{i=1}^{k-1}\left(U_{m\mathbf y_i}
                     P^{m y_i^0-2d}A_d\right)\Omega\right\rangle ,
$$
where the $y_i$ are successive relative spacetime displacements and $A_d$ is LN215 (4). Expand the word formula there, using translation and $P\Omega=\Omega$. The joint spectral factors extend to holomorphic contractions in
$$
                 \Re y_i^0>2b+4\sum_{j=1}^3|\Im y_i^j|.
$$
Indeed principal momenta satisfy $|p_j|\le4E$ for lattice energy $E=-\log P$ by the cone, and the positive time margin suppresses all differentiated multipliers on smaller neighborhoods. Set the infinite-energy multiplier to zero. The entire product is bounded by $J_d(g_m)^k$. Extract on countably many such domains by Cauchy estimates and diagonal compactness. Limits agree on real overlaps by mesh agreement and local equicontinuity. Thus all ordered Grams converge along a common subsequence, including moving mesh points at fixed strictly ordered limits. Reflected positivity passes to the limit. Translation identities, strong continuity by continuity of the Grams, and density of rational configurations give the match as in MC214 §3.

If the centered return at $2m$ is one, the vector at buffer one has norm one. LN215 §4 gives simple vacuum and $O_v(T^{-2})$ for each fixed centered word. This proves no positive edge or total interacting identification. For the normalized incident-face mark the microscopic assumptions still enter [PH215 (5)](phase215.md)'s small-support label approximation.

## 2. Genuine monotonicity and its limit

At fixed cutoff the liminf defining $J_d$ is a limit. On a rectangular torus of sides $2dp_i$ with even $p_i$, put a copy of the mark every $2d$ steps in all directions. The **unnormalized** signed integral raised to the reciprocal number of marks is nonnegative and nonincreasing in each $p_i$ separately. Indeed slice in direction $i$. With the other three sizes fixed this is the Schatten $p_i$ norm of one selfadjoint marked slab kernel raised to $1/\prod_{j\ne i}p_j$, using the unnormalized Wilson weights. The norm decreases by the scalar sequence inequality for singular values. The same empty root is bounded below by $\exp(-12\beta(2d)^4)$ since the action per site is at most $12\beta$. Thus the ratio has a limit as all four repeat counts diverge. For $D\ge d>w$, take torus sides through common multiples of $4D$ and $4d$. LN215 (2) in the four directions gives
$$
                         J_D(g)\le J_d(g).                          \tag{1}
$$
This includes every such pair of spacings. Compare the positive square block factors of [CR201 §1](critic201.md) for the torus Hölder step. The density comparison there for positive weights is insufficient by itself for signed products on a different phase.

For $h=h_\beta$ of MC214 §5, $C_\beta(n)=E h(0)h(ne_0)$, use its microscopic and leading pressure inputs. For all integers $d\ge2$ and all sufficiently large $\beta$,
$$
       0<c\le J_d(|h|)\le C,\qquad J_d(h)\le J_d(|h|),\qquad
                   C_\beta(2m)=o(m^{-2}) .                         \tag{2}
$$
The little-oh holds jointly for arbitrary $m,\beta\to\infty$. For the lower use LN215 (1) on one mark and the nonconstant quadratic Gaussian limit, with uniform integrability. For the upper reduce to $d=2$ by (1). The bounded scaled phase means imply $|h|\le C\exp(\tfrac12\beta\sum_{p\ni0}a_p)$, $a_p=1-\operatorname{Tr}U_p/2$. The incident plaquettes at distinct array sites are disjoint. Enlarge to all plaquettes. The resulting torus pressure ratio costs at most $\exp(4^4[p(\beta/2)-p(\beta)])$ per mark in the limit, bounded by the stated pressure input.

For the last assertion use AZ212c (1) for the centered scalar, so $m^2 C_\beta(2m)\le C n^2 C_\beta(2n)$ at every fixed $n\ge2$, $m\ge n$. In the fixed-list limit the right side is $O(n^{-6})$. Indeed each cross covariance of the Gaussian curls at these separations is $O(n^{-4})$. In the Fourier representation of MC214 §5 every symbol of the curl projection has two gradient factors in the numerator. Time integration replaces each time difference acting on $e^{-k\omega}$ by a factor $O(\omega)$ at positive separation, including backward differences, and spatial differences cost $O(|p|)$. Bounded shifts of the base points leave an integrable upper $C|p| e^{-cn|p|}$ in three spatial momenta. Pair the centered squares and then send $n$ to infinity.

Consequently the root with absolute values taken before integration is comparable to $1/\sqrt{C_\beta(2m)}$ on the proposed normalization, growing faster than $m$. Even replacing $g=h/\sqrt{C_\beta(2m)}$ by $g+\eta_m|g|$ forces
$$
        J_d(g+\eta_m|g|)\ge c|\eta_m|/\sqrt{C_\beta(2m)}
$$
by the phase mean alone. Thus a residual unsigned fraction $1/m$ already defeats the bounded-root test. Neither (1) nor the normalization controls the signed upper. For example in the rare-state chain of LN215 §4 the one-dimensional even roots obey the same spacing monotonicity, yet diverge after normalization.

## 3. A stronger obstruction in the shrinking windows

Use additionally [TP202 (3)–(4)](phase202.md), with its hypotheses. In each window $[B,B+W]$, $B^{-1/24+\epsilon}\le W\le B$, $0<\epsilon<1/24$, let $M(B)\to\infty$ be arbitrary. Outside sets of relative length tending to zero,
$$
              \sup_{m\ge M(B)} m^4 C_\beta(2m)=o(1)                 \tag{3}
$$
uniformly for the admitted phases. In particular even the unsigned fraction $m^{-2}$ fails there. A prescribed sequence can be exceptional.

Write $b$ for the centered unit four-cube mark of TP202 multiplied by $\beta$, and $Y_k=k^{-2}\sum_{x\in[0,k)^4}\tau_x b$. By those inputs, for all $k\ge\lfloor\sqrt M\rfloor$ simultaneously the reflected norms $\|[Y_k]\|$ are $o(1)$ outside the indicated exceptional sets. Indeed their squared norms are bounded by the same $\beta^2 B_0(\beta)$ minus raw variances bounded below uniformly by $9/2-o(1)$. To see nonnegativity of the common upper excess even at couplings where no additionally selected phase is specified, one can apply TP202 (3) to an ordinary periodic Gibbs limit with its axial reflection hypotheses. Use the same uniform variance lower, integrate the excess and apply Markov. For $P_u$ the projection to lattice energies $\le u$, the temporal geometric sum on $[0,1/k]$ is at least $k/e$ and each spatial modulus at least $c k$ since $|p_j|\le4/k$. Hence
$$
                    \|P_{1/k}[b]\|\le o(1) k^{-2}.                 \tag{4}
$$

Here is the centering correction between cube and incident marks. Write $T_i$ for the forward coordinate shift of a raw field, $B_{ij}$ for a centered scaled $ij$ plaquette based at zero, and
$$
 U_{ij}=(1+T_i^{-1})(1+T_j^{-1}),\qquad
 \bar b=\prod_{\ell=0}^3 (1+T_\ell^{-1})b/2^4 .
$$
The cube contains the four forward translates in the two complementary directions for each orientation, with coefficient $1/4$. Therefore
$$
  6h-\bar b=\tfrac14\sum_{i<j} U_{ij}
    \left[1-\prod_{\ell\notin\{i,j\}}\frac{2+T_\ell+T_\ell^{-1}}4\right] B_{ij}.
$$
Apply $T_0$ before reflection. There are no negative time powers after expansion. On $P_u$ each coefficient is $O(u^2)$ for $0<u\le1$, by the second differences and the cone, equivalently evaluating the symbol at $T_0=e^{-E}$ only on that band. Also $\|P_u[B_{ij}]\|\le C u$ by AZ212c (1) for radius one, using the uniform raw second moments, ergodicity and a return at separation of order $1/u$. The shift by one step used in that bound is invertible on the band at cost $\le e$. The $T_0\bar b$ term is an average of forward time and spatial shifts of $b$. Thus
$$
         \|P_{1/k}[T_0 h]\|\le o(1)k^{-2}+C k^{-3}.
$$
For $m\ge M$ integrate $e^{-(2m-2)E}$ against this vector's spectral measure. Use the band $E\le1/m$, then shells $2^{j-1}/m<E\le 2^j/m$ with $k=\lfloor m/2^j\rfloor\ge\lfloor\sqrt M\rfloor$. The bounds sum with weights $\le e^{-c2^j}$ to $o(1)m^{-4}+O(m^{-6})$. The omitted tail costs $O(e^{-cm/\sqrt M})$ by the uniform raw bound. This proves (3).

**Decision.** Retain the signs before averaging the ordinary label array, including the erased fillings. A proof of the uniform normalized signed bound, or a divergent shorter-lag ratio on the actual calibration, would decide this matching test. The inequalities above do not settle it. [Finite checks](analytic215.py) probe the cube identity, signed loss and the spacing estimate. No independent or formal verification.
