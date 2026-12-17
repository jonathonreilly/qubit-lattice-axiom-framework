# MA54. A common Wilson Gibbs law for all six swaps

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match54. Exploratory proof from [round 53](sources53.md). No framework or empirical premise, independent review or formal verification.

**Claim.** For each fixed $0<\beta<\infty$ there exists a translation-invariant Gibbs law for isotropic four-dimensional SU(2) Wilson with probability Haar and half trace, reflection positive and symmetric on gauge-invariant words for **all** the planes $x_i=x_j$ and their translates, as well as the axial planes. Use only links with both endpoints in the chosen closed half for a site reflection. On a joint scaling law as in [MA53 §2](match53.md) this yields
$$
 H\ge\max_{1\le i\le3}|P_i|
$$
and the raw invariant algebras of all four axes coincide. In particular time phases retain **all spatial translations**. This is an existence statement in a volume-first order. It does not give these properties for a specified sequence of ordinary Wilson tori, stationary cylinders or every Gibbs state.

Two direct approaches have difficulties. A period lattice with pointwise opposite cuts for overlapping pairs fails the trace test of MA53 §4. An arbitrarily accurate move on fixed active links of the original diagonal kernel fails [OB52 §§1–3](oblique52.md). Instead select a Gibbs state by vanishing local perturbations. Give the transverse links an extra interaction across each cut. Its effect on the other cuts must be included. We pay for that effect in a convergent expansion before any perturbation is removed.

## 1. A common finite alphabet approximation

Take any finite set of distinct unit quaternions with positive probabilities. Write $U_i(x)$ for the link from $x$ to $x+e_i$. Use the Wilson exponent $\beta\sum_p\operatorname{Re} U_p$ and add
$$
 \epsilon\sum_{x,i<j}\big(U_i(x)\cdot U_j(x)
      +U_i(x-e_i)\cdot U_j(x-e_j)\big)
 +d\sum_{x,i<j,\ k\notin\{i,j\}} U_k(x+e_i)\cdot U_k(x+e_j).       \tag{1}
$$
Here $\epsilon>0$, then $d>0$ sufficiently small depending on $\beta,\epsilon$ and the alphabet. Dot is the real four-dimensional inner product. These intermediate systems need no gauge symmetry. They have the same interaction for every choice of the pair tested.

Fix distinct $p,q$, and height $h=x_p-x_q$. At level $m$ write $A_m$ for its tangential links. Write $B_m$ for the bridges between $m,m+1$, grouped at $x$ with $h(x)=m$ in pairs
$$
     (a_x,b_x)=(U_p(x),U_q(x+e_p)).
$$
Every bridge belongs to exactly one such pair. On the lower side of this cut the reflected pairs of $B_{m-1}$ are
$(c_x,f_x)=(U_q(x),U_p(x+e_q))$. The grouping can change at the next cut. Each regrouping is a permutation of individual links over bounded distance in the translated charts.

Use rows $(A_m,B_m,A_{m+1})$. On the two rows meeting at level $m$, put the crossing matrix $C$ in mutually reflected charts. It is the tensor product of

1. identity on the shared $A_m$,
2. the tensor product of $\exp(d\,u\cdot v)$ on reflected pairs of links in $A_{m-1},A_{m+1}$,
3. the bridge matrix
$$
 L=\prod_x k((a_x,b_x),(c_x,f_x))
      \prod_{x,\ k'\notin\{p,q\}}
       \exp\{d(b_x\cdot c_{x+e_{k'}}+ f_x\cdot a_{x+e_{k'}})\},
 \qquad
 k((a,b),(c,f))=\exp\{\beta(ab)\cdot(cf)+\epsilon(a\cdot c+b\cdot f)\}.       \tag{2}
$$
Products in (2) are entrywise. The $pq$ plaquette runs along the two ordered paths $ab,cf$. The terms with one of $p,q$ in the shifted pair of (1) and the other as the link direction give precisely the second product in (2). Every remaining factor belongs to a single closed slab $[m,m+1]$, including the single-link probabilities. Split factors supported on a shared level equally between its slabs. With counting measure on row labels all remaining factors form a positive diagonal $D$ within a slab. These prescriptions respect each reflection.

Each $C$ is strictly positive definite for $2d<\epsilon$. For each edge $(x,y=x+e_{k'})$, assign $d$ of the matching diagonal coefficients at $b_x,a_y$ to the cross term. This gives the positive kernel
$\exp(d(b_x+a_y)\cdot(f_x+c_y))$.
Each individual bridge link has two such charges. The remaining site kernels are strictly positive definite. Indeed $\exp(t\,u\cdot v)$ for $t>0$ is strictly positive definite on distinct finite points by the tensor-power expansion and polynomial interpolation. Multiplying entrywise by a positive semidefinite kernel with strictly positive diagonal preserves strictness, by a Gram expansion. This also covers the Wilson factor. The smallness required in §2 can be much stronger than $2d<\epsilon$.

## 2. An inverse with a local error

For every matrix $B$ acting on a fixed finite set of bridge pairs, tensored with identity elsewhere, and every $\eta>0$, we can write on all sufficiently large tangential tori
$$
                   L B=J L+ L[E],\qquad L[E](x,y)=L(x,y) E(x,y),
                   \qquad \|E\|_\infty\le\eta .                      \tag{3}
$$
Here $J,E$ have finite support and are the same on all these tori. Crucially, $d$ can be chosen **before** $B$, its support and the tolerance. There is no bound uniform in the alphabet, $\epsilon$ or $\beta$.

Here is a proof including the conversion to entrywise relative error. Put $L_0=\bigotimes k$, replace each edge factor by $\exp(z_e h_e)$, $|h_e|\le2$ from (2), and set $Q=L(z)L_0^{-1}$. For an induced vertex set $X$ use just its edges in $Q_X$ and identity elsewhere. Expand each edge factor as $1+(\exp(z_e h_e)-1)$. Connected nonempty edge sets $\gamma$ give matrices $V_\gamma$ supported on their vertices $S_\gamma$. They are the site product on those vertices multiplied entrywise by the corresponding differences and then multiplied on the right by the inverse site product. Disjoint components tensorize. Thus $Q_X$ is the sum of products over vertex-disjoint components, including the empty product. In spectral norm for $|z_e|\le r\le1$,
$$
                  \|V_\gamma\|\le(C_0 r)^{|\gamma|}.
$$
Indeed each difference costs at most $2e^2r$, and dimension, site entries and inverse norms cost a constant per vertex, with $|S_\gamma|\le 2|\gamma|$. Constants hereafter are independent of the torus.

Choose $r>0$ so small that $\sum_{\gamma\ni i}\|V_\gamma\|2^{|S_\gamma|-1}\le1/2$ at every vertex, writing $\gamma\ni i$ for vertex incidence. The count at $n$ edges is at most $\max(2,\Delta)^{2n}$ for maximum degree $\Delta$, by walking the doubled connected graph from $i$. For $i\in X$,
$$
 Q_X = Q_{X\setminus\{i\}}
       +\sum_{\gamma\ni i,\ S_\gamma\subseteq X} V_\gamma Q_{X\setminus S_\gamma}.
$$
Inductively $Q_X$ is invertible and $\|Q_{X\setminus\{i\}}Q_X^{-1}\|\le 2$. Multiply the identity on the right by $Q_{X\setminus\{i\}}^{-1}$, telescope single deletions **in order** and invert a matrix within $1/2$ of identity. This uses no commutation of touching pieces.

Let $B_0=L_0 B L_0^{-1}$ have support in $S$. Then $Q B_0Q^{-1}$ has norm at most $3^{|S|}\|B_0\|$ on this polydisc. Factor through $Q_{X\setminus S}$ with $X$ the full vertex set. This matrix commutes with $B_0$. Forward single ratios cost at most $3/2$ and inverse ratios at most 2. By the multivariable Cauchy integral on the polydisc, a Taylor coefficient of total degree $n$ therefore costs at most $3^{|S|}\|B_0\|r^{-n}$. By setting unused variables to zero, every connected component of its edge support must meet $S$, since disjoint factors cancel from the conjugation. The coefficient acts only on $S$ and the used endpoints. The number of such multi-indices is at most $2^{|S|}C_1^n$ with $C_1=2\max(2,\Delta)^2$. Assign each component to its first vertex in $S$ in a fixed order, distribute $n$ among these possible roots and walk each doubled multigraph including multiplicities. Weak compositions cost at most $2^{n+|S|}$.

For any matrix $A$ supported on $Y$, $|(AL)(x,y)|/L(x,y)\le C_2^{|Y|}\|A\|$ at real $0<d\le1$. Only the input coordinates in $Y$ vary, so bound their number of choices and the ratios of touching factors separately. In particular $C_2$ is independent of $1/d$ since the **bridge** site kernel is fixed and strictly positive entrywise. With $|Y|\le |S|+2n$, choose $d$ so $C_1 C_2^2 d/r<1/2$ as well. Truncating the series at a large finite degree gives (3). The relative error is itself local by computing the difference $(LB-JL)/L$ directly. No inverse of the transverse $\exp(d\,u\cdot v)$ enters the convergence ratio.

## 3. Local insertions at the cut

We spell out the deterministic shared-level constraint since treating $C$ as entrywise strictly positive here would be incorrect. For a local row matrix $B$, conjugation through $D$ in either direction is exactly local, by cancellation off the touching factors. Moving through $C$ gives a local main term $J C$ and an arbitrarily small remainder in the following sense. Expand $B$ into finitely many tensors of matrix units on shared and outer tangential links times bridge operators. Write a summand as $M\otimes N\otimes B'$. With $C=I\otimes C_A\otimes L$, use
$$
 C (M\otimes N\otimes B')
   =(M\otimes C_A N C_A^{-1}\otimes J')C
       +M\otimes C_A N\otimes L[E'] .                              \tag{4}
$$
Here (3) is used on $B'$. In the remainder $|(C_A N)(u,v)|/C_A(u,v)$ is bounded by a constant depending only on this fixed $N$ and the finite system parameters. The identity on the shared links can be violated only on the fixed support of $M$. Neither of these costs grows when the accuracy in (3) increases.

In a path sum this remainder, between unmodified row weights and local multipliers, can be represented by an ordinary local path reading of arbitrarily small supremum. In detail, keep the right copy of the shared level and replace the left by it. Sum over the old left values on the support of $M$, inserting its matrix element and the ratios of all other factors at the old and new values. Each changed variable enters only this slab diagonal and the adjacent outer-link crossing on its left. All those weights are strictly positive, and the other shared-level identities there act on different variables. Take any earlier bounded multipliers at the old values without dividing by them. The number of old choices and the weight ratios are bounded by a fixed constant per altered link. Use $(C_A N)/C_A$ and $E'$ for the other two factors of the remainder. This gives the asserted small bound, also with left and right reversed. It is important that the only growing support of the error in (4) is on the bridges.

Take a real half reading $F$ in a fixed slab starting at the cut, expressed as a finite sum of products of row multipliers. Move the farthest multiplier to the cut, absorbing the intervening multipliers on the way, using (4) and diagonal conjugation. At each move stop the remainder at that step. It has earlier multipliers intact and later rows empty. Thus for any tolerance we obtain a local matrix $B_F$ just beside the central $C$, with all outward propagation empty, by subtracting a finite sum of the small remainders from the original insertion. Choose each precision after the previous finite operations. In a product $(\theta F)G$, apply these subtractions in each half and expand. A term has at most one shared-level defect per half, at distinct noncentral levels. The same variable substitution repairs both, even when the outer links of both defects meet the central crossing. Its strictly positive outer-link weights have bounded ratios under the two changes. Equivalently bound the two ratios by changing one endpoint at a time. Consequently the full path reading changes by arbitrarily little in supremum. It now has central insertion
$$
                            B_F^* C B_G .                             \tag{5}
$$
More explicitly, write the unrepaired half terms as $T_F,T_G$ and their total stopping errors as $R_F,R_G$. Expand $(T_F-R_F)^* C (T_G-R_G)$ first and repair each term on the full path. For two errors meeting an outer factor, changing $(x,y)$ back to $(u,v)$ uses the single ratio $C_A(u,v)/C_A(x,y)$. Split via $C_A(x,v)$ to bound it by two worst one-endpoint ratios. Multiplying separately repaired half readings could give the wrong answer. If $r(F)$ sums the half-error bounds including those worst ratios, old-label counts and multipliers, the full change is bounded by $r(F)\|G\|_\infty+\|F\|_\infty r(G)+r(F)r(G)$. These costs may be chosen in move order since the previous bounds do not use future inverse norms.

The changes are available also for products of separated tiles. Use disjoint tangential neighborhoods large enough for all the operations, adjacent factors and repairs. At a crossing, after the common untouched factors are removed, the kernels involving the active coordinates of distinct tiles are disjoint products. Thus expanding main terms and remainders in (4) separately on those coordinates gives the product of the single-tile subtractions. The same is true of the changes of diagonal weights and the shared-variable sums. Induct from the outer rows to the cut. Distinct normal slabs can be separated by empty rows.

We need a volume-independent cost at (5), even though $C$ couples neighboring bridges. In the positive kernel decomposition of §1 collect for each tile all factors touching its active coordinates, including both endpoints of any touched edge. Include the strictly positive definite site factors on this whole enlarged neighborhood. Take neighborhoods disjoint. The resulting local crossing $C_b$ is strictly positive definite on its coordinates. The remaining positive semidefinite kernel $C_*$ is independent of every active coordinate, though it can still depend on the added neighbors. For a real reflected square the local insertion $A_b=B_F^*C_b B_F$ is positive. For a real reflection-odd mark use a finite sum of antisymmetrized pairs to get a skew-symmetric $A_b$ instead. In either case $K=\|C_b^{-1/2}A_b C_b^{-1/2}\|$ is finite and independent of torus size.

For simultaneous insertions replace each local $C_b$ by $C_b-tA_b$. The full matrix is their tensor product multiplied entrywise by $C_*$, since the active operations do not affect $C_*$. Its norm between two $C^{-1/2}$ factors is at most the product of the corresponding local normalized norms. Indeed write $C_*$ as a Gram sum and use the resulting diagonal multipliers on the two test vectors, applying the local tensor bound then Cauchy. Extend the local tensor by the all-ones kernel on unused coordinates in this argument. The two squared bounds then use the original $C$. Explicitly, for $C_*=\sum_j v_jv_j^*$, $D_j=\operatorname{diag}(v_j)$ and $T$ the unperturbed extended tensor, the squared sums on a vector $f$ are $\sum_j\langle D_j^* f,T D_j^* f\rangle=\langle f,Cf\rangle$. Each tile therefore costs at most 1 for a square at $0<tK\le1$ (also for $K=0$), or $\sqrt{1+t^2K^2}$ for an odd reading. This is where simply dropping the second product of (2) would be unsafe.

## 4. From the cuts to a Wilson state

Fix the alphabet and both perturbations as above. Let $\mu$ be any translation-invariant Gibbs state of this approximant. Such states exist by ordinary periodic limits. For the comparison only, take a torus with periods $n(e_p-e_q),n(e_p+e_q)$ and $ne_k$ on the two other axes. Use $2n$ levels, each with $n^3$ vertices. Both reflection seams are pointwise fixed. As the normal pair varies these are different comparison boxes for the **same** $\mu$.

Split each crossing into its two positive square roots. The empty propagation between successive split cuts is a matrix $P$ alternating with $P^*$, so the empty partition function is $\operatorname{Tr}(P P^*)^n\ge\|P\|^{2n}$. Explicitly, a slab propagation consists of the two adjacent half crossings with the slab diagonal and the change of row labels between them. Use origins $k(e_p-e_q)$ on level $2k$ and $k(e_p-e_q)+e_p$ on level $2k+1$. Reflection through any level takes the preceding origin to the following one, interchanges their slabs and fixes the tangential displacement coordinates. It takes the half crossings to the reflected half crossings by uniqueness of the positive square root. Translation by $e_p-e_q$ repeats the chart, including at closure. This proves the adjoint relation without reflecting about a half-integral diagonal plane.

Take $G$ either a real reflected square or a real reflection-odd local function, $|G|\le 1$. Use §3 with total supremum tolerance $0<\zeta\le 1$ and place $M\asymp n^4$ translated copies on a grid with sufficiently large fixed pitch and collars. The pitch may depend on $\zeta,G$ and the parameters. Use the same even normal offsets and a rectangular tangential grid. For the corrected readings $\widetilde G_b$, $0<t\le1/4$ small enough, the torus expectation satisfies
$$
 E_{\rm torus}\prod_b(1-t\widetilde G_b)
       \le \dim(P)\exp(M t^2 K^2/2).
$$
Indeed after (5) insert the full normalized matrices of §3 at the split centers and use the ordinary trace bound by dimension times operator norm. Here $\log\dim(P)=O(n^3)$. The square case even allows zero in place of the quadratic charge. Since $\log(1-u)\ge-u-u^2$ for $|u|\le1/2$, comparison to an exponential of the **original** readings gives
$$
 \log E_\mu \exp(-t\textstyle\sum_b G_b)
       \le O(n^3)+M\{t\zeta+(4+K^2/2)t^2\}.                          \tag{6}
$$
For that comparison take representatives in the parallelepiped of the four periods, omitting boundary tiles. The DLR conditional law and torus law differ there by at most the exponential of twice the oscillation cost of a bounded interaction on the $O(n^3)$ boundary layer. Index links by their starting vertex and use identical product reference weights. This is applied only to a nonnegative function. Jensen, translation invariance, $n\to\infty$, $t\downarrow0$, then $\zeta\downarrow0$ give $\mu G\ge0$. Use both signs on odd readings. Thus each approximant has all six swap symmetries and positivities, including complex squares by the symmetry and real polarization.

At fixed $\beta$ take finite discrete probability measures converging weakly to probability Haar, $\epsilon\downarrow0$ and for each alphabet and $\epsilon$ a $d$ as in §§1–2 tending to zero. Take any local weak accumulation point of the above infinite-volume states on the compact link space. For every fixed finite region the conditional integral of a continuous local function converges uniformly in the exterior variables. Indeed the finite products of reference measures converge weakly, the integrands converge uniformly, the family indexed by exterior data is compact in supremum norm by continuity on a fixed finite compact product, and the denominators are bounded away from zero. Passing the integrated conditional identities gives exactly Wilson DLR. Finite vertex gauge invariance follows by the conditional change of variables with Haar. Translation invariance and all six reflection tests pass on continuous local functions and then by raw norm approximation. Apply [CU52 §§1–3](continuum52.md) now to the Wilson law for the axial statements. By [OB52 §4](oblique52.md) and CU52 one may further select almost any joint translation-ergodic component at this $\beta$, retaining all six tests. No continuity in the coupling, uniqueness of the Gibbs law or uniform inverse as the alphabet grows has been used.

## 5. A common positive-energy sector after refinement

Use these laws at any prescribed $\beta\to\infty$, with spacing tending to zero. Take a joint scaling law of bounded local gauge-invariant readings, closed under products, signed permutations and translations as in MA53 §2. Require translation continuity, matched translated and reflected Grams and strictly buffered future words. This is automatic for the countable smoothed packet system of [CU52 §4](continuum52.md) with dyadic mesh and its indicated geometric copies. All six swaps, their positive halves and the axial statements coexist. By the multiplier argument [MA53 §§1–2](match53.md) for every pair, the componentwise bound in the claim holds on the **whole** time completion. The raw fixed projections are all equal by MA53 (6).

In fact the scalar continuation argument of [MAT50 §§3–6](mat50.md) now applies without that note's finite-side heat assumption. Here are the inputs to the substitution. For a bounded local future word $F$ the raw correlation of its time reflection with a displacement $(t,x)$ of $F$ is the Fourier–Laplace transform of its full positive spectral measure for $t>0$. For a displacement well separated along any signed axis $i$, use that axis as time and shift the two marks into opposite halves. With $D_F$ exceeding the combined support widths and offsets the cross spectral integral is bounded and holomorphic on
$$
          \pm\Re z_i>D_F+\sum_{j\ne i}|\Im z_j|.
$$
The componentwise bound holds with every choice of time. The margin absorbs all tangential exponentials and their derivatives in the interior. On overlaps use real uniqueness since the intersections are convex and contain open real boxes. These are MAT50 (5)–(6) and the bounded local hypotheses used from there onward. Under that contour argument we obtain
$$
 H\ge |P|_2,\qquad
 \inf_{\mathrm{supp}\,\nu_F^+}(E\cosh s+p\cdot e\,\sinh s)=
 \inf_{\mathrm{supp}\,\nu_F^+}E                                     \tag{7}
$$
for unit $e$, real $s$ and nonempty positive-energy restriction $\nu_F^+$, with the **whole** zero-energy projection omitted. By [CC50 §§1–2](cone50.md) on these same domains its spatial marginal is equivalent to Lebesgue measure on $\mathbb R^3$. The density statement for each local word uses analyticity off the origin and connectedness there. For arbitrary vectors the conclusion on the positive part is absolute continuity. These transfers of earlier arguments concern the local law only. No stationary heat conclusion of MAT50 is used or transferred.

For the countably generated continuous system, disintegrate by raw time invariants as in [BA53 §2](bands53.md). Every axis translation preserves the conditional laws since all four fixed projections agree. Every axial reflection acts trivially on invariants, by translating approximants of the odd part into its positive half. Each swap does too by MA53 (6). For each half test multiply by bounded local approximants to an invariant multiplier translated sufficiently far into that half, using one of its normal coordinate directions. Passing in raw norm gives positivity weighted by the squared multiplier. Use countable dyadic operations and a dense algebra, then continuity. Unit-time invariants equal full time invariants by axial positivity and halving as in BA53. Cesàro averaging in raw norm and then in reflected norm gives almost sure simplicity of the time vacuum on the entire buffered completion in each such phase. All axes and (7) remain available there. This does not establish simplicity before conditioning.

For nontriviality use the packet hypotheses and local DLR extension of [MA53 §3](match53.md) and exactly its first dyadic crossing with threshold $0<q<q_*$. The inputs are the common-field limit $q_r\to q_*$ for $r^2\log^2(2r)=o(\sqrt\beta)$ and the local bound $q_r\le C\exp(-c r/(1+\beta))$ at large $r$. These are prior proof inputs. They apply to the resulting Wilson DLR law, never to the approximating alphabets. At the selected inverse spacing $c_q\beta^{1/4}/\log(2+\beta)\le m\le C_q(1+\beta)$, the filtered packet $v_h$ of physical size $u=2^{-h}$ has squared norm at least $q$ for every fixed $h\ge0$ on the common scaling law. With $c=q/2$, a positive-measure set of time phases has squared norm at least $c$ for infinitely many $h$ by the boundedness and limsup argument of BA53. In **each** such success,
$$
 \left\|\mathbf 1_{\{\min_i |P_i|\ge 2(c/2)^{1/4}/u,\
                    |P|_2\le H\le\log(2/c)/(4u)\}}v_h\right\|^2
       \ge c/2 .                                                    \tag{8}
$$
Indeed all three spatial differences are now simultaneous multipliers, with squared product $\prod_i\sin^4(up_i/2)$. The unfiltered reading has norm at most one after moving its initial $2u$ buffer back by $2u-b$ for $b\downarrow0$. Multiply by $e^{-4uE}(1-e^{-uE})^2$ as in BA53. On the **union** of the excluded momentum and energy tails the product is at most $c/2$. Without using MAT50 one may replace $|P|_2$ by $\max_i |P_i|$ here.

For every $\delta>0$ and every wait $w\ge0$, the norm on $|P|_2\ge\delta$ drops by at least the factor expressed by
$$
             \|e^{-(w+\tau)H}v\|\le e^{-\tau\delta}\|e^{-wH}v\|
             \qquad(\tau>0)
$$
for vectors in this sector, by (7). In a simple phase these sectors exhaust the vacuum complement as $\delta\downarrow0$, by absolute continuity. Their constants tend to one. This does not control the slowest surviving signal.

## 6. Controls and open obligations

* A real massless or massive Euclidean free scalar in four dimensions, smeared on bounded sets, admits all the planes. Indeed integrating the normal frequency in the covariance $(|k|^2+M^2)^{-1}$ gives the positive kernel $e^{-|t|\omega(p)}/(2\omega(p))$, $\omega(p)=\sqrt{|p|^2+M^2}$, and expanding Gaussian exponentials preserves the cross Gram. In the one-particle test of a smooth real compactly supported future smearing with nonzero integral, the massless squared norm after wait $w$ is asymptotic to a positive constant times $w^{-2}$. Use its squared Fourier–Laplace transform against $e^{-2w|p|}d^3p/(2|p|)$ and rescale $p$ by $1/w$. The fixed-increment ratio tends to one. Smearings are raw norm limits of bounded truncations. At $M>0$ the same test has ratio at most $e^{-2M\tau}$ in squared norm. Even an arbitrarily small fixed massless admixture in a direct sum beats any massive rate after sufficiently long waits. A shared independent static sign survives all reflection tests as a second invariant in the unconditioned law. These are controls outside Wilson theory.
* The strict condition $2d<\epsilon$ in §1 has a sharp obstruction (matchcrit54). On an even tangential torus with $V$ sites and alphabet $\{\pm I\}$, put $s_x=(-1)^{x_k+x_l}$ on the two transverse coordinates. The configurations $a_x=b_x=s_x I$ and their simultaneous negatives have identical Wilson path products. The principal two by two matrix of $L$ has diagonal $\exp[V(\beta+2\epsilon-4d)]$ and off-diagonal $\exp[V(\beta-2\epsilon+4d)]$. It loses positivity for $2d>\epsilon$ and strictness at equality. This does not give the smaller convergence radius required in §2.
* The $d$ couplings give invertibility across a shared plane and also create the neighboring terms of (2). If $d=0$ the transverse crossing is rank one for an alphabet with at least two points. At $\epsilon=0$ the bridge site kernel can identify distinct pairs with equal product. No conclusion follows by setting either parameter to zero inside the inverse. The required order is the thermodynamic argument at fixed perturbations, removal at fixed $\beta$, then refinement. The heat estimates on stationary cubes would require a separate comparison. If the bare coupling grows logarithmically in a prescribed inverse spacing $M$, the selected $m/M\to0$. There is no nontriviality result here at that $M$, no identification with a continuously rotation-invariant Yang–Mills field and no positive edge at small momentum.
* Searches of main for “diagonal reflection positivity”, “Wilson free boundary” and “oblique transfer” returned no files. Open PR results included the existing YM4D work and unrelated consolidation. The literature screen included diagonal reflections in Marek Biskup and Roman Kotecký, [Phase coexistence of gradient Gibbs states](https://math.ucla.edu/~biskup/PDFs/private/2006-2007/Biskup-Kotecky-PTRF07.pdf#page=23), (4.7) and Proposition 4.5. Their gradient interaction and torus decomposition are not inputs here. For the deletion step compare Paula Mendes Soares Fialho, [Abstract polymer gas](https://arxiv.org/pdf/2001.00652#page=5), (1.3), (2.16) and Proposition 2.1. The scalar hard-core identity partitions compatible sets by one polymer. Section 2 partitions by one occupied vertex and proves its own ordered matrix estimate. No external positivity or convergence theorem is assumed.

Run [the finite diagnostic](match54.py) with `python3 -B match54.py`. It enumerates the terms crossing one local height in all six orientations, using period five for indexing only. Omitting the bridge neighbors loses 500 of 1125 terms per plane. On a two-site sign alphabet, direct inversion tests a local conjugation series through order three, using a linear interpolation of the entire edge factor for exact rational arithmetic. A joint repair of two shared mismatches gives the raw sum $-10$, while omitting the change of the central weight gives $-35$. The final comparison uses the normalized continuous radial density $E e^{-E}$, whose squared return is $(1+2w)^{-2}$, against a single gapped atom. These are self-tests of the algebra. Same-family scrutiny by matchcrit54 of §§1–4, including the simultaneous corrections in §3. Independent proof review remains open.
