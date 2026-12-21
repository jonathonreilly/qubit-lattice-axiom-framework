# TR121. Random rotations erase the ungated dyadic Wilson packet at logarithmic coupling

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match121, input f3bfa84d72fc304399353dce7b40dd02b8425221. Same-lineage working argument. Independent verification open. No running, empirical value or framework premise.

## 1. Which crossing this tests

Take the ordinary four-dimensional isotropic SU(2) Wilson law with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ per plaquette. At each $\beta>0$ use a stationary jointly translation-ergodic volume-first Gibbs law $\mu$ with [MA63 (1)–(2)](match63.md), including its [MA54](match54.md) reflection inputs. These are hypotheses. The estimates must be uniform as specified there. Put
$$
 R=1+\beta,\qquad
 M=\max(1,\sup_p\|\sqrt\beta\,\operatorname{Im}U_p\|_{L^4(\mu)}),
$$
using quaternion coordinates. Here $R$ denotes a number, not the transfer. Always $M\le\sqrt R$. With [LR114i (2)](likelihood114i.md) on the chosen laws, $M=O(1)$ since $|\operatorname{Im}g|^2\le 2(1-\operatorname{Re}g)$.

Take the fixed sinc of [RL111 §2](refine111.md) with the increasing-axis recursive lower-corner paths of [LC66](local66.md). **Omit the plaquette gate.** Allow the separated spatial rectangle of [GM119 §2](matching119.md), or no rectangle. Keep the smoothing and delays exactly as in [CQ111 (1)](calibrate111.md). For dyadic $m\to\infty$ the result is
$$
 M^{5/2}R^6\log(2m)=o(m)
 \quad\Longrightarrow\quad
 E_\mu D_m=o(1),\qquad
 D_m=(\theta F_m)(\tau_{4m}F_m-\tau_{8m}F_m).                    \tag{1}
$$
In fact the whole centered buffered mark goes to zero in reflected norm. Thus on the inputs above, the moving lower [GM119 (5)](matching119.md) forces
$$
 1+\beta_m\gtrsim (m/\log(2m))^{4/29},
 \quad\text{or}\quad
 1+\beta_m\gtrsim (m/\log(2m))^{1/6}
 \quad\text{with LR114i (2)}.                                     \tag{2}
$$
Otherwise pass to a subsequence violating the corresponding lower by a factor tending to zero. Both bounds exclude every logarithmic trajectory for that calibration. This conclusion uses the volume-first lower for one eligible phase at each coupling. The proof never differentiates the soft minimum.

The same obstruction applies to a **prescribed** finite ungated packet with a positive lower on the ordinary four-cube **if** its bounded local expectations match these phases, for example given [NZ119 (1), §3](neutral119.md) with its inputs at $s=m^{12}$. Equation (1) alone does not assert this finite matching. Neither the supremum over readings in CQ111, nor arbitrary paths, nor an interacting scale in general are covered.

**Sharper range.** Section 6 replaces the power condition in (1) by $M^2R^5=o(m)$. The resulting necessary lower powers in (2) are $m^{1/6}$ and $m^{1/5}$ respectively.

## 2. Moment estimates on the actual tree

Write $G_x$ for the path from the lower corner to $x$ and
$$
 V_x=\operatorname{Ad}(G_x)\sqrt\beta\,\operatorname{Im}U_{12}(x).
$$
Here and below a path in a group expression denotes its holonomy. Coordinates are taken relative to the root of the dyadic box. In decreasing order of binary place, for each set bit of the target add its place value in increasing axis order. These paths really form a tree. At an intermediate vertex of a run of length $2^k$ in axis $i$, the displacements already made at that place in earlier axes are exactly the earlier set bits of this vertex. Until the run ends, the unfinished displacement in $i$ uses only smaller places and all other lower bits vanish. Its own algorithm therefore follows precisely the same prefix. At the end the current bit is completed. This proves the prefix assertion at every vertex, including junctions. The paths are monotone, so any pair reduces to the simple tree path. The same facts hold for reflected copies.

**One link.** Given all links but a set with no two in a common plaquette, the selected variables are independent and have translates of central densities proportional to $e^{t\cos\theta}$ on the unit three-sphere, $0\le t\le6\beta$. This follows by multiplying their six incident Wilson factors and dividing by each conditional normalizer. For every nonconstant irreducible representation their Fourier matrices have norm at most $1-c/R$, uniformly in the other links. Indeed the scalar before translation is the average of $\sin(k\theta)/(k\sin\theta)$, $k\ge2$ the representation dimension, by the SU(2) character formula. On $[1/(8\sqrt{1+t}),1/(4\sqrt{1+t})]$ its absolute value is at most $\cos\theta$ when $k\theta\le\pi$ by monotonicity of sinc, and at most $\theta/(\pi\sin\theta)\le1/2$ otherwise. This interval has probability bounded below. The normalizer after removing $e^t$ is comparable with $(1+t)^{-3/2}$ by the $\sin^2\theta$ density and the quadratic bounds on $1-\cos\theta$. Elsewhere use the bound one. Translation and inversion preserve the norm estimate.

A product of $k$ such links with fixed intervening factors is within
$$
 C R^{3/4} e^{-c(k-1)/R}                                           \tag{3}
$$
of Haar in total variation. The first density has second norm at most $C R^{3/4}$ by its supremum bound. On mean-zero functions each further convolution contracts the second norm by the matrix estimate and Peter–Weyl Plancherel. Use Cauchy at the end. Compare [NZ119 §6](neutral119.md) for winding lines.

**Two and four factors.** For any subset of $N$ sites in this tree and real coefficients $|a_x|\le a$,
$$
 E_\mu\Big|\sum_x a_x V_x\Big|^2\le C a^2 M^2 N R^4,
 \qquad
 E_\mu\Big|\sum_x a_x V_x\Big|^4\le C a^4 M^4 N^2 R^8 .            \tag{4}
$$
In $V_x\cdot V_y$ cancel common initial paths and exclude the two face boundaries from the remaining path. Choose greedily at least a fixed fraction of the remaining links with no shared plaquette, since the conflict degree is at most 18. Given the other links, each selected variable occurs just once in an adjoint matrix product. Integrating and using the matrix bound, then Hölder on the endpoint factors, bounds the absolute expectation by $C M^2 e^{-c|x-y|_1/R}$. Summing in four dimensions gives the first estimate.

Expand the fourth power into $(V_1\cdot V_2)(V_3\cdot V_4)$, allowing coincidences of the four labels. Let $d$ be the size of the symmetric difference of the two reduced tree paths. Exclude the four face boundaries, then choose a fixed fraction as above on this difference only. Every selected variable occurs only once in the two products combined. Shared edges stay in the conditioning. The analogous bound is $C M^4e^{-cd/R}$. The symmetric difference has odd vertices exactly at sites of odd endpoint multiplicity. Pair coincident labels first. Pair incident edges at each vertex, leaving one unpaired half-edge at each odd vertex. The resulting trails pair the remaining labels, with total length $d$ since there are no cycles. Consequently the bound is at most
$$
 C M^4 \sum_{(ij)(kl)}
     e^{-c(|x_i-x_j|_1+|x_k-x_l|_1)/R},
$$
summing over the three pairings. Summing the labels proves (4). A bound by the lengths of both original paths would incorrectly charge common edges twice.

## 3. Independent rotations of cells

Use a dyadic packet box of side comparable to $m$, with the support separated from its boundary as in RL111. Write its reading as $f=\operatorname{sinc}(|\sum_x w_x V_x|)$ with value one at zero. Its smooth finite-difference weights satisfy
$$
 |w_x|\le C m^{-2},\qquad |w_{x+e_j}-w_x|\le C m^{-3}
$$
by the iterated fundamental theorem of calculus, also across the edge of the bump. Partition the dyadic box into half-open cells of dyadic side $b$. Let $L$ be the smallest dyadic at least $A R\log(2m)$ with $A$ large absolute, and require $8L\le b=o(m)$. The paths to cell roots are exactly the dyadic tree on the $b$-grid, with each grid edge expanded to a straight run of $b$ links. After the cell root each local path stays inside its own cell.

On each such coarse run, select the links starting at distances $L/2+1,\ldots,L$ from its forward endpoint along the run. These sets have no common plaquettes internally or between runs. Collinear links never share a plaquette, distinct parallel coarse lines are separated by at least $b$, and on perpendicular lines any possible junction is a coarse vertex, far from the selected portions.

Delete sites within sup distance $2L$ of **any** coarse vertex, including boundary corners. This removes at most $C m^4(L/b)^4$ sites. No remaining local path after its cell root can use a selected link. Indeed, in the preceding cell a local path using such a link in direction $i$ has reached residue at least $b-L$ in that coordinate while all other residues are zero. Steps at binary places at least $2L$ end at or before $b-2L$ in this coordinate. All those places have therefore already been processed when the selected link is traversed. Every other final residue is less than $2L$, so the site was deleted. No remaining endpoint plaquette can touch a selected link either, by distance. This last observation also covers faces crossing a cell boundary.

Replace $w_x$ by its value $w_z$ at the root $z$ of its cell on the retained sites. By (4), deletion and this replacement together cost at most
$$
 C M R^2\big[(L/b)^2+b/m\big]                                      \tag{5}
$$
in mean absolute reading error, using the Lipschitz property from the sphere characteristic function. For each cell let $Y_z$ be the **unweighted** retained sum transported just to $z$, and $A_z=w_zY_z$. Condition on all but the selected links. All $A_z$ are then fixed. The products of the coarse runs are independent conditional on this record. By (3) and the product variation inequality they can all be replaced by independent Haar factors at total cost $O(m^{-10})$ since there are $O(m^4)$ runs and $R\le m$ in the range of (1).

With these substitutions, the transports to all nonroot cell vertices of the coarse tree are themselves independent Haar. Visit parents before children. Each new transport is the fixed previous parent transport times a fresh independent Haar, so its conditional law given the past is Haar. The root transport is identity. For each unit color $u$, the characteristic function of the sum tested against $u$ now gives one factor $\operatorname{sinc}(|A_z|)$ per nonroot cell by rotation invariance. Integrating $u$ on the sphere gives the same factor for the root. Therefore for **every** $|H|\le1$ measurable outside the packet box, with incident links of its tested faces included in the box,
$$
 \left|E_\mu(Hf)-E_\mu\left(H\prod_z\operatorname{sinc}(|A_z|)\right)\right|
 \le C M R^2[(L/b)^2+b/m]+O(m^{-10}).                              \tag{6}
$$
The lengths $|A_z|$ have the original joint law. They are generally dependent. In particular replacing all plaquettes by independent variables would change the problem.

## 4. Concentration of the conditional answer

Put $Q=\sum_z |A_z|^2$. Since $|\operatorname{sinc}r-e^{-r^2/6}|\le C r^4$ for all real $r$, telescope the products of bounded factors. By (4) on each cell the mean error in using $e^{-Q/6}$ is at most
$$
 C\sum_z E_\mu |A_z|^4\le C M^4 R^8(b/m)^4 .                       \tag{7}
$$
This uses no deterministic smallness of any individual cell sum.

Each $|Y_z|^2$ is gauge invariant with support of widths at most $b$, since a face based at the last site can end on the upper boundary. It is a translate of one common reading, with root and deletion rule translated too. Its second norm is at most $C M^2 R^4 b^4$ by (4). Apply MA63 (1) to its centered version with stride $b$. Write $P(q)=\sum_z w_z^2 e^{i(z/b)\cdot q}$ in relative coordinates. Then $\|P\|_\infty\le C b^{-4}$ and $\int |P|^2 dq\le C b^{-4}m^{-4}$ by Parseval with probability Haar. For $u=b/m$,
$$
 \begin{aligned}
 \operatorname{Var}_\mu Q
 &\le C M^4 R^8 b^8 \int \frac{|P(q)|^2}{\max_i\sin^2(q_i/2)}\,dq\\
 &\le C M^4 R^8 b^8\left[b^{-8}u^2+b^{-4}m^{-4}u^{-2}\right]
 \le C M^4 R^8 (b/m)^2.                                            \tag{8}
 \end{aligned}
$$
Indeed the weight has integral $O(u^2)$ inside the principal cube of radius $u$, and outside is at most $C/u^2$. This step uses joint ergodicity and the simultaneous reflection tests through MA63. The one-link estimate alone cannot give it.

Choose dyadic $b$ so that
$$
 \sqrt M R^2\log(2m)=o(b),\qquad b=o\big(m/(M^2R^4)\big).
$$
The strict hypothesis of (1) allows this choice, for instance by rounding the geometric mean of the two endpoints. Then (5), (7) and the square root of (8) vanish. Since $x\mapsto e^{-x/6}$ on $x\ge0$ is Lipschitz, (6) proves
$$
 \sup_{|H|\le1}\left|E_\mu(H f)-a_m E_\mu H\right|=o(1),
 \qquad a_m=\exp(-E_\mu Q/6),                                      \tag{9}
$$
where the supremum uses the same exterior as (6). In particular this bounds the first norm of the deviation of the conditional mean. It does not say that the raw variance of $f$ vanishes.

Translate or reflect this calculation with the packet. By the assumed symmetries $a_m$ stays unchanged. For any pair of summands in the smoothed reflected correlation, with either delay or zero delay, apply (9) twice. The other sinc and both disjoint auxiliary rectangles are exterior to the sinc being removed. The result is $a_m^2$ times the rectangle pair expectation up to $o(1)$, uniformly over the placements. With no rectangles use one. Otherwise center each rectangle. Their spatial widths are $O(1+r_m)=o(m)$, and their time separation is at least a fixed positive multiple of $m$ by the buffer. For the centered pair, split this separation into two integer waits at a plane between the rectangles. Cauchy in the reflected space and MA63 (2) bound its absolute expectation by $C((1+r_m)/m)^2$. Spatial shifts are harmless by stationarity. Thus the mean product is the same at all three delays up to $o(1)$, and agrees to $o(1)$ with the product of the single-mark means by (9). Averaging proves both assertions of (1).

## 5. Tests and decision

The obstruction is tied to these unsmeared path holonomies, even when the final mark is averaged over translations. To retain a motion test at logarithmic coupling one would need a different observable, for example one whose transports average alternative paths. The private portions in §3 would then have to be identified again. Reopen the present conclusion if the common phase, the uniform density estimate or the recursive path convention fails. A motion observation with no surviving joint sector, or motion below (2) on a finite torus with no matching estimate, does not test (1).

Two controls separate this statement from a spectral edge.

* For the same packet **outside** this range, the high-coupling calculation [LC66](local66.md) and [RL111 §2](refine111.md) has a positive difference between the two Gaussian limits. The lower in (2) is compatible with that observation. No common comparison transfers their Gaussian laws down to (1).
* For the massless lattice Gaussian free field in four dimensions, the field at a point has raw spectral density proportional to $1/\sum_i\sin^2(q_i/2)$, of precisely the order allowed in (8). Block means have vanishing variance by the same integration. Yet the time transfer energies at nonzero spatial momentum satisfy $\sinh(E(p)/2)=(\sum_i\sin^2(p_i/2))^{1/2}$ by the one-dimensional Fourier inversion of the lattice Green function. They approach zero. The concentration step is therefore consistent with zero edge.

The [finite checks](transport121.py) exercise the prefix and coarse paths, the shared-edge subtraction in (4), the private links and deletion, Haar multiplication on a noncommutative finite group, and the exponent balances. They do not establish the Wilson limit.

**Search and method.** Compared the branch notes above. Repository commit and open PR searches on “dyadic” with “transport” and “Wilson”, and “sinc” with “Wilson”, gave no matching proof. Bence Borda, [Equidistribution of random walks on compact groups, Lemmas 1–2, pp. 15–16](https://arxiv.org/pdf/1906.09432#page=15), couples products over gaps to Haar and uses Haar multiplication to create independent variables. His independent identically distributed walk does not describe the Wilson field. Here the needed independence is conditional, the products have different laws, the gaps form a tree, and the local lengths stay dependent. Sections 2–4 give the replacements directly. The estimate supplies neither heat bound and makes no identification of the interacting continuum.

## 6. Removing the logarithm in the power lower

A further decomposition suggested by critic121 gives (1) whenever
$$
 M^2R^5=o(m).                                                       \tag{10}
$$
Thus GM119 (5) forces $1+\beta_m\gtrsim m^{1/6}$, or $1+\beta_m\gtrsim m^{1/5}$ with LR114i (2), on the same inputs. This argument replaces (8) directly. It uses the logarithmic length in §3 only for the initial independent rotations.

Expand $Q$ into ordered pairs of retained sites $x,y$ in the same $b$-cell, each weighted by $w_z^2$ for that cell. For dyadic $1\le h\le b$ let $u_h(x)$ be the root of the $h$-cell containing $x$, and write $d_T$ for tree distance. Assign the pair to the **least** $h$ with
$$
 d_T(u_h(x),u_h(y))\le9h .
$$
This holds at $h=b$. Once it holds at $h/2$ it holds at $h$, since moving each root to its parent costs at most $2h$ and $9h/2+4h<9h$. If $h>1$, failure at $h/2$ gives $d_T(x,y)>h/2$ by subtracting the two tails, each of length less than $2h$.

At a fixed $h>1$ group the pairs by their two $h$-roots and the two specified child cells of side $h/2$. Membership in this scale is constant over all retained sites in such a child pair. For $h=1$ use the sites themselves. Up to translation there are a bounded number of group types per scale, uniformly in $b,L,h$. The root path has at most nine signed $h$-steps. The child positions fix the child-root paths, and the internal paths use the same rule. The deletion in each coordinate requires distance at most $2L$ from a multiple of $b$. If the child side exceeds $2L$, only a strip at an endpoint can be clipped in that coordinate. Otherwise both strip boundaries align with the child grid, allowing full or empty intervals and a possible single boundary layer from the inclusive endpoint. Intersect the four coordinate tests. These choices specify the deletion pattern, so each type indeed describes translates of one reading. All paths and faces in a group are contained in widths at most $24h$ even after adjoining a layer of incident plaquettes.

Write $T_{xy}=V_x\cdot V_y$. On its reduced path choose the independent set $J_{xy}$ used in (4), avoiding both face boundaries and breaking ties by a translation-covariant coordinate order. Put
$$
 P_{xy}=E_\mu(T_{xy}\mid\text{all links except }J_{xy}),
 \qquad D_{xy}=T_{xy}-P_{xy}.
$$
These choices can differ between pairs. By the conditional Wilson rule $P_{xy}$ is a gauge-invariant local mark, depending only on the original reduced path and faces and the staples of selected links. Gauge invariance follows also by changing integration variables on $J_{xy}$. The conditional matrix bound in §2 gives $\|P_{xy}\|_2\le C M^2e^{-ch/R}$ by Hölder on the two face factors, with an enlarged constant at $h=1$.

For one group the **unweighted** sum of the $P_{xy}$ thus has second norm at most $C M^2 h^8 e^{-ch/R}$. The sum of $T_{xy}$ has second norm at most $C M^2 R^4 h^4$ by (4) and Hölder, since it is the dot product of the two child sums after a rotation. The sum of $D_{xy}$ has this latter bound too, as $h^4e^{-ch/R}\le C R^4$.

Split each type by residues of its first $h$-root modulo $32h$ relative to the packet grid. Within each resulting class there is at most one group per position. The group marks have disjoint enlarged supports. Keep the coefficients $w_z^2\le C m^{-4}$, zero elsewhere.

* For the $P$ groups apply MA63 (1) at stride $32h$ after centering. As in (8), there are at most $C(m/h)^4$ coefficients, with Fourier supremum at most $C h^{-4}$ and squared integral at most $C h^{-4}m^{-4}$. The standard deviation is therefore at most $C h^{-4}(h/m)$ times the unweighted group norm, hence at most $C M^2 h^5 e^{-ch/R}/m$.
* Distinct $D$ groups in this class have zero covariance. For each pair of the first group, the other group is measurable outside its $J_{xy}$, so the conditional mean subtraction annihilates the product expectation. This needs no common conditioning for the different pairs within a group. The weighted sum has second norm at most $C (m/h)^2 m^{-4} M^2R^4 h^4=C M^2 R^4(h/m)^2$.

Sum standard deviations over boundedly many classes per scale, then over dyadic $h$. The two geometric sums use $\sum_h h^5e^{-ch/R}\le C R^5$ and $\sum_{h\le b}h^2\le C b^2$. Consequently
$$
 (\operatorname{Var}_\mu Q)^{1/2}
 \le C M^2 \big[R^5/m+R^4(b/m)^2\big].                              \tag{11}
$$
Take $\sqrt M R^2\log(2m)=o(b)$ and $b=o(m/(M R^2))$, possible since $M^{3/2}R^4\le(M^2R^5)^{4/5}$. By (10), equations (5), (7) and (11) all vanish, proving (9) and the asserted improvement. [Additional finite checks](transport121dyadic.py) test the assignment, the deletion patterns and the two powers.
