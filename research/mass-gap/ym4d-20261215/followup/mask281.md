# PM281. A positive Wilson compression using a fixed angular threshold

30 December 2026 UTC. Working argument on [SC280 §§1–5](signs280.md), [OB281 §§2–4](obstruction281.md) and their inputs. [Diagnostics](mask281.py). This uses the same projection at every time. It retains three flat bits beside the continuous adjoint record, and uses a fixed threshold on that record to decide which signs to average. This last dependence matters. [OB281](obstruction281.md) is an obstruction for **fixed** sign subspaces with uniform characters in a different comparison.

## 1. The positive kernel

Take ordinary isotropic four-dimensional Wilson SU(2), probability Haar, one face cost $\beta(1-\operatorname{Tr}U_p/2)$, integrated temporal links and both spatial half weights. Work on a periodic spatial cube of side $s=2M$, $M$ even, $M/m\to A_0\in(0,\infty)$, $\beta\sim(11/(3\pi^2))\log m$ as in [UV235](outside235.md). Put $V=s^3$, $q=2V+1$, $R=T/\|T\|$ and $Z_M=\operatorname{Tr}R^M$. Use SC280's spatial tree, with chord variables $x_e$, the binary chord sign space $G$ of dimension $q$, and its flat subspace $F$ of dimension three. Chord functions are invariant under simultaneous conjugation. Write all binary products as addition modulo two and let $\eta(x)$ have entries specified by
$$
 (-1)^{\eta_e}=\operatorname{sgn}\cos(3\theta_e),\qquad
 \cos\theta_e=\operatorname{Tr}x_e/2 .
$$
Ignore null ties. Thus $\eta(zx)=\eta(x)+z$. For the canonical lift with positive real part the only angular test is whether that part exceeds $\sqrt3/2$, by the triple-angle identity. In particular the threshold is fixed in the definition at every coupling.

There is a subspace $H_0\subset G$, disjoint from the flats except at zero, with
$$
 d=\operatorname{codim}_G(F+H_0)=O(Ve^{-4\beta}+\log M)
$$
such that for
$$
 P=|H_0|^{-1}\sum_{z\in H_0}U_z,\qquad
 C=1_{\{\eta\in F+H_0\}},\qquad
 Q=CP,\qquad D=2^{q-3},
$$
one has, as $m\to\infty$,
$$
 \boxed{\quad
 \|D R^{1/2} Q R^{1/2}-R\|_j\le\epsilon\|R\|_j,\qquad
 \epsilon=O(M^{-3}),\qquad j=M,\infty .
 \quad}                                                               \tag{1}
$$
Here $C$ is multiplication. The two projections commute, so $Q$ is an orthogonal projection preserving positivity. At each adjoint chord list choose the canonical lift and compute its $\eta$ coset in $G/(F+H_0)$. The mask keeps the corresponding coset of actual lift signs and averages over $H_0$ within it. There are exactly eight surviving orbits, permuted freely by the flats. The mask is a restriction, not just a conditional expectation under the original Haar law.

Consequently the following estimate is for a **positive one-step** kernel, with its own Perron root and without a prior heat bound:
$$
 \left|\log\frac{\operatorname{Tr}[(QTQ/\|QTQ\|)^M]}{Z_M}\right|
 \le 4M\epsilon.
                                                                        \tag{2}
$$
Indeed the nonzero spectra of $Q R Q$ and $R^{1/2}Q R^{1/2}$ agree. Compare their scaled $M$-norm and operator norm separately using (1), and take logs for $\epsilon<1/2$. Also for every $v\in 1_{[\lambda,1]}(R)$, $\lambda>0$,
$$
       |D\|Qv\|^2-\|v\|^2|\le(\epsilon/\lambda)\|v\|^2 .
$$
Apply the operator estimate to $R^{-1/2}v$. This is simultaneous over the band, including normalized survivors after arbitrarily long waits. The eigenvalues of the separately normalized compressed operator differ from those of $R$ by at most $2\epsilon/(1-\epsilon)$ in decreasing order by min–max, small compared to $M^{-1}$.

## 2. Two requirements on one binary map

Choose an independent uniform binary matrix with $d+3$ rows on $G$, and let $H_0$ be its kernel. For $t=c_0 e^{-\beta}$ from SC280 §1, choose $d$ a sufficiently large constant times $Ve^{-4\beta}+\log M$, rounded up. By SC280 §2
$$
 E\sum_{z\in H_0\setminus0}t^{|\delta z|}
 \le 2^{-(d+3)}8\exp(c_1 V t^4)\le M^{-5}.
$$
Here $\delta$ is the plaquette coboundary. With probability tending to one this sum is at most $M^{-3}$, excluding every nonzero flat. Simultaneously every nonzero combination of matrix rows has Hamming weight at least $q/4$. Indeed a fixed combination is uniform, so the union costs at most $2^{d+3-q(1-H_2(1/4))}$ by the binary entropy bound. This tends to zero since $d=o(q)$. The matrix then has full row rank. Fix one such choice, put $A=(F+H_0)^\perp$ and write $\sigma_a=(-1)^{a\cdot\eta}$. Orthogonality gives
$$
                 DQ=\sum_{z\in H_0}\sum_{a\in A}\sigma_a U_z .
$$
Each term is self-adjoint since $a\cdot z=0$.

## 3. Why a fixed threshold suffices

Let $W=\sigma_a U_z$. For any even $j\ge\max(4,\log\beta)$,
$$
 \|R^{1/2} W R^{1/2}\|_j^j
    =\operatorname{Tr}[(R W)^j]
    \le \exp[-c j|a|e^{-2\beta}]\operatorname{Tr}[(R U_z)^j].
                                                                        \tag{3}
$$
In the closed integral fix the spatial tree on each row and transform time links by the same gauges. Their conditional Haar measure is unchanged. Each chord occurrence participates in at most six faces with at most three other links each. The spatial half weights with and without the twist have the same link supports. Select at least $j|a|/19$ marked occurrences sharing no face by greedy deletion. Given all other links the unsigned integrand factors in these variables. Each factor has density proportional to $\exp(\beta v\cdot x)$ on unit quaternions, $|v|\le6$, since each face uses the link linearly and the two spatial halves have total absolute coupling at most $\beta$ per face. Its sign occurs just once in that variable.

At a mode of this density (any point for $v=0$), the polar angle is within $\pi/6$ of each of the two closed sign regions. Their switching latitudes are $\pi/6,\pi/2,5\pi/6$. Along a meridian choose a center in either prescribed region at distance at most $\pi/6+\pi/24$ from the mode, at least $\pi/24$ from the switches. A spherical cap of radius $\pi/24$ about that center has the required sign almost everywhere and lies within $\pi/4$ of the mode. Its conditional mass is at least
$$
     c_* \exp[-6\beta(1-\cos(\pi/4))]\ge c_* e^{-2\beta}
$$
by comparison to the maximum density before normalization, with $c_*$ the fixed Haar cap mass. The conditional absolute sign mean is at most $1-2c_*e^{-2\beta}$. Integrate the selected variables first, then remove all remaining phases by modulus. This gives (3) without assuming independent Wilson rows or independent observations of the signs.

SC280 §1 bounds the remaining relative $j$-norm by $t^{|\delta z|}$. Send $j$ to infinity at fixed cutoff for the operator bound. The $a=0$ terms other than the identity cost at most $M^{-3}$ in sum. Since $A$ has dimension $d$ and minimum nonzero weight at least $q/4$, the remaining cost is at most
$$
 (1+M^{-3})\Delta,\qquad
             \Delta=2^d\exp(-c' V e^{-2\beta})=o(M^{-N})
$$
for every fixed $N$ on the stated running. This proves (1). The common character cancellation is through a single row restriction applied at every time. The cost of raising the resulting norm ratio to the $M$th power is included in (2). No sampling or independent-copy gain enters.

One can also remove the common inversion using the tree and hypotheses of SC280 §§4–5. The inversion $J$ fixes all real parts, hence commutes with $Q$. Replace $Q$ by $Q(1+J)/2$ and $D$ by $2D$. For the additional term $D R^{1/2}QJ R^{1/2}$ use the proof of SC280 (1) with the multiplier $C$ of modulus at most one, and extra factor $2^d$. Both the row and column counts and the support in the reversed event are unchanged, and $d=o(V/\sqrt\beta)$. For the $M$-norm interpolate this operator estimate with the elementary Hilbert–Schmidt bound $D\sqrt{Z_2}$, using $\log Z_2=O(V\log\beta)$ there. The new cost remains exponentially small in $V/\sqrt\beta$.

## 4. Cost and a necessary number of constraints

At fixed adjoints the mask keeps exactly fraction $2^{-d}$ of the signs. Before masking the probability of any specified value of $\eta\bmod(F+H_0)$ on a unit vector in the $[\lambda,1]$ band lies in
$$
        2^{-d}\big[1-\Delta/\lambda,\ 1+\Delta/\lambda\big] .
$$
Indeed use (3) with $z=0$, multiply by the Fourier signs for that value, and apply $R^{-1/2}$ on the band. Thus for the Perron law, even the raw conditioning on the accepted mask is rare. Exact independent row draws with success probability $p$ miss it with probability $(1-p)^N$ for $N$ trials. This has no implication of independence along the path. Under product Haar conditioned on the mask the adjoints retain their product law. The selected coset computed from their canonical lifts has entropy between $c d$ and $d$ bits for a fixed $c>0$. Condition on all but $d$ pivot columns of the quotient map. Each pivot bit is then an independent threshold of the canonical real part with two fixed strictly positive probabilities, and the pivot submatrix is invertible. This information is contained in the continuous record. No uniform robustness to perturbing values arbitrarily close to a switch is asserted.

Conversely consider any such $H_0$ avoiding flats, now without an absolute-sum upper. Assume only that the sum of the per-word attenuation bounds $\exp(-c|a|e^{-2\beta})$ over nonzero $a\in A$ tends to zero, denoting this sum by $\Delta'$. For the positive Perron unit $\psi$,
$$
 D\langle\psi,Q\psi\rangle
    \ge (1-\Delta') \sum_{z\in H_0}\langle\psi,U_z\psi\rangle
    \ge (1-\Delta')\,2^{-d}(1+e^{-5.37\beta})^{cV}.                 \tag{4}
$$
For the first step strip the phases at a **single** seam in $\operatorname{Tr}(R^l\sigma_a U_z)$ by the same conditional argument. The absolute bound is the attenuation times the positive $\operatorname{Tr}(R^l U_z)$, before estimating the latter. Send $l$ to infinity at fixed parameters by Perron simplicity.

For the second step use the fixed disjoint spatial boxes of [OB281 §4](obstruction281.md), at one seam. For any subset of $k$ of the $N\ge cV$ packed links, the product of the Haar-preserving tree changes there and Jensen give a ratio at least $e^{-5.37\beta k}$ on any sufficiently long circle. The local good-event estimate used there is uniform as $l\to\infty$ by M19.3 and the fixed template. Thus the same lower holds on the Perron vector. The packed subspace meets the flats trivially by disjoint face changes. Intersect with $F+H_0$ and project along $F$ into $H_0$, still injectively. Extra flats preserve the overlaps since they commute with $R$ and the signs and fix $\psi$. The intersection has codimension at most $d$ in the packed space. Its binary weight enumerator at $y=e^{-5.37\beta}$ is at least $2^{-d}(1+y)^N$ by expanding into dual characters as in SC280 §3. All other Perron overlaps are nonnegative. This proves (4).

Consequently an operator estimate as in (1) in this class forces $d\ge c V\log_2(1+e^{-5.37\beta})-o(1)$. This is a constraint before separate Perron division. It is not an obstruction for arbitrary normalized compressions.

### Using the threshold on a vanishing fraction of chords

For $\eta=\operatorname{sgn}\cos(3\theta)$ one can take two sign balls of radius $1/50$ within angular distance $\pi/6+1/25$ of the maximizing quaternion. Move along a meridian to the nearest of the three switches. This costs at most $\pi/6$. Move $1/50$ onto either side and center the balls there. The polar angle is 1-Lipschitz for round distance, so each open ball has its intended sign. Since $3(\pi/6+1/25)^2<1$, the relative cost of either ball under $\exp(\beta v\cdot x)$, $|v|\le6$, is at least its fixed Haar volume times $e^{-\beta}$. Thus each selected phase integrates at relative cost $\le1-ce^{-\beta}$. The larger $\pi/4$ neighborhood with price $e^{-2\beta}$ also suffices.

One may restrict this frequency to just $N=\lceil C e^\beta(d+\log M)\rceil$ fixed chords, a vanishing fraction at the stated tuning. On all remaining chords use the ordinary sign of the real part. The canonical lifts have these latter signs identically positive. In the random-check proof, every fixed nonzero combination of the $d+3$ independent random rows is uniform on those $N$ columns, so the probability of any combination weighing below $N/4$ there is at most $2^{d+3}e^{-N/8}$. Request the original overlap sum with a constant-factor slack to obtain both properties. The quotient dual lies in this row span. The total relative oscillatory cost is now at most $2^d\exp[-cN e^{-\beta}/76]$, small with arbitrary polynomial accuracy for sufficiently large $C$.

Under the restricted Haar law the adjoints retain the original product law, since each adjoint fiber accepts equally many signs. The canonical lift of one active chord has positive phase probability $p=1/3-\sqrt3/(2\pi)$ by integrating the polar density on $[0,\pi/6]$. Every nontrivial quotient parity therefore has bias at most $|1-2p|^{N/4}$. The selected canonical-lift coset has each mass within a factor $1\pm 2^d|1-2p|^{N/4}$ of $2^{-d}$, hence entropy $d-o(1)$ bits. This is a Haar result. The actual phase syndrome of a survivor before masking follows from the multiplication estimate. The actual phase syndrome after masking is identically zero.

## 5. Physical status

At sufficiently large fixed $A_0$ on the same interacting tuning, a strict limsup below $10/9$ for the left numerator in (2) suffices for [OR263 (1)](orbit263.md). It then gives a fixed positive loss on the whole Perron complement over a fixed physical interval, including after arbitrary earlier waits on every larger side. The stationary spatial limit first at each cutoff and the mesh limit on a total translated Gram match with constants are required as in [CS281 §4](character281.md). A bit of ratio $e^{-1/m^2}$ retained independently multiplies both heats by $2-o(1)$ even with vanishing stationary mass. A static doublet gives two, whereas ratio $e^{-\mu/m}$ with fixed $\mu>0$ allows the test for sufficiently large aspect on a base with slack. The even massless scalar of OR263 §5 already contributes more than $1/9$ in excited heat. No comparison here excludes those controls by itself.

**Decision.** The fixed threshold and sparse number of global checks replace a high-frequency encoding on every link. The price is the rare restriction and its dependence on adjoints. Try a direct bound on the positive restricted kernel in (2) with both Perron factors retained. A claim of improvement merely from the size of its discrete alphabet fails (4) and the hidden-bit control. Neither that heat upper, unselected simplicity, a nontrivial total interacting construction nor the full group problem is established.
