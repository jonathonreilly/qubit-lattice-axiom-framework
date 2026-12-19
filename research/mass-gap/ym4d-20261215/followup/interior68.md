# IN68. A local divergence for a face with a small remainder

19 December 2026 UTC. Input aa4c136c5. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent verification open. No framework axioms.

Use the ordinary periodic isotropic four-dimensional SU(2) Wilson law with probability Haar and weight proportional to $\exp(-\beta\mathcal A)$, where $\mathcal A=\sum_p(1-\operatorname{Re}U_p)$ in unit quaternions. All four periods are even and at least $4096R$, $R$ sufficiently large dyadic. Put
$$
 \lambda=\sqrt\beta\ge R^2,\qquad L=\log(2R),\qquad
 n\asymp R^{4/7},\quad m\asymp R^{3/4}
$$
with the last two rounded down to powers of two. Write $\partial_i$ for a left rotation derivative on one link in one basis color, divided by $\lambda$. Use the Euclidean sum over **all** derivative entries before taking probability norms. The adjoint on arrays of link components is
$$
 \mathcal D a=\sum_i \big(\lambda^2(\partial_i\mathcal A)a_i-\partial_i a_i\big).
$$

For any positive face based at $y$, in its own frame, we obtain
$$
 F_y=\lambda\operatorname{Im}U_p=\mathcal D a_y+W_y,\qquad
 \|W_y\|_q+\|\partial W_y\|_q\le C\sqrt L\,m^{-3/2}
                    \quad(2\le q\le 32L).                            \tag{1}
$$
The vector output uses three columns of $a_y$. The block at any link $b$ has the form of a real scalar stencil times an orthogonal transport, averaged over grids. Before the average its norm is bounded by
$$
 k(b-y)=C(1+|b-y|)^{-3}\mathbf1_{\{|b-y|\le 4m\}} .
$$
Its first and second derivative norms are at most $C k(b-y)\sqrt m/\lambda$ and $C k(b-y)m/\lambda^2$. Paths from $y$ to the base of $b$ are a bounded number of monotone legs with a sum of square roots of straight segment lengths at most $C\sqrt m$. Here and below radii can use the maximum norm in a local lift.

## 1. Basic estimates and a single row

We use the individual face estimate [H17.3](heat17.md), $\|\lambda(1-U_p)\|_q\le C\sqrt q$. For a path interchange of two straight segments of lengths $a,b$ the second norm cost is $C\sqrt{ab}/\lambda$ by [W10.6](ward10.md). Its transfer proof works with different transverse periods since the spectral representation uses just the period along the chosen axis. The rough $q$-norm cost is $C\sqrt q\,ab/\lambda$ by unit swaps. Path differences and chords below use the Euclidean norm of quaternions. Conjugation on colors is Lipschitz for this norm.

Take any direction as time and a second one $i$ as the link direction. Use the electric faces $E_t$ of [SH67](shell67.md) and weights $w(x)$ in a spatial cube of radius $3r$, with $r=n$ or $m$. Bring both contributions
$$
           E_t(x)+\operatorname{Ad}_{g_{t-1}(x)^{-1}}E_{t-1}(x)
$$
to the spatial origin at time $t$ by the same coordinate paths. The weighted sum has $q$-norm at most
$$
             C\sqrt q\,\|w\|_{\ell^2}+C q r\,\|w\|_{\ell^1}/\lambda. \tag{2}
$$
Indeed this is the scaled **difference** of forward and reverse starting scores. Split links by parity in a transverse direction and bypass the active links by the three other sides of a face, using that parity separately. The path change has $2q$-norm $C\sqrt q\,r/\lambda$. Multiply by a scaled face using Hölder. In the bypass paths each scalar test direction is fixed on conditioning on the untouched links of the row and the opposite row. The difference bound of [VA67 §1](variance67.md) is subgaussian with scale $C\|w\|_{\ell^2}$ under this conditioning. It uses the two opposite translations of the active links, Haar substitution and Cauchy on the two identical arc factors. This proves (2). A common transport after taking the row sum preserves its norm.

## 2. A preliminary estimate with a pin

Let $P$ be a fixed distant row and $X$ the row at the present time. Suppose both distances to $P$ exceed $128n$. At any current link,
$$
 \left\| E\left(E_0+\operatorname{Ad}_{g_{-1}^{-1}}E_{-1}\mid X,P\right)
            \right\|_q
       \le C\big(\sqrt q\, n^{-3/2}+ q n^2/\lambda\big)=:D_q .        \tag{3}
$$
Here and in (3) the label zero moves with the present row. Only the **two-sided** force difference is needed. We give the details so that (1) does not depend on an improved endpoint or entropy estimate.

Use $g=\chi(\cdot/n)G$, $\psi=\mathbf1_0-\Delta g$, $H(t,x)=g(t,x)+g(t+1,x)$ as the $0i$ component of a two-form, with forward coboundary $d_{\rm c}$, positive Laplacian and cutoff of SH67 §2. The bounds used at scale $r$ are
$$
 |\nabla_{\rm lat}^{\,j}\psi|\le C r^{-4-j}\ (0\le j\le2),\qquad
 |d_{\rm c}^*H|+|d_{\rm c}H|\le C(1+|z|)^{-3}
$$
on the support of radius $3r$. Here the first estimate is for any lattice differences. On Fourier annuli of size $u\le1$ the Green integral with $j$ differences is bounded by $C_M u^{2+j}(1+u|z|)^{-M}$ by scaling and integration by parts. Summing and differencing the cutoff gives the estimates, using harmonicity off zero.

Use the unclamped dyadic paths of [WA67 §2](ward67.md) at scale $n$, rooted at the current vertex. In detail the lower corner of the side $16r$ box has coordinates $-8r+j$ with independent uniform offsets $0\le j<4r$. Descend from lower corner to child lower corner in axis order, and prepend the reverse descent to the root. For neighbors the smallest common cell side $a$ has probability at most $C/a$ at each dyadic size. Common prefixes cancel up to conjugation. The remaining loop has length $O(a)$ and sum of square roots of segment lengths $O(\sqrt a)$. This follows by geometric summation over the generations. The full path lengths are $O(r)$ and link multiplicities are bounded. Thus each transported link differs from identity in $q$-norm by at most $C\sqrt q\,a^2/\lambda$ by elementary swaps. Its grid mean cost is $C\sqrt q\,r/\lambda$.

In these frames apply the counting identity
$$
 \langle\Delta H,F\rangle
     =\langle d_{\rm c}^*H,d_{\rm c}^* F\rangle
                          +\langle d_{\rm c}H,d_{\rm c} F\rangle .     \tag{4}
$$
In a link term subtract $\mathcal D$ applied to the corresponding transported color on that link. This has conditional mean zero because the stencil vanishes on the spatial links of $X$ by $H(0,x)=H(-1,x)$, and avoids $P$. The path may depend on the varied link. Its divergence correction costs $C/\lambda$ by bounded multiplicity. Moving the generator to each incident face leaves a signed scaled face rotated by a bounded word in neighboring transported links. In a cube term compare the two orders of three adjacent swaps reversing the three axes. The products of the three transported face ratios on each side agree by telescoping. Linear imaginary parts give the signed incidence with such rotations. Products with at least two face chords cost $Cq/\lambda$ after scaling, by Hölder and bounded remaining factors. Thus after subtracting the divergence, (4) costs $C q r^2/\lambda$ in $q$-norm by the preceding grid estimate times the face bound and the $O(r)$ stencil sum.

On the left the two central faces use the desired transports up to the cost of changing a path. The weights $\psi_t+\psi_{t+1}$ pair all shell faces at successive times, on both sides of zero. Change to the paths in (2) followed by straight time transport. Each path change, including that at the two central faces, costs at most $C q r^2/\lambda$ after multiplication by the face by elementary swaps. The total absolute shell weight is bounded. For each of $O(r)$ rows, the weight norms are $O(r^{-5/2})$ and $O(r^{-1})$ respectively. Sum (2) by the triangle inequality. Taking the conditional expectation of (4) now proves (3).

## 3. Higher moments on a smaller box

For $2\le q\le 128 L$ and $a,b\le 64m$, on the same finite tori we have
$$
        D(a,b):=\|1-U_{\rm rect}(a,b)\|_q
                         \le C q^{3/2}\sqrt{ab}/\lambda .             \tag{5}
$$
Use the two martingales of [FT67 §1](finite67.md) with a different drift estimate. Take the row $P$ opposite the beginning of the time interval of length $b$. At each time $j$ let $v_j$ be the spatial product of length $a$ and $g_j^\pm$ the predictions of the forward and backward products given that row and $P$, transported by the two endpoint time links to that row before prediction. Expanding the products once about the current links gives
$$
 \|g_j^+-g_j^-\|_q\le C(aD_q/\lambda+q a^2/\lambda^2).
$$
Each insertion of the imaginary part uses (3) with the other factors fixed by the row. The real defect is half a squared chord. Telescope the remainder twice keeping unit factors and use H17.3. No conditioning of the moment bounds on a particular value of $P$ is used.

Express the path products and predictions in common frames via their two time lines. The sums of $v_{j+1}-g_j^+$ and $v_j-g_{j+1}^-$ are martingale sums based at the two respective ends by the Markov property on the circle cut at $P$. Each increment costs at most $2D(a,1)$ by Jensen. For Euclidean martingale differences the squared $q$-norm of the sum is at most $(q-1)$ times the sum of squared $q$-norms. Indeed the second derivative of $\|U+tV\|_q^2$ is bounded above by $2(q-1)\|V\|_q^2$ by Hölder, with regularization at zero, and the linear term vanishes at each martingale step. Transport the completed reverse sum isometrically to the forward frame. Their difference gives twice the net displacement up to the interior prediction differences and two endpoint errors each bounded by $D(a,1)$. Hence
$$
 D(a,b)\le C\sqrt{qb}\,D(a,1)
             + C ab(D_q+q a/\lambda)/\lambda .
$$
Now $m D_q+q m^2/\lambda\le C$ since $m n^{-3/2}+m n^2/\lambda=O(R^{-3/28})$. Use width one first with the axes exchanged and $D(1,1)\le C\sqrt q/\lambda$, then the displayed bound again. This proves (5).

## 4. Remove one face

Repeat (4) at $r=m$ with the **single** Green function $g$ in the plane of the face, taking one axis of this plane as time. There is no pin. Its adjoint stencil $d_{\rm c}^*g$ times the transported colors gives $a_y$ in (1) after averaging. All claimed stencil and derivative bounds follow by the path product rule since every path has bounded multiplicity. The central transport is identity. Put the shell and the two errors on the right of (4) after divergence subtraction into $W_y$.

At this radius each neighbor loop costs $C q^{3/2}a/\lambda$ in $2q$-norm by (5), sorting straight segments by perpendicular exchanges while retaining segment labels. The grid mean is at most $C q^{3/2}L/\lambda$. The shell path comparisons cost $C q^{3/2}m/\lambda$ before multiplying a face. To pair a single shell use row weights $w_t=(3\psi_t-\psi_{t+1})/4$. Then $\psi_t-w_t-w_{t+1}=(\psi_t-2\psi_{t+1}+\psi_{t+2})/4$ has total absolute mass $O(m^{-2})$ over space and time. Use (2) for the pairs. Consequently
$$
 \|W_y\|_q\le C\big(\sqrt q\,m^{-3/2}+q^2 Lm/\lambda\big).
$$

For the derivative, differentiate the original grid shell. Direct face derivatives cost $C m^{-2}$ by bounded incidence and the squared weights. Derivatives on the frames cost $C\sqrt{qm}/\lambda$. In the errors of (4) a differentiated scaled face costs $C(1+\sqrt{qm}/\lambda)$ in $2q$-norm. A differentiated link defect costs $C(\sqrt a+\sqrt m\,|1-V|)/\lambda$ for transported link $V$, by the common conjugation. The grid mean of $\sqrt a$ is bounded. Other rotations cost $C\sqrt m/\lambda$ when differentiated. The divergence correction has derivative at most $C\sqrt m/\lambda^2$ per link by bounded multiplicity. Thus the differentiated errors cost at most $C q^2 Lm/\lambda$ by the same products and stencil sums. Finally $L^3 m^{5/2}/\lambda=O(L^3 R^{-1/8})$. This proves (1). Its small remainder concerns a single integration by parts. The divergence itself need not be small.
