# MP69. A magnetic row and a first-order electric insertion

19 December 2026 UTC. Input 0e3f27e14. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [IM69](image69.md), [FP69](force69.md) and their stated Wilson inputs, independent verification open.

Use the ordinary four-dimensional SU(2) Wilson probability measure on even tori. Keep $\lambda=\sqrt\beta$, $J=\log(2\lambda)$ and the logarithmic convention of IM69. Fix a smooth nonzero nonnegative bump $b$ strictly inside $(-1,1)^3$. For a large dyadic $m$ use
$$
        f_{12}(x)=m^{-1}b(x/m),\qquad w=C_s^* f
$$
in centered coordinates of a spatial cell of side $4m$, all other components of the spatial two-form zero. Thus $w$ has zero spatial divergence, supremum $O(m^{-2})$, counting second norm $O(m^{-1/2})$ and first norm $O(m)$. Use spatial dyadic descents from the cell's lower corner, denoted by $G_x$ on the row in question. At time $t$ put
$$
 \begin{split}
 M_t&=\sum_x f_{12}(x)\operatorname{Ad}_{G_x}F_{12}(t,x),\qquad
 B_t=\Phi(M_t),\qquad \Phi(v)=\sin |v|/|v|,\quad\Phi(0)=1,\\
 D_t&=\sum_{x,i} w_i(x)\operatorname{Ad}_{G_x}
     \big(E_{t,i}(x)+\operatorname{Ad}_{g_{t-1}(x)^{-1}}E_{t-1,i}(x)\big),\\
 O_t&=\sqrt m\,\nabla\Phi(M_t)\cdot D_t .
 \end{split}                                                       \tag{1}
$$
Here $F$ is the scaled imaginary face, $E$ its electric version and $g$ the temporal link as in [SH67](shell67.md). Both $B$ and $O$ are gauge invariant. In contrast to the tree-link reading of [RW68](row68.md), the magnetic reading uses the **faces themselves**. The current uses $w$ directly. It need not be the row derivative of $B$.

There exists a finite absolute power $A$ such that for
$$
       c_0\sqrt\lambda/J\le m\le \lambda^{2/3}/J^A                 \tag{2}
$$
and shortest period at least a sufficiently large fixed multiple of $m$, the following hold for large $\lambda$. The positive lower constant $c_0$ is arbitrary and fixed. For every fixed nonnegative integer $a$ divisible by four,
$$
 \begin{split}
   E B_0&\simeq e^{-v/2},\qquad E B_0 B_{am}\simeq e^{-v}\sinh(c(a))/c(a),\\
   \sqrt m\, E O_0 B_{am}
          &\simeq -k(a)e^{-v}\int_{-1}^1 u e^{-u c(a)}\,du/2
                                  \quad(a>0),\qquad
             E O_0^2\le C .                                       \tag{3}
 \end{split}
$$
The symbol $\simeq$ here means absolute error below **any prescribed constant** by choosing the margin and then the lower size threshold. The power $A$ can be fixed before that choice. With $d\nu(p)=(p_1^2+p_2^2)|\widehat b(p)|^2\,d^3p/(2\pi)^3$ using the unnormalized Fourier integral,
$$
       c(a)=\int e^{-a|p|}\frac{d\nu(p)}{2|p|},\qquad
       v=c(0),\qquad k(a)=\int e^{-a|p|}d\nu(p).
$$
In particular the mixed limit is strictly positive. The estimate here must resolve a correlation of size $m^{-1/2}$ in the **actual** odd current. A constant absolute error on the law of the magnetic variables alone would not suffice.

## 1. Common frames and diffuse sources

Fix $R=Km$ for a large dyadic constant $K$ compared to $a+1$, with all periods sufficiently large multiples of $R$. Allow constants in $\lesssim$ to depend on $K,a,c_0,b$. We use the inner radius $T$ of IM69. If $R<\sqrt\lambda$, take instead $T$ dyadic comparable to a small fixed multiple of $R$. This changes bounds on powers of $T$ relative to $\sqrt\lambda$ by at most logs by (2). In this case use [CT34 §6](collar34.md) at reduced radius for the singleton and for the loop moments, so $T^{-2}\lesssim\lambda^{-1}$ and the available log orders are comparable to $J$. For $R\ge\sqrt\lambda$ use [SR40](surface40.md) as before. The only inputs from IM69 for the following calculation are the unrestricted §1 and the local link and cube expansion of §2. All derivative scalings keep the true $\lambda$.

Use an outer dyadic grid in the positive half with time starting at zero, spatially aligned to the cell, of side $64R$ with margin about the spatial center. Reflect its paths for negative times. In each generation put the temporal moves **last**. Then the path at time $-1$ is exactly the path at zero followed by the reversed temporal edge. At time $am$ the spatial cell uses its prescribed descent after a common prefix since $4$ divides $a$. The same holds at zero. Thus each scalar in (1) is unchanged when expressed with these full paths, including the current since its two factors rotate together. Denote the frames again by $G$ and the face array by $F^G$. On a fixed neighborhood of a site $z$ choose local side $s_z$ as in IM69, using reflected cells on the negative side and setting it to $64R$ in a bounded collar of the join. The number at side $u$ is $O_K(m^4/u)$. At the join the suffixes can include both reflected paths, still boundedly many monotone pieces. Within either marked row the spatial neighbors have the usual spatial seam count $O(m^3/u)$ for the **spatial** word, since the common prefix cancels.

For a deterministic two-form source $q$ let $U(q)=\langle q,F^G\rangle$. Take either of the following, with constant unit colors and bounded scalar coefficients.
* A sum of one or two magnetic sources $f$ on the indicated rows, with size parameter $l=2$.
* The electric source $q_{0i}(t,x)=w_i(x)(\mathbf1_{t=0}+\mathbf1_{t=-1})$, with $l=1$. Its reading is the chosen component of $D_0$.

Use $g=\chi(\cdot/R)G_{\rm Green}$, $\psi=\mathbf1_0-\Delta g$ as in SH67, and $h=d_{\rm c}^*(g*q)$, $l'=d_{\rm c}(g*q)$. We have
$$
  \|q\|_1\le C m^l,\quad \|q\|_\infty\le Cm^{l-3},\qquad
  \|h\|_\infty+\|l'\|_\infty\lesssim m^{l-3}
$$
by restriction of the inverse third power to a plane. Let $a_h$ use $h$ transported back on each varied link. Every path to a tail avoids the outgoing link except possibly in the reflected half for a temporal link. If a reversed temporal step goes through that link, it arrives at the exact spatial coordinate of the tail. Monotonicity forces it to be the last step. Its transported generator then varies by conjugation under left rotation of the link, so its ordinary divergence vanishes by the zero trace of the cross product. Thus the frame divergence is zero throughout. For an electric source $h$ vanishes on spatial links of row zero by time symmetry.

We get
$$
       \|U(q)-\mathcal D a_h\|_2
             \le C m^l/R^2+o_K(m^{l-2}),                           \tag{4}
$$
where $C$ is independent of $K$ and $o_K$ takes large sizes at fixed $K$. Indeed the full link and cube expansion has real error $\lesssim m^{l+1}/\lambda^2$ by the absolute stencil sum.

For the local nonlinear sum apply the proof of FP69 (5) with $r=m$ and multiply its weights by $O_K(J m^l)$. That proof uses $\||w|\sqrt{s}\|_{\ell^2}\lesssim m^{-1}$, $\||w|\sqrt{s}\|_{\ell^{4/3}}\lesssim1$, $\sum |w|s_z\lesssim m$ for normalized weights $O_K(m^{-3})$. They follow by the count above including the join. No separation from a core is needed since the weights are diffuse. The inner tree at each face is centered, and for the join its path comparisons fit side $O(R)$ as allowed by $s_z$. The resulting error is
$$
       \lesssim (m^l/\lambda)(m^{-1}+m/\lambda+\lambda^{-1/3}).
$$
After division by $m^{l-2}$ this costs, up to logs, $m/\lambda+m^3/\lambda^2+m^2/\lambda^{4/3}$. These tend to zero for a sufficiently large **fixed** $A$.

The remaining weights $\psi*q$ are bounded by $C m^l R^{-4}$ and their second differences by $C m^l R^{-6}$, with constants independent of $K$. In the first axis of each orientation pair the weights $v_t$ by using $(v_t+v_{t-1})/4$ on the pair of faces $t,t-1$. The mismatch at each face is a second difference divided by four up to sign, of total absolute size $O(m^l/R^2)$. Use the row paths of FP69 §3 with a common path to their origin. The paired norm is $O(m^l/R^2)$ by the same even-lag estimate on the full signed interval, taking the constant-weight test long enough to double its diameter. To return to the original paths use IM69 (3),(5) and the last path comparison of FP69 §3. In units of $m^l$ the errors cost
$$
          \lesssim (\sqrt R/\lambda)T R^{-2}+\sqrt R/\lambda^2
                         =o_K(m^{-2}).
$$
This proves (4). The sole constant-order shell error after rescaling is at most $C/K^2$.

## 2. Differentiate a magnetic reading

For a magnetic source $f'$ in a specified unit color on either row let $P=d_{\rm c}d_{\rm c}^*\Delta^{-1}$ on the infinite lattice. With either type of $q$ we have
$$
   E\left|\langle a_h,\partial U(f')\rangle-\langle Pq,f'\rangle\right|
                               =o_K(m^{l-2}).                       \tag{5}
$$
In the direct face derivative, replacing the final holonomy by identity costs $\lesssim1/\lambda$ times the size of $h$ per face. Each incidence bringing a generator to the base differs from the prescribed frame by a spatial neighbor word, at cost $\lesssim\sqrt u/\lambda$ times the size of $h$ there. The spatial seam count on the marked row thus gives total $\lesssim m^{l-1}/\lambda$. The remaining coefficient is exactly $d_{\rm c}h$ on the source, equal to $Pq$ since all source differences with margin lie on the plateau.

For the derivative through the paths, keep the signed sum over faces. The matrix multiplying $F_z$ before the weight of $f'$ is a sum of insertions, with total size at most $C R\|h\|_\infty/\lambda=:b_*$. Each is a product of rotations along the path, a prefix and the path to the inserted link, with a fixed color bracket. Its scaled gradient summed over insertions has norm at most $C b_*\sqrt R/\lambda$. The contraction with $b_z$ in IM69 (3) costs at most $C b_*/\lambda$ by the path sum of $K$, including variations on the inserted frame. Also
$$
          \|K_T*|f'|\|_{\ell^2}\lesssim m
$$
since the pointwise bound is $O_K(J/m)$ in a volume $O_K(m^4)$. By IM69 (3),(5) the second norm of the derivative through paths is therefore
$\lesssim b_*(m+m^2/\lambda)=o_K(m^{l-2})$. This proves (5).

For later use the single-row derivative satisfies
$$
                         \|\partial_{X_0} M_0\|_2\le C              \tag{6}
$$
using the spatial paths from the cell corner only. In the direct derivative the leading terms at each edge have the same frame after the spatial neighbor replacements, so their total norm costs $C\|w\|_{\ell^2}$. The replacements and final face errors cost $\lesssim\sqrt{m}/\lambda$ in Euclidean second norm by bounded incidence, the count $\sum u\lesssim m^3$ over the marked row and weights $O(m^{-1})$. For the path derivative apply IM69 (3),(5) to the tensor of first derivatives of the rotations as in [VP69 §1](price69.md). Its size is $O(\sqrt m/\lambda)$, its scaled derivative $O(m/\lambda^2)$, and contraction of one derivative costs $O(\sqrt m/\lambda^2)$ by path summability. With the same convolution estimate the total is $\lesssim m^{3/2}/\lambda+m^{5/2}/\lambda^2$, bounded for large enough $A$. The finite log powers used in (4)–(6) come from fixed local estimates whose exponents do not grow with $K$ or $a$. Thus one $A$ suffices, for instance any number exceeding twice one plus the maximum of the powers in the displayed error bounds and their derivations.

## 3. The mixed characteristic function

For magnetic sources in colors $\xi,\eta\in S^2$ use $Y=\xi\cdot M_0+\eta\cdot M_{am}$ in the full frames. For $a=0$ the two colors may be on the same row. Write $q_Y$ for the sum of the two sources. From (4),(5) and adjunction,
$$
       (\partial_t+t\langle Pq_Y,q_Y\rangle)E e^{itY}
                     =O(K^{-2})+o_K(1),\qquad 0\le t\le1 .
$$
The same holds for one source. The ordinary scalar magnetic covariance $c_m(n)$ on rows separated by $n\ge0$ is
$$
 c_m(n)=\int_{[-\pi,\pi]^3}
      |\widehat f(p)|^2(\widehat p_1^2+\widehat p_2^2)
      \frac{e^{-n\omega(p)}}{2\sinh\omega(p)}\,\frac{d^3p}{(2\pi)^3},
\quad \widehat p_i=2\sin(p_i/2),\qquad
  2(\cosh\omega-1)=\sum_i\widehat p_i^2 .
$$
Indeed the spatial curl adjoint gives $w$, and the inverse time difference operator at fixed spatial momentum has the indicated decaying kernel by substitution in the recurrence. The zero spatial frequency is negligible. After rescaling $p\mapsto p/m$, $m^{-2}\widehat f(p/m)$ tends to $\widehat b(p)$ and decays uniformly faster than any power on the rescaled cube by differencing. Since $\omega(p)$ is comparable to $|p|$ on the original cube, dominated convergence gives $c_m(am)\to c(a)$. The scalar variance in the differential equation tends to $2v+2(\xi\cdot\eta)c(a)$, hence
$$
                E e^{iY}=e^{-v-(\xi\cdot\eta)c(a)}
                                +O(K^{-2})+o_K(1).                 \tag{7}
$$

Now take the electric source in color $\xi$. Its $d_{\rm c}^*$ is the spatial one-form $w$ times $\mathbf1_{t=1}-\mathbf1_{t=-1}$ since $w$ is divergence free. Pairing against the spatial curl adjoint on the zero row gives zero, also clear from the exact vanishing of the spatial part of $h$ there. For $a>0$ the scalar pairing on the other row is
$$
         c_m(am-1)-c_m(am+1).
$$
The difference replaces the time kernel in the integral by $e^{-am\omega(p)}$. Thus $m$ times this difference tends to $k(a)$, with no subtraction of asymptotic errors. Use (4) for the electric insertion against $e^{iY}$, then (5) and (7). Uniformly in both colors this gives
$$
 m E[(\xi\cdot D_0)e^{iY}]
       =i(\xi\cdot\eta)k(a)e^{-v-(\xi\cdot\eta)c(a)}
                                      +O(K^{-2})+o_K(1).
$$
Average the magnetic phases alone, then the last display multiplied by $i$, over independent uniform unit colors. The separate spherical averages remove the respective common prefixes, and $\xi\cdot\eta$ is uniform on $[-1,1]$. This proves the correlation assertions of (3). In particular $\int_{-1}^1 u e^{-cu}\,du<0$ for $c>0$.

Finally use the starting vector
$$
 H_e=\sqrt m\,w_e\operatorname{Ad}_{G_x^{-1}}\nabla\Phi(M_0)
$$
on the cell, in the original spatial paths. Its length is bounded deterministically, and $\|\partial_{X_0}H\|_2\le C$ by (6), the path length bound and bounded first two derivatives of the spherical average. In (1), $O_0=H\cdot(u_A-u_C)/\lambda$ since the spatial half scores cancel. Given the row and the opposite row, the forward and reverse score tests are independent identical copies. Their difference has the same conditional second moment as the centered sum. The latter is the centered starting adjoint of $H$ up to sign. The first inequality of [PR68 (4)](product68.md) on this row gives $E O_0^2\le C$. This completes (3).
