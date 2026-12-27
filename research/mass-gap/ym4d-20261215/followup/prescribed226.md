# PW226. A proposed scalar window test relative to collapsing multiplicity

27 December 2026 UTC. **Open route, no closure.** Same-family exploration. These are candidate steps to test against [SR225](scalar-rank225.md), [QL221 (2)](likelihood221.md), [CU52 §2](continuum52.md) and [SA219p (5)–(6)](skew219p.md). The two main proof obligations are the uniform extension in §3 and its use for **simultaneous** positivity in §4. In particular, a proof for each fixed displacement alone would leave a gap. No upper on Wilson ranks or identification of the resulting law is supplied.

## 1. Proposed target

Use the ordinary four-dimensional isotropic pure SU(2) Wilson theory with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Fix $0<\beta,m<\infty$. Take periodic spatial cubes of side $s$ tending to infinity, $V=s^3$, and use the stationary physical one-step transfer $T$ with both spatial half weights and the **true** Perron divisor. Thus $0\le T\le I$, $\mathscr H_s=-m\log T$. Zero transfer has infinite energy. Write $P$ for the average over
$$
             G_s=(\mathbb Z/s)^3\rtimes \mathcal C,
$$
with $\mathcal C$ the 48 signed coordinate permutations. Optionally impose trivial spatial center throughout, since local gauge-invariant marks on contractible patches commute with it for large sides by moving the seams. Let
$$
      E_s=P1_{[1-\epsilon_s,1]}(T),\quad
      0\le\epsilon_s<1,\quad \epsilon_s\longrightarrow0,\qquad
      d_s=\operatorname{rank} E_s .
$$
Every source used below is a real unit eigenvector in an orthonormal basis of this space. Its ratio is denoted by $\lambda$. The finite Perron vector counts once. A smaller nonzero real scalar spectral subspace would also work if all its ratios tend uniformly to one.

Take a fixed real time-normal skew reading $J=H-U_0H^*$ from SA219p, supported on bonds 0 and 1, with $H$ an exact bounded one-bond reading. Let $C_J$ be the two-step marked kernel from exterior to cut, so $C_Ju$ uses $u$ on row 2, with output on row 0. Divide by the Perron eigenvalue squared. The mark acts on a single actual field. For bounded $I=(a,b)$ with $0<a<b$ and $0\le g\le1$ continuous of compact support in $(e^{-4b/m},e^{-4a/m})$, put
$$
   w_s=d_s^{-1}\operatorname{Tr}(E_s C_J^*g(T^4)C_J).
$$
The proposed inequality for fixed even $r\ge4$ is
$$
 \liminf_s {\operatorname{rank}(P1_{rI}(\mathscr H_s))\over d_s}
      \ \ge\ c_{J,r}\,(\liminf_s w_s)^r .                            \tag{1}
$$
Here $rI=(ra,rb)$. The test does not require the energy width of [EM225](electric225.md). It would be useful if the collapsing trace has weight in the prescribed divided band. Vacuum weight alone can be diluted by $1/d_s$. In particular (1) would not multiply the vacuum lower of SR225 by $d_s$ without a new input.

## 2. Exact projection and the choice of average

The following are proposed details for auditing (1). For each of $r$ slots take a cubic orientation $h_i$ uniformly, independently. Take the momenta $p_i$ uniformly subject to $\sum p_i=0$ on the finite dual. On the same two bonds use the product of the $r$ marks
$$
     \widehat J_{p_i,h_i}=V^{-1/2}\sum_x e^{ip_i\cdot x}(U_x h_i J),
$$
and denote the corresponding exterior-to-cut operator by $A$. Brackets $\operatorname{av}$ below refer to the tuple randomization. The input and output kernels are gauge projected where needed. No independent field copies are used.

For nonnegative unit path endpoints the unmarked path mass is at most one by Perron normalization. The proof of SA219p (6) for a time normal gives the subgaussian bound on the real and imaginary parts of each Fourier mark on this subprobability. Indeed color the enlarged spatial supports so they are disjoint in each class. On one class the positive linear factors at sufficiently small coefficients insert $\prod_i(I+t_i(R_i-R_i^*))$ between the two transfers. Its norm is at most $\exp(C_J'\sum t_i^2)$ by skewness, with bounded coefficients paid for directly when above the small threshold. Apply ordinary Hölder across colors. Outside transfers are contractions. This uses the operator argument before taking a thermal trace. Integrating the two tail bounds gives every fixed moment. Hölder on the path and absolute endpoint domination therefore give $\|A\|\le C_{J,r}'$ uniformly, including for complex tests by the nonnegative unmarked kernel.

For integer $t\ge0$ put $J_t=U_0^{2t}J$, let $\theta$ be time reflection at the site plane zero, and use the following empirical correlation for **every** $a\in G_s$:
$$
      Q_t(a)=|G_s|^{-1}\sum_{b\in G_s}\theta(bJ_t)\, (a b J_t).
$$
Define a positive measure on $[0,1]$ by
$$
  \Lambda_s(f)=d_s^{-1}\operatorname{av}
      \operatorname{Tr}(E_s A^* P f(T^4) P A).
$$
It has bounded mass, and its mass on a Borel set $B$ is at most $(C_{J,r}')^2\operatorname{rank}(P1_B(T^4))/d_s$ by taking the adjoint and summing squares at each target. The candidate moment identity is
$$
 \Lambda_s(x^t)=\frac1{48}\sum_{a\in G_s}\mathbb E^{\rm signed}_{s,t} Q_t(a)^r .  \tag{2}
$$
The signed integral averages the normalized path kernels between **the same** source at times $\pm(2t+2)$, with no division by the source eigenvalue. To derive it, $A$ is translation invariant by total momentum zero, and the center projector, if used, acts trivially on $Au$. Expand the remaining single cubic average. Use positions $x_i$ in the conjugated, reflected term and $y_i$ in the positive term. Averaging the phases forces $y_i-x_i=z$ common to all $i$. The $r$ factors of $V^{-1}$ now give uniform averages over the $x_i$. The common displacement $z$ is **summed**, not averaged. With cubic projector element $h$, the two labels are $b_i=U_{x_i}h_i$ and $hU_z b_i$. Averaging the independent $h_i$ makes each $b_i$ uniform on the entire group. The pairs $(h,z)$ run through $G_s$ without repetitions. This gives the factor $1/48$. This order of multiplication matters for the positivity test. Replacing $a b$ by $b a$ in just one formula would change the marks.

For a fixed list of lags one can try to evaluate (2) on the **same positive paths**. For each $t$ the quantity
$$
                    \sum_{a\in G_s}|Q_t(a)|^2                       \tag{3}
$$
has every fixed moment bounded uniformly under unit absolute endpoints. For a fixed pair of orientations the sum over displacements of the squared cross-correlations is, by the normalized spatial Fourier transform, $V^{-1}\sum_p |F_p|^2|G_{h p}|^2$ up to inverting or relabeling the frequencies. Here $F,G$ are the normalized transforms of the two oriented arrays. Use Jensen on the finite orientation averages and on the momentum mean, and the preceding moments. In particular the sums of products of at least two $Q$'s are uniformly square integrable. Replacing the two signed endpoints $u$ by $|u|$ makes a positive difference measure of mass at most $1-\lambda^{4t+4}$, and at most twice the absolute measure in density. Cauchy and (3) make its effect $o(1)$. Extending both ends to common $\pm N$ for any fixed larger $N$ changes inner endpoints to $T^{N-2t-2}|u|$. This costs $o(1)$ in norm uniformly since
$$
 \|(I-T^\ell)|u|\|^2\le1-\langle|u|,T^\ell|u|\rangle\le1-\lambda^\ell.
$$
For the unbounded integrand, expand each endpoint difference and use (3) on its normalized absolute value. The mass of each new path tends to one. The same arguments apply to the identity entry $Q_t(1)$, whose mean is $d_s^{-1}\operatorname{Tr}(E_s C_J^*T^{4t}C_J)$ up to $o(1)$. These errors are for fixed $t,N$, with no rate demanded of $\epsilon_s$.

## 3. First obligation, simultaneous temporal invariance

For every fixed finite collection of lags and time shifts needed below, one needs, on the positive padded paths,
$$
 \max_{a\in G_s}|Q_t(a)-U_0^jQ_t(a)|=o_{\mathbb P}(1),\qquad
 \max_{a\in G_s}|Q_t(a)-Q_t(a^{-1})|=o_{\mathbb P}(1).                \tag{4}
$$
Take $N$ large after the list, enclosing the reflected copies to be used. Only even $j$ will be needed. Reflection sends $Q_t(a)$ exactly to $Q_t(a^{-1})$ by changing the variable $b$ to $ab$.

Here is a proposed extension of QL221 (2) to prove (4). It should be checked directly on an open finite slab. For fixed $a$, fixed mark orientation in the sum over $b$, and site reflection $\vartheta$ in time, each summand minus its reflected copy is an odd reading on two spatial patches centered at $x$ and $a x$. Approximate this reading by a corrected one whose simultaneous insertions on separated supports reduce to skew operators on that site cut. The required cost for any fixed tolerance must be **uniform in the relative displacement and the size of the torus**. In temporal gauge the reading is a product of two fixed finite-slab shapes. Approximate each on its own links by finite sums of products of row polynomials, grouping into positive and reflected halves. At a site cut shared central variables may be put on either half. In [CU52 §2](continuum52.md), moving a half to the cut changes the path function uniformly by subtracting earlier multipliers times a uniformly small local residual on one bond. The convolution inverse is used there only through fixed finite approximations. For patches disjoint after the fixed enlargements, correct each half factor on each patch separately and use the simultaneous product property of CU52. At smaller distances there are only finitely many relative placements up to translation, including overlap and wrap when lifted locally at large $s$. Treat these directly before taking the uniform maximum of the costs. Antisymmetrize with the same corrections on both halves. The central operator is a sum of $B_1^* B_2-B_2^* B_1$.

For clarity, the conflict graph of the two-patch summands has bounded degree. In a fixed orientation $x\mapsto a x$ is a bijection of the torus, so a fixed-radius ball at either center meets only boundedly many possible first or second centers of the other pairs. Different orientations may be colored separately. For each color apply the positive linearization and skew product estimate as in QL221 (2), with possible unbalanced exterior time lengths absorbed by contractions. This would give an exponential upper $\exp(V(\eta|z|+C_\eta z^2))$ for a tilt of the unnormalized sum by $z$ near zero, uniformly over unit absolute endpoints. Choose $\eta$ smaller than the desired fixed tolerance, then $|z|$ small. A union bound over $48V$ elements is then enough. Composing two site reflections gives the required even shifts. Checking the path-level error and the simultaneous insertion identity is essential here. Separate bounds on the mean of each reading are insufficient.

## 4. Second obligation, positive definiteness tested at moving labels

For a real polynomial $p=\sum_t p_t x^t$ nonnegative on $[0,1]$, put $Q_p=\sum_t p_tQ_t$. The needed conclusion for each fixed $k$ and fixed real $c_i$ is
$$
       \inf_{a_1,\ldots,a_k\in G_s}
       \sum_{i,j}c_i c_j Q_p(a_j a_i^{-1})\ \ge -o_{\mathbb P}(1).    \tag{5}
$$
The following argument is proposed for hostile testing. Suppose there is a violation below $-\delta$ with probability bounded away from zero. Join labels $i,j$ when either direction of their ratio has some absolute $Q_t$ above $\eta$, using all constituent lags. The total absolute contribution between distinct components is at most $\eta \sum_t |p_t|(\sum_i|c_i|)^2$. Choose $\eta$ small enough. Some connected component has its restricted form below $-\delta/(2k)$. Fix a component index set and a spanning tree with this violation along a further subsequence of positive probability, since only finitely many are possible. Right-multiply all labels in this component by the inverse at its root. This preserves every $a_j a_i^{-1}$. Repeated labels and the singleton case are allowed.

For each rooted tuple take a bounded continuous cutoff, equal to one when the restricted form is at most $-\delta/(2k)$ and all tree maxima are at least $\eta$. Require the cutoff to vanish unless the form is below $-\delta/(4k)$ and all tree maxima exceed $\eta/2$. Use products of fixed piecewise linear cutoffs. Divide the list by the maximum of one and its Euclidean norm, obtaining weights $W_{\bf a}$. Their squared sum is at most one and equals one on the selected violation. By (3), outside an event of arbitrarily small probability, the sum over lags of (3) is at most a fixed $M$. Only $O_{k,M,\eta}(1)$ tuples can then have nonzero weight. Indeed there are at most $8M/\eta^2$ choices for each directed tree ratio, and starting at the identity these determine all vertices by left multiplication along the tree. Consequently (4) changes the whole normalized weight list by $o_{\mathbb P}(1)$ in Euclidean norm. Apply the count to both lists on the same event, and use continuity on the union of the active entries. The norm bound upgrades this to a first-moment error. This avoids charging the size of the full tuple set.

Multiply each restricted form by $W_{\bf a}^2$ and sum. Its expectation is strictly negative by an amount bounded away from zero. To try to contradict this, in the $t$ term place one copy of the cutoff in the exterior future centered at time $M_0+2t$, and its reflected copy at $-M_0-2t$. Here $M_0$ is a sufficiently large fixed even integer, beyond the temporal supports of all the cutoffs and marks. The cutoffs are functions of the **same** finite arrays of all labels at each new center, with the same normalization. The replacement costs $o(1)$ by (4) and Cauchy on the two lists, since the restricted forms at any fixed tuple are bounded. Leave the weight outside the average over $b$. The algebra to test for the remaining central pair is
$$
 \sum_{i,j}c_i c_j Q_t(a_j a_i^{-1})=
 |G_s|^{-1}\sum_b
  \theta\left(\sum_i c_i a_i b J_t\right)
           \left(\sum_j c_j a_j b J_t\right).
$$
In the $i,j$ summand relabel $b'=a_i b$. No commutation of the spatial rotations with translations is used.

Remove variable empty padding outside the cutoffs to leave the same endpoint $|u|$ at a fixed distance from each shifted mark. As in §2 this costs $o(1)$, now using the pointwise bound on the sum of products of the two lists. For fixed $u,b,{\bf a}$ the exterior vector $v$ on the nearer edge of the positive slab then consists of the weighted cutoff, the real linear combination of marks and the exterior endpoint. Relative to that edge all three are independent of $t$. The two copies are reflections, leaving exactly $4t$ unmarked steps. Thus the sum over $t$ would be $\langle v,p(T^4)v\rangle\ge0$. Check this step on the entire finite path before any expectation or average is replaced by its limit. In particular it would fail if the cutoff were reselected from the central positions after moving only one copy. This is the proposed contradiction for (5).

## 5. A possible localization argument

If (3)–(5) hold, the following deterministic extraction should suffice for every fixed $r>2$:
$$
      \liminf_s \mathbb E\sum_{a\in G_s}
                  \prod_{i=1}^r Q_{p_i}(a)\ge0
                  \qquad (p_i\ge0\text{ on }[0,1]).               \tag{6}
$$
All lag integrals here may use a sufficiently large common padding for that finite test, by §2. If (6) fails, the uniform moment bounds and uniform boundedness of the entries give deterministic offending arrays with uniformly bounded squared sums, all inverse symmetries and all fixed-size positivity tests asymptotically true. Use a countable dense list of rational coefficient tests, imposing a growing finite prefix by a diagonal subsequence. Padding can be fixed since the placements needed for (5) depend on the largest lag and do not grow with tuple size.

Sort the group elements by decreasing $\max_i|Q_{p_i}|$, breaking ties arbitrarily, and include the identity as a distinguished label. Pass to a diagonal subsequence on which relations between words in the resulting countably many labels stabilize, all cubic images stabilize and the values of all $Q_{p_i}$ on words converge. The quotient by eventual relations is a countable group with a map to $\mathcal C$ and abelian kernel, since the finite kernels are translations. The limit arrays are real symmetric positive definite in the convention $q(a_j a_i^{-1})$, by (4) and (5). They are square summable by restriction to finite sets. For the sum of their product the tails beyond the first $n$ labels cost at most $C n^{-(r-2)/2}$ in the finite groups by sorting and Cauchy on two factors. Any additional group word distinct from all sorted labels has value zero in every array by this sorting. Thus the offending sum passes to the limit.

The product $q$ is positive definite by tensoring finite Gram vectors, and absolutely summable. Its sum must be nonnegative. Indeed for an arbitrary finite set $F$ of group elements choose lifts $r_h$ of the finite image. Let $\mu$ be the distribution of $r_h\prod_j k_j^{n_j}$, with $h$ uniform in the image and the $n_j$ independent uniform in $1,\ldots,N$. Include as $k_j$ all kernel elements $r_{\pi(a)h}^{-1}a r_h$ for $a\in F$ and all $h$, where $\pi$ is the group map. Left multiplication by $a\in F$ permutes $h$ and shifts one exponent by one, so the change in total variation is at most $1/N$. Test the Gram matrix against $\sqrt\mu$. The coefficient of $q(a)$ is $\sum_b\sqrt{\mu(b)\mu(ab)}$, between zero and one and tending to one on $F$. Exhaust the group and use absolute summability. This would prove (6) without postulating a limit of the full group measure.

On a subsequence attaining the liminf in (1), extract limits of the finite mixed monomial sums and of $\Lambda_s$. Define the multilinear polynomial functional by (6) with a limit. By [SR225 §5](scalar-rank225.md) the product positivity would imply full cube positivity using Bernstein polynomials, hence extension to continuous functions. Its evaluation at $f(\prod_i x_i)$ is $48\Lambda(f)$ by (2). For the same polynomial in every slot, even $r$ permits retaining the identity element alone before Jensen. By uniform polynomial approximation in this positive functional and on the source spectral measures, its value at $\prod_i g(x_i)$ is at least $(\liminf w_s)^r$. A continuous $0\le f\le1$ supported inside the $T^4$ image of $rI$ and equal to one on products of the support of $g$ now gives (1) by the target norm bound. The argument uses fixed copy number before sending the side to infinity.

## 6. Scope, controls and possible use

If valid, (1) could be used without a supplied weight on a **different** limiting law. Take local limits of the positive padded paths averaged over the source basis. Consistency on inner windows follows from the endpoint estimate in §2. Spatial invariance is exact, time stationarity follows by shifting fixed padding, and the Wilson conditional specification holds in interior windows with exterior fixed. Reflection positivity at the central time cut follows from equal endpoints. One would still need to justify the full transfer reconstruction and the density argument on this law, for instance by the cited Gibbs inputs of QL221. The proposed identity for $w_s$ would then read its local spectral weight. If the scalar rank on $(a,b)$ divided by $d_s$ tended to zero, every fixed even dilation test could be applied to $(a/r,b/r)$ for all $r\ge4$. These intervals cover $(0,b/r_0)$ when $r_0$ is even, $r_0\ge4$ and $r_0>2a/(b-a)$. This argument would not identify that law with the stationary vacuum law or remove a second invariant. The case $d_s=1$ is already treated more strongly in SR225.

A direct sum of a vacuum carrying a local signal and many near-stationary copies carrying none makes $w_s$ tend to zero. A tensor product of the same signal with an independent slow sector instead transports all of its multiplicity to the band. A gapped Bose law has zero weight below its first excitation. The massless Bose example of SR225 already violates absolute polynomial counts on every fixed positive scalar band. None of these comparisons has all the Wilson hypotheses. The exponent $r>2$ is essential in the sorting argument. An array of $V$ entries of magnitude $V^{-1/2}$ has bounded squared sum and no vanishing tail in the squared sum at fixed list length. No small-overlap cutoff may be imposed on the source space.

The starting point was the published-branch working arguments cited above, the goal, active part and research index at a1602af6. The group argument and the all-offset extension are proposals pending adversarial derivation. No claimed check, construction, priority, quantitative matching at logarithmic running or physical gap.

## 7. Next audit and finite comparison

The [exact finite comparison](late226.py) expands (2) on translations modulo three with inversion, four slots and unequal arrays on the two sides. It compares independent finite sums in the third cyclotomic field with the group expression. Reversing $ab$ on only one side or paying an extra displacement average fails. This does not test simultaneous positivity.

The path correction to check first in §3 is the following. For a far pair write the odd function as a sum of $(\theta F_1)H_1(\theta F_2)H_2$ minus their reflections, with the two subscripts labeling the patches. Treat the two times of each mark relative to the proposed site cut before choosing the approximants. For finitely many polynomial terms, fix the tolerances so the sum of the product errors, estimated by telescoping in sup norm, is below the chosen tolerance. Use the main and residual terms of CU52 (2) independently on the disjoint enlargements, with the **same** approximation on both reflections. On that summand the cut is
$$
  (B_{F_1} B_{F_2})^* B_{H_1} B_{H_2}
       -(B_{H_1} B_{H_2})^* B_{F_1} B_{F_2}.
$$
The conflict coloring must use the final enlargements, including the finite set of overlapping templates. There is a common bound on those enlargements since the far threshold is set by the isolated-patch constructions first. Then test §4 with random weights supported on the shifted lists. If this fails, retain (2) and the absolute-endpoint bounds separately. Even a proof of (1) leaves the normalized spectral weight in §1 and the **upper** on the rank ratio as distinct obligations. For that reason this receives lower priority than the actual scalar upper and the late survival test.
