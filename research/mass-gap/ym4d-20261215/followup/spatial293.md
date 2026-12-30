# SI293. How much of a Wilson column can cross one spatial cut?

30 December 2026 UTC. Working argument with [finite tests](spatial293.py). Same lineage. Use [KS292 §1](slabs292.md), the ordinary isotropic four-dimensional Wilson SU(2) transfer with probability Haar, face cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half actions, all temporal transports integrated, and $R=T/\|T\|$ extended by zero off invariants. Take $s\ge4$, $\beta\ge1$, $V=s^3$, $Z_j=\operatorname{Tr}R^j$. No framework or empirical input.

The main positive result is [§5](#5-a-two-sided-degree-estimate-on-every-connected-interface). One joint angular restriction on every connected set preserves the ordinary normalized heat, with relative cost $O(k V e^{-L})$ for even $k\ge4$ and minimum set size $L$ when $kV e^{-L}\to0$. On a flat plane the logarithmic number of representation lists required at fixed fidelity is $(s^2-1)\log\beta/2+O(s^2)$ by (11). Repeating a positive fraction of the lists around one thermal circle contributes negligibly even in absolute sum by (12). The raw rank cost in (1) is larger. Neither bound separates the slowest signal from the vacuum.

## 1. A single cut, all energies in the estimate

Split the raw row links into $L$ and $L^c$. For a unit $v=R^{1/2}u$ let $\rho_L(v)$ be the reduced density of the pure vector on the first set of links, formed in product Haar space. Write $p_L(v)=\|\rho_L(v)\|$, the largest squared overlap with a unit product. For $a$ vertex-disjoint spatial plaquettes each using both colors,
$$
 \boxed{\quad p_L(v)\le\|u\|^2(C\beta^{-3/2})^a.\quad}                    \tag{1}
$$
Here and below the constants are absolute. For two slabs cut between consecutive $x$ layers, put each link on the side of its initial vertex in positive orientation. Then one can use $a=2(s^2-1)$, taking **both** interface planes at once. For an even number $j\ge2$ of alternately colored slabs use $a=j(s^2-1)$.

**Proof.** Put $H=\beta\sum h_p$ for the chosen faces. [TM138 (1)](tails138.md) applied at every time on the ordinary torus gives, at $t=1/4$,
$$
 \|(R^{1/2}e^{tH}R^{1/2})\|\le 2^a,\qquad
 \int |v|^2 e^{tH}\le 2^a\|u\|^2 .
$$
Indeed the trace of the $n$th power divided by $Z_n$ is the marked expectation, at most $2^{an}$. Take $n$th roots and send $n\to\infty$ at fixed side and coupling. The angular multiplier is bounded at each cutoff. No boundary condition has been changed.

On $k\ge2$ independent rows $X_i$ of density $|v|^2$, cyclically move the $L$ entries by one, calling the new rows $Y_i$. Write $H_X=\sum_i H(X_i)$, and likewise for $Y$. The contraction $\operatorname{tr}\rho_L(v)^k$ is the integral over product Haar of $\prod_i\overline{v(X_i)}v(Y_i)$. This holds first for finite Schmidt sums and then in second norm. Use Cauchy with weights $\exp(\pm t(H_X-H_Y))$, the positive sign on the original density. The two squared bounds are
$$
                   E_X e^{t(H_X-H_Y)}
$$
for the two opposite cyclic orders, by changing variables in the second.

Average independent Haar vertex gauges on every $X_i$. They leave the original density and $H_X$ unchanged. At a vertex of a selected face where the colors change, the hybrid holonomy, up to conjugation, contains the ratio of the gauges on two consecutive sheets, or its inverse, exactly once. Conditional on the other vertices, the first $k-1$ such ratios are independent Haar. Indeed removing the closing edge of the cyclic ordering leaves a path, and successive Haar translations from a root give the ratios. Thus dropping the last sheet from the negative exponent costs at most
$$
  J_\beta^{(k-1)a},\qquad
  J_\beta=\int_{\mathrm{SU}(2)}e^{-t\beta(1-\operatorname{ReTr}g/2)}dg
  \le C\beta^{-3/2}
$$
for the gauge average. The last inequality integrates $\frac2\pi\sin^2\theta\,d\theta$ against the exponential using $1-\cos\theta\ge2\theta^2/\pi^2$ on $[0,\pi]$.

For the slabs, take a spanning tree of transverse edges on each plane of first vertices in a new slab. For each edge use the plaquette joining it to its copy one step back in $x$. Only the transverse edge on the new plane has the new color. In that hybrid face all gauges cancel except at the two ends of the tree edge. Integrate the gauges of a leaf as above, then remove the edge and continue. Other trees use disjoint sets of mixed vertices even for slabs of width one. This proves the same estimate for the asserted number of faces. Keeping a factor for the closing sheet as if it too were independent would be unjustified.

Both squared bounds are at most $(2^a\|u\|^2)^k J_\beta^{(k-1)a}$. Take the $k$th root and let $k\to\infty$. This gives (1). In particular no rare-event lower bound on $|v|$ is needed.

**All balanced raw cuts.** If both sides contain at least $V$ of the $3V$ links then $a\ge c s^2$ is available for every such split. Call a site mixed when its three positive outgoing links differ in color. Each mixed site gives a split face at that anchor. If at least $s^2/1000$ sites are mixed this suffices. Otherwise each monochromatic class has at least $V/4$ sites. Assign arbitrary colors to mixed sites. At least $V^2/16$ ordered pairs have opposite colors. Route each pair in positive coordinate order on the torus. A directed bond lies on at most $sV$ paths, by translation for each displacement. Thus at least $s^2/16$ bonds cross colors. Remove the at most $6s^2/1000$ bonds incident to mixed sites. Each surviving bond gives a split face via its two transverse parallel outgoing links, with bounded multiplicity. In both cases greedily take vertex-disjoint faces at bounded loss. This argument is simultaneous over cuts. For example a trivalent tree with single-link leaves always has a balanced edge, by following any component with more than half the leaves until no such component remains and using the largest adjacent component. A tree of product contractions thus needs a bond of dimension $\exp(c s^2\log\beta)$ for a fixed nonzero overlap with the vacuum as $\beta\to\infty$, even with arbitrary leaf order.

## 2. A gauge-invariant residue

Here $s$ is even, $\beta\to\infty$, $s/\beta^{1/100}\to\infty$. Across a flat cut take $a=s^2$ pairs of adjacent $yz$ plaquettes facing each other along $x$ on the two sides. More generally use any set of $a$ distinct such bonds crossing a slab coloring. Let $f_p=1_{\{\beta h_p\le1\}}$. Allow **any** unitary row coordinates in a product Hilbert space in which the two bit multipliers of each pair act on opposite factors. This includes fixing a spanning tree with trees within the slabs joined by connecting edges, retaining the nontree coordinates grouped by slab and putting the transfer equal to zero off the remaining invariant subspace. Indeed tree fixing uses independent Haar coordinates, and each within-slab plaquette trace uses only the framed edges in that slab. In this version
$$
                       p_L(v)\le \|u\|^2 e^{-c a}.            \tag{2}
$$

On two rows let $W$ be the sum over those bonds of the product of the two bit differences between replicas. Write $D=(R\otimes R)^{1/2}$. Then
$$
                      \|D e^{-\eta W}D\|\le e^{-c_0 a}
$$
for small fixed $\eta>0$. To see this, mark that same set of bonds at every time of the ordinary pair of independent circles of even period $n$ and take the trace as in §1, now with denominator $Z_n^2$. The spatial trace Hölder argument of [PP285 §§2–4](patch285.md) applies before the time limit. Each occupied spatial unit cube gives a fully reflected estimate with exponent $1/V$. With all times occupied there, the reflected score includes all $x$ bonds at every time, with the $yz$ traces unchanged by reflection. Its exponential moment is at most $\exp(-c_0 nV)$ by PP285 (3) and its proof. Equivalently apply the time Hölder step there to duplicate every other time. The free boxes in that proof have sides between $\lfloor\beta^{1/100}\rfloor$ and twice that size and the error per site is uniform once all four periods dominate this size. Use type zero only, so no seam or heat comparison is necessary. Empty cubes contribute one. Taking $n$th roots gives the stated norm.

The partial exchange $S_L$ sends $W$ to $-W$, including in the indicated product coordinates. Thus weighted Cauchy on $v\otimes v$ gives
$$
 \operatorname{tr}\rho_L(v)^2
 =\langle v\otimes v,S_L(v\otimes v)\rangle
 \le \langle v\otimes v,e^{-\eta W}(v\otimes v)\rangle
 \le \|u\|^4 e^{-c_0 a}.
$$
The two weighted norms agree because $S_L e^{\eta W}S_L=e^{-\eta W}$. Taking a square root proves (2) with $c=c_0/2$. Unlike the alternating triangular-coordinate masks of [EX270](swap270.md), these bounds apply on a single ordinary spatial interface. Only (1) includes its raw gauge cost.

## 3. The price for actual normalized pins and products

In either (1) or (2), write the bound as $p_L(v)\le e^{-\lambda}\|u\|^2$ with positive $\lambda$ for sufficiently large sizes. For a unit $w$ of Schmidt rank at most $d$,
$$
 |\langle w,v\rangle|^2\le d p_L(v),\qquad
 \|R^{1/2}w\|^2\le d e^{-\lambda}.                                    \tag{3}
$$
For the first inequality use the projection onto the left Schmidt space of $w$. For the second use duality and homogeneity in $R^{1/2}u$. Thus every normalized state in $1_{[\rho,1]}(R)$, including after any wait within this band, costs at most the factor $1/\rho$ in the first bound. A projection back to invariants followed by renormalization costs the inverse squared projection norm. The claim cannot drop this price.

For [IP292 §1](pins292.md) put $D_j(x)=R^j(x,x)$ and $B\ge4$ divisible by four. On the true sampling law $D_B(x)dx/Z_B$, the column $v_x=R^{B/2}(\cdot,x)/\sqrt{D_B(x)}$ has $\|u_x\|^2=D_{B-1}(x)/D_B(x)$. Hölder on the spectral measure of the kernel column gives
$$
 (D_{B-1}/D_B)^{B/2}\le D_{B/2}/D_B .
$$
For instance express all diagonals via the vector $R(\cdot,x)$ and the powers $R^{j-2}$. Consequently for $r$ pins and $t>0$,
$$
 \Pr\{\exists i:\|u_{x_i}\|^2>e^t\}
        \le r e^{-Bt/2} Z_{B/2}/Z_B.                                   \tag{4}
$$
This uses only the one-pin marginals, even if the rows are repeated. One event covers every partition with $\lambda\ge2t$ and all trial vectors chosen after seeing the list. On it their squared overlaps with each normalized column cost at most $d e^{-t}$. Under a subsequent selection event of probability $p>0$, (4) costs at most $1/p$ more, capped at one. For a changed list law of density $g$ and $q>1$ use $\|g\|_q$ times the original failure bound to power $1-1/q$ by Hölder.

Use [UV235 §1](outside235.md) with $\beta\asymp\log m$, even $M$ with $M/m\to A_0>0$, $s=2M$, $B\sim M/\log m$ rounded to a multiple of four. On the [SH170i §4](heat170i.md) even-cube input,
$$
 \log Z_{B/2}\le h=C s^3\log(1+\beta)B^{-p_0},
 \qquad p_0>0.215,\qquad h=o(B s^2).
$$
Thus with $\log r=O(h)$, one can take $t=c s^2\log\beta$ for all balanced raw cuts or $t=c s^2$ for (2) on any flat cut, with failure at most $e^{-Bt/4}$ eventually. Each pin individually requires exponentially many separated summands even though there may be more pins than that threshold. At $B\sim m^{4/5}$, $h=3s^3m^{-0.17}$, the same argument works for $j\asymp m^{1/10}$ alternating slabs in §1 or §2, since $h=o(B j s^2)$. The single-plane estimate for these shorter, unfiltered pins does not follow from that comparison.

If $k$ copies are genuinely tensored, $p_L$ multiplies across the grouped split. Thus on the one event, a rank $d$ trial across the grouped cut has squared overlap at most $d e^{-kt}$ with $k$ tensor factors chosen from the list, even with repetitions. For $k$ different lists union-bound the failure probabilities instead. If the actual amplitude is a coherent sum of $d$ separated terms through common interface labels, (3) applies to the normalized sum with arbitrary coefficients. For a positive mixture of normalized states the expected squared overlap obeys the same estimate. Conditioning on a shared continuous wall and integrating **before** factoring need not have finite rank.

## 4. Can the normalized operator avoid the column cost?

There are two different tests. First, a positive approximation $A=\sum_i b_i|w_i\rangle\langle w_i|$ with $b_i\ge0$, unit $w_i$ of rank at most $d$, satisfies
$$
       \|A-R^B\|\ge1-d e^{-\lambda}\operatorname{Tr} A                 \tag{5}
$$
by testing on the true vacuum in (3). This holds for any number of terms, including integrals of finite total mass. Each $w_i$ may use a different cut satisfying the same bound. The trace matters because the empirical covariance in IP292 has trace one **before** division by its top.

A stronger obstruction for a common split does not require positive coefficients. Let $K$ be a bounded operator on the ambient product space such that $K$ and $K^*$ send each product to a vector of Schmidt rank at most $D$. In particular this holds for $\sum_{\alpha=1}^D A_\alpha\otimes B_\alpha$. For any $b\ge1/2$,
$$
   \boxed{\quad
   \delta=\|K-R^b\|\ \ge\
     \frac{1-\sqrt D e^{-\lambda/2}}{1+\sqrt D} .
   \quad}                                                           \tag{6}
$$
For $\delta\ge1/2$ this is immediate. Otherwise $\sigma=\|K\|\ge1-\delta>\delta$. This norm is attained since $R^b$ is compact. Indeed a weakly convergent subsequence of a maximizing unit sequence cannot have weak limit zero, since $R^b$ would then vanish on it in norm. Its nonzero limit belongs to the kernel of $\sigma^2-K^*K$ by positivity. Choose unit right and left singular vectors $\psi,\phi$ for $\sigma$, with largest product overlaps $\alpha,\gamma>0$. Maximizing products exist by Schmidt decomposition. For a product $w$ attaining $\alpha$, (3) gives
$$
  \sigma\alpha=|\langle\phi,Kw\rangle|
       \le\sqrt D\,\gamma\,\|Kw\|
       \le\sqrt D\,\gamma\,(\delta+e^{-\lambda/2}).
$$
The fact $b\ge1/2$ was used in the last step. Exchange $\alpha,\gamma$ and use $K^*$ for the reverse inequality. Multiplication cancels both unknown overlaps, giving (6). This argument requires neither an exact vacuum eigenvector of $K$ nor an isolated excited eigenvalue.

For example, (6) at error $e^{-c h}$ of IP292 §2 requires $\log D\ge \min(2ch,\lambda)-O(1)$. In particular even a single ordinary cut has an exponential cost at that accuracy. For a list of $r$ rank-$d$ surrogate columns across the **same** split, a scalar normalization of the covariance has $D\le r d^2$. To price such a list at $B\sim M/\log m$, take alternately colored slabs of typical width $m^{1/10}$, rounding their number to an even integer and distributing leftover layers. Then $\lambda\gg h$ even after the gauge change in (2). If each column has $\log d=o(\lambda)$ and $\log r=O(h)$, the covariance normalized to operator norm one has trace at most $r$, so (5) instead forces error at least $1-o(1)$. This last assertion permits different splits. Also, the span of **any** $r$ such columns on a common split consists of rank at most $rd$, so by (3) the entire span has exponentially small projection onto the true vacuum and every fixed surviving band. Arbitrary coefficient cancellations or an inverse Gram on its support do not help here.

These obstructions concern ambient vectors and operators. Equating an isolated numerical Gram spectrum without matching its vectors is a different task. A Gram matrix can be realized entirely in one tensor factor with its other factor fixed.

## 5. A two-sided degree estimate on every connected interface

There is a positive alternative to small interface rank. Keep the exact representation projectors on the **raw links**. Write $\ell_e=2j_e$ for the nonnegative integer Peter–Weyl label, so its matrix coefficient space on one link has dimension $(\ell_e+1)^2$. These labels commute with the vertex gauge action. A statement about the labels of a vector means the squared norms of its orthogonal projections. It need not describe a classical plaquette sample.

Give the $3V$ links any fixed connected adjacency of bounded degree $\Delta$, for instance join links if their bases are equal or nearest neighbors. For this example all normal links crossing a given flat plane form a connected set. Fix $0<\nu<1/2$ and $1\le L\le3V$. For sufficiently large $\beta$ there are constants $c,C>0$ depending only on $\nu,\Delta$ such that the following conditions hold on one common projector $Q$, simultaneously for **all** connected sets $E$ of at least $L$ links:
$$
 \#\{e\in E:\ell_e<c\sqrt\beta\}\le\nu |E|,
 \qquad \sum_{e\in E}\ell_e\le C|E|\sqrt\beta.                         \tag{7}
$$
Precisely $Q$ is the joint spectral projection on these conditions, with no constraint added on the other labels. For even $k\ge4$,
$$
 \boxed{\quad
 \|(I-Q)R^{1/2}\|^2+
 \frac{\operatorname{Tr}((I-Q)R^k)}{Z_k}
 \le \epsilon_L=C'V e^{-L}.
 \quad}                                                              \tag{8}
$$
Here $C'$ is a constant. In particular at least a fraction $1-2\nu$ of every such set has labels between $c\sqrt\beta$ and $(C/\nu)\sqrt\beta$. The estimates of this section need no short-heat input. The argument for the lower end uses TM138. For the upper end we extend the holomorphic estimate of [H19 (1)–(3)](heat19.md) to signed inputs and arbitrary selected subsets.

### Small labels

Take any prescribed nonempty set $F$ of links, not necessarily connected. Keep the most frequent orientation, say $x$. In each plane of links from position $x$ to $x+1$, leave out one selected link if every normal link was selected. This leaves $d\ge |F|/4$ selected links for $s\ge4$. View their positions as vertices of the transverse torus. Root a forest at the other vertices, assigning to each selected vertex a transverse neighbor one step closer to the root set. Use for each forest edge the spatial plaquette containing the corresponding two normal links. Write $H$ for their total action. They are $d$ distinct faces.

At fixed values of **all** other raw links, integrate the selected links with product Haar. Peeling the forest from leaves, each leaf link occurs just once among the remaining faces, hence
$$
                 \int e^{-H/4}\,dX_{\rm selected}=J_\beta^d .
$$
This normalization concerns the Haar reference. It is not a claim of independent Wilson links. For a unit $w$ supported on $\ell_e\le q$ on $F$, the squared modulus on each fibre is bounded by its fibre squared norm times
$$
 \left(\sum_{\ell=0}^q(\ell+1)^2\right)^d\le(q+1)^{3d}.
$$
Indeed the diagonal of the finite orthogonal projection kernel on that fibre is constant by group translations and its integral is the dimension. No regularity or factorization in the other links is required. Weighted Cauchy gives for any $v$
$$
 |\langle w,v\rangle|^2\le((q+1)^3J_\beta)^d
                             \langle v,e^{H/4}v\rangle .              \tag{9}
$$
Thus for $P_F$ the indicated joint low-label projection, both $\|P_F R^{1/2}\|^2$ and $\operatorname{Tr}(P_F R^k)/Z_k$ are bounded by $[C_1(q+1)^3\beta^{-3/2}]^d$. Use the supremum over $w$, then §1 for the first bound. For the second apply (9) to every $R^{k/2}e_i$ in an orthonormal basis and sum. The resulting $\operatorname{Tr}(e^{H/4}R^k)/Z_k$ costs at most $2^d$ by TM138 on that very circle. Taking $q=\lfloor c\sqrt\beta\rfloor$ makes the base as small as desired, by choosing $c$ small then $\beta$ large. This step charges the common gauge positions and tolerates arbitrary shared data on all unselected links.

### Large total degree

For $E$ of size $n$ independently shift each selected output link by left multiplication with $\exp(i t X_e)$, $X_e$ a unit pure imaginary quaternion, $0<t\le1/4$. The pointwise squared modulus of any ordinary integer-step kernel $R^j$, $j\ge1$, increases by at most $e^{C_0\beta n t^2}$. Indeed the odd terms in the trace expansion are imaginary. The absolute real change in half-trace is bounded by $\cosh(\sum_{e\in p}t_e)-1\le 2\cosh(1)\sum_{e\in p}t_e^2$ with $t_e=t$ or zero. Each link occurs at most six times. Use the original positive hidden-link integral with spatial halves. For $Rf$ with signed or complex input the modulus is therefore bounded by $e^{C_0\beta nt^2/2}R|f|$, of norm at most $e^{C_0\beta nt^2/2}\|f\|$.

Average the shift axes independently. For each link, by irreducibility, the squared Fourier coefficient multiplier after averaging is
$$
 \frac1{\ell+1}\sum_{j=0}^\ell e^{2t(\ell-2j)}
                   \ge \tfrac14 e^{t\ell}.
$$
The coefficient identity holds by Haar translation for real group parameters and holomorphic continuation one parameter at a time. Apply Parseval at the shifted argument as in H19. With $P_>$ denoting $\sum_{e\in E}\ell_e>C n\sqrt\beta$, take $t=1/\sqrt\beta$ for $\beta\ge16$. Then
$$
 \|P_>R\|^2,\quad \operatorname{Tr}(P_>R^k)/Z_k
                 \ \le\ (4e^{C_0-C})^n.
$$
The second bound integrates the squared kernel of $R^{k/2}$, keeping its original Hilbert–Schmidt normalization. Also $\|P_>R^{1/2}\|^2=\|P_> R P_>\|\le\|P_>R\|$. So both tails can have arbitrarily large fixed exponential rate in $n$.

A violation of the first part of (7) contains a prescribed choice of at least $\nu n$ low labels, with at most $2^n$ choices. The number of connected sets of $n$ links is at most $3V\max(2,\Delta)^{2n}$ by traversing a spanning tree from a root. Make each exponential rate large enough to absorb these counts and sum the geometric series from $L$. All the label projections commute, so the operator union bound follows from the same sum of quadratic forms. This proves (8).

### Every time step and the true normalization

$Q$ has finite rank since the full link set is connected. Put $r_Q=\|Q R Q\|$. If $k\epsilon_L\le1/2$ then
$$
 \boxed{\qquad
 \left|\log\frac{\operatorname{Tr}(Q R Q/r_Q)^k}{Z_k}\right|
                 \le 2 k\epsilon_L .
 \qquad}                                                            \tag{10}
$$
Indeed $1\ge r_Q\ge1-\epsilon_L$ by testing $R^{1/2}Q R^{1/2}$ on the vacuum. Its nonzero spectrum equals that of $Q R Q$. The unnormalized trace of its $k$th power is at most $Z_k$ by min-max. Scalar Jensen in an eigenbasis of $R$ bounds it below by
$$
 \sum_i \rho_i^k\langle e_i,Qe_i\rangle^k
 \ge Z_k-k\operatorname{Tr}((I-Q)R^k)
$$
for $R e_i=\rho_i e_i$. This gives (10), including repeated use of the projection, not just a single endpoint mask. For $b$ independent tensor copies multiply the log error bound by $b$. No powers of an averaged wall failure have been taken.

Thus at $s=2M$ and every even $4\le k\le M$, $L=\lceil 8\log M\rceil$ costs $O(M^{-4})$ in relative heat. For just macroscopic regions take $L=s^2$ and the error is exponentially small in area. For $v=R^{1/2}u$ unit, including the good pins of (4), the squared discarded norm is at most $\epsilon_L\|u\|^2$. For any fixed surviving band this needs no bound on the wait. For any $B$ divisible by four the mean squared discarded norm of one ordinary $B$-pin is at most $\epsilon_L$ by (8), without a bound on $Z_B$. Conditional on a positive probability event divide this mean bound by the event probability. This is an additive estimate on pin vectors. An arbitrary relative loss after normalizing a tiny difference is not controlled.

**Consequence for polynomials.** In a given connected set of $n\ge L$ raw links, a polynomial of total degree below $c(1-\nu)n\sqrt\beta$ in the defining matrix entries and their conjugates, with arbitrary coefficients on all other links, has zero projection onto $Q$. On each link the defining representation is equivalent to its conjugate and a tensor power of degree $b$ contains labels at most $b$. Thus the total-degree test applies even after combining the coefficients. In the reverse direction $Q$ uses only degrees up to $Cn\sqrt\beta$ on that set, by the symmetric power matrix elements. The constants leave a window, but the dependence on area and coupling agrees in both directions. The lower bound permits arbitrary within-region dependence below the total degree limit. It would not apply after multiplying by an unrestricted function of the same selected links.

### How many common labels actually survive?

Take the $a=s^2-1$ normal links of a flat plane after omitting one root position. Use the adjacency by nearest bases and $L\le a$. For a prescribed list $\ell$ on these links, let $P_\ell$ be its projection. Replacing the fibre space in (9) by this single representation list gives the simultaneous estimates
$$
 \begin{aligned}
 \|P_\ell R^{1/2}\|^2,\quad \frac{\operatorname{Tr}(P_\ell R^k)}{Z_k}
 &\le (2J_\beta)^a\prod_e(\ell_e+1)^2\\
 &\le (C_2/\sqrt\beta)^a\qquad
                   \text{when }\sum_e\ell_e\le Ca\sqrt\beta .
 \end{aligned}                                                       \tag{11}
$$
The forest can now use all $a$ nonroots. For exact labels, the fibre dimension is precisely the displayed product. The last inequality is the arithmetic-geometric mean. No control is placed on the matrix indices, the unobserved normal link, the intertwiners or any interior function.

Consequently a choice of $N$ whole label lists, with projection $P$ onto their union, satisfies
$$
 \|P R^{1/2}\|^2,\quad \operatorname{Tr}(P R^k)/Z_k
                \le \epsilon_L +N(C_2/\sqrt\beta)^a .
$$
Indeed labels above the degree bound lie in $I-Q$ since the punctured transverse plane is connected. The others give (11) summed over orthogonal projections. Conversely the number of nonnegative lists under the degree bound is at most
$\binom{\lfloor Ca\sqrt\beta\rfloor+a}{a}\le(C_3\sqrt\beta)^a$,
and keeping all of them loses at most $\epsilon_L$. At $L=a$ this pins down the logarithm of the number of lists needed for any fixed positive fraction below one of an ordinary thermal reading or any unit vector on a fixed surviving band:
$$
                         \tfrac{a}{2}\log\beta+O(a).
$$
For the vector assertion use (8) and (11) times $1/\rho$ on $1_{[\rho,1]}(R)$, $0<\rho\le1$ fixed. The same conclusion holds simultaneously for every pin in §3 at $B\sim M/\log m$ by taking $t=a/2$ in (4). This permits an adaptive choice of the retained list set for each pin. The upper count is for the **label lists** only. Each list still carries all matrix indices and arbitrary dependence elsewhere. A separated expansion with a single product for each such list would fall far short of (1) on the raw split.

For $b$ independent thermal replicas the probability that all have the same in-window list is bounded by $(C_2/\sqrt\beta)^{a(b-1)}$ by summing the $b$th powers of the one-copy probabilities. For conditionally independent repetitions given a shared record this expression must instead be computed by taking the powers of conditional probabilities **before** averaging over the record. If the record includes the list then every conditional repetition agrees. The two replica tests are therefore inequivalent even when all the marginal estimates above hold.

### Repeated lists along one actual thermal circle

There is an additional price for reusing a list at many times of the **same** Wilson field. Take $s=2M$, $L=a=s^2-1$ and the logarithmic trajectory of §3. For each retained list let
$$
       A_\ell=R^{1/2} Q P_\ell R^{1/2},\qquad
       F=R^{1/2} Q R^{1/2}=\sum_\ell A_\ell .
$$
These are positive operators, $\|A_\ell\|\le(C_2/\sqrt\beta)^a$ by (11), and $A_\ell\le R$. By §5 above $\operatorname{Tr}F^M/Z_M=1+O(M\epsilon_a)$. Expand this trace by ordered sequences of lists **without assuming the individual trace terms nonnegative**. For any fixed $0<\delta<1$ and any family $\mathcal W$ of at most $\exp((1-\delta)M a\log\beta/2)$ such sequences,
$$
 \boxed{\quad
   \frac{1}{Z_M}\sum_{(\ell_1,\ldots,\ell_M)\in\mathcal W}
     \left|\operatorname{Tr}\prod_{i=1}^M A_{\ell_i}\right|
   \le \exp\left(-\delta M a\log\beta/4\right)
   \quad}                                                           \tag{12}
$$
eventually. Indeed use Schatten Hölder with exponent $B$ on any $B$ terms and operator norm elsewhere, for $B\sim M/\log m$ as in §3. Each $B$-norm is at most $Z_B^{1/B}$ by min-max. Thus each word costs at most $Z_B(C_2/\sqrt\beta)^{a(M-B)}$. Use $\log Z_B\le h=o(Ba)$, $Z_M\ge1$ and $B/M\to0$. This step uses the SH170i input separately from (8)–(11).

In particular sequences with at most $(1-2\delta)M$ distinct lists, $0<\delta<1/2$, satisfy the count eventually. Choose up to that many lists from the alphabet of size at most $(C_3\sqrt\beta)^a$, then allow $M^M$ assignments. Thus they carry asymptotically none of the ordinary heat even in absolute sum. This conclusion is about exact labels in the compressed trace. It allows cancellations among the remaining words. At $2M$ on the same box the argument holds with that exponent in place of $M$ and the same $a,B$. Hence the low-distinct-count restriction can be discarded in both the ordinary and exchanged contractions for purity $Z_{2M}/Z_M^2$. The two-circle denominator uses independent sums. No assertion of independent labels on successive rows enters (12).

**Ordered transfer levels and the same centered input.** Assume $\epsilon_L<1$. Write $R_Q=Q R Q/r_Q$. In decreasing order with zero padding every level satisfies $|\rho_i(R_Q)-\rho_i(R)|\le 2\epsilon_L$. Indeed $R-R^{1/2}Q R^{1/2}$ is positive of norm at most $\epsilon_L$ by (8), so min-max and top renormalization suffice. For the **same** unit vector at any prior wait one instead has
$$
 \|R-R_Q\|\le2\sqrt{\epsilon_L}+\epsilon_L,\quad
 \big|\|R^j v\|^2-\|R_Q^j v\|^2\big|
 \le 2j(2\sqrt{\epsilon_L}+\epsilon_L),\qquad j\ge1.
$$
Use $\|(I-Q)R\|\le\sqrt{\epsilon_L}$, split the two sides and telescope contractions. Thus one can test a fixed physical contraction on every side $s\ge2M$ with $L=\lceil 12\log s\rceil$ and $j=O(M)$, up to vanishing additive error uniformly on those sides. This leaves the physical scale of the slowest loss in the compressed space undecided.

## 6. A comparison with polynomial approximations of ground state projectors

Read Anurag Anshu, Itai Arad and David Gosset, [An area law for 2D frustration-free spin systems, §4, (41), Theorems 4.1 and 4.4](https://arxiv.org/pdf/2103.02492#page=17), and [Appendix B, (50)–(59)](https://arxiv.org/pdf/2103.02492#page=23). Their setting uses four-site plaquette projectors on a rectangular qudit array with a unique normalized ground state up to phase, annihilated by every projector. The local gap in (41) is the minimum over subsums. The area estimate assumes a uniform local gap and bounded site dimension. Theorem 4.1 uses a Hermitian operator fixing the ground state with norm error from its projector times operator Schmidt rank at most $1/2$. None of these conditions on local projectors is assumed for Wilson. The proof of Lemma B.3 separates the two commuting sides from the terms meeting a chosen column, fixes the number of occurrences of the latter, and counts the intervening powers. Lemma B.1 takes a column of smallest degree for each multidegree, extracts coefficients by interpolation and pays for moving the cut back.

Here is a direct transfer with a reversed test. Consider any bounded operators on a fixed split and any sum of the coefficients up to order $p$ in $z$ of
$$
  \sum_{i=0}^a c_i
 \left(F\otimes I+I\otimes G+ z\sum_{b=1}^q C_b\otimes D_b\right)^i .
$$
We permit scalar weights on the retained coefficients. With $0\le p\le a$ and $q\ge1$, its operator Schmidt rank is at most
$$
              \sum_{l=0}^p q^l (a+1)^{2l+2}.
$$
Indeed $l$ occurrences of the last sum leave $l+1$ intervening powers. Each length is in $[0,a]$, and the lengths determine $i$. A power of the first two terms has at most $a+1$ separated terms by commutation. Sum over the $q^l$ choices. By (6), approximating $R^b$ for $b\ge1/2$ to error $\delta>0$ therefore requires
$$
 (p+1)\log\big(2(q+1)(a+1)\big)
       \ \ge\ c'\min\big(\lambda,\log(1/\delta)\big)-O(1).
$$
For $\delta<1/2$ this follows by rearranging $1-\delta\le\sqrt D(\delta+e^{-\lambda/2})$. For larger error it is immediate. Thus low occupation of a single common interface has a direct cost even for noncommuting factors with arbitrary coefficients in this family. This calculation permits neither a separate free cut for each coefficient nor infinite site dimension as a free price to move a cut.

**Scope of search.** Read the target records, [IP292](pins292.md), [GA30](activation30.md), [WS124](walls124.md), [SE209b](seams209b.md), [EX270](swap270.md), [PP285](patch285.md), [TM138](tails138.md), [H19](heat19.md) and [SH170i](heat170i.md) at 893ccc3ed02176bd62998dc242f2ccbe98a62d58. Searched main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 for Wilson Schmidt, Wilson interface rank and gauge theory area law. The open PR search for Wilson and Schmidt returned no hits. The Wilson and interface query included the conditional crossover PR, open gate and truncated theory work. No identical result in the retrieved summaries. Also looked for weak-coupling gauge entanglement and spin truncations. Compare the different entropy question in Đorđe Radičević, [Entanglement in weakly coupled lattice gauge theories, §§3,5](https://arxiv.org/pdf/1509.08478). No external entropy or field-theory result enters the estimates.

## 7. Discrimination and decision

Take a separate two-state reversible refresh factor with invariant weights $(1-p,p)$, $0<p<1$, nonleading level $r$, and projection $P$ onto $(\sqrt{1-p},\sqrt p)$. Its transfer in counting measure is $P+r(I-P)$. Assign this factor to the right side of every split and let all angular projections act on the original factor. The lower-rank obstruction for an individual product trial persists, by tensoring the original left-vs-right compression with a contraction on the right or applying the original bound in a basis diagonalizing the added transfer. The normalized thermal fraction removed by (8) is unchanged and the heat ratio in (10) is unchanged. Yet the full $M$-heat gains $1+r^M$ and its second level is at least $r^M$ at that time. This is exact even for $p=e^{-s^4}$. For $r=e^{-1/m^2}$ the factor tends to two, and for $r=e^{-g/m}$ with fixed $g>0$ it tends to $1+e^{-g A_0}$, below $10/9$ for $g A_0>\log9$. These examples separate the added factor only. For a massless tower adjoin the zero-mode-deleted Bose control of [GA30](activation30.md). Its growing-side heat fails GA30.5 by the mode count there, while the same normalized upper on discarded heat survives. At fixed aspect $s=2M$, even the six unit-momentum oscillators contribute $(1-e^{-\pi})^{-6}>10/9$. No such factor has been appended to the Wilson model in (1)–(12).

[Exact tests](spatial293.py) integrate a polynomial on the actual SU(2) gauge ratios, compare cyclic contractions, exercise both thermal sign rates and the asymmetric rank argument, test (9) on a positive polynomial tilt of a single free link, compare a repeated finite projection with the single-discard price, and give an explicit negative ordered word in a positive Gram transfer. The closing ratio changes the first integral from $1$ to $17/16$, omission of representation multiplicity violates the low-label comparison, and a one-discard trace estimate fails for the noncommuting projection. In developing the finite test the first Bell residual assertion used the identity on the entire four-dimensional space. Its square is the complementary projector divided by nine, since it vanishes on the Bell vector. The corrected assertion checks that matrix equality. These finite controls cannot establish the Wilson bounds.

**Decision.** At $s=2M$ the ordinary [OR263 (1)](orbit263.md) test below $10/9$ with fixed slack survives replacement by the finite transfer in (10). Retain the complete angular window (7) on both sides of a shared interface. Discarding that window or retaining $\exp(o(s^2\log\beta))$ normal representation lists loses even the vacuum. Next compare the two replica contractions inside the window after isolating their ordered representation labels. By (12) restrict to sequences with almost all lists distinct. Test whether the difference of the ordinary and exchanged traces is small after summing these sequences with all multiplicities and signs. A single slow sign survives every tail and rank estimate here. Physical heat, the strict physical contraction, a nontrivial total match and uniqueness of the limiting vacuum remain open.
