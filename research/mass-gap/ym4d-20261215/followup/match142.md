# MP142. Counting Wilson transitions and testing the whole field hierarchy on its own cubes

21 December 2026 UTC. Same-lineage working proof on the specified construction. Independent mathematical and formal verification open. No framework axiom. The two dynamical estimates in (1) remain open.

## 1. Claim and order

Use pure isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use [WM141 §1](match141.md)'s **one** November family with inverse spacing $m=m_N$, period $L=L_p$ in physical units, $s=mL$ and actual $\beta(N,p)$. Keep the spatial cube $s^3$ for **all** auxiliary traces, including at shorter integer time lengths $B$. The transfer $R$ includes the spatial half weights, integrated time links, vertex projection and division by this cube's true Perron value. Put $E_i=-m\log r_i$ for its positive eigenvalues with multiplicity, $Z(v)=\operatorname{Tr}R^v$, $Z_0(v)=\operatorname{Tr}P_0R^v$ with $P_0$ the projector onto invariants of the eight spatial flat signs. For positive integer lengths $v\ge2$ and every character $q$, its trace $Z_q(v)\le Z_0(v)$ by positivity of each twisted integral. Thus $Z(v)\le8Z_0(v)$.

Use fixed-period mesh limits first, then increasing periods and the corresponding further hierarchy extraction as in WM141. Use separated point returns including arbitrary finite products and all reflected images, and the native microscopic linearity, conjugation, signed coordinate changes, translations, gauge invariance and fixed stencils. Assume the cited train, trace and reconstruction clauses as detailed in §§7–8. Fixed quantities below can be taken on a diagonal for any countable list, by full mesh convergence on compact separated sets at each period. For (1), asymptotics of $B/m$ mean $B/(m\log L)\to C$ in the indicated order on the chosen pairs, for instance $B=\lceil Cm\log L\rceil$. In particular all estimates about increasing periods with arbitrarily fine meshes mean the iterated limit, with no uniform mesh threshold in the period.

**Without a heat hypothesis**, there exist $0<e<K<\infty$ and $c>0$ such that on all sufficiently large prescribed periods and all sufficiently fine meshes there are at least $cL^3$ **distinct spatial momentum differences** at unit physical strides in transitions with $e\le E_j-E_i\le K$. These occur in one fixed grade-four list, with $i,j$ of the same charge. Neither index is required to be the vacuum. In particular for $B/m\sim C\log L$, $C>0$,
$$
 \liminf_p\liminf_N\frac{\log Z_0(B)}{\log L}\ \ge\ \max(0,(3-CK)/2).
$$
In fact (16) below gives **growth faster than every polynomial** for a nonempty interval of small $C$. The constants are qualitative. The argument in §3 adds spatial multiplicity to the signal in WM141.

**Sufficient test.** On an increasing sequence of prescribed periods and arbitrarily fine meshes of each, suppose on the same pairs that
$$
 \boxed{\quad Z_0(B)\le L^D,\quad B/m\sim C\log L,\qquad
 E_{1,0}\ge L^{-a},\qquad D<\infty,\ C>0,\ 0<a<1 .\quad}       \tag{1}
$$
Here $E_{1,0}$ is the first excited neutral energy. The late test $Z_0(\lceil m L^a\rceil)\le2-c_0$ with $c_0>0$ works as well, increasing $a$ slightly. No size-independent positive lower on this energy is assumed. On any corresponding extracted hierarchy there is only one character and the selected cyclic theory has
$$
             1_{(-\infty,3/C)}(H)=\Pi_\Omega,\qquad
             0\ne\Omega^\perp .                                  \tag{2}
$$
In particular after any previous wait the norm of each centered survivor over a further time $t\ge0$ satisfies $\|e^{-tH}v\|\le e^{-3t/C}\|v\|$. **Even with only the first inequality in (1)**, the same spectral conclusion holds within each reconstructed phase, with nontriviality in every phase on the common faithfulness input, by §§6–7.1. The second test is used to collapse the mixture. The count in (1) may have **any fixed polynomial degree**. The field amplitudes need no uniform sup norm, raw second norm or moment at coincident points. This is an alternative to WM141's finite seeds. It neither compares different extractions nor changes [AP138](application138.md)'s calibration and order of limits.

## 2. Estimates on one ordinary circle

All power traces testing the Wilson law have integer lengths. Fractional exponents in the estimates refer only to spectral calculus. All slab kernels below incorporate the same Perron divisor to their width. Interiors of slabs have spare fixed positive physical margins, including across every reflected seam. A spatial cut flip is a vertex gauge on each contractible stencil. Extending the flip through a slab shows that its marked kernel commutes with all three flips. The positive transfer eigenbasis can include the three generator signs and transverse translations. Translations commute with the flips on gauge-invariant states since moving their cuts changes them by vertex signs.

Here are two consequences of separated returns used repeatedly.

* For two fixed words, an arbitrary relative transverse translation, and separation in a chosen axis bounded below by their enclosing widths plus a fixed positive physical margin in **both** arcs, the absolute ordinary two-word reading is bounded. In the spectral sum apply Cauchy to the two kernels with the same two nonnegative arc weights. Each square sum divided by $Z(s)$ is an ordinary reflected pair with one gap variable. It is log convex in that gap, with bounded endpoint readings when either gap is the fixed minimum. Those configurations have bounded physical diameter after wrapping. The transverse phases disappear. Equalize the two widths by padding.
* With $A$ a fixed marked kernel of width $w$, for any **fixed** power of two $p\ge2$ and $u,v\ge0$ with $w+u+v=s/p$,
$$
                \|R^u A R^v\|_p\le C_p Z(s)^{1/p}.                  \tag{3}
$$
This is [TD30 (1)](tensor30.md). Interpolation on the strip moving the real padding from left to right costs at most the larger endpoint norm, by imaginary powers and Schatten duality on finite positive spectral truncations. The endpoint $p$-th powers reduce to the $p/2$ case for $A^*A$ or $AA^*$ with the combined padding on each side. For $p=2$ the endpoint trace uses a reflected pair. Thus one needs only finitely many products of $p$ adjacent copies, reflected or original, with the remaining power on the same circle. Positive margins separate every marked site in these products. For integer kernels the endpoints allow a zero pad even with null states, by projection or taking the endpoint norm itself.

We also use (3) for a pair of marks with bounded axial separation, on opposite sides of a fixed time reflection plane with strictly positive time margins. Their **transverse** separation may grow. In the adjacent-copy test just described, the two types give two fixed groups at a common relative transverse displacement, since all copy reflections are axial. Within each group the sites are separated by the margins. With bounded displacement use compact separated configurations, and for large displacement read the largest transverse component as transfer and apply the first bullet. The opposite time margins exclude collisions even at vanishing spatial displacement. Equivalently take further subsequences of bounded offsets. In our applications the chosen transfer axis here is spatial. All coordinates are rounded with vanishing physical error at fixed offsets.

## 3. A band occupying order $L^3$ different momenta

For the coordinate basis at grade four in WM141 write $A_v$ for each original token insertion. Put
$$
       D_h=\prod_{j=1}^3(1-U_j(h))^2,\qquad Y_v=D_1 A_v ,
$$
where $U_j(h)$ translates by $hm$ steps for integer $h$. Use the same reflected return $c_v[l]$ and second difference $Q_v(l,d)$ as there, now for $Y_v$. Then
$$
           \liminf_p\lim_{N}\sum_v Q_v(m,m)>0 .                   \tag{4}
$$
Indeed on an arbitrary extraction lift the selected centered trace to a grade-four combination $A$, and use $W_r=A(0)(D_1 A)(r)$ with the first site at spatial zero. At the selected character only the term at zero spatial shift has the trace singularity. Each other term stays bounded as $r\downarrow0$ by smoothness on separated configurations. Time-translation invariance of the signatures follows as in WM141 §2 from convexity of the reflected return, its bounded integer train limit and the train applied to a difference of translates. Thus the singular coefficient is positive and $\sigma(W_{2r})/\sigma(W_r)\to2^{-8}$ there. At some small fixed dyadic $r$, continuity and full support give a positive train limit for the reflected square of $W_r-W_{2r}$. Fix a sufficiently large finite train separation. Isolate the last factor by reflection Cauchy halfway between the second cluster origin and its first later time. The other reflected square is bounded by separated six-token returns. This gives positive limiting $Q_{D_1 A}(d,d)$ for even $d$ with $d/m\to r$. The multiplier in the positive transfer sum is $(1-(r_j/r_i)^d)^2$. Increasing $d$ in the step to $m$ increases it. Log convexity in the start between $\lfloor d/2\rfloor$ and $m$, and positivity of the coefficient-space quadratic form, now give (4) exactly as in WM141. A contradicting sequence of periods would have such a further extraction.

At start $m$ the sum of the squared-entry weights for $Y_v$, before the difference in time, assigns at least a fixed positive mass to $e\le E_j-E_i\le K$ for suitable $e,K$. In detail the multiplier for difference $x=E_j-E_i$ is $(1-e^{-x})^2$. Bound the part $0\le x<e$ by $e^2$ times the return at one, $x>K$ by $e^{-K/2}$ times the return near $1/2$, and $x<0$ by $4/(T-3)^2$ times the return at fixed integer $T>3$. The latter comparison follows from $y^2 e^{-(T-3)y}$ at $y=-x>0$. The outer upper limits of these returns are bounded independently of $T\ge1$ by convexity and the finite train limit on every extraction. This proves the assertion by (4).

For each unit-stride momentum difference the weight is at most $C_1 L^{-3}$. Its Fourier transform at $x\in(\mathbb Z/L)^3$ is the ordinary reflected pair with spatial displacement $x$. In the largest component of torus distance $d$, read that axis as time. The two second differences there give a fourth difference of the axial separation. At large $d$, a holomorphic shift by radius $d/4$ in physical units has bounded modulus. Indeed in the spectral Cauchy estimate of §2 the imaginary parts give phases, and the real separation remains between the two fixed endpoint gaps. The finite differences in the other two directions cost a constant by expansion. Cauchy's estimate and four unit integrations give $O((1+d)^{-4})$, using ordinary fixed separated returns at small $d$. This is summable in three dimensions. Fourier inversion proves the bound. All estimates at fixed finite configurations are uniform in the ordered limits by the extraction property. The number of differences follows.

For the trace lower, suppose along a contradicting sequence $Z_0(B)$ is polynomial. For fixed $\eta>0$ the weight with outer energy above $\eta$ vanishes. To see it, write the pair with the entire intervening physical separation included by padding the marked kernel $A$ to width $w=O(m)$ and using adjacent reflected copies. For a spectral projection $P$ on outer indices, diagonal Cauchy gives
$$
 \frac{\operatorname{Tr}P R^{s-2w} A^* A}{Z(s)}
 \le \left(\frac{\operatorname{Tr}P R^s}{Z(s)}\right)^{1/2}
     \left(\frac{\operatorname{Tr} R^{s-4w}(A^*A)^2}{Z(s)}\right)^{1/2}. \tag{5}
$$
The second factor is bounded. The first is at most $(8 Z_0(B)e^{-\eta(s-B)/m})^{1/2}$. For odd separations split the free interval into two integer pads and one residual step, or use $A^*R A$ in (5) with total width $2w+1$ replacing $2w$. Remaining pairs number at most $(8Z_0(B))^2 e^{(K+2\eta)B/m}$. This must dominate a positive multiple of $L^3$. Send $\eta\downarrow0$.

## 4. Fixed products and a count without a degree loss

Assume (1). Fix $a<b<\sigma<1$. At $u=\lceil m L^b\rceil$, powering from $B$ gives
$$
 Z_0(u)-1\le L^D e^{-(u-B)L^{-a}/m}=o(1).
$$
At most one eigenvalue in each of the eight charges can have $r^u>3/4$, since $Z_q(u)\le Z_0(u)$. Keep these **leaders**, including the ordinary Perron state. They are simple within their charge, hence real up to choice of basis. Their energies are $O(L^{-b})$. Every discarded state satisfies $r^u\le3/4$ and
$$
     \sum_{\rm discarded}r^s\le8Z_0(u)(3/4)^{s/u-1}
                                  \le C e^{-c L^{1-b}} .          \tag{6}
$$
In particular $1\le Z(s)\le 8+o(1)$. In a trace with normalized marked factors as in (3), a remaining free gap $g$ steps uses Schatten exponent $s/g$. Deleting its discarded indices costs at most $C e^{-c g/(m L^b)}$ in that norm by (6). This estimate permits a mesoscopic gap as well as a macroscopic one.

Fix the original time axis and any strictly future, buffered, centered word $F$, or finite linear combination, using **ordinary cutoff centering**. All arguments hold with any coordinate as time. Products making a word use distinct points, and we require fixed limits of their placements. Write $c_F(T)$ for the limiting ordinary reflected return at extra delay $T\ge0$. Take integer spatial stride $h$ fixed and positive, or $h=\lceil L^\sigma\rceil$. Write $X=D_h F$. Take an arbitrary fixed integer $k\ge2$. In each transverse axis choose $k$ intervals of length $\asymp_k L$ in the unit grid, pairwise separated cyclically by at least $c_k L$. Choose $x_i$ independently and uniformly in box $i$, the product of the three intervals of index $i$. These locations index **one** Wilson realization. Form the product $\prod_{i=1}^k U(x_i)X$, with common normalized time kernel $K_x$ on a slab $[0,w]$ of fixed physical width, including the original buffer. Define
$$
        v_x(j,i)=Z(s)^{-1/2}(K_x)_{ji} r_i^{(s-2w)/2},\qquad
        Q=\mathbb E_x |v_x\rangle\langle v_x|.
$$
Here $i$ in a matrix index denotes the exterior state. The two-copy Gram entry $\langle v_y,v_x\rangle$ uses one time-reflected product and one original product at zero extra delay. All points on the two sides of that plane are strictly separated. We claim
$$
       \operatorname{Tr}Q\le C_{F,k},\qquad
       \operatorname{Tr}Q^2\le C_{F,k}(h/L)^{3k}.                 \tag{7}
$$
Constants are independent of $h$ in the indicated ranges once $h=o(L)$.

**Upper estimates.** For the trace bound expand differences by the triangle inequality in vector norm. For each resulting tuple the reflected square consists of $k$ fixed pairs in macroscopically separated slabs along the first spatial axis. Apply (3) with a fixed dyadic $p$ large enough to take the pads from those gaps. Hölder with the residual powers gives a bounded normalized reading. The same proof with four copies instead of two bounds the second factor of (5) for each expanded tuple, including any fixed extra delay by padding. In the four copies each of the $k$ translated words has the same spatial placement throughout, so all four form a single fixed local cluster in that spatial slab. For a general linear combination expand only the spatial displacements here, keeping its finite coefficients or expanding those too.

For the squared Gram estimate first use a single spatial axis $j$ as transfer. Write $d_i$ for the unit grid distance between $x_i$ and $y_i$ on this axis. We show
$$
     |\langle v_y,v_x\rangle|\le C_{F,k}
                        \prod_i (1+d_i/h)^{-4}.                  \tag{8}
$$
Each pair has one mark from either side of the original time reflection. Distinct pairs have macroscopic axial gaps. Expand all differences in the two other spatial axes. For $d_i$ larger than $C_F h$, leave both second differences in axis $j$ unexpanded. Regard each member of this pair as a separate kernel and move the two marks by complex displacements of size at most $d_i/16$ in physical units, initially about their unshifted centers. Reduce the fixed fraction $1/16$ if necessary depending on $k$ and the chosen intervals. Both the internal gap and all interpair gaps stay open. **Take the full padding in (3) from the external side of each of these two marks**, never from the internal gap. A fixed large dyadic $p$ works for every pair. For $d_i\le C_F h$, expand the differences as well. If the resulting two actual axial locations have fixed bounded separation, group them and apply the last paragraph of §2. Otherwise use separate kernels with external pads and a positive internal gap. Concretely group whenever their axial distance is at most twice the fixed slab width plus two physical units. Thus even large transverse offsets in a grouped pair require only a two-cluster bound.

The sum of residual real gap lengths divided by $s$, plus $1/p$ per padded kernel, is one. Imaginary powers are contractions on positive spectral spaces. By (3) and Schatten Hölder the normalized trace is bounded on the whole polydisk. The continuation comes from shifting the free powers alone, with the lattice displacement measured in steps by multiplying by $m$. Cauchy on smaller concentric disks and integrating twice over length $h$ for each moving mark costs $C_k(h/d_i)^4$ per far pair. Choose $C_F$ sufficiently large for those integration paths, allowing dependence on $k$. This proves (8). No norm estimate at a fractional lattice spacing for the fields is used.

Take the geometric mean of (8) in the three axes, square and average over $x,y$. For each pair in each axis the resulting power $8/3$ is summable with average $O_k(h/L)$. Independence of the locations gives (7). Unlike the growing products for bounded observables in [GA30](activation30.md) and [FA112](activate112.md), every moment used here has fixed finite order before the cutoff limits.

**Compression.** Let $C_{k,h}(T)$ denote the average ordinary reflected return of these product marks at extra delay $t=\lfloor mT\rfloor$ steps. Its spectral sum is the diagonal of $Q$ multiplied by $(r_j/r_i)^t$ on positive exterior entries, with the convention for zero inner eigenvalues at zero delay. At fixed $T$, discarded exterior indices give $o(1)$ by (5)–(6), expanding the differences first by the triangle inequality on the restricted positive sum. For fixed $E>0$ there are at most
$$
                   64 L^D\exp(kE B/m)
$$
pairs with exterior leader and $E_j\le kE$. The sum of their unweighted diagonal entries is at most the square root of this count times $\sqrt{\operatorname{Tr}Q^2}$. This tends to zero when $D+CkE<3k(1-\sigma)$ for moving $h$, or $D+CkE<3k$ for fixed $h$. On leaders $r_i^{-t}=1+o(1)$ at every fixed $T$. The rest of the inner spectrum costs at most $e^{-kET}$ times the trace bound. Hence in the respective ranges
$$
                \limsup C_{k,h}(T)\le C_{F,k} e^{-kET}.            \tag{9}
$$
The constant on the right comes from zero delay, independent of $T$. We pay a degree loss $D/k$ only before allowing arbitrarily large **fixed** $k$.

## 5. Getting back one centered word, including a possible invariant

We detail how to pass from products to one word. A Jensen argument with repeated identical locations would require unavailable coincident moments.

First every leader $l$ with $\liminf r_l^s>0$ has the same limiting diagonal mean as the ordinary circle on every fixed mark $W$, in **any** axial reading:
$$
                (A_W)_{ll}-\langle W\rangle_{\rm ord}\to0 .       \tag{10}
$$
One can always extract to make the at most eight weights converge. Here and below $A_W$ includes fixed padding. To verify (10), [dyadic8](dyadic8.md) gives ordinary factorization for two copies of $W$ separated by half a circle in that direction, since $Z_0(s)\to1$ and all its fixed separated moment hypotheses hold. For clarity, its neutral factorization uses (3) on each fixed mark with $1/p$ smaller than half the least fractional separation and deletes non-Perron neutral indices at each residual gap by Hölder. To recover the ordinary reading, take $n$ translates of the centered product of the two slots (subtract the product of Perron means) with all distinct slots separated by at least $s/(4n)$, for fixed $n$. Apply [Q8 (2)](neutral8.md) to their average, using two other axes with both copies translated together into a fixed positive quadrant. In the fourth power comparison the right side is at most eight times the corresponding neutral four-image reading divided by $Z(s)$. This follows by positivity of tangential twists and pairing the possible negative double-incident twist with its single deletion by reflection. Terms with all four translate indices distinct vanish by neutral factorization. Coincidences combine **distinct spatial images** into fixed words, with only finitely many types independent of $n$, and cost $O(1/n)$ after the cutoff limits. The same proof for one slot identifies its mean. Take $n\to\infty$. This comparison uses no hypothesis of matching at moving separations.

Now read the two-slot ordinary trace directly with (3) and (6). Only leaders remain at both macroscopic gaps. Since marks preserve charge, the two leaders must agree. For $W$ and its pointwise conjugate, their diagonal entries are conjugates in a real leader basis. Thus the centered pair is
$$
       Z(s)^{-1}\sum_l r_l^{s-2w}|(A_{W-\langle W\rangle})_{ll}|^2+o(1).
$$
This proves (10) by the preceding vanishing, also for complex marks. The conjugate here does not reflect the axial positions of the word. The powers on fixed pads tend to one on all leaders.

For fixed $h$, each box contributes the same fixed pair $W=(\Theta X)\tau_T X$ on the diagonal of the averaged return. Read in the first spatial axis. The interbox gaps are macroscopic. Delete all but leaders by (3), (6). All leaders in the cyclic product have one charge, hence are identical. Tangential translations do not change a diagonal element in a simple character line. Leaders with $r_l^s\to0$ cost $o(1)$ by retaining a macroscopic fraction of one gap outside the pads. The rest give (10), whence
$$
                    C_{k,h}(T)\longrightarrow c_{D_h F}(T)^k .   \tag{11}
$$

For moving $h$, expand the differences on the two sides of the original time plane. If the displacements agree in every box, the same reasoning applies to the fixed pair $(\Theta F)\tau_T F$. Their coefficients sum to $(6^3)^k$. In every other term choose a box and axis with unequal displacements. Read that axis as time. The chosen two marks are separated by at least $h-O_F(1)$ and have macroscopic exterior gaps. Group or split each other pair exactly as in (8), without complex shifts. Apply (3) and keep only leaders at all interbox gaps and at the chosen internal gap. The latter deletion costs $O(e^{-c h/L^b})$ by (6), because neither adjacent pad uses this gap. The retained lines have the same charge. A leader with vanishing thermal weight is negligible as before. On every other line the chosen single centered mark has vanishing diagonal by (10). All other padded factors are bounded by (3). Thus
$$
               C_{k,h}(T)\longrightarrow (6^3 c_F(T))^k .          \tag{12}
$$
No rate of coincidence of charged and neutral means was multiplied by a growing count. The use of transverse stencils means that $X$ has many terms, but for each fixed $k$ the number of displacement choices is fixed.

Apply (9) to (12) with $k$ sufficiently large. This gives exponential decay for the centered return at every rate strictly below $3(1-\sigma)/C>0$ in **all four axes**, including exclusion of an extra invariant on these readings. By reflection Cauchy the corresponding ordinary connected pair of any two fixed words decays when separated along one such axis, uniformly in further fixed transverse translations. Indeed split the empty arc approximately in half with a site plane. Each reflected square has the same relative geometry independently of the transverse translation. This step can also use the two spectral Cauchy sums of §2. Send cutoff limits first.

Now apply (9) to (11) with fixed integer $h$. The bound is uniform in this fixed integer. At fixed $T$, send $h\to\infty$ only in the limiting correlation. Off-diagonal displacements in its difference expansion vanish by the axial decay just obtained. The equal displacements give $6^3 c_F(T)$. Consequently
$$
          c_F(T)\le C_{F,k}'e^{-ET}\qquad
                \text{for every } E<(3-D/k)/C .                  \tag{13}
$$
Choose $k$ afresh for each $E<3/C$. No control of constants as $k\to\infty$ has been used.

## 6. What the polynomial test alone decides

The following strengthens the positive-spectrum conclusion. **Drop the second test** of (1). Allow the first to hold on arbitrarily fine meshes of each period as before. Then
$$
 c_{D_h F}(T)\le C_{F,h,E}e^{-ET}\qquad
    (h>0\text{ fixed},\quad E<3/C).                               \tag{14}
$$
Here we allow any fixed physical stride by rounding. Use the centered stencil $U_j(-h)-2+U_j(h)$ in each axis, which merely translates the old product. Moving $h$ is unnecessary in this section. No selection of a phase has been made.

**Recovering the lower moment with separate locations.** Use real $F$ even or odd under the first spatial reflection about zero. This suffices by splitting a word into real and imaginary parts and these parities. Its transverse difference $X$ keeps that parity, and $W=(\Theta X)\tau_T X$ is real and even in the first spatial coordinate. Work with the corresponding integer lattice reflection and shifts. Take even fixed $k$, and choose $k$ equal slots on the first spatial circle, with centers rounded to nearest sites. Independently offset each center uniformly by the integers in $[-\lfloor L/(16k)\rfloor,\lfloor L/(16k)\rfloor]$ in physical units and choose the two remaining spatial coordinates independently and uniformly on their physical unit grids. Thus the first-coordinate gaps are macroscopic. For two independent tuples used in (7), the rounded center is the same in each corresponding slot. The diagonal product reading averaged over this law obeys
$$
             \mathbb E_x\langle\prod_i U(x_i) W\rangle_{\rm ord}
                \ \ge\ |\langle W\rangle_{\rm ord}|^k-o(1).      \tag{15}
$$
To see this, use the first spatial transfer and the averaged marked kernel $A$ on one centered interval of even width $w<s/(3k)$ enclosing all its offsets. It is self-adjoint by the parity and symmetry of the offsets. Put $J=R^{(s/k-w)/2} A R^{(s/k-w)/2}$. At ideal equal spacing the left side is $\operatorname{Tr}J^k/Z(s)$. Schatten duality gives
$$
   |\operatorname{Tr}J R^{s-s/k}|^k\le
                  \operatorname{Tr}J^k\, Z(s)^{k-1}.
$$
The left trace is the actual one-word integral in Perron units. Rounding the slot centers affects the normalized product by $O_{F,k,h,T}(1/s)$. Indeed first expand the average over offsets, leaving individual fixed-width $W$ kernels. In each trace the residual gaps are macroscopic. Apply (3) on these kernels and Hölder as in (8) for complex shifts of each center of radius $c_k s$ steps. Cauchy's bound for first derivatives gives the claim. This avoids any divisibility assumption on $s$.

Partition each remaining transverse circle into $n$ approximately equal intervals. Discard tuples with two positions in the same or adjacent bins on either axis, including wrap. The probability is $O(k^2/n)$ in the large-period limit. The cost in (15) is $O_{F,k,h,T}(1/n)$ by (3) applied solely along the first axis to the $k$ fixed $W$ kernels. For each retained **assignment of bins**, all three axes now have the separated intervals of (7). Use (7) conditionally for each such assignment. The squared trace bound may depend on $n$, but the trace and four-copy bounds use only the first axis and are independent of $n$.

With no late test, discard exterior $E_i>L^{-1/2}$ by (5), paying a polynomial times $e^{-c\sqrt L}$ for each fixed $T$. The normalized moment bounds still hold since (3) keeps the powers of $Z(s)$. At most $64 L^{2D}\exp((kE+L^{-1/2}) B/m)$ pairs remain with $E_j\le kE$. The same compression as for (9) works if $2D+CkE<3k$. The surviving high-energy estimate is independent of $n$. Sum the conditional estimates with their actual bin probabilities, take the cutoff limits for fixed $n$, and only then send $n\to\infty$ at each fixed $T$. By (15), $c_X(T)^k\le C_{F,k,h}e^{-kET}$. Taking $k$ sufficiently large and using the reflected triangle inequality on the parity components proves (14).

**A necessary lower on the actual short trace.** Let $d>0$ be strictly below the lower limit in (4) and $B_*>d$ strictly above the finite upper limit of the corresponding sum of $Y_v$ returns at physical time $1/2$. Set $G_*=2\log(B_*/d)$. Then, on the same construction inputs and **without either test**,
$$
     0<C<3/G_*\quad\Longrightarrow\quad
     \liminf_p\liminf_N\frac{\log Z_0(\lceil Cm\log L\rceil)}{\log L}
                         =+\infty .                              \tag{16}
$$
Otherwise a fixed polynomial upper would hold along some increasing sequence of periods and arbitrarily fine meshes of each. Extract the hierarchy there. For these coordinates (14) applies starting at distance $1/2$ by a positive time buffer. Log convexity implies $c_v(1)\le e^{-3/(2C)}c_v(1/2)$ by interpolating against an arbitrarily late time and taking $E\uparrow3/C$. The nonnegative, nonincreasing returns give $Q_v(1,1)\le c_v(1)$ in physical notation. This contradicts $d>B_* e^{-3/(2C)}$. For each candidate polynomial degree the proof takes a sufficiently large fixed product order. This excludes an interval of proposed logarithmic times and does not exclude every $C$.

## 7. From the ordinary readings to the full physical space

We give the transfer for (14) even if the character measure is not known to be a point. The physical inputs below are substantive. In particular we use strong continuity of the full Lorentz action for this version.

**Character by character.** Write $\sigma_\chi$ for a phase reading. Each is time-translation invariant by WM141 §2. Reflected positivity holds on the separated future words at **every** character. Indeed multiply a fixed future combination $Y$ by a polynomial in distant positive-time slots, putting one word per slot, reflecting a word inside its slot to implement the conjugate signature, and padding by empty words. Reflect the entire product at zero. At fixed sufficiently large integer slot spacing all configurations in the square are separated. Take the lattice limits, then the slot spacing to infinity. In the central slot combine the two parts of $Y$ into one separated word. Translate the entire train to start at slot zero. The train law, reflection on whole words and linearity give
$$
                 \int |p(\chi)|^2\,\sigma_\chi((\Theta Y)Y)
                                        \,d\mu(\chi)\ge0 .
$$
Here a reflected word used as a positive slot has conjugate signature by the adjoint train identity (also by its joint moments against all signature polynomials). For the latter argument, put either that word or the adjoint flag on the original word into the same slot of identical trains and compare the limiting integrals. Polynomials in signatures and their conjugates separate points, include constants and are dense among continuous functions by Stone–Weierstrass. Continuity and full support yield the assertion, including reality. This uses only fixed words before each limit.

For $Y=D_hF$, each phase return $f_\chi(t)$ is nonnegative and log convex by this positivity and time translations. Its mixture is (14). Therefore
$$
                       f_\chi(t)\le e^{-3t/C} f_\chi(0).            \tag{17}
$$
If $f_\chi(0)=0$ use Cauchy. A strict reverse inequality for some $t>0$ otherwise persists with positive initial lower and a strictly larger ratio than $e^{-Et}$ on an open set for some $E<3/C$. Iteration of log convexity at $nt$ contradicts (14) and positive measure of that set. Apply this to every finite combination of words with the same filter.

The reflected completion of this filtered span at a character has a strongly continuous symmetric semigroup of forward shifts with norm at most $e^{-3t/C}$. Indeed the squared norm after a shift is the return at twice the shift, and strong continuity follows by expanding the squared difference and using smoothness at strict separation. Symmetry follows from time translation invariance, positivity by halving the shift. Its spectral theorem gives a finite complex Laplace measure supported on $[3/C,\infty)$ between any two such vectors. This construction is used only to continue **ordered split correlations**. Place their split plane strictly between the two times and reflect the left list to write the correlation with spatial differences on both lists as such a pairing.

**Boundary and coverage.** Apply the proof of [WM141 §4, (7)–(9)](match141.md) with these spatially filtered joint functions in place of the connected function. More explicitly, take any Schwartz test $b\mapsto f(b)$ whose transform $\int f(b)e^{ibE}db$ vanishes on $[3/C,\infty)$. At strictly ordered Euclidean heights, the common complex time shift of the right list equals the continued spectral integral in the upper half-plane by one-variable uniqueness. At real shifts the integral against $f$ vanishes by finite variation. The resulting identity extends to the joint ordered tube by uniqueness successively in each variable, using slice growth to integrate holomorphically. Smear the spacetime variables against Schwartz factors, pass the shift integral onto the joint test and take the ordered heights to zero by the joint tempered boundary clause. This passage uses convergence of the shift integral in Schwartz seminorms, since translations cost only polynomial growth. The finite spatial differences also move onto the tests. The tensor boundary, adjoints and covariance identify the result as
$$
        \int f(b)\langle D_h X,e^{ibH}D_h Y\rangle\,db=0
$$
for arbitrary polynomial vacuum vectors, now with $D_h$ the centered spatial translation stencil on the physical space. Empty lists are annihilated. Use smooth compactly supported transforms below $3/C$ and cyclic density. Thus the time spectral projection there kills the range of $D_h$ for every $h$.

Positive-energy states have no spectral projection on a spatial component hyperplane $p_j=0$. Indeed a boost in direction $j$ sends its portion with positive energy to a disjoint set for any nonzero rapidity, by covariance of the translation spectral measure. Covariance follows from the Poincaré group law and uniqueness of Fourier transforms, with the dual action on momenta. Strong continuity of the boosts precludes moving a nonzero vector to an orthogonal one at every such rapidity. Off the three hyperplanes a sufficiently small reciprocal integer stride has nonzero stencil multiplier in all three components. By the joint spectral theorem and this countable choice, **the polynomial bound alone excludes $(0,3/C)$ in each reconstructed phase**. It has not excluded a static label. This inference uses positive energy and covariance, never the uniqueness clause in W0.

**With the late test.** The ordinary cluster bound from (13) and the two-slot train give zero variance of every signature. Continuity, full support and separation leave one character. Use the unfiltered centered version of (17), now directly from (13) by log convexity. Apply the same boundary argument to the connected function, subtracting the product of the two marginals as in WM141 §4. The product is invariant under a common shift on the right by time invariance and holomorphic uniqueness. The physical identity therefore has $e^{ibH}-\Pi_\Omega$ and arbitrary unfiltered polynomial vectors. This proves (2), including elimination of every additional invariant in the cyclic space. Nontriviality follows from (4) by the boundary uniqueness argument at the end of WM141 §4. In a one-dimensional theory all connected two-point boundaries vanish, hence the ordered continuation vanishes by the Cauchy–Riemann equation on compact Fourier tests and the tempered-boundary convergence, contrary to (4). All fixed tests precede arbitrarily late times. Once (2) holds the spectral norm bound is simultaneous on the entire complement.

### 7.1. Vacuum within a phase using just the polynomial bound

In fact the positive-energy conclusion of §7 also removes vacuum multiplicity **inside each phase**, without the late test. The late test was used to deduce that the original hierarchy itself has one character. Here are the details to handle characters of zero individual mass.

First take arbitrary strictly future words $Y$ without a difference. The phase reflected returns are bounded by their values at zero. Otherwise at some $t>0$ the ratio $f_\chi(t)/f_\chi(0)$ exceeds one on an open set with positive lower margin and initial value bounded below. For all integers $n>t$, log convexity gives $f_\chi(n)\ge f_\chi(0)[f_\chi(t)/f_\chi(0)]^{n/t}$ there. This contradicts boundedness of the mixture by the ordinary train law. Thus the unfiltered reflected completion in each phase has the strongly continuous symmetric contraction semigroup constructed in §7 with rate zero. Constants have norm one and give a reducing line, with inner product against a word equal to its signature. One may use that the reflected one-word mean is its conjugate by positivity. For strictly ordered future words let
$$
 b_\chi(t)=\sigma_\chi((\Theta Y)\tau_tY)-|\sigma_\chi(Y)|^2 .
$$
This is the Laplace transform of a finite positive measure on $[0,\infty)$, by projecting off the constant. No identification of this completion with a physical Hilbert space is assumed.

Set $g=3/C$. To see that this measure gives zero mass to $(0,g)$, **reverse** the boundary filter for the joint term. Use Schwartz $f$ with $\widehat f_+(E)=\int f(b)e^{ibE}db$ smooth and compactly supported inside $(0,g)$. The joint Wightman boundary after this right-list shift filter vanishes on tensor tests by the positive spectral exclusion in §7 and translation covariance. It vanishes on all joint Schwartz tests by tensor density and continuity, since moving the filter onto the test is continuous. The filtered slice at heights $r y$, for any strictly increasing $y$ and $r>0$, converges to this zero boundary in tempered distributions as $r\downarrow0$. In the real coordinates its Fourier transform $U_r$ with kernel $e^{-ix\cdot\xi}$ satisfies
$$
               \partial_r U_r=-(y\cdot\xi_{\rm time})U_r .
$$
The slice bounds and interior Cauchy estimates justify differentiation on each compact positive interval of $r$. On compact frequency tests the distribution $e^{r y\cdot\xi_{\rm time}} U_r$ is constant in $r$, and is zero by convergence and equicontinuity at the boundary. Thus every filtered slice vanishes pointwise by continuity. On the ordered Euclidean configuration the common right-list displacement has the unfiltered semigroup Laplace representation already proved. Continue that one variable and take its real boundary as in §7. This gives zero integral of $\widehat f_+$ against the return measure. The constant subtraction costs nothing since $\widehat f_+(0)=0$. The argument extends to linear combinations by polarization or expansion over pairs of strictly ordered words, reordering distinct times within each list.

Consequently
$$
             0\le b_\chi(t)-b_\chi(\infty)
                \le e^{-gt}\sup_{\psi}b_\psi(0) .
$$
The supremum is finite by compactness and continuity for this fixed separated configuration. Thus $b_\chi(\infty)$ is continuous in the character. Its integral is zero by the ordinary two-slot train and mixture identity, so it vanishes **everywhere** by nonnegativity and full support. This is where a common rate avoids an exceptional null set depending on the word. The connected boundary argument following (17) now gives $1_{(-\infty,g)}(H_\chi)=\Pi_{\Omega_\chi}$ in each cyclic phase, without W0 vacuum uniqueness. Nontriviality in the selected phase even when there are many characters follows directly from the selected trace singularity and zero-boundary uniqueness, since constant time-independent two-point functions cannot have that singularity.

With the common field table and faithfulness supplied for each phase, every phase is nontrivial. The unit and centered trace labels are independent, since the table is multilinear, insertion of the unit deletes the slot, and the selected trace correlation is singular. In a one-dimensional phase the field for each label would be a scalar tempered translation-invariant distribution by W1 and W2, since translations fix labels and the vacuum. It is a multiple of the integral. For example its Fourier transform is killed by each momentum coordinate, by differentiation of the translation invariance, so it is supported at the origin and only the undifferentiated delta can occur. The resulting linear map from the two-dimensional label span to scalars has a nonzero kernel, contradicting PhaseSource faithfulness.

## 8. Premise record, controls and decision

**Primary inputs.** This is a mathematical implication on the [4 November comparator source at c1bb5a5](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean), with paths below relative to its Lean tree. Use [WM141's source links](match141.md) for the individual files. Read the following source clauses and proof interfaces at that revision. The revision is the comparator dependency. Its statements are used as supplied, with no transitive formal replay, byte comparison of mirrors or independent verification.

* `Comparators/Existence/Solution.lean:27–75` chooses the run before the sequence of requested periods and supplies the same fixed point rows to the subsequent hierarchies. `YangMills/Existence.lean:20–48` fixes the order. In `Solution/PointReturns.lean:290–333` the rows use full-mesh cluster bounds and the outer identification uses compact comparison inside the eventual period patch. We use uniformity on fixed compact separated sets only. The auxiliary shorter thermal lengths change neither the coupling nor the marked-law period.
* `YM/Source/Construction.lean:70–117` proves reality and signed covariance using the calibrated terminal map at grades already reached, together with translation, invariance, continuity and locality. `YM/Euclid/Register.lean:73–96` composes the signed mirror with conjugation. The parity decomposition requires these spatial operations. `Solution/Research/IssuedBridge/FieldQuotient.lean:13–30` uses surjectivity on each grade and the induced adjoint, which matters for lifting the centered trace. `YangMills/CutoffTrajectory.lean:30–41` supplies the calendar, with period divisible by four but no need for divisibility by arbitrary $k$.
* `YangMills/CorrelationHierarchy.lean:117–144,177–195` supplies coverage, smoothness, full support, continuity, the mixture and the selected trace test. `TraceBridge.lean:61–74` passes the short-distance and positive amplitude hypotheses to that test. `YangMills/Phases.lean:33–49` gives all finite trains and separation. The native proofs in `YangMills/WilsonProof/NativeSupport/IssuedBridge/OriginalTrainMoments.lean:12–38` and `OriginalAdjointTrain.lean:11–48` use the ground product, multiplicative characters and reflection of entire words. They are required for the localization in §7.
* `YangMills/VacuumReconstruction.lean:17–31,92–149` provides a common table, every character's joint boundary, tensor values, tube, growth, translation action on labels and selected identification. `YangMills/Wightman.lean:85–101,127–265` supplies cyclicity and adjoints, the positive joint measure, strong continuity, Poincaré group action, pullbacks, covariance and vacuum invariance. W0 also states vacuum uniqueness. **That clause is not an inference premise** here. This does not remove any such dependency that may occur upstream in constructing the supplied data.
* Compared [two directions](alternative8.md), [neutral comparison](neutral8.md), [dyadic gaps](dyadic8.md), [simultaneous marks](tensor30.md), [growing products](activation30.md), [finite amplification](activate112.md), [finite momentum](fourier112.md), [endpoint weights](endpoint113.md) and [the field signal](match141.md) at a4eade2d4. Default-branch and open-PR searches for order-parameter towers, Anderson towers and reflection-positive infrared bounds gave no further matching proof. The returned #10129 concerns a different question. The comparison with Tohru Koma and Hal Tasaki, [§§2.3, 4](https://arxiv.org/pdf/cond-mat/9708132), suggested checking low-energy multiplicity independently of one reading. Their local Hamiltonian and order-operator hypotheses were not used. Compare Marek Biskup, [Theorem 5.8, (5.34)–(5.46)](https://arxiv.org/pdf/math-ph/0610025), where repeated reflection Cauchy inequalities homogenize an even block tiling. For a recent quantum example, J. E. Björnberg and K. Ryan, [§4, Proposition 4.3](https://doi.org/10.1007/s00023-026-01690-3), establish positivity for a coupled marked spin measure by conditioning on a separating plane. Neither their loop representation nor the large-spin decay estimate is supplied here. Equation (15) uses direct Schatten duality on the original positive transfer, independent offsets before gluing and a rounding bound for periods without exact tilings. No external infrared or nuclearity theorem is imported.

**Controls and reversal.** Take free bosonic modes on a spatial torus, energies $\sqrt{M^2+|2\pi n/L|^2}$, $n\in\mathbb Z^3$, with the constant oscillator removed for $M=0$. At $M>0$ and $CM>3$, the normalized Fock trace at $C\log L$ tends to one. Indeed $\sqrt{M^2+p^2}\ge M+c_M\min(p^2,|p|)$ and the log trace is bounded by $O_M(L^3 e^{-MC\log L})$ by summing the Gaussian core and exponential tail. At $M=0$ the shell of order $(L/\log L)^3$ modes of bounded Boltzmann cost makes the trace superpolynomial at every such time. Restricting to even total occupation retains at least half the trace by the product formula. A separate neutral sign with energy $L^{-2}$ multiplies a gapped thermal trace by at most two but becomes static, passing the early test and failing the late one. A mixture of two distinguishable static labels still permits simple phase vacua.

A stronger control for a single visible coordinate uses a real free massive scalar plus $\varepsilon$ times an independent massless one, with $\varepsilon>0$. Its Gaussian moments at every fixed finite list of separated configurations approximate the massive ones as $\varepsilon\downarrow0$. In the one-particle construction the mass shells are disjoint. Applying the massive Klein–Gordon operator to test functions kills the massive component and multiplies the massless component by the nonzero mass squared up to sign. Hence the massless modes lie in the **cyclic** space of this single field. At zero spatial displacement their Euclidean contribution is $\varepsilon^2/(4\pi^2 t^2)$ by integrating $e^{-t|p|}/(2|p|)$ with $d^3p/(2\pi)^3$. It eventually dominates the exponentially suppressed massive integral. For a further fixed delay the return ratio tends to one. This is not a Wilson construction. It defeats a positive edge based only on finite-window agreement, however small the tolerance. A component whose overlap goes to zero **before** the time limit can vanish from the matched cyclic space, a different order.

**Decision.** Seek $\log Z_0(B)=O(\log L)$ at one sufficiently large $C$ on the prescribed November cubes. At $C<3/G_*$ abandon this upper by (16). A single successful larger $C$ on the stated ordered sequence would already give the full selected phase conclusion. For the unselected hierarchy test separately the neutral trace below two with fixed margin at $L^a$, $a<1$. An extra static phase cannot be excluded by the polynomial budget alone on positive spectral lists. No value of $C$ with a passing Wilson upper has been shown. The first finite crossing of [AP138](application138.md) uses other inputs and is not identified with this family. Neither the interacting construction independently of its premises nor uniqueness across different outer extractions has been proved here. [Exact finite checks](match142.py) attack the product bounds, signs, spectral multipliers and waiting order. They evaluate no Wilson continuum integral.
