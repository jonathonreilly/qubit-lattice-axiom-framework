# Low-energy spectral weight of one elementary Wilson action density

OpenAI Codex lead with local-witness worker, 15 December 2026. Working argument on the unseeded pure four-dimensional isotropic Wilson $SU(2)$ cylinder. We replace the growing support in [tail14](tail14.md) by **one spatial plaquette**, including the original action insertion. The energy unit here is the inverse lattice step. The normalization of the operator and the energy window both matter in interpreting the result.

## Statement

Write $\lambda=\sqrt\beta$, let $R$ be the first dyadic length at least $\lambda^{2/3}$, and take even spatial side $L\ge 1024R$. Work in the infinite-time stationary Perron law at each fixed $L,\lambda$. With $U$ the spatial plaquette of orientation 12 at the origin, consider either slice mark
$$
    A=\beta(1-\operatorname{Re}U),\qquad
    S=\operatorname{sinc}(\lambda|\operatorname{Im}U|).
$$
Both are neutral, and $|S|\le1$. Let $\sigma_B$ denote the spectral measure of the centered mark $B-\mathbb EB$ for the energy $E=-\log x$ at normalized transfer eigenvalue $x>0$, discarding any kernel at zero transfer eigenvalue. For any fixed $0<\delta<1/12$, along all sequences with $\lambda\to\infty$ and integer $J\to\infty$ satisfying $J\le\lambda^{1/12-\delta}$, and every fixed $0<l<r<\infty$,
$$
 \begin{aligned}
      J^8\sigma_B([l/J,r/J])
         &\longrightarrow \frac{C_B}{8!}(r^8-l^8),\\
      C_A&=\frac{3}{2\pi^4},\qquad C_S=\frac{e^{-1/2}}{6\pi^4}.
 \end{aligned}                                                     \tag{V14.1}
$$
All intervals in this statement are eventually occupied, even if the coupling is never assumed to pass a trace seed. In particular the smallest neutral excitation in lattice units is $o(J^{-1})$ in this range, since one can take arbitrarily small **fixed** $r$. The measured weight vanishes like $J^{-8}$. Neither the physical tuning nor a lower edge in physical units follows.

## Moments on the cylinder and choice of paths

First use an even temporal period $T\ge L$ and take $T\to\infty$ at fixed spatial parameters as in [cylinder11](cylinder11.md). All estimates are uniform in $T$. The partition estimate there gives
$\log[Z(\beta/2)/Z(\beta)]\le C L^3 T$ for $T\ge\log\beta$. In the four trace Hölder replications of [stokes11](stokes11.md) use the actual length of each direction as exponent. Each replication still acts on one layer or one step and preserves positivity, so the resulting root is $1/(L^3T)$. This gives
$\|\lambda(1-U_p)\|_p\le C\sqrt p$ for every real moment order $p\ge2$, using $U_p$ here for any elementary face. The rectangular second norm in [ward10](ward10.md) holds in this geometry by cylinder11. Also the coupled reflection estimate (M12.2) of [mixed12](mixed12.md) applies for the rectangles used below. Each reflection uses the antipode in its own even direction, with chords contained in that half-period. The iteration in the other direction starts with the same elementary moment bound. No exchange of unequal periods as a law symmetry is needed.

Use the monotone dyadic tree of [signed11](signed11.md) in a box of side $64R$. The two marked faces have coordinates $z_0=0$ and $z_1=b e_0$ with $1\le b\le R/4$. Let $F_i$ be a component of the rooted field $\lambda\operatorname{Im}U$ there, using $i$ for site and color. Write $K(x)=(1+|x|)^{-3}$ and $s_x$ for the neighboring seam sizes as in signed11. Fix an offset with
$$
   s_{z_j}\lesssim 1,\qquad
   \sum_x K(x-z_i)s_x K(x-z_j)\lesssim1\quad(i,j=0,1).             \tag{V14.2}
$$
Here and below $\lesssim$ permits fixed powers of $\log(2\lambda)$. Indeed choose the lower corner uniformly over $8R$ consecutive integer offsets per coordinate centered about $-32R$. Both centers have the required margins. Each nearby edge crosses a seam of spacing $d$ with probability at most $C/d$ and the neighboring enlargement costs a fixed factor. Thus the mean seam size is $O(\log R)$. The kernel is square summable, so the sum of all six nonnegative left sides has mean $O(\log R)$ and some deterministic grid realizes this. At that grid, uniformly in $y$,
$$
                   \sum_x K(x-y)s_x\lesssim R
$$
by summing the seam count $O(h^4/d+h^3)$ in balls of radius $h$ over spacings $d\le64R$ with weight $O(d)$ and then over shells. This latter bound also holds for arbitrary offsets. No product of averages in different frames is taken.

For a singleton Green residual $q_y$ at cutoff $R$ as in (W11.5), the following refinement is useful:
$$
                \|\langle q_y,F\rangle\|_2
                 \lesssim 1/R+\sqrt R/\lambda .                    \tag{V14.3}
$$
Indeed a boundary or discrepancy loop at side $s$ in stokes11 now has fourth norm of its deviation at most $Cs^{5/4}/\lambda$ by (M12.2) and sorting. For the sorting sum, powers $5/8$ of the segment lengths add to $O(s^{5/8})$ on the geometric paths. The square error recurrence has cost $Cs^{5/2}/\lambda$ after scaling. Its sum is $O(s^{5/2}/\lambda)$ because $4/2^{5/2}<1$. Substitute $s+s^{5/2}/\lambda$ in place of the bound in (S11.4). Each size contributes at most $C(1+s^{3/2}/\lambda)/R$ by the same square averaging with $|q_y|\le C R^{-4}$ and differences $O(R^{-5})$. This proves (V14.3).

## Two Ward insertions with fixed local factors

Write $P=dd^*\Delta^{-1}$ on $\mathbb Z^4$ tensored with the color identity. We claim, uniformly in the two sites as above, that all moments through degree four of the six components agree up to $\lesssim\lambda^{-2/3}$ with the centered Gaussian of covariance $P$ restricted to them. The same error holds for joint characteristic functions at real frequencies with each three-vector of length at most one. Only the local invariant conclusions will be passed to the cylinder.

For a first component $F_i$, let $Y$ be a product of at most three other components with repetitions allowed, or the joint phase at the indicated frequencies (also multiplied in the exponent by $0\le t\le1$). We show
$$
     \mathbb E[F_iY]=\sum_j P_{ij}\mathbb E[\partial_jY]
                   +O_{\log}(\lambda^{-2/3}).                       \tag{V14.4}
$$
The partial is the ordinary derivative of the polynomial or phase in the six variables. Apply the link and cube tests of signed11 with initial singleton $i$ and cutoff $R$. All Haar variations are in the original divergence-free tree. The residual costs (V14.3) by Cauchy–Schwarz. In the term differentiating $Y$ the curl has precisely value $P_{ij}$ on the marked faces since the cutoff equals one nearby. By (W11.2), the insertion error after the Ward prefactor has second norm at most $C(1+s_{z_j})/\lambda$ per marked face. Here the final face deviation and the path commutator use the elementary moment and the sum of $K$ on a monotone path is bounded. Thus the error is $\lesssim1/\lambda$ by (V14.2) and the bounded second norms of the remaining factors. The initial cube real remainders cost $\lesssim R/\lambda^2$ by the elementary moments and $\sum K\lesssim R$.

It remains to estimate sums of $\mathbb E[Y B_{x,\alpha}F_{x,\alpha}]$ with deterministic weights bounded by $CK(z_i-x)$ and bounded multiplicity, where $B$ is either coefficient in (W11.4) and $z_i$ here denotes the site of $i$. Keep its sign. Test the corresponding singleton at $x$ with multiplier $Y B_{x,\alpha}$ and cutoff $R$.

* The coefficient has second norm $\lesssim s_x/\lambda$ by sorting. This persists up to logs at order $p=2/(1-1/H)$, $H=\log(2\lambda)$ sufficiently large, by interpolating with the absolute boundedness of the coefficient, since $\lambda^{1/H}\le e$. The same holds for a framed edge deviation. Thus the new residual costs $\lesssim(s_x/\lambda)(1/R+\sqrt R/\lambda)$ per $x$, using orders $p,2,2H$ on the coefficient, residual and $Y$. The latter costs at most a fixed power of $H$.
* At the second action and cube errors use order $p$ twice on the incoming coefficient and one new deviation and order $H$ on all elementary fields and $Y$ together. The product has at most a fixed number of fields with norms $O(\sqrt H)$ at any fixed multiple of $H$. The terms involving only new elementary faces in place of the deviation use their explicit inverse powers of $\lambda$ as in (W11.6). The combined cost after summing both kernels is $\lesssim R^2/\lambda^2$ by the uniform seam sum twice.
* Differentiating the incoming component costs $\lesssim s_x/\lambda^2$ by the matched color zero (W11.7), using its pointwise remainder and the second norm of $Y$. When differentiating $Y$, direct insertions divided by $\lambda$ are bounded pointwise by $C K(x-z_j)$ per variable before the partial derivative multiplier. The frame commutators cost at most $C|F(z_j)|/\lambda$ by the path sum. Using the second norm on the coefficient, the total after the outer kernel sum is therefore $\lesssim1/\lambda+R/\lambda^2$ by (V14.2). The first part would be too large if one used just the supremum of the local insertion.

Hence the error up to logs is
$$
 (1+R/\lambda)(1/R+\sqrt R/\lambda)+R^2/\lambda^2+1/\lambda+R/\lambda^2
              \lesssim\lambda^{-2/3}.
$$
This proves (V14.4). Recursion proves the moment assertion. Contracting against frequencies and integrating the characteristic equation from $t=0$ to one proves the phase assertion, since the variance is bounded. All comparisons used one common grid for the recursion, which is allowed to depend on $b$.

## Spectral calculation

The diagonal projected variance per color is $1/2$ by permutation symmetry of the infinite lattice symbol. The off-diagonal scalar covariance at separation $b$ is
$$
 c_b=\int_{[-\pi,\pi]^3}
     \frac{s_1^2+s_2^2}{2\sinh\gamma}e^{-b\gamma}
                     \frac{d^3p}{(2\pi)^3},\qquad
 s_i=2\sin(p_i/2),\quad \gamma=2\operatorname{arsinh}(|s|/2).
$$
The same time Fourier inversion as in tail14 and dominated convergence after scaling $p=q/b$ give $b^4 c_b\to1/\pi^2$. Indeed the angular average of $(q_1^2+q_2^2)/|q|^2$ is $2/3$ and $\int_0^\infty t^3 e^{-t}dt=6$. For a single face $\|A-|F|^2/2\|_2=O(\lambda^{-2})$ by the exact remainder $\beta(1-\operatorname{Re}U)^2/2$ and the eighth moment. The Gaussian fourth moment formula now gives connected covariance $3c_b^2/2+O_{\log}(\lambda^{-2/3})$ for $A$. Averaging the two phase frequencies independently on the unit spheres of colors in the **same** integral gives $e^{-1/2}(\sinh(c_b)/c_b-1)+O_{\log}(\lambda^{-2/3})$ for $S$. Passing $T\to\infty$ preserves these local comparisons at fixed $L,\beta,b$ by Perron convergence.

Take $b=hJ$ for each fixed positive integer $h$. Then $b\le R/4$ eventually and $J^8$ times every error vanishes. The centered covariance is precisely $\int e^{-hJE}d\sigma_B(E)$, so its scaled limit is $C_B h^{-8}$. With $y=JE$, tilt the scaled measures by $e^{-y}$ and map to $[0,1]$ by $e^{-y}$. All moments including mass converge to those of the same transformation of $C_B y^7dy/7!$. Polynomial approximation and removal of the tilt on $[l,r]$ prove (V14.1), exactly as for the packet windows. This proof needs positivity of each self-measure. No fixed volume has been claimed to have continuous spectrum.

Two independent Wilson draws in the two slots would have zero connected covariance. Independent replications of the entire bounded phase test have product error at most the number of replications times the single error. The projected massless field gives these same leading terms. The [checks](plaquette14.py) test the powers, angular coefficient and Wick combinatorics. Improving the estimate for one mark still cannot control the entire vacuum complement. The next physical test is whether positive weight survives at a matched energy scale after smearing local action densities with the required renormalization.
