# GT138i. Resolving the Wilson trace one forecast at a time

21 December 2026 UTC. OpenAI Codex. Working proof. We sharpen [CL138i](closing138i.md) at sufficiently small fixed $\beta>0$ and resolve which links pay the cost in [CW138i](window138i.md). The leading matrices below are common to the ordinary circle and both sign averages. They are defined on the stationary cylinder with all the specified earlier links still present.

Use the conventions and disk estimates of [BC138i](band138i.md), the raw order of CW138i, and write $H_N$ for the $3V$ by $3V$ matrix, $V=N^3$, $8\mid n$. Let $k_i$ count the spatial unit squares closed at step $i$, from zero to four. Put
$$
                       b_N(n)=V^{-1}\operatorname{Tr}(u^4 H_N)^n .
$$
There are matrices $A_i$ depending on the side, coupling and prefix **set**, independent of $n$ and the choice of law among $Q,P,A$, such that
$$
 \begin{split}
 & A_i\ge0,\qquad \sum_i A_i=I,\qquad
 \sum_{p,q}|(A_i-\mathcal E_i)_{pq}|\le C u^2,\\
 & E v_i=\operatorname{Tr} A_i (u^4 H_N)^n+O((C u^6)^n)
        =\left(\tfrac{k_i}{3}+O(u^2)\right)b_N(n).                    \tag{1}
 \end{split}
$$
Here $\mathcal E_i$ is the diagonal indicator of the $k_i$ faces in question. The constants are absolute and uniform even over the reveal order. The second equality includes the absolute error of the first. In particular **every** elementary closing has the true pressure scale, which after space first is $A_\beta n^{-3/2}e^{-m_*n}$ at late periods by [DP138i](dispersion138i.md). Zero closings can still convey information. The leading terms sum to the band trace exactly. The upper and lower on each closing do not require comparison of the number of closings to the number of coarse variables.

## 1. The fixed-volume identity to the requisite order

Write $\nu=\psi^2$ for the unit stationary row density. On $L^2(\nu)$ let $\Delta_i$ be the difference of conditional expectations onto the row links through step $i$ and before it. They are orthogonal projections resolving the centered space. Use division by $\psi$ to pass from Haar vectors to this space. At fixed $N$ and $u$ small enough depending on $N$, let $\Pi$ be the actual first excited band projection and $U=\Pi B Z_0^{-1/2}$ the isometry of BC138i §4, with $B$ its normalized centered plaquette columns. Define
$$
              A_i=(\Delta_i(U/\psi))^* \Delta_i(U/\psi).               \tag{2}
$$
No eigenbasis choices within the band enter here.

Relative to $\nu\otimes\nu$ the ordinary pair has density
$$
 1+2h(x,y)+O_{N,n}(u^{4n}),\qquad
 h(x,y)=\frac{(R^{n/2}-|\psi\rangle\langle\psi|)(x,y)}{\psi(x)\psi(y)}
                       =O_{N,n}(u^{2n}).
$$
These estimates hold in sup norm by CW138i §1. For $P$ use the projection of $h$ on $X$. For $A$ average the density after squaring, giving this same projection to first order. Each $h$ is centered separately. Thus $f_i/h_i=1+2\Delta_i^Y h+O_{N,n}(u^{4n})$ by the quotient of two successive marginal densities, with the appropriate $h$. In the triangular cost, the leading quadratic term has coefficient $1/4$ on the squared relative difference. Replacing the prefix and reference forecast law by the stationary product in this term costs $O_{N,n}(u^{6n})$ since the change in density is $O_{N,n}(u^{2n})$. Consequently
$$
                 E v_i=\|\Delta_i^Y h\|_{\nu\otimes\nu}^2
                                  +O_{N,n}(u^{6n}).
$$
Orthogonality on **$X$** eliminates all cross terms between different levels. The part outside the band costs $O_{N,n}(u^{6n})$ by the squared tail in BC138i §4. The entire band here is neutral, because the columns of $B$ are neutral and $\Pi B$ spans it. Its contribution is exactly the trace in (1). This proves the order of vanishing at fixed side.

## 2. Uniformity for a single observed step

We give details of the two separate analytic bounds needed before using the maximum principle. Work on a common smaller disk in complex $u$. Transposes continue real adjoints in all bilinear expressions.

**Forecast.** The proof of CW138i §1 gives an expansion for $v_i$ with bounded sum of sup norms weighted by $e^{a l}$, $l$ the total number of faces, for any prescribed fixed $a$ by decreasing the disk. Each term depends on at most $4l$ links. For a bounded function of $d$ specified row links its complex expectation is bounded in modulus by its sup norm times $\exp(\epsilon d)$, with arbitrarily small fixed $\epsilon$ on a smaller disk. Indeed the log of their marginal density is the difference of the two pinned and unpinned logs, involving only clusters touching those links. This argument works also on the stationary cylinder by taking the time limit. It follows that $E_Q v_i$ is analytic and bounded uniformly, with no volume prefactor.

For either sign average use a fixed seam on each arc. For any pin set the log difference with a specified twist is a sum of clusters touching **a seam** and of size at least $cN$, by CW138i §2. Thus even the total weighted sup sum of the difference is at most $CVe^{-c'N}$, since only $O(V)$ faces can start such a cluster. It can be made arbitrarily small uniformly in $N\ge12$ by shrinking the disk, using an extra exponential weight. For a finite sum over labels factor out the ordinary pinned partition function. In the remaining logarithm of the average of exponentials, the Taylor series in these small differences converges absolutely also with the weighted sup sum, since a product uses at most the sum of support sizes. This applies both to equal twists for $A$ and independent twists for $P$. It gives the same bounded analytic estimate for the single-gate expansion and at most an extra constant in the marginal density bound. Thus the analytic bound for $E v_i$ holds for all three laws, even when $n$ is large relative to $N$.

**Observation of the band.** To avoid a volume-dependent bound on eigenfunctions define the row of functions
$$
                   Y_j=\Delta_i(R^j B/\psi),\qquad j\ge0 .
$$
Its entries before the $G^{-1/2}$ normalization are differences of stationary predictions of a plaquette at time $j$ given the two successive sets of links at time zero. This follows by the stationary transfer pairing with an arbitrary bounded function of the observed links. Take a single source derivative of the pinned log as in BC138i §2. Terms missing the observed edge $i$ cancel. The remaining clusters meet both $i$ and the source. Summing the weighted sup bounds over all source faces costs only a polynomial in cluster size, since their base points are within that many steps up to an absolute factor. The time limit exists termwise with exponential tails. Multiplication by $G^{-1/2}$ preserves bounded summed norms by its uniform row bound. Products use the sum of the support sizes, so the marginal estimate above gives
$$
        \left|E_\nu Y_j^{\mathsf T}Y_k\right|_\Sigma\le C,\qquad
        |D|_\Sigma=\sum_{p,q}|D_{pq}|,                                \tag{3}
$$
analytically and uniformly in $j,k,N$ and the prefix. The current edge anchors this estimate. An unanchored bound on an entire row would lose a factor of volume.

Use $D_j$ from BC138i (3), $D_0=I$, and set $J_j=\sum_{l=0}^j Y_{j-l}D_l$. At real positive $u$ the formal block resolvent identity gives
$$
 J_0=Y_0,\qquad
 J_j=\Delta_i\left((QRQ)^{j-1}QRB/\psi\right),\quad j\ge1,            \tag{4}
$$
where $Q$ here is BC138i's complementary projection. Indeed the $B$ coordinates of $(I-zR)^{-1}B$ are $W(z)$ and its $Q$ component is $z(I-zQRQ)^{-1}QRB W(z)$. Multiply on the right by $W(z)^{-1}$. In particular (4) is $O_{N,j}(u^{6j+1})$ in stationary second norm for $j\ge1$ by BC138i §3. At the same time the analytic bound in (3) for $E_\nu J_j^{\mathsf T}J_k$ is at most $C^{1+j+k}$ by the row bounds on $D_l$. Divide by the vanishing powers and use the maximum principle to get
$$
 |E_\nu J_j^{\mathsf T}J_k|_\Sigma
    \le C^{1+j+k}|u|^{6(j+k)+1_{j>0}+1_{k>0}} .                       \tag{5}
$$
This uses only analyticity of the pairings, with no uniform claim about the continuation of individual stationary wave functions.

On the circle $\Gamma$ of BC138i §4, with its $S(y)$, define
$$
 C_j=\frac1{2\pi i}\int_\Gamma y^{-j}S(y)^{-1}\,dy\, Z_0^{-1/2}.
$$
The row norms are at most $C^{1+j}$. By (4) and the block resolvent, for fixed side and sufficiently small real $u$ we have
$\Delta_i(U/\psi)=\sum_{j\ge0}u^{-4j}J_j C_j$.
Indeed the compressed resolvent of $y-R/u^4$ is $S(y)^{-1}$ and the exit from its $B$ coordinates to the other coordinates has the series (4) at $z=1/(u^4 y)$, convergent there by the fixed-side bound on $QRQ$. Thus
$$
          A_i=\sum_{j,k\ge0}u^{-4(j+k)}
                   C_j^{\mathsf T}(E_\nu J_j^{\mathsf T}J_k) C_k.      \tag{6}
$$
By (5) this extends analytically to the common disk with bounded $|\cdot|_\Sigma$. At zero it is the martingale increment Gram of Haar plaquettes. A trace has zero conditional mean until its last link is revealed and distinct traces are orthogonal, so $A_i(0)=\mathcal E_i$. The matrix is even by the spatial signs of DP138i §1. The link sign changes preserve each observed sigma field, reverse all plaquette columns, and conjugate the conditional projections. This proves the stated quadratic remainder.

For clarity, positivity and the sum rule extend throughout the small positive interval. At fixed $N$ use the spectral separation in BC138i §4 to continue the isolated projection along that interval. The Perron vector, conditional projections in (2) and the isometry are locally real analytic there. For the conditional projections use the continuous strictly positive stationary density and its marginal divisors on the compact row. The identity $B^*\Pi B=Z_0$ continues from zero, so the square root stays invertible by BC138i. Equation (6) agrees with (2) there by uniqueness of continuation. Thus positivity and the resolution of the identity follow from the actual orthogonal increments.

## 3. Uniform error and size

The trace in (1) is analytic and uniformly bounded on a common disk by (6) and the row norm of $u^4H_N$. Together with the first bound of §2 and the order from §1, division by $u^{6n}$ and the maximum principle give the first error of (1). At positive $u$ the diagonal of $(u^4H_N)^n$ is constant by spatial translations and rotations and equals $b_N(n)/3$. Positivity bounds every entry by that diagonal. Apply the absolute sum bound on $A_i-\mathcal E_i$. Since $b_N(n)\ge3(3u^4/4)^n$, the remaining absolute error is also absorbed in $O(u^2)b_N(n)$. This proves (1).

At $\beta=0$ all the costs vanish. At fixed small positive $\beta$, summing (1) over all steps uses $\sum_i k_i=3V$ and the exact matrix sum rule. Using the off-tree count in place of the number of completed faces gives the wrong normalization. At large $\beta$ [CL138i (1)](closing138i.md) survives but these two uniform analytic bounds have no continuation proved here. In particular (1) cannot yet estimate the surviving density at continuum scales. No independent review.
