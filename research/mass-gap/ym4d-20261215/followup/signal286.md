# AH286. Sampling both sides of a slow Wilson signal without a lower bound on its overlap

30 December 2026 UTC. Working argument with [checks](signal286.py). The cut proof and the graph interpretation use a common Gaussian direction. See the [source comparisons](sources286.md). No empirical premise or external verification.

## 1. The exterior tensor as a sampling law

Keep the ordinary isotropic four-dimensional pure Wilson SU(2) transfer of [SG286 §1](graph286.md), normalized by the actual Perron root with both half actions and integrated time links. Use any of those sizes, including **every sequence** $s\ge 2M$ with $M/m\to A_0>0$. Write $A=R^M$ on the real Haar row space, $\lambda_0=1\ge\lambda_1\ge\cdots\ge0$ for its levels, $r=\lambda_1$ and $Z=\operatorname{Tr}A$. The following also applies to the finite normalized positive semidefinite graph transfer in §4. Entrywise nonnegativity is required separately. For rank one the interval kills the complement, so set the loss reading below to one and skip the construction.

Choose an even integer $p\ge2$, let $L=A^p$ and put
$$
 e_2=\tfrac12[(\operatorname{Tr} L)^2-\operatorname{Tr} L^2],\qquad
 H=((\operatorname{Tr} L)L-L^2)/e_2.
$$
These formulas for $H$ are unchanged by a common positive rescaling of $A$. With $B=A^{p/2}$, take the four-index tensor
$$
 X(x,a;b,c)=B(x,b)B(a,c)-B(x,c)B(a,b).
$$
Integrate its square over all four indices to get $4e_2$. Contracting all but the first index of $X$ against a second copy gives $2e_2 H$ by expansion. Thus its normalized squared law has first marginal $H(x,x)/2$. In particular $H$ is a Gram kernel. Use $H(x,y)=w(x)w(y)\langle u_x,u_y\rangle$ with $w(x)=\sqrt{H(x,x)}$ and unit $u_x$ the normalized tensor section. Ignore $w=0$ in sampling. The kernel diagonals here are the actual factorized ones, with all integrals justified by the Hilbert–Schmidt factor $B$ and Fubini.

Equivalently, put probability proportional to $(\lambda_i\lambda_j)^p$ on unordered pairs $i<j$. The eigenvalues of $H$ in the transfer basis are the inclusion probabilities. In particular
$$
 0\preceq H\preceq I,\qquad \operatorname{Tr}H=\|w\|^2=2,\qquad
 1-r\le D:=\operatorname{Tr}[(I-A)H]
 \le -\frac p{p-1}\log r+\frac{2\log Z}{p-1}.                                     \tag{1}
$$
Indeed $D$ is the mean sum of two deficits, at least one of which is at least $1-r$. Bound the sum above by $-\log(\lambda_i\lambda_j)$ on the sampled support. If $E_q=\sum_{i<j}(\lambda_i\lambda_j)^q$, Jensen bounds that mean by $\log(E_1/E_p)/(p-1)$. Use $E_1\le Z^2$ and $E_p\ge r^p$.

## 2. A bounded loss with a common sign

Take a common standard Gaussian linear process $g$ on the space of the $u_x$ and split by the sign of $g(u_x)$. In the continuous case take independent standard normals in a countable orthonormal basis, with the series converging almost surely for almost every row by the unit variance and Fubini. Let $S$ be the plus set, $s_+=\|w1_S\|^2$, $s_-=2-s_+$. Keep this sign experiment if
$$
                            s_+s_-\ge1/8 .
$$
The probability of retention is at least $1/5$, uniformly even at arbitrarily small second overlap. To prove this, the probability of separation of two rows is $\theta/\pi$ for $\theta=\arccos\langle u_x,u_y\rangle$, by planar Gaussian rotation. Use
$$
 \frac{1-\cos\theta}{\pi}\le\frac{\theta}{\pi}
                    \le\sqrt{\frac{1-\cos\theta}{2}}
$$
from integration of sine and concavity of sine on the half interval. Integrate the lower against $w(x)^2 w(y)^2$. The integral of the cosine is $\langle w,Hw\rangle\le2$. Thus $2\mathbb E s_+s_-\ge2/\pi$, and $s_+s_-\le1$ proves the claim. Both unnormalized masses are then at least $1/16$.

On retention choose a fair side $T=S$ or $S^c$, sample $x$ there with density $w^2/s_T$, and calculate
$$
            Y=\frac{(A(w1_T))(x)}{w(x)},\qquad
            \mathcal L=\mathbb E[1-\min(1,Y)\mid\text{retained}] .
$$
All expectations in this definition include the fair side and the final row. Put $v_T=w1_T/\sqrt{s_T}$. Then the conditional mean of $Y$ given the split and side is $q_T=\langle v_T,A v_T\rangle$ and its second moment is at most $\|A v_T\|^2\le q_T$. No supremum bound on the density or inverse minimum probability enters. We obtain
$$
 \boxed{\qquad \frac{1-r}{2}\le \mathcal L
                \le 40(1+\sqrt2)\sqrt D .\qquad}                     \tag{2}
$$

For the lower use $q_S+q_{S^c}\le1+r$ by orthogonality and min–max. For the upper put $U=\langle w,A w\rangle$. Then $2-D\le U\le2$ by nonnegativity and contraction. The integral of $A(x,y)w(x)w(y)(1-\cos\theta)$ is $U-2+D\le D$. By Cauchy and the angular upper the expected **ordered** cross mass is at most $\sqrt{UD/2}\le\sqrt D$. For the clipped loss keep the unrestricted row sum until after applying the positive part. For a fixed direction,
$$
 \sum_T s_T\,\mathbb E[(1-Y)_+\mid S,T]
 \le\int w|w-Aw|+\iint_{\text{opposite signs}} A(x,y)w(x)w(y)\,dx\,dy.
$$
Indeed on $T$ write $w-A(w1_T)=w-Aw+A(w1_{T^c})$. The first integral is at most $\sqrt{2D}$ by Cauchy and $(I-A)^2\preceq I-A$. The second has expectation at most $\sqrt D$.
Here zero-mass terms are taken as zero before conditioning. Retention costs a factor at most five, dividing by either side mass at most sixteen, and the fair side gives the factor one half. This proves (2).

This is an overlap bound on the **endpoint distribution obtained after reweighting**. It does not assert that a rare state occupies macroscopic Haar or vacuum mass. For the Wilson operator one may set $p=2\lceil W\rceil$, since $\log Z\le\log Z_B=o(W)$ by EX283, where $B$ here denotes the short period of SG286. It follows that if an arbitrarily slow direction is present, both conditional unit readings return almost entirely over the fixed physical interval, in probability under accepted signs. There is no choice of packet or vacuum eigenfunction in the sampling law. A lower $\mathcal L\ge\eta>0$ uniform on those sizes would force $\liminf D>0$ by (2) and $\limsup r<1$ by (1). This would apply after every prior wait by the spectral theorem. The use of $p$ is at finite mesh only. Convergence of continuum correlations over $p$ intervals is not assumed.

## 3. A Wilson estimate after sign selection

There is also a uniform test of what the reweighted end laws see at short distance. In SG286 notation let $F$ be EX283's deleted pair event at fixed tolerance, using the short-circle density on both ends of a $b$-step interval. Under the law of a **single** length-$M$ Wilson path with nonnegative unit end $v_T$ at each end, normalized by $q_T$, we have
$$
     \Pr_T(\text{any of the }k\text{ consecutive blocks falls in }F)
                 \le k e^{-cW}/q_T .                                   \tag{3}
$$
Indeed for a marked block the operator before normalization is $R^j E R^{M-b-j}$ with $E=R^b 1_F$ entrywise. One flank has length at least $(M-b)/2$. The squared norm estimate of EX283 §4 bounds this operator by $e^{-cW}$ using just that flank. This is uniform over the selected ends. Use a union bound, without treating these observations as independent. Thus in the collapsing case even the two sign-selected laws with $q_T\ge1/2$ both have the normal short information, except with exponentially small probability. The probability of choosing a side with smaller $q_T$ tends to zero by §2. Repeating the same observation cannot force the loss in (2). A product with the arbitrarily rare two-state factor of SG286 has the same conclusion for the **Wilson** short-pair event by tensoring the one-block estimate with contractions. Its collapsing version actually defeats the desired lower. Discard the route through atypically low short information on one of the selected sides.

## 4. Integer evaluation and multiplicity

Use [SG286 (1)](graph286.md) with polynomial degree and optionally the common deletion of [CP286](common286.md). Keep **one** side and let $J=(GG^*)^{k/2}$, $A=J/\|J\|$. Even powers on the full bipartite dilation would already have two top directions. Write $q$ for the row dimension and take $p=2\lceil\log^2(2q)\rceil$. Here $\log Z\le\log q$ in (1). Thus $\mathcal L\to0$ in probability on the graph whenever the Wilson interval level tends to one. A fixed lower in probability excludes that collapse, with no comparison of individual eigenvectors or exchange of a growing power and the error of SG286. In particular the fixed-interval result is not inferred from (2) at a period increasing like $\log L$.

The integer tensor obtained using $B=J^{p/2}$ has exactly the required normalized sections. One can replace $\|J\|$ in the reading by $(\operatorname{Tr}J^p)^{1/p}$. Its ratio to $\|J\|$ lies between one and $q^{1/p}$, so the mean loss changes by at most $1-q^{-1/p}$, using the first moment bound. An exact replication of vertex $i$ uses the sum of squares of its integer tensor section as its multiplicity. The total multiplicity is $4 e_2$ computed with $L=J^p$ and can be enormous. Its bit length is $O(pk\log(2q+2q'))$ with $q'$ the other side size, by the walk interpretation. Conditional sampling uses these weights directly. One integer power calculation suffices per graph. At fixed graph, each accepted experiment uses an expected at most five independent Gaussian directions, one fair side and one weighted row. For tolerance $\epsilon$ and failure probability $\gamma$, $\lceil1/(4\gamma\epsilon^2)\rceil$ independent accepted experiments suffice for the bounded mean by Chebyshev. This does not estimate the probability of drawing the graph itself.

An approximate replication with at most $2qk^2+q$ vertices suffices to convert **both** selected probes to ordinary indicators in a matrix isometric to $A$ on its supported part. Use $t_i=\lceil q k^2 w_i^2\rceil$, omitting zero entries, and entry $A_{ij}/\sqrt{t_i t_j}$ between each pair of copies. The group-constant isometry sends a basis vector to the normalized group indicator. Thus the pullback of the indicator of all copies on side $T$, divided by $\sqrt q\,k$, has components $\sqrt{t_i/(qk^2)}1_T$. Its norm difference from $w1_T$ is at most $1/k$ by summing the rounding errors in squares. On a retained side, normalization costs at most $8/k$ in norm difference. Each side uses at least $qk^2/16$ copies. The Rayleigh error is at most $16/k$. This replication is applied to the already powered matrix. No new independent paths are generated, and no bounded-degree claim is made for this last matrix.

## 5. Two controls and decision

For the two-state reversible transfer with masses $1-\epsilon,\epsilon$ in symmetric coordinates, eigenvalues $1,r>0$ and any $\epsilon\in(0,1)$, $H=I$ for every $p$. Retention selects opposite signs and the two readings are on the individual states with equal probability. Their mean loss is exactly $(1-r)/2$, independent of how fast $\epsilon$ tends to zero. Without the reweighting, sampling the two singleton returns at their stationary masses instead would give $2\epsilon(1-\epsilon)(1-r)$, tending to zero even for a fixed gap. On larger sides the zero-deleted massless shell has a level tending to one at fixed positive physical time. With the short heat bound in SG286 §6 it still has $\log Z=o(W)$, so it actually gives $\mathcal L\to0$. The same is true for an additional exact vacuum. The logarithmic-period GA30.5 comparison addresses the positive spectral sector under different hypotheses.

**Decision.** The small-overlap obstacle for this sampling law has been removed. The long exterior weighting has not been estimated by a bounded-cost short dynamics. Next seek a fixed positive lower on the probability that $Y\le1-\eta$, for some fixed $\eta>0$, **after** the common sign and side selection. By boundedness that suffices for (2)'s strict loss. Keep both occupations on the same Wilson law and the actual interval between the endpoints. Neither this probability lower, an interacting total matched construction, simple vacuum, Wilson gap nor general-group solution has been obtained.
