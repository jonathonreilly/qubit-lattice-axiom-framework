# PC114i. A local Gaussian comparison in both probability directions

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [IN111i §§2–3](interior111i.md), [IR111i §2](return111i.md), [XC70 (1)](cross70.md) and [LR114i (2)](likelihood114i.md). Independent verification open.

## 1. Statement

Use the four-dimensional infinite-volume Wilson laws in LR114i at $\beta\to\infty$. Use XC70 (1) in each direction, which divides out a **finite** set of crossings. On limits of ordinary even cubes this follows directly by temporal gauge at one crossing, positivity of the remaining return and reinstating the untouched positive convolution factors by the Schur product. On general stationary Gibbs laws we use the working proofs of [CU52 §§1–3](continuum52.md) and XC70 §1. No phase uniqueness, rate, heat or matching hypothesis is used.

Set
$$
 m\to\infty,\qquad m\le\beta^{1/22},\qquad
 r=\lceil m^{4/3}\log(2m)\rceil,\qquad \lambda=\sqrt\beta .
$$
Round box sizes to integers. In a cube of side comparable to $m$ (any fixed comparison constants), take a prescribed tree of depth $O(m)$. Gauge it to identity with its root frame described below. Write $X$ for the $\lambda$-scaled principal logarithms of the links and $Y=dX$ for their additive curls, with $d$ the lattice exterior difference. In this chart gauge-invariant readings of the original box are exact functions of $Y$. Indeed $Y$ recovers the tree section linearly by summing on faces spanning each chord loop. Then exponentiate each recovered link, using this prescription also on unrestricted Gaussian data. Changing a common root conjugates all the links together.

Let $\gamma$ denote the restriction to this cube of the centered Gaussian of covariance the orthogonal projection onto square-summable additive curls (closed span) on the infinite lattice, independently in each of three colors. For any fixed $0<\alpha<1$, every measurable event $A$ on these coordinates satisfies
$$
 \begin{split}
 P(Y\in A)&\le C_\alpha\gamma(A)^\alpha+e^{-c r^4},\\
 \gamma(A)&\le C_\alpha P(Y\in A)^\alpha+e^{-c r^4},\\
 \sup_A|P(Y\in A)-\gamma(A)|&=o(1).
 \end{split}                                                     \tag{1}
$$
These statements use the patch tree frame for $Y$, without independently rotating its individual links. They apply in particular after any common measurable mapping. The exponent on $m$ is a sufficient range. The two errors $e^{-c r^4}$ and $o(1)$ serve different purposes.

## 2. An exponential bound on a single plane

Fix one orientation and a crossing sheet in a patch of side $O(r)$. Let $D,E$ be adjacent rows in temporal gauge. For each tested crossing $e$ bring $Z_e=\lambda\operatorname{Im}(D_e E_e^{-1})$ to one origin by a prescribed lower row path of length $O(r)$ in this patch. Take one Cartesian component of their weighted sum,
$$
 S=\sum_e b_e(D)\cdot Z_e,\qquad
 b_e(D)=a_e\operatorname{Ad}_{P_e(D)^{-1}}u,\qquad
 \sum_e a_e^2=1,\quad |u|=1 .
$$
With constants uniform in this choice,
$$
              E e^{tS}\le C e^{t^2/2}
           \quad\text{for } |t|\le c\lambda/(r^{5/2}\log(2r)).     \tag{2}
$$

Include the path edges in the removed set of XC70 (1) with zero coefficients. Write $K(D,E)$ for the product of the crossing factors on that set. Put $D_t=(\exp[t b_e(D)/\lambda]D_e)_e$ and similarly $E_t$. The kernel $K$ has a continuous Gram map. Apply XC70 (1) to the Gram of any real linear combination of its maps at $D_t$ and $D$. By row symmetry the resulting two by two matrix is symmetric. Its determinant gives
$$
 \left(E\,\frac{K(D_t,E)}{K(D,E)}\right)^2
                    \le E\,\frac{K(D_t,E_t)}{K(D,E)} .
$$
This uses no change of variables. On the left the log ratio is at least $-tS-t^2/2$ by the quaternion second derivative. On the right use the maximum $M$ of $\lambda|D_e-E_e|$ on the enlarged crossing set. The two prefix rotations give
$|b_e(D)-b_e(E)|\le C|a_e|rM/\lambda$ by telescoping. In computing each new chord, remove the common left rotation. Its change as a vector has size at most $|t|\,|b_e(D)-b_e(E)|/\lambda$ since the imaginary quaternion exponential is 1-Lipschitz. In the **upper** bound on the log ratio the square of this change has negative sign. Thus that log is at most $C|t|r^{5/2} M^2/\lambda$ using $\sum |a_e|\le Cr^{3/2}$. By LR114i (2) and a union bound, $\Pr(M>v)\le C r^3 e^{-cv^2}$. In particular $E\exp[c' M^2/\log(2r)]$ is bounded for small $c'$, proving (2) with both signs.

## 3. Patch and harmonic component

Take an enclosing lattice cube of radius $8r$. Include the local tree and a boundary tree of depth $O(r)$ in a single patch spanning tree of depth $O(r)$ rooted on the boundary. Contract each specified tree, take a shortest path tree from the contracted boundary and restore them. Condition on the exterior including the surface. Its tree rotations are fixed before gauging the interior forest with one edge per interior vertex. The remaining interior coordinates have product Haar reference by conditioning on that forest and changing variables at the interior vertices. Denote this conditioning data by $\omega$ and the resulting true conditional law by $P_\omega$. Use $X$ also for the full patch coordinates, $F=dX$. The tree frame on the little cube now includes the path from the patch root.

For the same boundary values use the additive Gaussian law $Q_\omega$ of density proportional to $e^{-|F|^2/2}$ in the free logs with Lebesgue measure. Write $P_f,P_0$ for the projections onto all patch curls and onto those with zero tangential boundary potential. The conditional mean and covariance of $F$ are
$$
                  F_0=(P_f-P_0)F,\qquad P_0 .                     \tag{3}
$$
Indeed a curl-free difference is a gradient with constant boundary value for its potential, hence zero in the forest section. Every zero-boundary curl representative can be put in that section by an interior gradient. This proves injectivity and the affine minimum formula. The mean depends just on the boundary. Use $C$ as a subscript for restriction to the central cube and let $\Sigma,\Sigma_0$ be the covariances of $\gamma$ and the central conditional Gaussian. On the open central curl space,
$$
 c I\le\Sigma_0\le\Sigma\le I,\qquad
                  \operatorname{tr}(\Sigma-\Sigma_0)\le C m^4 r^{-4}. \tag{4}
$$

For the lower bound take the least-norm central potential for a given curl $y$. Its norm is $\le Cm\|y\|$ by the open product path calculation of [VS111i §3](speed111i.md). In four dimensions take cosines on vertices and sines on edges of each interval of $l$ vertices. Difference sends mode $j$ to its edge mode times $2\sin(\pi j/(2l))$ up to sign. On mode products curl is exterior multiplication by the four multipliers, bounded below by $c/m$ off gradients. **Reflect** the potential into neighboring cubes by folding each coordinate back into the interval, reversing the link when needed. The extended curl is the same reflected curl since the map preserves the boundary of every elementary square. Cut off the extension with a scalar equal to one on the cube and zero beyond the adjoining copies, with edge changes $\le C/m$ (evaluate at link midpoints). Its curl costs at most $C\|y\|$ by the product difference bound and bounded repetition. This gives a bounded right inverse to restriction, proving the first inequality by duality. Extending zero-boundary fields by zero proves the second inequality.

For a central unit face $e$, $c_e=(P_f-P_0)e$ has norm $\le Cr^{-2}$ and first norm $\le C$. Indeed use the infinite form Laplacian $\Delta$ and cut off both $d^*\Delta^{-1}e$ and $d\Delta^{-1}e$ at distance comparable to $r$ inside the patch. Their $d$ and $d^*$ images lie respectively in the smaller space and perpendicular to the larger. The residual in their sum versus $e$ is bounded by $Cr^{-4}$ on $O(r^4)$ cells. Here a first Green difference at distance $r$ costs $Cr^{-3}$ by the Fourier shell argument of [IR111i §3](return111i.md), and the cutoff difference costs $C/r$. Project the residual, then use Cauchy for first norm. Restricting a unit global curl to the patch cannot increase its norm, so $\Sigma_{ee}\le(P_f)_{ee}$. Sum $\|c_e\|^2$ over all central faces and colors for (4).

## 4. Uniform exponential moments on the retained region

On the full patch, put $M=\max_p\lambda|1-U_p|$ and $W=(\sum_p\lambda^2|1-U_p|^2)^{1/2}$. From LR114i (2),
$$
       P(W>K r^2)\le e^{-c r^4},\qquad
       P(M>v)\le C r^4 e^{-cv^2}                                   \tag{5}
$$
for a sufficiently large fixed $K$. Take good exteriors $\mathcal G$ on which the conditional probability in the first bound is at most $e^{-c r^4/2}$. Their complement costs at most that much. All constants below allow fixed enlargement of $K$.

On $W\le K' r^2$, for any fixed $K'$, every scaled tree log is at most $Cr^2 M$ by filling the corresponding loop of length $O(r)$ with $O(r^2)$ path interchanges and using angle versus chord. Let $Z$ be the collection of scaled **four-real-coordinate** face differences $\lambda(U_p-1)$ in this frame. Include the additive curl as a purely imaginary quaternion. Expansion of the four links gives
$$
 \|Z-F\|_2\le C r^6 M^2/\lambda,\qquad \|F\|_2\le C r^2 .          \tag{6}
$$
The first bound uses $O(r^4)$ faces and error $C r^4M^2/\lambda$ each. For the second use $M\le K'r^2$ and $r^8/\lambda\to0$. On a good exterior there is such a witness with $K'=K$, so $\|F_0\|_2\le C r^2$. Under $Q_\omega$ the same order bound with a larger constant holds for $\|F\|_2$ except on mass $e^{-c r^4}$ by the normal square moment in dimension $O(r^4)$. There $|X_e|\le Cr^2\|F\|_2\le Cr^4$ for all edges by the additive tree filling. This lies in the principal chart, and expanding as in (6) gives $W\le C r^2$ since $r^{10}/\lambda=o(r^2)$. Thus with a fixed sufficiently large $K'$ the **same** set $\mathcal B$ of principal coordinates with $W\le K' r^2$ has both conditional masses $\ge1-e^{-c' r^4}$ on $\mathcal G$.

The mean $v=(F_0)_C$ obeys, for each fixed $q>0$,
$$
                \int_{\mathcal G} e^{q\|v\|^2}dP(\omega)=1+o(1).    \tag{7}
$$
To see this, evaluate $c_e\cdot F$ in the true law on $\mathcal B$. Replacing by the imaginary part of $Z$ costs $Cr^4 M^2/\lambda$ by the first norm of $c_e$. Split by orientation and crossing plane. Within each plane take paths of length $O(r)$ in the lower sheet to one common origin. Changing from the tree frame to these transports costs $Cr^3 M^2/\lambda$ in total by the tree log bound, up to an overall rotation on each sheet which disappears in the norm. For a sheet of nonzero coefficient norm, normalize its coefficients in second norm, and take the three component tests in (2). Their vector norm is frame independent. The sum of the removed coefficient norms per $e$ is $\le C\sqrt r\|c_e\|_2\le C r^{-3/2}$. Consequently
$$
     \|v\|\le C m^2\left(r^{-3/2}Z_*+ r^4 M^2/\lambda\right)
                  \quad\text{on }\mathcal B ,
$$
where $Z_*$ is the maximum of the normalized sheet vector lengths for all these choices. There are polynomially many tests in $r$. Each is at most $C r^{3/2}M\le Cr^{7/2}$ there. The range of (2) exceeds any fixed multiple of $r^{7/2}$ eventually since $\lambda\gg r^8$. Chernoff with both signs gives $P(\mathcal B,Z_*>u)\le C r^C e^{-c u^2}$ throughout. The squared second term costs at most $C m^4 r^{12}M^2/\lambda^2$ since $M^2\le C r^4$. Both
$$
        (m^4 r^{-3}+m^4 r^{12}/\lambda^2)\log(2r)=o(1)
$$
by the stated scales. Integrating the two tails and using Cauchy bounds the exponential moment on $\mathcal B$ by $1+o(1)$ (split at a large multiple of $\sqrt{\log(2r)}$). Since $v$ is fixed given $\omega$ and $P_\omega(\mathcal B)$ is uniformly near one on $\mathcal G$, (7) follows.

## 5. Normalize before projecting

On $\mathcal B$ write
$$
 \frac{dP_\omega}{dQ_\omega}=c_\omega e^{L},\qquad
 L=\frac{\|F\|^2-W^2}{2}
          +2\sum_{\rm free}\log\frac{\sin(|X_e|/\lambda)}{|X_e|/\lambda}.
$$
Here the sum uses the free interior triples after tree fixing, the value at zero is continuous, and constants including fixed face terms can be absorbed in $c_\omega$. From (6) and $|X_e|\le Cr^2 M$,
$$
 |L|\le C r^8 M^2/\lambda,\qquad
                E_P[1_{\mathcal B} e^{q|L|}]\le1+o(1)              \tag{8}
$$
for each fixed $q$, since $(r^8/\lambda)\log(2r)\to0$. This is integrated under the true law. Using only the supremum over $\mathcal B$ in (8) would lose the range in §1.

On good exteriors,
$$
 c_\omega=\frac{E_{P_\omega}[1_{\mathcal B}e^{-L}]}{Q_\omega(\mathcal B)},
 \qquad
 c_\omega^{-1}\le
 \frac{Q_\omega(\mathcal B)E_{P_\omega}[1_{\mathcal B}e^L]}
      {P_\omega(\mathcal B)^2}
$$
by Cauchy. Thus $c_\omega$ and its inverse have all fixed positive moments bounded on $\mathcal G$ by conditional Jensen and (8), and $c_\omega\to1$ in probability there. On $\mathcal G\cap\mathcal B$ the likelihood in either direction has bounded moments of every fixed order under $P$, hence also under $P(d\omega)Q_\omega$ by weighting with the inverse. It tends to one in probability under $P$ and the inverse tends to one in first norm there by uniform integrability. The two omitted masses are exponentially small. This proves total variation convergence and comparison in both directions by Hölder with any fixed exponent less than one, before discarding the exterior.

Finally on the central curl space whiten by $\Sigma$. By (4) the conditional covariance becomes $I-D$ with $D\ge0$, $\operatorname{tr}D=o(1)$, and the mean becomes $a=\Sigma^{-1/2}v$. Relative to standard normal $z$ the log ratio has absolute value at most
$$
 C\big(\operatorname{tr}D+z^t D z+\|a\|^2+
                        |z^t(I-D)^{-1}a|\big) .
$$
Indeed diagonalize $D$ and expand the density. For each fixed order the quadratic exponential costs $\prod_i(1-O_q(1)D_i)^{-1/2}=1+o(1)$ with a fixed positive coefficient depending on that order. The linear exponential costs at most $2e^{C_q\|a\|^2}$ by the two signs. Thus (7) and Cauchy give all fixed moments of both likelihoods on $\mathcal G$ under the common exterior times $\gamma$, and by a change of density under the conditional Gaussian as well. The log ratio tends to zero in probability there by (4),(7). This gives the second total variation comparison and both Hölder bounds. Use exponent $\sqrt\alpha$ at each comparison, reduce $c$ for the exceptional sets and project to obtain (1). No estimate on a worst exterior is involved.
