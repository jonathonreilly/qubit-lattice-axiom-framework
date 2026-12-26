# GM204. A single covariance choice removes both four and six on many cuts

26 December 2026 UTC. OpenAI Codex. Working proof, pending separate check. Same Wilson model, temporal marks and $K$ as [HM204](harmonics204.md) at d88266764. Replace its spatial shifts by the fields below. The estimate here takes the average **inside** the absolute value. It treats the bent six-edge loops as well as the planar ones and needs no reflection symmetry of the changed weights.

## 1. Statement

Let $X(x)$ list the ordinary traces around all unoriented simple cycles of lengths four and six on the spatial row, one entry per edge set. Its dimension is $d\le C V$, $V=s^3$. For each temporal interval $i$ take two independent centered Gaussian vectors $h_i^-,h_i^+$ of the same covariance $Q$, independently over intervals modulo $n$ and repeated on all lifts. In addition to marking the temporal harmonics, add to the **log weight** of that step
$$
 (1-z_i^4)\big(h_i^-\cdot(X(x_i)-2\mathbf1)
                   +h_i^+\cdot(X(x_{i+1})-2\mathbf1)\big) .
$$
Choose $Q$ translation invariant with $\operatorname{Tr} Q=V\Delta^2$, $\Delta=1/\log(2\beta)$, $\beta\ge2$, by the finite optimization in §2. Each coordinate has standard deviation at most $C\Delta$, since its orbit has size at least $V/C$ by the bounded size of a cycle. There is no bound on the largest realized field over the entire torus. For arbitrary real fields all weights at real marks in $[0,1]$ remain positive. The physical endpoint is unchanged for **each** realization.

Use $E_i$ as in HM, $L_{i,e}=[z_i^e]$ for $e=4,6$ and $D_i=E_i-L_{i,4}-L_{i,6}$. For $J\subseteq[n]$, $e\in\{4,6\}^J$, set
$$
 B_{J,e}=\left(\prod_{i\in J}L_{i,e_i}\prod_{i\notin J}E_i\right)U,
 \qquad
 A_{J,e}=\left(\prod_{i\in J}L_{i,e_i}\prod_{i\notin J}D_i\right)U .
$$
Then $K=\sum_{J,e}\mathbb E_h A_{J,e}$ and we have, for $l=|J|\ge1$,
$$
 \boxed{\quad
 |\mathbb E_h B_{J,e}|\le C V\left[q(n/l)^2\right]^l,
 \qquad q=C\,\log^{7/2}(2\beta)/\beta .\quad}                         \tag{1}
$$
For all sufficiently large $\beta$ put $k=\lceil n/\log\beta\rceil$. It follows that
$$
 \boxed{\quad
 \sum_{|J|\ge k,\ e}|\mathbb E_h A_{J,e}|\le C V e^{-n/2},
 \qquad
 K=\sum_{|J|< k,\ e}\mathbb E_h A_{J,e}+O(V e^{-n/2}) .\quad}           \tag{2}
$$
Every $D_i$ on the right takes the real remainder with eighth derivative and weight $(1-t)^7/7!$. In particular this bound holds at $n\sim Cm\log L$, $s=mL$ on overlapping windows as well as isolated ones. All constants in (1)–(2) are numerical. There is no lower threshold on the physical rate hidden in a choice of $Q$.

## 2. Variational choice on open slabs

In a slab of $r=1,\ldots,n$ rows use the full isotropic Wilson action and independent end log weights $g\cdot Y_0+h\cdot Y_{r-1}$, where $Y=X-2\mathbf1$ and $g,h\sim N(0,Q)$. Write $Z_r^{\rm op}(g,h)$ for this integral and $\langle\cdot\rangle$ for its normalized expectation. Both fields act on the same row if $r=1$. Maximize
$$
         \Phi(Q)=\sum_{r=1}^n r^{-2}\mathbb E_{g,h}
                   \log Z_r^{\rm op}(g,h)
$$
over positive semidefinite translation-invariant $Q$ of the specified trace. The set is compact and nonempty. Continuity follows by the continuous square root and the linear growth bound from bounded traces. A maximizer suffices, with no concavity claim.

Define the positive matrix
$$
 M=\sum_{r=1}^n r^{-2}\mathbb E_{g,h}
             \left[\operatorname{Cov}(X_0)+\operatorname{Cov}(X_{r-1})\right] ,
$$
where the covariances are **first taken at fixed fields**. The derivative towards any other admissible $Q'$ is $\tfrac12\operatorname{Tr}((Q'-Q)M)$. Indeed interpolate the independent Gaussian pairs by $\sqrt{1-t}$ and $\sqrt t$ times independent copies of the two laws. Integration by parts in the original standard normals gives the Hessian formula for $0<t<1$. Bounded second derivatives at fixed size extend the integrated formula to the endpoints, even for singular covariances. Each same-end Hessian of the log integral is precisely the covariance displayed. There is no mixed-end Hessian term because the two fields are independent.

The matrix $M$ is translation invariant. Choose $Q'$ by averaging a real top unit vector projector of $M$ over translations and multiplying by $V\Delta^2$. Maximality and a second Gaussian integration by parts give
$$
 V\Delta^2\|M\|\le\operatorname{Tr}(QM)
 =\sum_{r=1}^n r^{-2}\mathbb E_{g,h}
                     \langle g\cdot Y_0+h\cdot Y_{r-1}\rangle .        \tag{3}
$$
This pays simultaneously for every gap length.

To bound (3), first observe that
$$
  \mathbb E_{g,h}\langle P_0+P_{r-1}\rangle
                \le C V\log^2(2\beta)/\beta ,                        \tag{4}
$$
with $P$ the spatial sum of plaquette actions without coupling as in HM §3. Repeat that proof with $g,h$ fixed. For any initial segment the changed log weight has oscillation at most $8(\|g\|_1+\|h\|_1)$. Thus the upper on its **original** expected action from relative entropy increases by at most this much. Indeed subtract the field in the Hamiltonian and bound it above and below by its range in the normalized integral. After averaging the additional charge is at most $C V\Delta$ by the trace constraint and Cauchy. This is absorbed into the $C r' V\log(2\beta)$ allowance at every prefix length $r'\ge1$, including the comparison around identity. Summing the same recursion proves (4).

Pointwise $\sum_j |Y_j|\le C P$ on any one row. Each loop lifts to a closed path in the cubic lattice since $s\ge8$. Sort its steps by axis using at most 15 adjacent interchanges, canceling inverse steps within each axis. Every interchange of different axes costs in quaternion distance at most the distance of the corresponding elementary holonomy from one. Squaring the sum costs at most a factor 15, and squared distance equals two minus trace. All used faces have bounded multiplicity in this list of local loops by translation and bounded length. This proves the pointwise comparison.

On coordinates with $|g_j|\le C_0\Delta\sqrt{\log(2\beta)}$ use this comparison and (4). On the rest use $|Y_j|\le4$ and the one-dimensional Gaussian tail, which gives $\mathbb E|g_j|\mathbf1_{\rm rest}\le C\Delta\beta^{-2}$ with a fixed large $C_0$ by the orbit estimate. The same applies to $h$. No independence of a field from the measured loop under the tilted law is being used. Substitution into (3), using $\sum r^{-2}\le2$, proves
$$
            \|M\|\le C\log^{5/2}(2\beta)/(\beta\Delta)=q .
$$
In particular the matrix of averaged **cross** covariances $C_r=\mathbb E_{g,h}\operatorname{Cov}(X_0,X_{r-1})$ has norm at most $q r^2$. Apply Cauchy first at fixed fields, then to their expectation. Both averaged variances in each unit direction are bounded by $r^2\|M\|$.

## 3. Six-edge crossings and the residual

In addition to [HM (3)](harmonics204.md), at degree six the projected crossing has kernel
$$
                   \eta_1^6\sum_{p:\, |p|=6}\chi_p(x)\chi_p(y).       \tag{5}
$$
In fact the odd-labeled edges have even incidence at every vertex by the central sign. At total degree six, if none are odd there are at most three used edges, impossible by the leaf test. If four are odd they form a square. Adding degree two to one label gives unequal labels at a two-edge vertex, with zero invariant projection. Adding a new edge gives a leaf because the square has no chord. Six odd edges must form one simple cycle, since any even-incidence graph splits into cycles and the girth is four. The unique invariant contraction and its trace normalization are the same as for the square. All odd total degrees vanish by the bipartite sign.

Repeat the slab calculation of HM §2 modulo $z_i^8$ separately at each marked step. With spatial fields held fixed, contact starts at four on each cut, so the variations of the end fields proportional to $z_i^4$ cannot enter before degree eight there. The second exterior power still requires one nonconstant coordinate per cut. Two cost at least eight, so all the discarded terms in that calculation still vanish. Between successive slab cross covariances insert the coordinate projection onto length $e_i$ times $\eta_1^{e_i}$, of norm at most one. In particular the signed coefficient for **any** choice of the lengths four and six is a single cyclic trace of the resulting product.

If the successive slabs have $r_1,\ldots,r_l$ rows, $\sum r_i=n$. Their end fields are independent, because distinct sides of even a single broken step use independent vectors. Integrate the product before taking the norm. The resulting matrices are exactly $C_{r_i}$ from §2, with the indicated projections. The trace has modulus at most $d\prod_i(q r_i^2)$. The arithmetic-geometric mean bound proves (1). All coefficient averages here are finite. For instance normalized moments of the loop traces are bounded, regardless of the end fields.

Expanding the $D_i$ gives the same subset inversion as HM, now summing over both extensions of each added index. Each fixed decorated $B_{I,e}$ of size $l$ appears in at most $2^l$ terms. There are $\binom nl 2^l$ decorated sets. Thus the left side of (2) is bounded by
$$
             C V\sum_{l\ge k} [4\exp(1) q(n/l)^3]^l .
$$
For $l\ge k$ the bracket is at most $\beta^{-1/2}$ for large $\beta$, giving (2). Taylor's formula through order seven gives the stated eighth derivative on each complementary cut. The formulas can be used at each realization before averaging. At fixed volume even the integrated derivatives are integrable in the fields, since on the real cube the unperturbed single-face kernels have positive minima and the extra action and its derivatives grow at most linearly in the fields before exponentiation.

## 4. Two tests at eight

* Leaving only an arbitrary **single** longer simple loop at a cut would miss terms. At eight a plaquette in label two and two spatially disjoint fundamental squares are both allowed. For two vertex-disjoint squares the unit invariant is the product of their traces. Their number is of order $V^2$. Also the logarithm and the third exterior power can now contribute. The estimate $d=O(V)$ and the deletion of the third exterior power in §3 both fail for this attempted extension.
* Even a single independent mode exhibits the issue with treating a second selection as another covariance. For one broken cut and a two-state row, use a scalar reading $X$ with mean $m_0$ and variance $v>0$, and kernel $1+xX(x_0)X(x_1)$ in the row probability measure, with scalar $x=z^4$. The one-step matrix in the constant and standardized reading basis has trace $1+x(m_0^2+v)$ and determinant $xv$. Writing $y=xv/(1+x(m_0^2+v))^2$, the signed log is $\log(1-3y)-2\log(1-2y)$. Its quadratic coefficient is $-2v m_0^2-5v^2/2$. The mean term is invisible to a rule using only $v^2$. In a slab with many plaquettes one must cancel products with the genuine higher crossing terms before bounding such means. This control does not assert cancellation in Wilson.

The next issue is the connected part at degree eight, including the change of fields, or a direct estimate of the full higher-order remainder in (2). No bound for that remainder, total matching, vacuum simplicity or physical gap is deduced.
