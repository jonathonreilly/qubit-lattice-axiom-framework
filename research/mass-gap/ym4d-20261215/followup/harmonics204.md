# HM204. Removing the fourth temporal degree on many cuts at weak coupling

26 December 2026 UTC. OpenAI Codex. Working proof, no independent check. Pure four-dimensional isotropic Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, integrated time links, ordinary spatial torus of even side $s\ge8$, $V=s^3$. No empirical or framework input. The evaluation point is the supplied physical transfer with both spatial half weights. This is an upper on an explicit part of its signed heat, including arbitrarily long intervening **fully interacting** slabs. No convergence of a Taylor series at the evaluation point is used.

## 1. Which contribution is small?

In the three periods $n,2n,3n$ use the same marks $z_i$ on intervals $i$ modulo $n$. On each temporal face mark harmonic degree $l$ by $z_i^l$, keeping its Wilson coefficient. Also take two triples $h_i^-,h_i^+$ with components in $[0,\Delta]$, $0<\Delta\le1$. Add
$$
             (1-z_i^4)h_i^-,\qquad (1-z_i^4)h_i^+
$$
to the three spatial plaquette couplings on the row **before**, respectively **after**, that step, adding both contributions if applicable. The triples refer to the three spatial orientations. Take them independently uniform in their cubes and identical on all lifts. This is a choice of interpolation. At the evaluation point $\mathbf1$ every addition vanishes identically. At zero the changes are important. No bound on isotropic susceptibility at every coupling is presumed.

Write the log partition combination $U=\log Z_n+\log Z_{3n}-2\log Z_{2n}$ with those weights. Constants per period cancel, including any choice of Perron scalar. Thus $U(\mathbf1)=K$ in [TA200 §1](thermal200.md) with step lengths $n,2n,3n$. For each index let
$$
 E_i f=f|_{z_i=1},\qquad L_i f=[z_i^4]f,\qquad D_i=E_i-L_i ,
 \qquad
 B_J=\Big(\prod_{i\in J}L_i\prod_{i\notin J}E_i\Big)U,\quad
 A_J=\Big(\prod_{i\in J}L_i\prod_{i\notin J}D_i\Big)U .
$$
Different indices commute. Then $K=\sum_{J\subseteq[n]} A_J$ for each choice of the triples. The $D_i$ here have only degrees six and higher in the precise integral sense below. For $\beta\ge2$ and a numerical $C$ set
$$
                  q=\frac{C\log^2(2\beta)}{\beta\Delta}.
$$
We obtain
$$
 \boxed{\quad
 \mathbb E_h|B_J|\le 3V q^{|J|}\quad(J\ne\varnothing),\qquad
 \mathbb E_h\sum_{|J|\ge k}|A_J|
       \le 3V\sum_{l=k}^n {n\choose l}(2q)^l
       \quad(1\le k\le n).\quad}                                    \tag{1}
$$
In the first estimate the unselected intervals are already at one. In particular with $\Delta=\beta^{-1/2}$ and $k=\lceil n/\log\beta\rceil$, the second bound is $\le 6V e^{-n/4}$ for all sufficiently large $\beta$. Indeed $2eq\log\beta\le\beta^{-1/4}$ eventually. It follows that
$$
      \left|K-\mathbb E_h\sum_{|J|<k} A_J\right|\le6V e^{-n/4}.         \tag{2}
$$
This also gives existence of a deterministic choice with the absolute tail bound. At fixed mesh $m$, $V=m^3L^3$ and $n\sim Cm\log L$ with fixed $C>0$ in the period prescription, the error divided by $V$ saves a power $Cm/4+o(1)$ of $L$. The error is small on refinement in this order. The retained sum is open.

## 2. The coefficient after summing the intervening slabs

Normalize each temporal face by its constant harmonic. In unit quaternion coordinates its kernel is the one-link convolution of [FC204 §1](caps204.md) with degree $l$ multiplier $\eta_l z_i^l$. For $0\le z_i\le1$ it is strictly positive. Indeed multiplying by $z_i^l$ is harmonic extension into the unit ball evaluated at radius $z_i$, by the homogeneous harmonic expansion. The boundary function has a strictly positive minimum. Factorial decay from the series in FC §2 gives analyticity through the interval. Hence the logs are real analytic near the real cube in finite volume.

At a single step integrate all temporal links, leaving row endpoints $x,y$. The kernel through degree five is
$$
  1+\eta_1^4 z_i^4\sum_p \chi_p(x)\chi_p(y),\qquad
               \chi_p(x)=\operatorname{Tr}U_p(x),                     \tag{3}
$$
with $3V$ unoriented elementary spatial squares. For verification, a used spatial edge carries a nonconstant harmonic of its temporal face. At an endpoint with only one used edge the vertex average vanishes. A nonempty support therefore contains a cycle of length at least four. Total degree is even by flipping all vertex gauges on one sublattice, using the even torus. At degree four the cycle is a square with fundamental labels. On these four edges the invariant subspace has dimension one, since each of the four degree-two vertices has just the scalar intertwiner of two fundamental factors after orienting the cycle. Its unit vector is $\chi_p$ by Haar orthogonality. The projected convolution acts there by $\eta_1^4$, proving (3). Equivalently integrate the fundamental indices around the square. Here $0<\eta_1<1$ from averaging a coordinate against the strictly positive one-link density.

At $z_i=0$ the crossing has constant kernel on **all** lifts. Cutting there factors each multiple-period partition into the appropriate power of the single period for arbitrary other marks and arbitrary repeated spatial weights. Thus $U$ vanishes there, and (3) gives contact through degree three and zero fifth coefficient. The spatial changes cannot affect those cancellations. In particular on $U$ and after operations on other indices,
$$
                 D_i f=\int_0^1\frac{(1-t)^5}{5!}
                         \partial_i^6 f|_{z_i=t}\,dt .               \tag{4}
$$
This identity is a finite real remainder formula. The change of spatial weights first affects mixed coefficients beyond the leading contact in a marked interval. To see this, regard all spatial weights as independent fixed parameters until after taking the coefficient. The signed log is divisible by $\prod_{i\in J}z_i^4$ locally at the marked zeros for **every** such parameter. Substitution therefore only evaluates the parameters at the marked zeros for $B_J$.

Break the $|J|=l$ selected steps, with all other steps at one. There are $l$ ordinary open slabs in cyclic order, possibly just one row each. In slab $i$ let $X_i,Y_i$ be the vectors of traces $\chi_p$ at its first and last rows. They coincide for a single row. Use the normalized open law with full spatial weight on every row and the prescribed additions at its two ends. Set
$$
    M_i=\mathbb E\binom{1}{X_i}(1,Y_i^t),\qquad
    C_i=\mathbb E X_iY_i^t-\mathbb E X_i\,\mathbb E Y_i^t.
$$
Then
$$
                    B_J=\eta_1^{4l}\operatorname{Tr}\prod_i C_i .     \tag{5}
$$

Here is the subtraction in detail. Work modulo powers $z_i^5$ for marked indices. Divide out the product of open partition functions on every copy, which cancels in $U$. In cyclic order use $W=\prod_i M_i\,\mathrm{diag}(1,\eta_1^4 z_{\text{next cut}}^4 I)$, one diagonal after each slab. The three integrals are $\operatorname{Tr}W^b$ for $b=1,2,3$ by (3). Write $e_b=\operatorname{Tr}\wedge^b W$. Each second exterior power of a diagonal requires at least one marked factor and the third requires two. Thus $e_2$ is proportional to the full marked monomial, $e_3=e_2^2=0$, and $e_1$ starts at one. By the elementary trace identities the signed log is
$$
          \log(1-3e_2/e_1^2)-2\log(1-2e_2/e_1^2)=e_2 .
$$
The only surviving exterior coordinates pair the constant index with one trace index. The corresponding minors of $M_i$ are exactly $C_i$, proving (5). With no spatial action and every cut marked, these covariances are identity matrices by Haar, giving $3V\eta_1^{4n}$. For the doubled log the factor is twice that, in agreement with [TL103 (5)](tensor103.md).

## 3. Uniform control of an endpoint action

Consider one slab of $N$ rows. The only perturbations are the nonnegative shifts at the two ends, each bounded by one per orientation. With $P_i$ the sum of $1-\operatorname{Tr}U_p/2$ over row $i$, put $a_i=\mathbb E P_i/V$. We need
$$
                   a_0,\ a_{N-1}\le C\log^2(2\beta)/\beta            \tag{6}
$$
uniformly even as $N$ diverges. Bounding the total action of the entire slab and dividing by its length would not control the two ends.

Gauge the time links to identity along this open interval. This is a measure-preserving row rotation at fixed temporal links and leaves all spatial actions invariant. For $1\le r<N$, condition on rows $r$ and later. In the conditional integral use the nonnegative action $H$ from the first $r$ rows, their internal bonds and the last bond into row $r$. Its conditional mean is at most minus the log conditional partition against product probability Haar, by nonnegativity of relative entropy. Restrict all $3rV$ links to balls of radius $1/\beta$ around the corresponding link on row $r$. Each has measure at least $c\beta^{-3}$ by spherical polar coordinates. The four-link product changes in norm by at most $4/\beta$ by telescoping. The temporal pairs also change by at most $2/\beta$. On this event $H\le r\beta P_r+C rV$ including the bounded additions. The lower $H\ge\beta\sum_{i<r}P_i$ now yields
$$
           S_r:=\sum_{i<r}a_i\le r a_r+C r\log(2\beta)/\beta .
$$
Consequently $S_r/r\le S_{r+1}/(r+1)+C\log(2\beta)/(\beta(r+1))$. Stop at $m_0=\min(N,\lceil\beta\rceil)$. To bound $S_{m_0}/m_0$ use the same comparison around identity instead of row $m_0$. At worst there is one outer set of $3V$ temporal bonds costing $\le6\beta V$, absent if $m_0=N$. This gives $S_{m_0}/m_0\le C\log(2\beta)/\beta$. Summing the harmonic losses proves (6), also in the reversed direction.

## 4. A covariance operator bound by varying only end weights

Let $\Sigma$ be the $3V$ by $3V$ covariance of $X$ at the first row. For one orientation $\alpha$ write $P_\alpha$ for its sum of actions without coupling on that row. Then
$$
       \|\Sigma\|\le 4\sum_\alpha \operatorname{Var}(P_\alpha)/V .     \tag{7}
$$
For each orientation separately, translation invariance diagonalizes its covariance in spatial Fourier modes. Fix two tangential momenta and consider the corresponding normalized sum of centered traces with base in one spatial layer. Its correlation against the conjugate translate at any displacement $d=1,\ldots,s-1$ along the remaining axis is nonnegative. Indeed reflect through the midpoint between the two supports' centers, at $(d+w)/2$ with $w=0$ or $1$ the width along that axis. The original support $[0,w]$ fits in the closed half including its opposite boundary because $w\le d\le s-w$. Reflection gives the translated trace, including for a reversed orientation. Tangential phases are unchanged before conjugation.

For completeness, reflection positivity here only needs ordinary axial cuts. At site cuts fix the two boundary hyperplanes and pair the two half integrals as a square. At bond cuts the crossing plaquettes pair parallel links of the two sides after transporting the upper hyperplane by the crossing gauge variables. Each factor $\exp(\gamma x\cdot y)$ has a positive kernel expansion by powers of the dot product for $\gamma\ge0$. The product commutes with simultaneous vertex rotations, since the coefficients are constant along the reflection axis. Integrating crossing links projects onto the corresponding invariant subspace and preserves positivity. The two seams use disjoint copies of these positive kernels. The open time boundary and the altered end couplings are tangential data, identical on the two halves. This proves the assertion for the complex tangential sums by the sesquilinear pairing.

The partial correlation sequence thus has its Fourier maximum at zero. Remove momenta successively to get the same conclusion for the full spatial transform. The zero-momentum eigenvalue for the trace is $4\operatorname{Var}(P_\alpha)/V$. For the three orientations together apply the triangle inequality for standard deviations and Cauchy to the three coefficient norms. This proves (7) without a sign assumption between different plaquette orientations.

Holding all other additions fixed, varying the corresponding first-row component $h_\alpha$ gives
$$
 \int_0^\Delta \operatorname{Var}(P_\alpha)\,dh_\alpha
       =\mathbb E_{0}P_\alpha-\mathbb E_{\Delta}P_\alpha
       \le C V\log^2(2\beta)/\beta
$$
by finite-volume differentiation and (6). This is also true when the last row coincides with the first, keeping its own addition fixed. Thus $\mathbb E_h\|\Sigma\|\le q$ after increasing $C$. The last-row covariance obeys the same estimate. By Cauchy, the norm of the cross covariance is at most the geometric mean of the two norms. Hence $\mathbb E_h\|C_i\|\le q$.

Different slabs in (5) use disjoint components of the independent additions, including when one selected interval separates two single rows. Thus the absolute trace is bounded in expectation by $3V q^l$. This proves the first estimate of (1). Expand each $D_i=E_i-L_i$ to obtain
$A_J=\sum_{I\supseteq J}(-1)^{|I|-|J|}B_I$.
Each $B_I$ occurs at most $2^{|I|}$ times. This proves the rest of (1).

## 5. What is still unbounded

Equation (5) itself also holds for exactly isotropic spatial weights, with no additions, but §4 uses their average to control the operator norm. Equation (2) is for the exact isotropic **endpoint**. Permitting the additions inside the interpolation is essential to this proof. The cost of their removal lies in (4). The proof bypasses diagonal reflections on an ordinary torus and any assumption that a β-average controls a prescribed β.

For the residual at least $n-k+1$ different temporal variables carry sixth derivatives in (4). Estimating the derivative of each log separately, or paying a volume factor per differentiated interval, would destroy the saving. Even a much smaller nonzero density of fourth-degree terms can still be present in that residual. This result neither establishes a positive heat rate nor rules out an interacting massless spectrum. The singularity in [SZ204](seams204.md) is in a different variable, which charges the same amount to every nonconstant transfer harmonic. It gives no radius bound for the present real remainder.
