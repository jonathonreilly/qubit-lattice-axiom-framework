# TM144. Detecting short Wilson assignments on a circle of fixed physical length

21 December 2026 UTC. Working proof. Independent verification is open. Use pure four-dimensional isotropic Wilson SU(2), probability Haar, action $\beta\sum_p h_p$ with $h_p=|1-U_p|^2/2$ in unit quaternions. Keep both spatial half weights, integrated time links and vertex projection. The new estimate is a lower bound on neutral heat at short periods and a failure of a tensor comparison at the **actual fixed physical period**. The argument below uses no renormalization group input. On the separate blocking hypotheses of [HV144 §5](heat144.md) and [WP144 §1](wp144.md), the proposed fixed-aspect purity test is already excluded on the gated AP138 sequence. Its status at the critical logarithmic slope is different, as discussed in §7.

## 1. Statements

Use [AP138](application138.md), $s_0=m^{12}$ for the finite first crossing, $1/m$ for the spacing. The only running input to the main estimates is $\beta=\beta_m\to\infty$ as in [CQ111](calibrate111.md). At this coupling use [PU142](purity142.md) with fixed $k\ge27$, even $t$, $kt/m\to A_*>0$, $n=2kt$. On the spatial cube $n^3$ divide the ordinary physical transfer $R$ by its own Perron value, so its top is one. Write $P_0$ for the eight-flip average. Uniformly for integers
$$
       1\le d\le D_0=\min(\beta^{1/40},m^{1/16})
$$
and all sufficiently late cutoffs, with a fixed $c>0$,
$$
            \boxed{\quad\log\operatorname{Tr}P_0 R^{2d}\ge c(n/d)^3 .\quad}       \tag{1}
$$
Only the ordinary joint face bound [TM138 (1)](tails138.md) and the local Wilson rule are used for (1). In particular no heat seed, gap, or independence of observed plaquettes is used.

Write $C_l$ for the raw long-direction projected sum of [CP142 §2](period142.md), $S=C_{2t}/C_t^2$. Partition the **full** short period $t$ arbitrarily into steps of lengths $d_j\le D\le D_0$. Retain the physical rows at the cuts, with magnetic labels as below. There are two laws of these pairs of rows. The even law $Q_e$ uses two independent $C_t$ circles, the odd law $Q_o$ uses one $C_{2t}$ circle cut into two sheets. In each law independently randomize the ordering of the two rows at each cut. There is a test $A$ using just gauge-invariant spatial readings of those rows such that
$$
          Q_e(A)\le\epsilon,\qquad Q_o(A^c)\le\epsilon,
           \qquad \epsilon=\exp[-c(n/D)^3].                         \tag{2}
$$
In fact it decodes every local matching with joint error at most $\epsilon$. It need not inspect the magnetic labels, time links or the fields between retained rows.

Consequently the exact nonnegative likelihood estimate of $S$ by summing the local assignment words on two independent circles suffers an exponential loss. Absolute values applied before the final parity sum also leave an upper bound on the absolute bias tending to one. This holds even for perfect integration of every internal strip. It does not apply to [CP142 §6](period142.md)'s antipodal assignment, whose two steps are each $t/2$.

## 2. Which tensor experiment fails

Use the **raw** kernel $K=\bigoplus_{b:b_i=0}P_{i,+} T_b$ in CP142, with counting measure on the four magnetic backgrounds, probability Haar on each row, $P_{i,+}$ the average of identity and the $i$-flip. Thus $\operatorname{Tr}K^l=4C_l$. The entries are strictly positive in a common block and zero between distinct blocks. Use representatives with all twists on one common long seam as in §5. The ordinary Perron divisor cancels if inserted equally throughout. At cut $j$ write $D_j,X_j$ for the products of two entries of $K^{d_j}$ to the next pair, straight and crossed respectively. Define
$$
     Q\ \propto\ \prod_j(D_j+X_j),\qquad
     H=\prod_j \frac{D_j-X_j}{D_j+X_j}.
$$
Zero denominators have zero $Q$ mass. Expand with an assignment bit at each step. The map from bits to partial parities starting at zero and the terminal parity is bijective. Relabel rows by these partial parities. Every even word integrates to $(4C_t)^2$, every odd one to $4C_{2t}$. Equal numbers of the two give
$$
 E_Q H=\frac{4-S}{4+S},\quad
 \frac{dQ_e}{dQ}=\frac{1+H}{1+E_QH},\qquad
 \frac{dQ_o}{dQ}=\frac{1-H}{1-E_QH}.                                 \tag{3}
$$
Indeed the assignments are independent **given the ordered row pairs** under $Q$, and $H$ is the conditional expectation of the parity sign. The uniform words at each parity give exactly the two randomizations in §1. The odd law is absolutely continuous with respect to the even one, since all its rows have a common magnetic label. For the even law, backgrounds are drawn separately before Wilson weighting. Different labels force $H=1$.

From (2), the Bayes error gives $E_Q(1-|H|)\le2\epsilon$. Thus a bound by the average product of the absolute local biases cannot attain $E_QH\le(4-.50175)/(4+.50175)$ at $k=32$. Before observing the rows, any one proper subset of the assignment bits is uniform at **either** parity. Even if all these marginal laws are known, they leave the prior parity probability undetermined.

On two independent $C_t$ draws let
$$
 U=4\,\frac{1-H}{1+H}= S\,\frac{dQ_o}{dQ_e}.
$$
Reordering the pairs leaves $H$ unchanged, so the ordering coins can be omitted for $U$. This is an exact estimator, $E_e U=S$. By Cauchy on $A$, and by splitting off any occurrence of $A$ before applying Markov on its complement,
$$
 E_e (U/S)^2\ge(1-\epsilon)^2/\epsilon,\qquad
 \Pr\!\left\{L^{-1}\sum_{\nu=1}^L U_\nu\ge S/2\right\}\le(L+2)\epsilon .   \tag{4}
$$
Here $L$ counts independent complete trials. For the second inequality use $E_e[(U/S)1_{A^c}]=Q_o(A^c)$. No lower bound on $S$ is needed. With independent magnetic priors on the two circles and an independent uniform flip bit at every strip before weighting, the $6tn^3$ faces per circle cost at most $12\beta t n^3$ in action. Thus each pair can cost up to $2\exp(12\beta t n^3)$ proposals in expectation by raw Haar rejection. Evaluation of all kernels is additional. In contrast the antipodal score of CP142 is bounded by eight and uses at most $3\exp(12\beta t n^3)$ proposals in expectation per independent trial, with $\lceil32\log(2/\xi)/v^2\rceil$ trials for absolute error $v$ except with probability $\xi$. The lower in (4) is specific to this likelihood estimate.

## 3. A packet visible on a single row

We prove (1) and (2) together. Take $j=\lceil\log(2d)\rceil$, $r=\lceil Bdj\rceil$ with a sufficiently large **fixed** $B$. Use four-dimensional lattice boxes of radius $r$. Work in their central part at times 0 and $d$, allowing time translates. For clarity write $\mathsf d$ for the lattice exterior derivative and $\mathsf d^*$ for its counting-measure adjoint. In three independent colours let $P_\infty$ be the orthogonal projection onto the closed span of compactly supported additive curls on $\mathbb Z^4$. The following calculation uses a Gaussian with this covariance only as a local comparison.

Fix a smooth nonnegative $\phi$ supported inside $(-1/20,1/20)^3$ with $\phi(0)>0$. On spatial $12$-plaquettes of one row use translates of the real packet
$$
  f_d=P_j(L_d)\,[d^{-1}\phi(\cdot/d)],\qquad
  L_d=(2-\tau_{d e_3}-\tau_{-d e_3})/4,\qquad
  P_j(x)=\sum_{a=\lceil j/2\rceil}^j {j\choose a} x^a(1-x)^{j-a}.
$$
Here $\tau$ translates the array. Its support has radius $\le (j+1)d$ and $\|f_d\|_1\le C d^2 2^j$, since $L_d,I-L_d$ each have coefficient norm one. For centre $v$, transport each spatial plaquette in this support to $v$ by a fixed spatial coordinate path within the row. Apply $f_d$ to the imaginary parts of these transported quaternions multiplied by $\sqrt\beta$. Write $Y_v$ for the resulting three-vector and $F_v=\exp(-|Y_v|^2)$. This reading is gauge invariant and unchanged by flat centre flips. All the paths have length $O(r)$.

For one Gaussian colour with covariance $P_\infty$, write $a_d$ for the variance of the corresponding linear curl packet, $b_d$ for the covariance with its translate by $d$ in time. We have
$$
      c\le b_d\le a_d\le C,\qquad
      \operatorname{Cov}\big((Y_v^{\rm Gauss})_{v\in d\mathbb Z^3}\big)\le C I       \tag{5}
$$
as forms on finite arrays, also with the two times jointly after doubling $C$. Here the Gaussian variables are linear, without group transports.

Indeed put $s_i=4\sin^2(q_i/2)$ in spatial frequency, $\cosh\omega=1+\frac12\sum_{i=1}^3s_i$. The symbol of the $12,12$ entry of the curl projection is $(s_1+s_2)/(s_0+s_1+s_2+s_3)$ by exterior multiplication with the difference vector and contraction by its adjoint. Taking its time Fourier coefficient at $l=0,d$ gives
$$
     w_l(q)=(s_1+s_2)\frac{e^{-l\omega}}{2\sinh\omega}.
$$
This is the geometric series for the denominator, with the value at zero immaterial. Integrate $|\widehat f_d(q)|^2w_l(q)$ on the spatial frequency cube with normalized measure. On $1/2\le dq_1,dq_2\le1$, $2\le dq_3\le 5/2$, the bump transform has modulus at least $c d^2$ by positive real parts and its positive central mass. The multiplier $P_j(\sin^2(dq_3/2))$ is at least $1/2$ by binomial symmetry and monotonicity. Also $w_d\ge c/d$. This gives the lower. Everywhere the multiplier is at most one and $w_0\le C|q|$. Summation by parts in a largest component gives the bump transform bound $C_Nd^2(1+d|q|)^{-N}$ at any fixed order. For the full stride array, sum $d^{-3}|\widehat f_d|^2w_0$ over frequencies differing by $2\pi/d$ in each coordinate, inside the frequency cube. This is bounded by a summable translated lattice sum, uniformly in the starting frequency. Parseval gives the form bound. Cauchy gives the two-time version.

Thus for the Gaussian comparison $F_v$ has mean $\alpha_d=(1+2a_d)^{-3/2}$ and its covariance at lag $d$ is
$$
      [(1+2a_d)^2-4b_d^2]^{-3/2}-(1+2a_d)^{-3}\ge \gamma>0 .         \tag{6}
$$
All constants in (5)–(6) are independent of $d$.

## 4. Interior comparison, uniform in the retained exteriors

In a box fix tangential links on the boundary and integrate all links incident to interior vertices. Every affected face is in the box. Call the boundary good if some filling has total $\beta\sum h_p\le C_0 r^4$ including the tangential faces. Here $C_0$ is a sufficiently large fixed constant. There are no twist seams in the box.

**Chart.** Put $L_\beta=\sqrt\beta$. Fix a tree on the boundary and extend to the interior with total depth $O(r)$, for example by shortest paths to the boundary. Surface gauges are chosen from the boundary alone. The interior tree gauges integrate out by Haar invariance. Write $x_e=L_\beta\log U_e$ in principal imaginary quaternion coordinates in this frame. Every tree link vanishes. For any filling,
$$
       \max_e |x_e|\le C r^2(\beta\sum h_p)^{1/2}.
$$
Indeed each remaining loop has length $O(r)$ and fills by $O(r^2)$ coordinate interchanges in the box. Chord distance is subadditive on products and controls the principal angle. The analogous linear bound holds with $\|\mathsf d x\|_2$ on the right instead of the square root energy.

Compare to the Gaussian density proportional to $\exp(-\|\mathsf d x\|_2^2/2)$ with the same tangential coordinates and tree section. On $\max |x_e|\le r^5$ the log integrands, after omitting the constant Haar factor per free edge, differ by
$$
                  O(r^{19}/L_\beta+r^{14}/\beta)=o(1).               \tag{7}
$$
Each face costs $O(r^{15}/L_\beta)$ by the cubic Taylor remainder and the scaled Haar Jacobian costs $O(r^{10}/\beta)$ per edge. The maximum $d\le\beta^{1/40}$ makes the estimate uniform, including powers of $\log(2\beta)$. At fixed small $d$ take the cutoff large after choosing $B$. On this chart replacing the transported packet by the additive curl packet costs at most $C d^2 2^j r^{11}/L_\beta=o(1)$ per reading. Indeed transporting contributes a rotation error $O(r^6/L_\beta)$ times a scaled face of size $O(r^5)$. The face expansion alone costs $O(r^{10}/L_\beta)$.

Both conditional tails outside the chart are at most $\exp(-c r^6)$ for large fixed $B$, with constants allowed to depend on $C_0$. In the coordinates above the good witness has maximum $O_{C_0}(r^4)$ and also Gaussian energy $O_{C_0}(r^4)$ by (7). A unit coordinate cube about the witness has mass at least $\exp(-C_{C_0}r^4)$ before normalization in both integrals, by the Lipschitz bound per face and the Haar Jacobian. In the shell with maximum between $2^a r^5$ and $2^{a+1}r^5$ the energy is at least $c4^a r^6$ by the loop bound. The volume costs $\exp[O(r^4)(a+\log r)]$ and the scaled Haar Jacobian is at most one. Summing proves the tail claim and gives an upper change of density $\exp(o(1)+O(e^{-c r^6}))$ on the chart.

**Means and covariances.** The Gaussian curl mean $h$ minimizes squared norm among curls of the fixed boundary extensions, so $\|h\|_2\le C_{C_0} r^2$. It is closed and co-closed in the interior. Variations may use arbitrary internal edges since the tree section is reached by an additive gauge zero on the boundary. Componentwise $h$ is lattice harmonic there. The curl covariance $P_r$ is projection onto curls of zero-tangential potentials extended by zero. These form a subspace of the range of $P_\infty$. Hence $P_\infty-P_r$ is an orthogonal projection, with outputs harmonic in the same interior by the same two differential identities.

For any one such harmonic component $g$ and $0\le l\le 2j$, on the central half-box,
$$
 |\nabla_3^l g|\le C r^{-2}(C(j+1)/r)^l\|g\|_{2,\rm box}.            \tag{8}
$$
For details, testing the discrete Laplace equation against $\chi^2 g$ and summing by parts gives $\|\nabla g\|_{2,\rm inner}\le C h_0^{-1}\|g\|_{2,\rm outer}$ for nested boxes at distance $h_0\ge4$, by a cutoff with first differences at most $C/h_0$. Equivalently the edge identity for the test is $(\chi_xg_x-\chi_yg_y)^2-g_xg_y(\chi_x-\chi_y)^2$. Apply this to successive harmonic differences on $l$ intermediate boxes with gaps of order $r/(j+1)$, retaining a fixed fraction of the radius. For the resulting harmonic function $u$, multiply by a smooth sampled cutoff into that margin and bound differences of orders $0$ through $3$ in second norm by $C r^{-a}\|u\|_2$ at order $a$, using three further fixed-fraction gaps. Fourier Cauchy with weight $(1+r^2\sum_{i=0}^3 s_i)^3$ gives the factor $Cr^{-2}$ since the integral of its reciprocal is $O(r^{-4})$.

In every term of $P_j(L_d)$ there are $a\ge j/2$ second differences of stride $d$, each a sum of $d^2$ translated unit second differences divided by four, up to sign. The other factors have coefficient norm one. For centres within radius $r/8$ all translates remain inside the central half-box. Thus
$$
       |\langle f_{d,v},g\rangle|\le C d^2 2^j (C/B)^j r^{-2}\|g\|_{2,\rm box}.
$$
This tends uniformly to zero as $B$ grows for $g=h$, since $j\ge\log(2d)$. Apply it also to $g=(P_\infty-P_r) f_{d,w}$ of total norm at most $\sqrt{a_d}$ by (5), for either time. This bounds every required one- and two-reading covariance error. The **joint** covariance of all linear packets remains bounded in norm by (5) and $P_r\le P_\infty$. Consequently the expectations in (6) and of the individual readings under the conditional Gaussian can be made uniformly as close as desired by increasing $B$. Only bounded continuous functions of at most four three-vectors occur in these expectations.

## 5. Many boxes and overlapping readings

Take $N\asymp(n/r)^3$ separated spatial positions for the boxes. Keep them strictly inside a central half in the fixed long direction $i$. Place $J\asymp(r/d)^3$ centres at stride $d$ per box in its central spatial eighth. The same pattern is used in every row comparison. In particular
$$
             NJ\asymp(n/d)^3 .
$$
The packets in a box can overlap. We need the following two comparisons.

* For (1), compare a pair of stationary rows across lag $d$ with two independent stationary rows, using the sum over centres of $(F_v(X)-\alpha_d)(F_v(Y)-\alpha_d)$. In the first law take one box enclosing both times at each position. In the second law take a separate box per copy.
* For (2), condition on an arbitrary assignment word of either parity and unfold it as in §2. At a given matching of length $d$, the true row pairs are in two separate circles or in segments distance $t$ apart on one circle. Use one enclosing box per true pair per position. They fit since $r=o(t)$ uniformly. Score a straight match by summing $(F_v(X_1)-F_v(X_2))(F_v(Y_1)-F_v(Y_2))$. Its negative scores a crossed match. The tested function uses just the rows in their given order.

**Price of the exteriors.** Except on probability $\exp(-cNr^4)$, at most any prescribed small fixed fraction $\eta N$ of positions have a bad boundary on either box. Indeed a bad boundary forces the full box energy above $C_0r^4$. On a specified list of $l$ disjoint boxes the ordinary probability is at most $\exp(-c C_0lr^4)$ by [TM138 (1)](tails138.md) at $u=1/4$, enlarging $C_0$ once. This also holds on the stationary cylinder by the time limit. For the projected circles the same conclusion holds with changed constants. In the long reading all three twists are electric. Place their seam outside the central half. Specifically, take the retained long half of width $n/2$ with transfer $L=T^{n/2}$, where $T$ is the raw ordinary transfer along $i$ on the other three widths $t,n,n$ or $2t,n,n$. On the complementary half use $J_0=P_0L$ in this orientation. Writing $a,b$ for the endpoints, the density of the retained half against the ordinary half is
$$
 \frac{\operatorname{Tr} L^2}{\operatorname{Tr} J_0^2}
 \frac{J_0(a,b)}{L(a,b)}.
$$
Its second moment equals $\operatorname{Tr}L^2/\operatorname{Tr}J_0^2\le8$ by the ordinary endpoint density $L(a,b)^2/\operatorname{Tr}L^2$ and the untwisted term in the original average. This is [NP137 (3)](project137.md) on the present rectangle. The identity needs only an integral half and symmetry, satisfied since $n=2kt$. It costs at most 64 in second moment on two independent circles. Apply Cauchy **before** conditioning on any magnetic label. All three signs can be realized on the same long seam. In the short reading this places both magnetic signs on planes meeting that seam and the electric flip at a closing cut. Moving the latter from successive strip cuts to a single cut is a flat change of the intermediate rows and preserves every tested reading. Thus the ordinary action holds inside the boxes. Sum over at most $2^{2N}$ choices of bad boxes. The moment has only been used on the full, unpinned law.

Now fix the exterior, including the seam signs in the second comparison. Distinct box interiors are independent by the local rule. Discard positions with any bad boundary, paying at most $\eta NJ$ in either score. In the first comparison each remaining summand has conditional **Gaussian** mean at least $7\gamma/8$ for a true pair and at most $\gamma/8$ for independent rows, by §§3–4. In the second the correctly signed mean is at least $3\gamma/2$, from two within-box covariances and the product of the differences of the means. Choose $B$ sufficiently large for all these margins, and $\eta<\gamma/32$.

Here are the concentration details. In one good position the Gaussian total $Z$ of the $J$ summands is $C\sqrt J$-Lipschitz in independent standard normals, by (5), projection order and the bounded gradient of the scalar reading. Thus $E\exp(u(Z-E Z))\le \exp(C u^2 J)$ by Gaussian concentration. To see this directly, replace the subtracted mean by an independent copy using Jensen. Write the difference as the integral of the derivative of $Z(G\cos v+G'\sin v)$ over $0\le v\le\pi/2$ for independent standard normals $G,G'$, reversing the sign if needed. Jensen in $v$ and independence of the rotated position and velocity give the stated estimate by the one-dimensional normal moment formula. The corresponding Wilson score $Z_W$ on that position satisfies, for a fixed small $u$ of either sign,
$$
 E\exp(u(Z_W-E Z))\le
      \exp(Cu^2J+o(1)+O(e^{-c r^6})+|u|o(1)J)
                 +C\exp(2|u|J-c r^6).
$$
This follows by (7) on the joint chart and the conditional tail bound. First choose $|u|$ small compared to $\gamma$, then $B$ large, then the refinement large. As $J\le C r^3$, the right side is at most $\exp(|u|\gamma J/16)$ after those choices. Multiply over positions and use exponential Markov. This yields combined error $O(e^{-c NJ})$ at threshold $\gamma NJ/2$ for the first comparison and at zero for the second. The estimate charges the joint density once per box. It would be unjustified to count the $J$ centres as conditionally independent.

## 6. Returning to heat and the parity experiment

Let $\Omega$ be the positive $L^2$-unit ordinary Perron vector. It is invariant under the flips. With respect to two Haar rows put
$$
 p(x,y)=\Omega(x)(P_0 R^d)(x,y)\Omega(y),\qquad q(x,y)=\Omega(x)^2\Omega(y)^2 .
$$
The first comparison of §5 still applies to $p$ since the score is unchanged by every separate flat flip. If $A_d$ denotes acceptance of a true pair, then $p(A_d)\ge1-\exp[-c(n/d)^3]$ and $q(A_d)\le\exp[-c(n/d)^3]$ with adjusted $c$. Cauchy gives
$$
   \operatorname{Tr}P_0 R^{2d}=\int p^2/q\ge p(A_d)^2/q(A_d),
$$
proving (1). In particular, on this same spatial cube the analogue $C_{4d}/C_{2d}^2$ is at most $4\exp[-c(n/d)^3]$. Here $4m_2/m_1^2\le4/m_1$ by the magnetic norm bound, and $m_1$ at time $2d$ contains the entire neutral list as in [CP142 (3)](period142.md). No relation of divisibility between $2d$ and $n$ is used. This shorter period cannot be substituted for the period $t$ of the physical test.

In the second comparison of §5, the error bound holds uniformly given the word, without any independence between distinct steps. Use the sign of each score to guess its matching, then report $A$ for odd total parity. The union over at most $t$ steps costs a factor absorbed in $\exp[-c(n/D)^3]$. This proves (2).

**An optional consequence on the strip inputs.** Assume the countable strip and tail estimates of [DF138](discrete138.md), [DS138](dense138.md) and [CG137 (8)–(9)](period137.md) as used by [RG141 §1 (2)](tensor141.md) with its stated hypotheses. Then also $S\ge\exp[-o((n/D)^3)]$. Indeed at $t'=8\lfloor t/8\rfloor$ choose its $h$ of order the smaller of $m^{1/5}$ and $(\beta/\log(2\beta))^{1/8}$ on [MP112 (2)](match112.md)'s polynomial upper. Its ordinary tail bound and each thermal weight at most $1/Z_{t'}$ give $Z_t\le Z_{t'}\le K_{\rm tab}/(1-\epsilon_{\rm tab}^4)$ for ordinary normalized heat. Then
$$
 \log Z_t=O\big(\log m+n^3\log^2(2\beta)/h^2\big)=o((n/D)^3)
$$
by both restrictions on $D$. In CP142, $m_1\le4Z_t$ by magnetic twist deletion, $m_2\ge4$ by the doubled cube and powering. Hence $S\ge Z_t^{-2}$. This shows absolute second moment blowup in (4) on these inputs. The relative loss needs none of them.

## 7. Controls and decision

The failure of the proposed comparison in (2)–(4) reflects the persistence of local information in the retained rows. It does not prescribe the sign of the physical heat comparison. For example take four identical positive blocks with powers $1,x$ at time $t$, $0<x<1$. Realize each by $P+x^{1/t}(I-P)$ with $P$ the orthogonal projection onto the square root of a strictly positive two-state probability. Then $S=(1+x^2)/(1+x)^2$ regardless of the second state's stationary mass. A hidden mode with $x\to1$ fails the fixed threshold. A fixed positive physical energy can pass at sufficiently large fixed $t/m$. Tensor in each block $n^3$ independent symmetric two-state transfers with nonconstant eigenvalue $1/2$ to see a comparison at bounded mesh. Their contribution to $S$ tends to one, since $n^3 2^{-t}\to0$. Yet for each bounded step the product of the two sign differences on their signs decodes the matching with error exponentially small in $n^3$. On the doubled loop the competing separation is $t-d$, whereas on separate loops it is independent. The sign correlation at lag $l$ on a loop of length $h$ is $(2^{-l}+2^{-(h-l)})/(1+2^{-h})$. Sum over independent sites and apply Hoeffding. Thus a vanishing parity overlap is compatible with both outcomes. The zero-deleted massless even scalar fails the heat target already by the 21 weights totaling at least $21e^{-2\pi}>1/44$ at $M=kt$ in [PU142 §5](purity142.md). These spectral controls assert no Wilson realization.

**Decision.** Distinguish two regimes. On the interval producer, locality and normalized Gaussian comparison inputs of [RB143i](blocking143i.md), [GL143i](gaussian143i.md) and [MS143i (6)](signal143i.md), the gated first crossing satisfies $\liminf\beta_m/\log m>\kappa=11/(3\pi^2)$. Then [HV144 §5](heat144.md) excludes the PU142 threshold for every fixed $k\ge27$ at this crossing. More quantitatively [WP144 (2)](wp144.md) gives $S\le8\exp[-.00005(n/t-1)^3]<.00003$ at $n=64t$. Retire the proposed AP138 upper on those inputs. The smaller-scale argument above supplies no replacement proof of that physical exclusion without the blocking premises.

At $\beta/\log m\to\kappa$ the strict margin is unavailable. The proof of (1)–(4) still works on the same geometries because it needs only $\beta\to\infty$. If testing a physical purity there, keep genuinely long unobserved arcs. Summing all short assignment words is exact, but the product of bias magnitudes loses the needed sign cancellation and on the even sample the expectation is carried by rare rows. Neither the physical threshold there nor matching or interacting continuum identification follows.

## 8. Reading and checks

I revisited the pinned primary TeX in openai/math at d8a83e95f2784780115951f4e26343f0de305676, using the links of [TP142 §7](tensor142.md). These are targeted inspections, without a formal replay or inference from number theory.

* Euclidean geometry, intro.tex 39–58, exact.tex 180–265 and diagonal.tex 293–324. Shared names preserve all ordered streams, and the terminal entry still has to be computed by summing exactly its compatible assignments. Here the two rows at a cut are shared by their adjacent steps. The terminal parity cannot be dropped.
* Arithmetic tensor geometry, main.tex 457–518 and 7089–7143. The first proof separates a norm error from a divisible error. No divisibility is available here. The segment proof uses a bijection to a first word and successive differences, retaining an end permutation. In (3) it is precisely the end permutation of two labels that selects the long circle.
* Adelic comparison, main.tex 386–437 and 14375–14403, and simultaneous comparison, main.tex 704–817 and 998–1030. Pairwise corrections suffice for the cited distance argument. A common law permits a monotone loss limit in the simultaneous result. Here no one proper subset of the assignment bits gives prior parity information. A comparison at each step cannot be multiplied after separate field draws.
* Dedekind application, main.tex 5816–5849, 5880–5955 and 7341–7411. The binomial factor pays for activated locations and a fresh factor survives only after handling the known carry. Here the local bits become independent given the rows under the unconditioned law in (3). Fixing parity constrains them again. The binomial in §3 instead constructs an explicitly bounded frequency filter.

For the outside comparison see Mohammad Hassan Ahmad Yarandi and Luca Ganassali, [Sharp Statistical Thresholds for Attributed Gaussian Graph Matching, §3.1–3.2, Lemmas 3.1–3.2, p. 11](https://arxiv.org/pdf/2603.23305#page=11), version dated 15 October 2026. Their matching argument distinguishes concentrating planted contributions from the exponential costs of competing assignments on a good event. Here the two costs are the conditional concentration of the score and the change to the opposite terminal parity. The Wilson calculation uses neither an independent Gaussian model for the observed rows nor a graph recovery theorem. Compare the conditional curl chart in [IR111i §2](return111i.md). The high spatial differences in §4 suppress the unknown harmonic mean even with a deterministic energy bound on a good extension.

[Exact checks](tensor144.py) test the assignment identities, half-density cost, hidden probability, loss on a product example, Fourier filter and projection with a finite rational model. They do not certify the uniform estimates.
