# ET323. A Wilson winding beyond the quadratic box scale

2 January 2027 UTC. Working proof by OpenAI Codex. §9 includes the fixed-moment rectangle proof needed here, specialized from [JP176i](paths176i.md) and [PR176i](perimeter176i.md). Independent verification remains open. This is an upper bound on an energy. It restricts the range of a proposed sufficient test for a gap.

## 1. The range and the two tests

Use the ordinary periodic four-dimensional pure SU(2) Wilson law, quaternion norm, probability Haar, $\beta(1-\operatorname{Re}U_p)$ once per geometric square, $\operatorname{Re}$ equal to half trace. Use even spatial side $s$, both spatial half actions, all temporal links integrated and transfer $R$ divided by its own Perron eigenvalue. In every nontrivial spatial electric character $\chi$ of the three commuting center flips, I get
$$
 \beta^{1.99}\le s\le\beta^{2.001}
 \quad\Longrightarrow\quad
 0<sE_\chi\le\beta^{-.003+o(1)} \qquad(\beta\to\infty).             \tag{1}
$$
Here $E_\chi$ is the bottom in lattice units. Axis permutations give three trials, reflected products give the remaining four. The choices of powers below leave slack. The earlier [EW179i](electric179i.md) reaches all seven charges through $c\beta^2/\log^3(2\beta)$. Its final two-direction argument will also be used here. No tightness of the heat or renormalization estimate is needed for (1).

At $t=s/2$ the true ordinary heat is therefore at least $8-o(1)$ and the purity at most $1/8+o(1)$, since $\sum p_i^2\le\max p_i=1/Z_t$. This defeats the upper required in [PB322 (1)](physical322.md) for every listed normalization and admissible lag in this range. Even one such charge suffices. In fact for all three pins there, for $4\mid t$, $1\le l\le t/4$, for all sufficiently large $\beta$,
$$
                      E_\mu\min(\log D_f,4)\ge 2.                    \tag{1a}
$$
To see this, take the notation of [PB322 §2](physical322.md). Write $u(x)$ for the vector with components $p_i^{1/4}\psi_i(x)$, so $W(x,y)=u(x)\cdot u(y)$. The Hilbert-Schmidt norm of $\int k_h(x)u(x)u(x)^*dx$ equals $\sqrt{D_f(h)} A(h)$ where $A=R^l(g^2/f)$. Its operator norm is at least $\|R^lu(h)\|^2/B(h)$ by Cauchy with weight $R^l(h,x)f(x)$, $B=R^lf$. Since $W$ is a Gram kernel and $R^l W R^l$ has coefficients $r_i^{t/2+2l}/\sqrt{Z_t}\ge r_i^t/\sqrt{Z_t}$, this numerator is at least $\sqrt{Z_t}\mu(h)$. Thus $\log D_f\ge\log Z_t-2\log b$, $b=AB/\mu$. The mean of $b$ under $\mu$ is at most one. It is $\|R^lg\|^2$ for $f=g$, one for the Perron function, and $\langle v,R^{3l}v\rangle\le\langle v,R^lv\rangle=1$ for $f=R^lv$ with $vf=\mu$. For any constant cap $C$ we therefore have
$$
 E_\mu\min(\log D_f,C)\ge\min(\log Z_t,C-2).
$$
Indeed the capped variable dominates that minimum plus $2(1-b)$ pointwise. This proves (1a) since $\log8>2$.

At the ordinary first crossings of [frontier142 §1](frontier142.md), taking $\beta=(2j)^{1/2.001}$, continuity and $U_j(0)=0$ give $b_j\le(2j)^{1/2.001}$ eventually.

**A separate test at logarithmic running.** Take as an explicit, unverified input the *upper* half of Yan Ru Pei's [Theorem 1.1, (1.1)–(1.3)](https://hexagonmath.org/pdf/2701.01119v1#page=2), including Hypothesis 2.2. The integral kernel in §2.1 agrees exactly with this transfer before division. Take large fixed $b$, fixed $n$ divisible by 48 in that window, $m=D_N$, $s=nm$, $t=s/2$. The input gives $\beta_N\asymp\log m$ (one can extract a convergent positive log slope) and
$$
 r_1^t=\exp[-(n/2)(E_1-E_0)]\ge\exp[-M/(10\sqrt b)],\quad
 P\le(1+\exp[-M/(10\sqrt b)])^{-1}<.79 .
$$
Here the $E_i$ are Pei's energies per $D_N$ steps and $M=\exp((\log\log b)^2)$. The inequality holds for all sufficiently large $b$. This uses the full cutoff spectrum, not an identification of the blocked Hilbert space. Even at $l=t/24$ the proposed strict pin upper fails on these inputs. The claim concerns those boxes and couplings alone. Neither (1) nor this conditional calculation excludes the test at a larger physical side on an interacting trajectory.

## 2. Two estimates on the actual circle

Work first with fourth period $v\ge s$. In any axis make the crossing links identity on the comparison arc by changing variables, leaving the gauge projection on the complementary arc. All estimates below are uniform in $v$. A price $\lesssim_* x$ means $O_\epsilon(\beta^\epsilon x)$ for every $\epsilon>0$, with choices of auxiliary good sets made for that accuracy. Write
$$
 \delta_L=\sqrt{L/\beta}.
$$
On polynomially many prescribed boxes of polynomial total size, call the fields regular when every coordinate rectangle used below of longest side $L\le C\beta^{.996}$ has chord at most $\delta_L\beta^\eta$ for fixed arbitrarily small $\eta>0$. For any requested accuracy in $\lesssim_*$ take $\eta$ sufficiently small, always less than $10^{-5}$. The complement costs $O_A(\beta^{-A})$ for every fixed $A$ by §9 and the union bound. Alternatively [GT176i (1)](gauss176i.md) would allow $\log^2\beta$ in place of $\beta^\eta$. All extents are below half the periods and the required thickenings fit. This includes crossings over one step and all subrectangles. One only needs local boxes about the marks, even as $v\to\infty$. On a box of side $CL$, any two transports with the same endpoints and at most a fixed power of $\log\beta$ axis runs are within $\lesssim_*\delta_L$, by sorting the runs with rectangle interchanges. In particular they agree to that accuracy in coordinate tree frames. All assertions involving open paths compare them in the stated frames. No gauge fixing on the whole torus is inferred.

**Orthogonal transport.** Let a slab of $a$ consecutive steps carry a measurable real orthogonal matrix $Q$ of fixed dimension on the paths, reversed to its transpose by time reflection interchanging the ends. Use the same translated rule at each step of length $a$. For a real bounded vector $F$ of one row, $l$ even with $la$ strictly below the period,
$$
 E|F_0-Q_1\cdots Q_l F_{la}|^2
       \le l\,E|F_0-Q_1F_a|^2 .                                    \tag{2}
$$
Here $Q$ is evaluated in temporal gauge with all links of the comparison slabs in that direction set to one. One can equivalently keep the temporal links in covariant formulas. There is no positivity assumption on the twisted kernel. Indeed let $T$ be the unnormalized projected transfer and $H$ its unprojected version. They commute, $T=PH$ for vertex averaging $P$, and $H\ge0$ by the exponential feature below. The slab integral $J$ of $Q$ with the unprojected weights has real symmetric bounded kernel, hence is compact self-adjoint. With $n$ the full period the cross term times the partition is
$\operatorname{Tr}(T^{n-la}F^*J^l F)$, viewing $F$ as a multiplication column. Insert eigenbases of $T,J$ including the null space of $J$. Each pair with eigenvalues $\lambda>0,\nu$ contributes weight $\lambda^n|\langle j,F i\rangle|^2$ times $(\nu/\lambda^a)^l$. For the one-slab cross term the same weight multiplies $\nu/\lambda^a$. At zero lag the weights sum to the unnormalized squared norm, and both ends have the ordinary marginal in temporal gauge for gauge-invariant squared norms, as used here. Equivalently the unprojected complementary calculation uses $H^{la}T^{n-la}=T^n$. Apply $1-x^l\le l(1-x)$ on the entire real line for even $l$. This proves (2). Odd counts can use the preceding even count and one last slab by triangle. Independent left multiplication and right inverse multiplication by unit quaternions act together as one orthogonal matrix.

**Weighted increments.** In one step write $X,Y$ for the two rows in temporal gauge. For a real polynomial $f$ extended to ambient link coordinates, put
$$
 S_\tau(f;x)=\sum_{j\ge1}\tau^j\|\partial^j f(x)\|_{\rm HS}^2/j!,
 \qquad \tau=1/\beta .
$$
Use ordered real derivatives, summing over real output coordinates too. If $q_x(z)$ is a vector of polynomials in $z$ with bounded measurable coefficients in $x$ at fixed cutoff, then
$$
 -E\langle q_X(Y),q_Y(X)\rangle\le E S_\tau(q_X;Y).                    \tag{3}
$$
Indeed apply $q_x(\partial_x/\beta)$ to the exponential feature with entries
$e^{-\beta N/2}\sqrt{\beta^k/k!}\,x^{\otimes k}$, where $N$ counts row links, keeping coefficients fixed. Its Gram kernel divided by $e^{\beta(x\cdot y-N)}$ is the displayed cross pairing plus all paired derivative terms at $y,x$ by Leibniz. Integrate against the two half weights and the positive complementary kernel $T^{n-1}$, and bound each positive-order term by the two squared norms. This is the calculation of [LM152i (3)](motion152i.md) with row-dependent coefficients. Importantly the evaluation is at the **opposite** row. We may set $q_x=0$ off any good row set and insert the same two row indicators on the right of (3), since the entire differentiated pairing vanishes if either coefficient list is zero.

For $q_x(z)=f(z)-f(x)$ this costs $ES_\tau(f;Y)$. We also use the following form. Let $F=\operatorname{avg}_{ij} C_i f_{ij} D_j^*$ with $C_i,D_j$ unit short rails from two basepoints, $f_{ij}$ polynomial transports between their ends of norm at most one. At a step take
$Q_C=\operatorname{unit}\operatorname{avg}_i C_i(X) C_i(Y)^*$ and similarly $Q_D$, where $\operatorname{unit} u=u/|u|$. At zero use the unsmeared crossing. The operations reverse correctly. Assume the differentiated cost on the right below is at most a fixed power of $\beta$ even on irregular pairs, or insert row cutoffs as specified below. Suppose in regular configurations that rail changes are at most $e$, and at each row $C_i f_{ij} D_j^*$ differ from one another by at most $u$. Then
$$
 \begin{split}
 E|F(X)-Q_C F(Y) Q_D^*|^2
 \lesssim\ & E_{\rm reg} S_\tau(\operatorname{avg}_{ij}
            C_i(X) f_{ij}(\cdot) D_j(X)^*;Y)\\
 &+e^2\big(u^2+e^2+\max_{ij} E|f_{ij}(Y)-f_{ij}(X)|^2\big)
   +O_A(\beta^{-A}).                                                 \tag{4}
 \end{split}
$$
For the first term take a uniform regular bound below. More precisely (3) can use separate row cutoffs, so for a joint irregularity one must bound its derivative contribution too. For the uses below we specify bounds without regularity on the step between two regular rows.

To see (4), use $q_X(Y)=\operatorname{avg} C_i(X)(f_{ij}(Y)-f_{ij}(X))D_j(X)^*$. Its sum with $q_Y(X)$ has squared norm at most $C e^2$ times the average squared change of the middle words on regular pairs. Use $2\langle r,s\rangle=|r+s|^2-|r|^2-|s|^2$ in (3). In restoring the two rotations, write $C_i(X)C_i(Y)^*=Q_C+O(e)$ with mean error $O(e^2)$ by the unit norm identity. Similarly on the right. The constant part of the aligned words therefore costs $O(e^2)$ and their variation costs $O(eu)$. All undifferentiated quantities are bounded on exceptional pairs.

## 3. Short transverse paths and polynomial estimates

Here are the estimates needed to use (3)–(4) on a long product.

* For two independent random paths from a specified recipe, let $p_e$ count expected traversals of the unoriented link $e$. Put $S=\sum p_e^2$. In an average of words of length $O(b\log^C\beta)$ and bounded or polylogarithmic multiplicity per link, with bounded total absolute weight, the squared norm of the ordered $j$th derivative is at most $S(C\log^C\beta)^j b^{j-1}$, with loads counted with absolute weights. Indeed the first paired hit costs $4S$ and each further hit at fixed words has at most $Cb\log^C\beta$ choices. Reversal is linear conjugation. In fixed-degree real products the same argument applies to the concatenated lists, including scalar parts. Thus $S_\tau\lesssim_* S/\beta$ for $b\le C\beta^{.996}$ and the part of order at least two costs $\lesssim_* S b/\beta^2$. If the words are split into a bounded number of pieces with different lengths, a hit on a specified piece on **both** sides uses that piece's loads. For mixed assignments use triangle on derivative tensors before squaring. In particular for the order at least two, lists touching a long piece of length $b$ cost $\lesssim_* S_{\rm long} b/\beta^2$ and lists touching only shorter pieces of length $d$ cost $\lesssim_* S_{\rm short} d/\beta^2$.
* We use diffuse connectors between point distributions in dimension $D=2,3$. For clarity here is a construction in a cube of side comparable to $d$. From a point move out through dyadic scales $l=1,2,\ldots,d$ (doubling), drawing independent uniform lattice points within a coordinate cube of side $l$ about the start, clipped to the box. Join successive points by coordinate runs. At the last scale use a uniform point in the whole box. Join the two ends to the same such point. Conditional on the start, each run at scale $l$ has load at most $C/l^{D-1}$ on any edge by independence of the transverse coordinates. It stays within $Cl$ of the start. With a start uniform on a $k$-dimensional coordinate patch of side $H\le d$, there is the further factor $\min(1,C(l/H)^k)$, also for boxes clipped at faces. The total load at that scale is $O(l)$. Triangle in the edge second norm gives $S\lesssim_*1$ for a point in two dimensions, $S\lesssim_*1/H$ for a line in three dimensions, and $S\lesssim_*1/d$ for a two-dimensional face of side $d$ in three dimensions. The two ends contribute additively up to a factor two. There are $O(\log\beta)$ runs. Reversed paths use the reversed average.
* To use unit factors as polynomials write
$$
 N_p(u)=u\sum_{j=0}^{p-1}4^{-j}{2j\choose j}(1-|u|^2)^j .
$$
On the unit ball it has norm at most one and differs from the polar unit by at most $(1-|u|^2)^p$ away from zero. On regular short boxes each use will be on a mean of transports within $\lesssim_*\delta_b$ of a common unit, or on fixed products of such factors. The radial defect is $\lesssim_* b/\beta$ by the variance identity, including the previous radial errors. Use $p=10000$ fixed, making the error $O(\beta^{-30})$ even at the largest short scale. The first derivative near the unit sphere is bounded, and at the sphere it projects onto the tangent plane. All constants may depend on $p$.

We record the product bookkeeping. For a product of local polynomial factors of norm at most one at unit inputs, suppose each ambient variable belongs to at most $m$ factors. Then
$$
 1+S_\tau(\text{product})\le\prod_i(1+S_{m\tau}(f_i)).                \tag{5}
$$
For each coordinate list use Cauchy on at most $m^j$ assignments and cancel the multinomial against $j!$. Real quaternion multiplication preserves products of norms. A useful refinement is to retain the true first derivative. The cost of orders at least two is bounded by
$\sum_i S^{\ge2}_{m\tau}(f_i)+A^2 e^A$ with $A=\sum_i S_{m\tau}(f_i)$, by the same proof. These statements hold at each point. When taking an average of products, if each paired derivative list must start on a common edge of the two supports, one can use the following more precise bound. Suppose each factor lives within bounded grid distance of its edge, each grid path has bounded multiplicity there, and each factor costs at most $D$ at $m\tau$. For two paths of lengths at most $N$, the absolute sum of nonempty paired terms is at most
$$
 C\, I\,D\,e^{CND},                                                   \tag{6}
$$
where $I$ counts neighboring pairs of grid edges. Indeed for a nonzero pairing at least one hit on each side lies in the union of the common variable supports. On either side retain assignments touching a factor there, at most $C I$ choices of that factor, and use (5) with its nonempty cost. Apply Cauchy between the resulting restricted derivative lists. The same bound works with powers of $\log\beta$ enlarging $m$ and the constants. No product of probabilities under the Wilson measure is required here.

## 4. Moving between thin and wide families of parallel lines

Use dyadic integer lengths (round down)
$$
 h\sim_2\beta^{.06},\quad r\sim_2\beta^{.44},\quad
 d\sim_2\beta^{.58},\quad B\sim_2\beta^{.82},\qquad W=\beta^{1.004},
$$
where $\sim_2$ permits a factor two. The thin rule $Q_x$ for an $x$ step is the polar mean over $h$ parallel steps, joined to the base ends by straight rails in a chosen other direction. In $x$ temporal gauge it is exactly $Q_C$ of (4). On longer intervals $Q_x$ denotes the product. The transverse direction is fixed along a run.

A wide rule for length $b$ is either

1. $b=r$, uniform positions on a transverse line of $r$ vertices, or
2. $b=B$, uniform positions on a transverse square of $d^2$ vertices.

In either case let $a$ be the linear transverse size, $r$ or $d$. At each end choose the coordinate paths $D_u$ from the base to these positions. With $L_u$ the straight $x$ transport of length $b$, the rule is
$$
 U=\operatorname{unit}\operatorname{avg}_u D_u(0)L_u D_u(b)^* .
$$
Use identical prescriptions at both ends and the straight base run as zero fallback. Products over $k$ successive intervals satisfy
$$
 \|U_1\cdots U_k-Q_x(0,kb)\|_2\lesssim_*\beta^{-.028},
 \qquad kb\le C W .                                                  \tag{7}
$$
The thin and wide offsets need not be in the same direction. This freedom will allow the moving mark to leave the comparison axis completely free.

**Proof.** Partition the wide positions into lines of length $h$ along one transverse axis. For one group use short connectors $D'_j$ from its first point to its $h$ members. Use $C_i$ on the thin side. For each pair take a diffuse transverse connector $H_{ij}$ from thin member $i$ to group member $j$, in three dimensions in a box of side $Ca$, as in §3. Put
$$
 F=\operatorname{avg}_{ij} C_i H_{ij} (D'_j)^* .
$$
The endpoints of $F$ are the two group bases. Apply (4) in the $x$ direction with $e\lesssim_*\delta_h$, $u\lesssim_*\delta_a$. In fact the short rail changes are single rectangles. The weighted derivative term costs $\lesssim_*1/(\beta h)$ by the line loads, uniformly even for **arbitrary** frozen unit rails. A single connector change costs $\lesssim_*a/\beta$ in mean square by (3). Thus
$$
 E|F_0-Q_C F_1 Q_{D'}^*|^2
       \lesssim_* 1/(\beta h)+ha/\beta^2 .
$$
Here and below the subscripts on single-step rotations refer to the local step when they are composed. Apply (2) for $b$ steps with the two moving rotations.

For this group the product of the $b$ short rotations can be replaced in second norm, at cost $\lesssim_* b h/\beta$, by the polar mean of the $h$ length-$b$ transports joined by the short end rails. Indeed on every subinterval of length $l$ the constituent transports differ from the base path by at most $\lesssim_*\sqrt{lh/\beta}$ on the regular set. To see this for all $l$, use the rectangle estimate with longest side at most $lh$. Joining two halves uses the same label on the two pieces before averaging. Replacing this average of products by a product of averages loses at most the product of the two deviations from their means. Polar normalization changes each average by at most the squared deviation. For non-dyadic lengths always split into two integer lengths differing by at most one. Thus each join costs $\lesssim_*lh/\beta$ and the sum has the stated order. The replacement is made only on the wide group side.

Restore the long rails to the group bases. To make the averaging step explicit, let $T_j$ be the coordinate path from the wide base to the group base (constant within the group), with $D_j=T_jD'_j$ by taking the group direction last. Write
$$
 V_{\rm group}=\operatorname{avg}_{ij} C_i H_{ij} D_j^*,\qquad
 U_{\rm group}=\operatorname{unit}\operatorname{avg}_{j\ {\rm in\ group}}
           D_j(0)L_jD_j(b)^* .
$$
Then $Q_x(0,b)V_{\rm group}(b)$ differs from $V_{\rm group}(0)U_{\rm group}$ in second norm by at most
$\lesssim_*\sqrt{b/(\beta h)+bha/\beta^2}+bh/\beta$.
Put $V=\operatorname{unit}\operatorname{avg}_{\rm groups}V_{\rm group}$, using identity at zero. In the regular frames all $V_{\rm group}$ differ from identity by $\lesssim_*\delta_a$ with radial errors $\lesssim_*\delta_a^2$, and the $U_{\rm group}$ differ from the straight transport by $\lesssim_*\delta_b$. Thus replacing the average product by $V(0)U$ costs at most $\lesssim_*\delta_b^2$ by the same covariance and radial estimates. Apply (2) now to $V$ and the two length-$b$ rotations $Q_x,U$. Both rules reverse to their inverses, including at zero. At the ends $V$ costs $\lesssim_*\delta_a$. The squared bound is
$$
 \lesssim_*\ a/\beta + W/(\beta h)+Wha/\beta^2+Wbh^2/\beta^2
             \lesssim_* \beta^{-.056}.
$$
This proves (7). All group averages above are deterministic averages of functions on one field. In particular the argument does not add the norm errors of all $k$ blocks.

## 5. Moving a long horizontal transport vertically

We prove for the planar thin rules $Q_x$ with offsets in $y$, $Q_y$ with offsets in $x$, on rectangles of sides divisible by $r$ and at most $CW$,
$$
 \left\|1-Q_x(\mathrm{bottom}) Q_y(\mathrm{right})
                 Q_x(\mathrm{top})^* Q_y(\mathrm{left})^*\right\|_2
       \lesssim_* \beta^{-.028}.                                    \tag{8}
$$
The horizontal length is first $kB$. To move it in $y$, a mark that uses no $y$ links is required. Write $z,t$ for the remaining axes. The following construction runs on the three-dimensional $x,z,t$ row.

**Internal joints.** Use the second rule of §4 with square offsets in $z,t$. At each joint let $A_v$ be a fan from the base to square member $v$ in that plane, using the two-dimensional prescription of §3, averaged over its choices. Let $B_{vu}$ be a diffuse connector from $v$ to square member $u$ using all three row coordinates in a cube of side $Cd$ about the joint. Set
$$
 C_u=\operatorname{avg}_v A_v B_{vu}.
$$
These are contractions. A block with two internal ends carries
$$
 T_j=N_p\left(\operatorname{avg}_u C_{j,u} L_{j,u} C_{j+1,u}^*\right).    \tag{9}
$$
Use identical $C$ at a shared end. At the extreme left replace the starting $C_u$ by a diffuse path average from member $i$ of the $h$-point $x$ line at the base to $u$. Similarly at the right from line member $j$ to its face, taking the adjoint there. At these outer blocks **omit** $N_p$, taking the linear average. Use both replacements for a single block. Write $f_{ij}$ for this product. Close it with the two straight short $x$ rails as in (4), giving $F$.

On the regular set $F$ differs from the product of the original wide rules by
$$
 \lesssim_* \delta_B+k(\delta_d\delta_B+\beta^{-30}).                \tag{10}
$$
Indeed write $C_u=M_uD_u$, with $D_u$ the original coordinate path. Then $M_u$ is within $\lesssim_*\delta_d$ of identity with radial loss $\lesssim_*\delta_d^2$. Subtract the mean over $u$ at each end of a block. The linear terms against a common straight transport cancel, the variation costs $\lesssim_*\delta_d\delta_B$ and the quadratic terms $\lesssim_*\delta_d^2$. The two mean rotations after taking polar units cancel exactly at each shared joint. The radial map is equivariant for left and right unit factors. At the two extreme positions all choices after closing differ by $\lesssim_*\delta_B$ from using the corresponding ordinary blocks, uniformly in $i,j$. The same endpoint argument without summing internal errors shows variation $\lesssim_*\delta_B$ among the closed $f_{ij}$. This comparison uses three-dimensional detours **only in the observable**. The comparison (7) applies before those detours are introduced.

**Derivative cost.** For the frozen-rail combination $G=\operatorname{avg}_{ij} c_i f_{ij} e_j^*$ at a regular row, for arbitrary unit coefficients, the bound is
$$
 S_\tau(G)\lesssim_*
 \frac{h^{-1}+k(B/d^2+1/d+d/\beta)}{\beta}
 +\frac{k(d+B^2/d^2)+k^2}{\beta^2}.                                \tag{11}
$$
The following details are important since differentiating a separate frame at every joint without cancellation loses this estimate.

The two outer averages factor, one at each end, or use the joint average if $k=1$. Thus the exterior connectors have squared load $\lesssim_*1/h$ by §3, also with the frozen unit coefficients in the words. In every block the long straight lines have squared loads $B/d^2$, the internal $B_{vu}$ cost $\lesssim_*1/d$, and the anchored $A_v$ cost $\lesssim_*1$. All polynomial degrees in the number of path factors are fixed. Without cancellation the single-block cost is therefore $\lesssim_*1/\beta$. The order at least two in one block costs $\lesssim_*(d+B^2/d^2)/\beta^2$ by §3. Each variable belongs to a bounded number of blocks since $d=o(B)$. The refinement of (5) now pays the second fraction of (11).

For the first derivative isolate the $A_v$ occurrences at one internal joint. For one differentiated coordinate use
$$
 \xi=\operatorname{Im}\operatorname{avg}_v (\partial A_v) A_v^*.
$$
With ambient differentiation the real part need not be small. More precisely, for a unit link $g$ and coordinate increment $\dot g$ the radial component of $\dot g\,g^*$ is $\operatorname{Re}(\dot g\,g^*)$. One must either remove this component in the ambient extension or account for the scalar it produces. We use the following extension throughout (9), **including the outer blocks**. Replace each ambient quaternion $g$ by $g(3-|g|^2)/2$ before multiplication or conjugation. Its derivative at a unit link is the tangent projection. The estimates of §3 still hold, as each occurrence now has bounded degree three and is unchanged at unit input. For higher derivatives one can count a differentiated occurrence up to three times, with an absolute constant per derivative. This extension avoids a scalar term at an unnormalized end.

For each individual fan path $A$, $(\partial A) A^*$ is then imaginary. All such paths ending at $v$ agree to $\lesssim_*\delta_d$. For the part from the fan derivatives,
$$
 \partial C_u=\xi C_u+O_*(\delta_d\,p_e)
$$
uniformly in $u$, where $p_e$ is the fan load averaged over $v$. Indeed insert $A^* A$ using each individual unit path and replace $A B_{vu}$ by $C_u$, possible to that accuracy for all choices. Replacing the mean of the individual logarithmic derivatives by $\xi$ costs the same error. The common imaginary rotation cancels by the product rule, since the left block transforms on the right by its inverse and the right block on the left by the rotation. All maps in (9) commute with these rotations. The remaining squared cost at this joint before division by $\beta$ is $\lesssim_*\delta_d^2$. Summing squares uses bounded spatial overlap. This proves (11), for coefficients frozen at any row, with no regularity assumption on that row. For one unaveraged $f_{ij}$, replacing the endpoint $1/h$ by $O_*(d)$ suffices. In these bounds an arbitrary irregular evaluation row also admits the crude product estimate using loads $O_*(d)$ per block, hence a polynomial bound since $kd/\beta=o(1)$.

**Closing the rectangle.** Apply (4) with $e\lesssim_*\delta_h$, $u\lesssim_*\delta_B$ and the individual unweighted change bound $\lesssim_*(d+k)/\beta$ from (3), (11). Propagate by (2) along $y$, with the two $Q_y$ rotations from the short rails. The mean-square cost through $CW$ is bounded by $C W$ times (11) plus
$$
 \lesssim_* W (h/\beta)(B+h+d+k)/\beta.
$$
For $k\le CW/B$, the largest exponent from (11) after multiplication by $W$ is $-.056$ from the endpoint. The bulk long-line exponent is $2(1.004)-1-2(.58)=-.152$. The joint term $W k d/\beta^2$ has exponent $-.232$. The last displayed bound has exponent at most $-.116$. Combining (10) and (7) proves (8) at horizontal lengths divisible by $B$.

For completeness the remainder of length a multiple of $r$ below $B$ can be handled by a single wide block of its own length if its length is at least $d$. Use the same $d$ square and the one-block estimates, with that length instead of $B$ in the construction and using $B$ as an upper bound in the costs. The proof of (7) with $k=1$ applies unchanged. Below $d$ use a single block with square side equal to its length $b\ge r$. Then $B/d^2$ in the load calculation becomes $1/b$, $d$ in the short costs may be bounded by the old $d$, and no internal joint is present. The term $W/(\beta b)$ is smaller than $W/(\beta h)$. Join the two rectangles with the identical thin vertical transport along their common side, which cancels. This proves (8).

## 6. A plane with inexpensive coarse edges

We now need a planar polynomial with the long displacement property (8) **and** small derivatives across either of its two unused axes. Using the thin step product itself for differentiation would be expensive.

On the planar grid of mesh $r$, start with the first wide rule of §4, with positive transverse offsets. At a coarse vertex take the straight connectors $D_u$ and a two-dimensional diffuse path average $J_u$ to the same endpoints, from §3. Put
$$
 g=N_p(\operatorname{avg}_u J_u D_u^*),\qquad
 P_e=g_{\rm start}\,N_p(\operatorname{avg}_u D_u(0)L_u D_u(r)^*)\,
                 g_{\rm end}^*.                                     \tag{12}
$$
The fans of the same orientation at a shared vertex are identical. Take adjoints on reversal. Use fans on the inward side if a vertex lies on the vertical boundary of a working strip. The entire prescription fits within bounded grid distance. Factors have norm at most one. On regular configurations $g$ differs from identity by $\lesssim_*\delta_r$ with radial error $O(\beta^{-30})$. Thus along any straight run of length at most $CW$ the interior $g$ factors cancel up to negligible radial error, and (7) compares the result to the thin product in second norm within $\lesssim_*\beta^{-.028}$. On any one axis rectangle in this grid of longest side at most $CW$, (8) therefore holds for $P$, by telescoping. Unit versions of all the factors are equivalent up to negligible errors.

For $\tau'=\beta^{-1}\log^C\beta$ with any fixed $C$, uniformly at regular inputs,
$$
                         S_{\tau'}(P_e)\lesssim_*\beta^{-1}.          \tag{13}
$$
Indeed the second and higher orders cost $\lesssim_*r^2/\beta^2$ by the crude length price. For the first derivative work in tree frames of the local regular box, using the tangent extension of §5. Terms on $J$ and the straight long runs have squared loads $\lesssim_*1$ by §3 and $r/r=1$. On the straight connectors $D_u$ the leading terms cancel. Explicitly at the starting vertex put $\xi=\operatorname{avg}_u (\partial D_u)D_u^*$ for the part being differentiated. It is imaginary. In the inner mean the derivative is $\xi$ times the mean up to $\lesssim_*\delta_r p_e'$ with $p_e'$ the average connector load on the link being hit. The derivative in the mean defining $g$ is minus that mean times $\xi$ up to the same error. This uses only the $\lesssim_*\delta_r$ variation among the undifferentiated transports with the same endpoints. Equivariance and the bounded first derivative of $N_p$ give cancellation in (12). At the other end take adjoints. The errors cost $\lesssim_* r^2/\beta$ before multiplication by $\tau'$, proving (13).

**Shorter runs without a probability loss.** For any straight run of length $l$ in this grid, $r\le l\le C\beta^{.996}$, its transport differs on the regular set from the microscopic straight one by
$$
                     \lesssim_* \delta_l+l/\beta.                    \tag{14}
$$
Indeed use the original $r$-line means. Concatenating a fixed offset along the whole run gives exactly the corresponding length-$l$ transport with its two end connectors by retracing. Merge adjacent intervals in a balanced binary tree. At scale $j$ (length in microscopic steps) the original offset transports differ by $\lesssim_*\delta_j$ by the raw rectangle estimate since $j\ge r$. As in §4 this costs $\lesssim_* j/\beta$ per merge and $\lesssim_*l/\beta$ in all, including rounding by one block. The final mean differs by $\lesssim_*\delta_l$ from the straight line, and the two end $g$ factors and radial errors are covered. This estimate uses the same offsets at the two ends and does not add $l/r$ separate errors of size $\delta_r$.

## 7. Two lengths of path averaging

In a strip of $N$ grid steps in $x$ use the planar paths in [EW179i §2](electric179i.md), with $P$ on their edges. Namely, let $D$ be the largest dyadic at most $N/2$. At dyadic distances $j=1,\ldots,D/2$ choose independent uniform heights in $[0,j)$ and jump from the height for $j$ to the one for $2j$ at a uniform column in $[j,2j)$. Take the height for $D$ uniform in $[0,D)$. Keep it through the middle and reflect the prescription to finish. All coordinates here are integers. A path has $O(N)$ edges and $O(\log N)$ runs. It uses no edge twice. At scale $j$ each edge has inclusion probability at most $C/j$ by the height or the jump column. The band uses $O(j)$ edges. The middle costs $O(1)$ since $N/D\le4$. Thus squared inclusion probabilities sum to $O(\log(2N))$, also up to constants for intersections within a fixed grid distance by Cauchy.

Use one common grid and identical edge rules for the entire strip. For $Nr\asymp W$ let $Y$ be the exact path average. With $S$ the straight grid product on the base,
$$
                \|Y-S\|_2\lesssim_*\beta^{-.028},\qquad
                S_{\tau'}(Y)\lesssim_*\beta^{-1}                     \tag{15}
$$
where the second estimate is on the regular set. Drop each horizontal run to the base with vertical segments at both ends. Each change costs (8) with (12), since all path factors can be replaced by their unit versions except on a negligible set. The vertical segments telescope by retracing. Average and use triangle. The derivative estimate follows by averaging the paired terms of (6), using (13) and $N\lesssim\beta^{.564}$. This is a bound on derivatives of the actual average, not an average of squared derivatives.

Divide this same strip into consecutive substrips of lengths in grid steps comparable to $\beta^{.996}/r$ by distributing the remainder. On each take the same path average $Y_j$ restricted to that length. Put $U=\prod_j N_p(Y_j)$. Since $N_p$ on $Y_j$ will be used at a longer scale, we detail both the value and derivative estimates:
$$
 1-|U|=O(\beta^{-20})\ \text{on regular rows},\qquad
 \|U-S\|_2\lesssim_*\beta^{-.020},\qquad
 S_{\tau'}(U)\lesssim_*\beta^{-.992}\ \text{on regular rows}.         \tag{16}
$$
For the first, (14) on the runs and the straight rectangle bound on this shorter scale put all constituents within $\lesssim_*\beta^{-.002}$ of the same unit. The radial defect is $\lesssim_*\beta^{-.004}$, raising which to $p$ suffices. For the second, apply the first argument of (15) on each short strip and sum over $O(\beta^{.008})$ strips. The polar approximation costs at most a constant times the distance to a unit straight grid product, using the bounded derivative of $N_p$ on the ball. For the third, the second argument of (15) applies on each shorter strip. Use (5) on the fixed polynomial and then on all the strips. Their supports, extended by bounded grid distance, have bounded overlap.

For a large strip the small second moment in (15) would **not** justify taking the polar unit of $Y$ in every strip around the torus. Use $U$ only for those $Y$ at risk of a singular normalization. With $n=\lceil C_0\log\beta\rceil$, define
$$
 w=|Y-U|^2/4,\qquad
 \chi(w)=\sum_{j=0}^{\lfloor n/64\rfloor}{n\choose j}w^j(1-w)^{n-j},
 \qquad V=U+\chi(w)(Y-U),\qquad Z=N_n(V).                            \tag{17}
$$
Here $C_0$ is an absolute sufficiently large constant. On the unit balls $\chi$ lies in $[0,1]$. On $w\le1/128$ we have $|1-\chi|+|\chi'|\le\beta^{-20}$, on $w\ge1/32$ we have $|\chi|\le\beta^{-20}$. For example apply the exponential Markov bound to the Bernoulli sum, and use $\chi'=-n{n-1\choose \lfloor n/64\rfloor}w^{\lfloor n/64\rfloor}(1-w)^{n-1-\lfloor n/64\rfloor}$ for the first interval. On regular rows $|V|\ge1/2$, by (16) and $2/\sqrt{32}<1/2$ where $w\le1/32$. Thus $1-|Z|\le\beta^{-15}$ there after increasing $C_0$.

On the same rows,
$$
 S_{\tau'}(Z)\lesssim_* \beta^{-1}
                 +\mathbf1_{\{w>1/128\}}\beta^{-.992},\qquad
 \Pr(w>1/128)\lesssim_*\beta^{-.040}.                                \tag{18}
$$
The probability is by (15)–(16). For the derivative bound the outer map on the pair $(Y,U)$ is a real polynomial of degree $O(n^2)$ bounded by one on the product of the two unit balls. Its Taylor coefficients of total degree $j$ there are bounded by $(C n^C)^j$ for $j\ge1$. One elementary justification is to use Markov's univariate polynomial derivative inequality on each segment from any point $x$ of the product to $\pm e_i/2$, parameterized on $[0,1]$. Subtract the two initial derivatives to get the coordinate derivative, then iterate on derivative polynomials. In first degree the coefficient for $U$ on $w\le1/128$ costs only $\lesssim_*\beta^{-20}$ by the chain rule. To bound higher terms at a particular row, center the eight input variables there. For a product of $j$ such increments the square root of its derivative cost is bounded by the product of the $j$ individual square roots at $j\tau'$ by the proof of (5), since all empty costs vanish. The estimates (15)–(16) hold for this polylogarithmic inflation too. Thus the Taylor series from degree two costs at most $\lesssim_*\beta^{-.992}$ in **square root** by geometric summation, which suffices. This avoids expanding the large polynomial in monomials at zero.

## 8. Around the torus

Take a positive half of the $x$ circle. Partition its complete grid intervals into strips of lengths comparable to $W$ and append the remainder of fewer than $r$ microscopic steps by a straight line. Use the changes of fan direction at the strip boundary only to stay within the positive half. More explicitly one may choose the $x$-extent of the two-dimensional fans at each vertex inward in that half, with the same choice wherever that vertex and orientation occur. For $y$ edges the transverse $x$ offsets can always go to the right in the strip paths above. Every vertical jump is at least one grid step from the right boundary. The thin $y$ rule used in (8) can then be the same throughout. Intermediate comparisons can leave the strips. Construct the other half by reflection across the cut planes and reversal. Let $f$ be the real part of the product, using $Z$ on each strip. It has absolute value at most one, is gauge invariant and odd under the flat $x$ flip. Each averaged path has the same parity, and all radial and blending coefficients in (12), (16), (17) are unchanged by a flip. Other seams have even parity.

There is a further necessary precaution. The expectation of the sum of (18) is small, but exponentiating that sum in (5) may be expensive. Cutting each plane off separately in a Fourier sum also leaves uncontrolled cross terms. Instead, in $f$ replace each $Z$ by the polynomial
$$
                  Z'=(1-\beta^{-.990}w)Z.
$$
Continue to denote the resulting mark by $f$. The extra derivative cost is negligible by (5), (15)–(16), for example apply triangle after separating the scalar product $\beta^{-.990}w Z$. On regular rows and at any fixed multiple of $\tau$ we have
$$
 |Z'|^2+S_{\tau'}(Z')\le1+O_*(\beta^{-1}) .                          \tag{19}
$$
Indeed when $w>1/128$ the loss in squared norm dominates the second cost in (18), since $.992>.990$. The mean loss of squared norm is $\lesssim_*\beta^{-1.030}+\beta^{-15}$ using $Ew\lesssim_*\beta^{-.040}$ from (15)–(16).

Apply (5) in its sharper immediate form with $|\text{product}|^2$ in place of one on the left and $|f_i|^2$ in place of one on the right, **before** taking the real part. On regular rows the right side is bounded by $\exp(O_*((s/W)\beta^{-1}+r/\beta))$. The mean of the empty term on the left, restricted to regular rows, is at least $1-O_*((s/W)\beta^{-1.030}+\beta^{-15})$ by the product of squared quaternion norms. The true straight remainders are unitary. Thus
$$
                  E_{\rm reg} S_\tau(f)\lesssim_*\beta^{-.003}.       \tag{20}
$$
Each microscopic variable belongs to a bounded number of strip factors. None of these arguments factors the Wilson law.

For $j\le s$ let $f^{(j)}$ average $j$ consecutive translates in either unused axis. Across the other unused axis these are disjoint functions on the row. In (3) use the **same** row cutoff for the whole average, requiring regularity in every constituent plane. The exceptional probability remains smaller than every power by a union bound. All derivatives of positive order for distinct planes are orthogonal, and the average has absolute value at most one. Equation (20) and then (2) for identity transport give
$$
 E|(\tau_{l} - I)f^{(j)}|^2\lesssim_*(l/j)\beta^{-.003}               \tag{21}
$$
for $1\le l\le s$ in the other axis, using periodicity at equality if necessary. Here $\tau_l$ is translation. The joint cutoff was used only in the one-step proof. There is no conditioning of the path in (2).

Let $F=s^{-1}\sum_z f_z$ average all translations in $z$. Its time increment costs $\lesssim_*\beta^{-.003}/s$. To see that it retains norm, grow a square average in $z,t$ from side one by dyadic doublings, first along one axis then the other. Each change is bounded in second norm by $\lesssim_*\beta^{-.003/2}$ by (21) and triangle on the untranslated offsets. At the largest dyadic $j\le s$, average the square also over all $s$ translations in $z$, at the same price by (21) with $l\le s$. This last average is a time average of $F$ and has norm at most $\|F\|_2$. Thus $\|F\|_2\ge\|f\|_2-o(1)$. This uses at most $s$ planes per comparison even when $v$ is arbitrarily large.

Finally replace the two halves of $f$ by unit transports. The second-norm error tends to zero by the empty-term estimate. One can use the polar unit of the half product and a straight fallback at zero. Given both spatial cut planes the two halves are independent reflected copies. For the four real components $a$ of the first unit half the conditional squared real trace of the winding in expectation is $\operatorname{tr}[(E(aa^T\mid\text{cuts}))^2]\ge1/4$. The support respects these cuts, including at incomplete grid cells. Thus $\|F\|_2\ge1/2-o(1)$. Pass to the Perron law as $v\to\infty$ at fixed $s,\beta$, by the positive compact transfer, using the bounded polynomial marks. Then
$$
 \langle F,(1-R)F\rangle_\pi=\tfrac12 E|F(1)-F(0)|^2
                \lesssim_*\beta^{-.003}/s
$$
in stationary coordinates. The center flip commutes with the transfer and fixes its simple positive top state. This handles a single direction.

**Products.** As in [EW179i §4](electric179i.md), denote the real unit-half replacement by $f_i^\circ$ and its original averaged trial by $F_i$ for the winding in direction $i$. The $z$ average for the first trial, and the corresponding unused spatial average for each other trial, is an orthogonal projection. Thus $\|F_i-f_i\|_2^2=\|f_i\|_2^2-\|F_i\|_2^2=o(1)$, giving $\|F_i-f_i^\circ\|_2=o(1)$. The unit versions at fixed cutoff may be merely measurable. All reflection bounds hold on the finite circle and pass to the stationary law, since at fixed cutoff convergence of the one-row density is in total variation by the spectral expansion.

For $0\le G\le1$ supported on the positive half in direction $i$, denote its reflection by $\theta_iG$. In the conditional matrix argument insert $G$ with $aa^T$ on the positive half and $\theta_iG$ on the other. The trace of the resulting conditional matrix is $E(G\mid\text{cuts})$. Hence
$$
 E[(f_i^\circ)^2 G\theta_iG]\ge\tfrac14 E[G\theta_iG]\ge\tfrac14(EG)^2 .
$$
Choose the $y,z$ windings on the $x=0$ plane, each detouring in the other coordinate. Base the $z$ trial at $y=\lfloor s/4\rfloor$ so its entire detour including fans fits in the positive $y$ half since $W=o(s)$. Use $G=1$ for $z$, then $G=(f_z^\circ)^2$ for $y$ and drop $\theta_yG\le1$ on the left. This gives $E[(f_y^\circ f_z^\circ)^2]\ge1/64$. For $x$ use $G=|f_y^\circ f_z^\circ|$ fixed by reflection, and the first inequality, to get $E[(f_x^\circ f_y^\circ f_z^\circ)^2]\ge1/256$. Subproducts only increase that floor. Thus every nonempty product of $F_i$ has squared norm at least $1/256-o(1)$, and one-step squared change at most nine times the single bound by telescoping contractions. These products have precisely the seven nonempty characters. The Rayleigh bound in each space and $-\log(1-x)\le2x$ for small positive $x$ prove (1).

**Scope and check request.** The only raw regularity needed is the single-rectangle estimate below. The moving rotations, the two different uses of the transverse cube and the suppression in (19) need scrutiny. The result gives no exclusion at $\beta\asymp\log s$ without extra input. It is consistent both with a local mass gap and with its absence. See [the search and scope](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round323.md).

## 9. The single-rectangle input from the Wilson law

For clarity here is the needed part of [JP176i §§2–4](paths176i.md) and [PR176i §§2–4](perimeter176i.md). This checks the input by specializing their derivation. It is not independent corroboration. Constants can depend arbitrarily on each fixed even order $p\ge2$.

**One moving word average.** Let $f$ be a convex average of quaternion paths with common ordered endpoints in one row, length at most $C\beta$, bounded edge multiplicity, squared loads $S$ as in §3. On a proper arc of $h$ steps in temporal gauge,
$$
 \|f(X_h)-f(X_0)\|_p\le C_p\sqrt{h u},\qquad u=S/\beta.             \tag{22}
$$
Drop $u=0$. Use the linear conjugation extension for inverse links. The occurrence count in §3 with bounded multiplicity gives $S_{c/\beta}(f)\le C_c u$ for each fixed $c$, also at length $C\beta$ by the exponential series.

For a polynomial $q_x$ write $B[q]$ for the divided Gram kernel in (3), including order zero. For complex coefficients conjugate the second entries. With $d=(f(y)-f(x))/\sqrt u$ and $q_{a,x}(z)=((f(z)-f(x))/\sqrt u)^{\otimes a}$, one has
$$
 B[q_a]=(-1)^a |d|^{2a}+O_a((1+|d|^2)^{a-1})\qquad(a\ge1).
$$
Indeed count the positive derivative orders on each side as in (5), using $a/\beta$ and retaining the true empty squared cost $|d|^2$. At least one slot is differentiated. Pair the two sides by Cauchy. The kernels here are invariant under simultaneous vertex rotations since those act orthogonally on the coordinates and the common-endpoint outputs.

Add a large constant to $B[q_p]$ to obtain $b\asymp_p(1+|d|^2)^p$. The pointwise product $K=H b$ is positive as an operator by the Gram identity, and entrywise nonnegative. Also $H B[q_{p+1}]$ is positive as an operator. Writing $\mathcal S_n$ for Schatten norm of order the period $n$, we have
$$
                    \|P K\|_{\mathcal S_n}\le C_p\|T\|_{\mathcal S_n}.
$$
Indeed integrate $B[q_{p+1}]$ against $H(x,y)(P K^{n-1})(y,x)$. This measure is nonnegative and the integral is nonnegative by positive trace pairing, since $P$ commutes with $K$. The negative leading term bounds the integral of $|d|^{2p+2}$ by $C_p$ times that of $(1+|d|^2)^p$. Absorb half the higher power to bound the integral of $b$ by $C_p$ times the mass. This says
$\operatorname{Tr}P K^n\le C_p\operatorname{Tr}T(P K)^{n-1}$.
Apply trace Hölder and cancel.

Choose any real output component $i$. On the active steps replace $H$ by $L(x,y)=H(x,y) E_p(z d_i)$, where $E_p$ truncates the exponential after degree $p$ and $|z|\le1$. Applying the polynomial to just the first exponential feature gives $L=UV^*$ with $VV^*=H$ and
$$
             |(UU^*)(x,y)|\le H(x,y)+C_p |z|^2 K(x,y).
$$
For order zero take $|E_p(z d_i) E_p(-z d_i)|$ and cancel the linear term. Positive derivative orders carry $z$ on each side and use the tensor bound above, expanding the two degrees separately. All feature operators here are Hilbert-Schmidt by integration of the finite diagonal at fixed cutoff.

To retain the seam, let $Q$ project onto gauge types of polynomial degree at most $p$ at each endpoint (add allowances at coincident ends), invariant elsewhere. Its group averaging weight is bounded by $C_p$ independently of the volume. Indeed the coordinate polynomials of bounded degree on the unit quaternions form a bi-translation-invariant space. Its projection kernel has constant diagonal equal to its dimension and hence modulus bounded by that dimension. Convolution with this projection keeps the corresponding full isotypic spaces in any unitary action by matrix coefficient orthogonality. Only two sites need nontrivial weights.

If $A$ is positive with kernel dominated in modulus by the nonnegative kernel of a positive $M$ commuting with $P$, then in this application
$$
 \|Q A Q\|_{\mathcal S_n}^n\le\operatorname{Tr}Q A^n
                    \le C_p\operatorname{Tr}P M^n .
$$
Use scalar Jensen on a compressed eigenbasis for the first inequality. In the second integrate around the circle with the **one** weight of $Q$, then majorize each kernel and integrate the unweighted gauge, giving $P$. Apply to both feature squares and use Schatten Hölder on $Q U V^* Q$. The preceding estimate on $P K$ gives
$$
             \|Q L Q\|_{\mathcal S_n}
              \le C_p^{1/n}\|T\|_{\mathcal S_n}(1+C_p|z|^2).
$$
Form the trace of $(Q L Q)^h T^{n-h}$ divided by $\operatorname{Tr}T^n$. At degree $p$ the projections act identically on all contributing terms. Starting in the invariant space, propagation by $H$ preserves types and each multiplication by a component of $f$ uses one degree at each end. At most $p$ such multiplications occur. The coefficient is therefore exactly $E[(f_i(X_h)-f_i(X_0))^p]/(p!u^{p/2})$ by telescoping. On $|z|=h^{-1/2}$ trace Hölder bounds the normalized trace by a constant depending only on $p$ and the fixed length and multiplicity bounds. Cauchy's coefficient estimate and summation over four components prove (22).

**From area to longest side.** For a coordinate rectangle of sides $b\ge l$, $b\le C\beta^{.996}$, we claim
$$
                        \|1-U(R)\|_p\le C_p\sqrt{b/\beta}.           \tag{23}
$$
Name the long axis $x$, the short one $t$. In this paragraph quote $L^p$ costs in units of $1/\sqrt\beta$. Interchanging runs of lengths $i,j$ costs $C_p\sqrt{ij}$ by (22) on a straight word. At each of the two $t$ ends grow a mean of parallel $x$ runs over a cube of offsets in $t,y,z$, taking $t$ inward, joining endpoints by the same three coordinate runs in reverse order on return. Grow from width one to the largest dyadic $H_0\le\sqrt l$. In doubling from $a$ to $2a$ change one width at a time. Put that direction first on the rails by interchanges costing $O_p(a)$. For each old position move the word averaged over the two other offsets by $a$ steps. Its squared loads are $O(b/a^2+a)$ from the long runs and two end connectors. Thus the shift costs $O_p(\sqrt{b/a}+a)$ by (22), and half mixing gives the new average. Summing these costs and putting $t$ first at the end costs $O_p(\sqrt b)$.

For each common inward offset $c<H_0$, it remains to shift the average over the two other offsets by $l-2c$. With $H_0=1$ use the straight run. Otherwise $2H_0\le b$. At dyadic distances $j\le H_0$ choose uniform independent pairs of heights in $[0,j)^2$. At an independent uniform column in $[j,2j)$ for $j<H_0$ switch to the next pair by a $y$ then a $z$ run. Keep the terminal pair through the middle, then use the reversed reflected pattern. To compare with the original average, couple its offsets to the terminal pair. After every switch move the two new increments back to the starting plane over at most $2j$ horizontal steps, interchange the old $z$ with the new $y$, and concatenate. These interchanges cost $O_p(j)$, whence $O_p(H_0)$ for both ends. The new average has squared loads $O(1+b/H_0^2)$. Each edge in a switching band has probability at most $C/j^2$ by the pair of heights or by the column and the unchanged height, and total load there is $O(j)$. The middle uses uniform terminal pairs. Thus (22) charges at most $C_p\sqrt{l(1+b/H_0^2)}=O_p(\sqrt b)$ for the remaining shift. The $t$ rails cancel along the original sides. This proves (23) and supplies the regular sets by taking $p$ as large as needed **after** fixing $\eta$.
