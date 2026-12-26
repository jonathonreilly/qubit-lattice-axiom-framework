# PQ213x. Exact recovery on a separated phase grid

26 December 2026 UTC. Use [PH213x §§1–3](phase213x.md)'s true stationary isotropic Wilson SU(2) transfer $X=P^b$ and deformed two-row operator $Y(z)$ on centered invariant rows. Both spatial half weights, time links and the actual Perron normalization remain in the law. We remove the overhead of PH213x (6) by changing the phase weights. A two-point version gives relative error $4^{-h}$ on squared losses with $h$ prescribed rows visited just once. These are working estimates. The absolute interacting upper is open.

## 1. Positive quadrature with optimal omitted arc

For $2\le d\le D$ consider all polynomials $F$ of degree at most $D$ for which $F-F(1)$ is divisible by $(1-z)^d$. Put $r=\lfloor d/2\rfloor$.

* For $d=2r$ use the roots of $\zeta^D=-1$ and $\theta_j=(2j-1)\pi/D$.
* For $d=2r+1$ use the roots of $\zeta^D=1$, omit $1$ and set $\theta_j=2j\pi/D$.

Delete the first $r-1$ conjugate pairs at arguments $\pm\theta_j$. On the remaining $D-d+2$ nodes normalize to a probability $w$ the positive weights
$$
        |1-\zeta|^{-2r}\prod_{j=1}^{r-1}(\cos\theta_j-\operatorname{Re}\zeta).
$$
For any $0<\rho\le1$,
$$
       F(1)=E_w F(1-\rho+\rho\zeta),\qquad
                |\arg\zeta|\ge\pi(d-1)/D .                        \tag{1}
$$
Apply the affine substitution first. Write the difference as $(1-\zeta)^d G(\zeta)$. After multiplication by the unnormalized weights the result on the grid is
$$
    (-\zeta)^r(1-\zeta)^{d-2r}G(\zeta)
    \prod_{j=1}^{r-1}\left(\cos\theta_j-\frac{\zeta+\zeta^{-1}}2\right).
$$
This uses only powers $1,\ldots,D-1$ and vanishes also at the deleted points, including one for odd $d$. Its sum over the full grid is zero.

The omitted arc is optimal on the specified circle for positive recovery from these polynomial conditions alone. By invertible substitution it suffices to use $\rho=1$. Put $\epsilon=d-2r$, $s_0=(-1)^{d+1}$ and
$$
      G_*(z)=\frac{1-s_0 z^D}
      {(1-z)^\epsilon\prod_{j=1}^{r}(z^2-2z\cos\theta_j+1)}.
$$
This is a polynomial of degree $D-d$, since all the indicated distinct roots are on the grid. For $z=e^{it}$ with $\pi\ge |t|>\theta_r$ the real part of $(1-z)^dG_*(z)$ is
$$
       \frac{(-1)^r |1-z|^{2r}(1-s_0\cos(Dt))}
              {2^r\prod_{j=1}^r(\cos t-\cos\theta_j)}\ge0 .
$$
It vanishes only on the grid. By continuity it also vanishes at $\pm\theta_r$ since the numerator has a double zero there. Any positive exact recovery on this closed arc must therefore be supported on the retained nodes. At least $D-d+2$ nodes are necessary for any finite support avoiding one, since otherwise the zero moments of $(1-z)^d z^k$ for $0\le k\le D-d$ force all masses to vanish by Vandermonde. Thus no larger exclusion works and at equality the weights are unique by the one-dimensional nullspace and normalization. Even the universal inequality $|F(1)|^p\le E|F|^p$ for scalar polynomials and fixed $p>0$ forces exactness by testing $1+\delta(1-z)^dG(z)$ and varying complex $\delta$ at zero.

## 2. All levels on the Wilson cylinder

Take $d=b+1$, $D=K$ counted layers. For $K<d$ the operator $Y(z)=X$ identically. Otherwise use (1) and put $V=Y(1-\rho+\rho\zeta)$. The deformed layer acts on the orthogonal complement of its projection by the scalar $1-\rho+\rho\zeta$. It is contractive. At $\rho=1/2$ this scalar has modulus at most $\cos(\pi b/(2K))$ at **every** node. By PH213x §3 the polynomial hypotheses hold. On bounded row operators define
$$
 \mathcal T(C)=E[V^* C V]=XCX+E[(V-X)^*C(V-X)] .
$$
The identity follows from $EV=X$. Thus for every integer $p\ge1$,
$$
 \boxed{\quad
 X^{2p}\preceq\mathcal T^p(I)\preceq I,\qquad
 \operatorname{Tr}_c P^{2bp}
 \le\operatorname{Tr}\mathcal T^p(I)
 \le E\operatorname{Tr}|V|^{2p}.\quad}                              \tag{2}
$$
Iterate positivity for the first pair. The middle trace is the expected squared Hilbert–Schmidt norm of a product of $p$ independently chosen $V$'s, so Schatten Hölder and arithmetic-geometric mean give the last bound. All traces here remove the constant exactly, with finiteness by PH213x §5. With one **common** phase on all $p$ passages use (1) with $F=Y^p$ at $D=pK$. The vanishing order $d$ persists, giving
$$
       \operatorname{Tr}_c P^{2bp}\le
                 E_{w_{pK}}\|Y(1-\rho+\rho\zeta)^p\|_{\rm HS,c}^2 .   \tag{3}
$$
The omitted angle in (3) shrinks by $p$ compared with (2). The two averages generally differ. The independent uniform-grid cost discussed after PH213x (6) is not required with these weights.

One can give a subset of the spatial-row bands in PH213x (4) one common parameter. Use $d$ equal to the total number of rows in the subset and $K$ the sum of their layer counts, keeping $d\ge2$. The product divisibility gives the order and other parameters can be fixed at zero. Splitting a simultaneous layer changes its deformed action. Many other rows can undergo long unmodified schedules.

## 3. Two damped readings with a relative bound

Mark $h\ge2$ different rows from zero through $b$. Require exactly one counted layer touching the spatial links in each marked row. Split those projections by marked row as above and deform only these $h$ factors. There is no bound on the other visits. Let $R$ be the real fully updated two-row operator. Then
$$
        Y(z)=X+(1-z)^h E,\qquad E=R-X.                             \tag{4}
$$
Indeed the multiaffine difference vanishes when **any** marked projection is bypassed. The two row readings lie on opposite sides of an unchanged spatial row, including the case of a held endpoint. Thus it has the product of all the linear factors. Evaluation at zero identifies the coefficient.

Put $\alpha=\pi/(2h)$ and take $z_\pm=1-\cos\alpha\,e^{\pm i\alpha}$. These have modulus $\sin\alpha$ and yield $V_\pm=X\pm i\cos^h\alpha\,E$. This is the smallest possible maximum modulus for positive recovery in the disk from the family (4) alone. For $|z|<\sin\alpha$, $|\arg(1-z)|<\alpha$ and $\operatorname{Re}(1-z)^h>0$. Use both signs equally in $\mathcal T$. Then
$$
 \boxed{\quad
 (1-4^{-h})(I-X^2)\preceq I-\mathcal T(I)\preceq I-X^2 .
 \quad}                                                            \tag{5}
$$
Indeed $z'_\pm=1-2\cos\alpha\,e^{\pm i\alpha}$ lie on the unit circle. Averaging the two contractive squares there gives $X^2+4^h\cos^{2h}\alpha\,E^*E\preceq I$. The same calculation on the inner pair has just $\cos^{2h}\alpha$ multiplying $E^*E$. This proves (5), even for a single arbitrarily small loss after any prior wait. If $q=\|X\|$ off the constant, (2) and (5) imply
$$
      q^{2p}\le\|\mathcal T^p(I)\|\le [q^2+4^{-h}(1-q^2)]^p
$$
by positivity. Conjugation makes the two Schatten norms identical. One should not infer termwise complex singular domination from real parts. Even $X=xI_2$ plus the imaginary perturbation $i x\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ can have singular values $2x,0$.

**A cost that remains.** With $c=\cos^h\alpha$, the single-phase heat obeys
$$
  \operatorname{Tr}|V_+|^{2p}\ge
  \operatorname{Tr}(X^2+c^2E^*E)^p\ge
           \operatorname{Tr}X^{2p}+c^{2p}\operatorname{Tr}|E|^{2p}.    \tag{6}
$$
Use convexity of the Schatten $p$ power for the first bound. The column with entries $X,cE$ has the same nonzero squared singular values from either side. Deleting the off-diagonal blocks on the output cannot increase the Schatten norm, by averaging with a sign reversal. Thus multiplicities of artificial errors still matter for this trace. The averaged iteration in (2) is a separate candidate.

The phase weights are positive but the underlying trajectory expansion is complex. For the two chosen values the total absolute weight per passage is at most $(\sin\alpha+\cos\alpha)^h\le e^{\pi/2}$. Summing the proper subwords before sampling improves this to $\sqrt{1+c^2}+c\le1+\sqrt2$, via $V_\pm=(1\mp ic)X\pm icR$. This last estimator includes the unupdated passage. With paired independent histories, phases held in common in a squared entry, $p$ passages and unit-bounded tests, $\lceil(1+\sqrt2)^{4p}/(\epsilon^2\xi)\rceil$ independent batches suffice by Chebyshev for additive error $\epsilon$ with failure probability at most $\xi$. This is not a trace estimator without further basis and truncation costs.

## 4. Discrimination and decision

At $b\asymp m$, $2bp\sim C_*m\log L$, (2) or (3) transfers the **same** absolute or [GA30.5](activation30.md) log bound without overhead in heat. The absolute excess $L^{-\gamma+o(1)}$ would give a physical norm at most $e^{-\gamma T/C_*}$ after each fixed increment $T$, spatial size first at each large cutoff and then refinement. The weaker logarithmic test retains its probe and vacuum requirements. A single extra energy with $mE=L^{-2}$ defeats the absolute bound, and the soft Bose cube in GA30 defeats the logarithmic bound. In PH213x §6 the gapped Gaussian upper holds on the whole disk since $|1-z|\le2$, including (2) and (3).

The two damped readings remove the overhead and limit the relative error in small physical deficits by (5). They do **not** resolve the hard upper. In particular $X$ is exactly the real part, as a real-kernel decomposition, of $V_+$. Expanding back into $X$ and $R$ risks assuming the desired result. Try to bound (2) directly from conditional resampling of the unmarked rows at the same physical period, or work on invariant pair heat in [HT212c](heat212c.md). [Finite diagnostics](quadrature213x.py) test the exact recovery, extremal arc, contraction price and a failed singular claim. Same-family working result. No physical lower or interacting construction is assumed or obtained.

## 5. A different weighting extends PH213x to every diffusive budget

Write $R=Y(0)$ for a general schedule as in §2 and $x_j=s_j(X)$. For **every** $K$, even when PH213x's small-error constant is too large, there is an absolute $a>0$ such that with $c=a/(1+K/b^2)$,
$$
 c(1-x_j)\le1-s_j(R)\le c^{-1}(1-x_j),\qquad
 c(I-X)\preceq I-\operatorname{Re} R\preceq c^{-1}(I-X).             \tag{7}
$$
Here the real part is Hermitian. This uses a *different* positive quadrature on the full grid. If $K<b+1$ we are done. Otherwise set $D=K+1$, $r=\lfloor(b+1)/2\rfloor$. On the roots of $\zeta^D=-1$ uniform probability $\mu$ gives $E_\mu Y=R$ since $\deg Y<D$. Put $y=|1-\zeta|^{-2}$. Every linear combination of $y,\ldots,y^r$ gives exact recovery of $X$ upon normalization whenever the weights are positive. Indeed $y^j(1-\zeta)^{2r}=(-\zeta)^j(1-\zeta)^{2r-2j}$, so the difference has only powers $1,\ldots,D-1$. Here only $2r$ vanishing orders are used.

Index distinct $y_i$ in decreasing order by distance $(2i-1)\pi/D$ from the held phase, with multiplicity two except possibly at the antipode. Put $\ell=\lfloor r/2\rfloor$, $n=r-\ell+1$, $u=y/y_{\ell+1}$. Use
$$
 w=1-\left[\prod_{j=1}^\ell(1-y/y_j)\right]F_n(u),\qquad
 F_n(\sin^2 t)=\frac{\sin^2(nt)}{n^2\sin^2 t}.
$$
The squared sine quotient is a polynomial of degree $n-1$ in $u$ by expanding into cosines of even multiples, and $F_n(0)=1$. Thus $w$ is of the required form. It is exactly one on the first $\ell$ pairs. Elsewhere $0<u\le1$ and the product lies in $[0,1]$. Uniformly,
$$
  w\asymp\min(1,n^2u)\asymp\min(1,r^4/i^2).
$$
Indeed $1-\prod(1-y/y_j)\le\ell u$ there. For $n^2u\ge2$ one has $F_n\le1/2$. Otherwise take $t=\arcsin\sqrt u$ and use
$$
 1-F_n(u)=\frac4{n^2}\sum_{k=1}^{n-1}(n-k)\sin^2(kt).
$$
The upper follows from $|\sin kt|\le k\sqrt u$, the lower by $k\le n/2$, where $kt\le\pi/2$ and $\sin(kt)\ge2k\sqrt u/\pi$. Finally $y_i\asymp(D/i)^2$ gives the index comparison, valid also on the first pairs.

Consequently $\mu w\asymp\min(1,r^2/D)$ by summing the inverse squares, and $\min w\asymp\min(1,r^4/D^2)$. Each of $\mu$ and $\nu=w\mu/(\mu w)$ therefore dominates $c$ times the other. Since $R=E_\mu Y$, $X=E_\nu Y$ and the samples are contractions,
$$
 R=cX+(1-c)U,\quad X=cR+(1-c)W
$$
for contractions $U,W$. Taking Hermitian parts and using $s_j(A+B)\le s_j(A)+\|B\|$ proves (7). It applies in the same stationary padding limits as PH213x. An arbitrarily small loss cannot be masked by any fixed multiple of the diffusive budget, even for a nonsymmetric sweep. To turn (7) into a gap one would still have to prove the physical loss for the **updated crossing**, including conditioning at the two readings.

This budget dependence is sharp up to constants from the scalar polynomial and contraction properties alone. For $K\ge2d^2$ apply Markov's polynomial inequality on $[0,K]$ to real polynomials $H$ of degree at most $d-1$. The derivative is bounded by $2(d-1)^2\|H\|_\infty/K$, so by nearest integer $\|H\|_\infty\le2\max_{j=0,\dots,K}|H(j)|$. Extend the functional $H(1)-H(0)$ from grid evaluations by finite Hahn–Banach to obtain coefficients $a_j$ of total absolute sum at most $4d^2/K$. Then
$$
 f(z)=1-z+\sum_{j=0}^K a_jz^j+5d^2/K
$$
has real part at least $d^2/K$ in the disk, and $f-f(1)$ vanishes to order $d$ by applying the functional to falling factorials. Also $f(1)=5d^2/K$ and $f(0)\ge1$. Thus $1-\epsilon f$ is a disk contraction for all sufficiently small positive $\epsilon$ and its deficit at zero relative to the deficit at one is at least $K/(5d^2)$. This example does not realize a Wilson schedule.
