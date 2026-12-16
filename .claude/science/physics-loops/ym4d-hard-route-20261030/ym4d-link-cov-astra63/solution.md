OpenAI gpt-6.3-astra, reasoning effort persistent (Codex persistent mode), FINISH row 2474, not an audit.

# The two marked Wilson steps and the link-covariance estimate

The frozen reductions in rows 2453 and 2466 are unrefereed. This work takes them as inputs. The question is whether the ordered lower limit of (65) can fall arbitrarily far below log p at matched couplings.

## Input and notation

**CITED** — Throughout, R is `src/row2466-solution.md` and D is `src/build.md`. I use R 59–61, 1630–1648, 1705–1737 as stated. In particular at fixed physical \(u,p\), with \(n\) even and \(l=pn\), the bare coefficient \(\beta\) grows as a positive constant times \(\log n\). I use only comparability to \(\log n\) for the first result. Limits are along the supplied refinements at each tuning period and then through the tuning periods. The intended quantifiers concern a lower limit at **fixed** \(u,p\). I do not vary the tuning to match the auxiliary rectangle. I take the interpretation of the test and the Gaussian information identity in R as inputs. I do not audit either draft.

Let \(q_f=1-\operatorname{ReTr}(U_f)/2=|1-U_f|^2/2\), using Euclidean quaternion distance. Write \(V=nl^3\). The law before gauge choice is
\[
 d\mu=Z^{-1}\exp(-\beta\textstyle\sum_f q_f)\,dU
\]
with independent probability Haar reference. Use the two lists of (64) by keeping the lower spatial links and transporting each upper link by the two temporal links of its face. Work in the original variables throughout. In particular both the data and their likelihood can be generated one marked step at a time. Write \(\mathcal O_X,\mathcal O_Y\) for the Gaussian observations at the two steps, with their powers included, and \(\mathcal O\) for both. Put \(f_i=\operatorname{ReTr} X_i/2,\ g_j=\operatorname{ReTr} Y_j/2\). For fixed powers the field marginal after sampling the observations, then sampling from the posterior, is \(\mu\). Indeed the two orders give the very same joint law by conditional probability.

## Screening inside spatial boxes

**PROVED below, at the matched couplings.** There is an estimate of the required order for the part of \(C_{ij}\) left after conditioning on a set of walls. It holds for the actual law, averaged over its observations, uniformly even with the two powers fixed. The mechanism is a two-replica interchange at many time cuts, with a gauge chosen to match the replicas on a common spatial boundary. The cost per cut on the good part of a box is controlled by its measured plaquette losses. No mixing of the wall values themselves is included.

Let \(r\ge 2\) be an integer, \(r^5=o(\log n)\). Partition each spatial circle into integer intervals of lengths from \(r\) to \(2r\). A spatial wall is a coordinate plane at a partition point. Over a time interval record all links lying **in** the walls, including the temporal links there. In a strip of times \([-H,1+H]\) about the first mark use \(W_X\) for this record. Use \(W_Y\) for the translate about the second mark. One may take
\[
 H=\left\lceil e^{A r^5}(1+\log n)^2\right\rceil=n^{o(1)}
 \tag{1}
\]
with \(A\) sufficiently large absolute. In particular the two strips are disjoint for large \(n\). Only \(O(1/r)\) of all strip links are retained, measured relative to the **strip**. This need not be a saving in number of links relative to a single cut.

For a link off the walls, take its spatial box \(D_i\). Write \(W_i\) for the record on that box's lateral boundary in its strip, \(O_i\) for the power and the observed links on its own marked step in the box, and set
\[
 F_i=\mathbb E[f_i\mid W_i,O_i],\qquad
 G_j=\mathbb E[g_j\mid W_j,O_j].
\]
On a wall use the link reading itself, which is determined by the wall links. A box here is closed and can include data on its boundary. The expectations use the actual prior, with no imposed values on the two time ends. Then for every fixed \(D>0\), as \(n\to\infty\) at fixed \(u,p\),
\[
 \sup_{a,b,i,j}\mathbb E_{a,b}
 \left|C_{ij}-\operatorname{Cov}(F_i,G_j\mid\mathcal O)\right|
       =o(n^{-D}).                                                \tag{2}
\]
Here and below the powers may be held fixed throughout each conditioning argument. In particular
\[
 B=32\beta^2 m^2\,\mathbb E\operatorname{Cov}(F_i,G_j\mid\mathcal O)^2+o(1).
 \tag{3}
\]
The remaining covariance is taken with respect to the joint law of the wall links given **all** the observations.

There is also a comparison that removes the tilt altogether. With \(I\) denoting Shannon mutual information in nats,
\[
 B\ \le\ I_\mu(W_X;W_Y)+o(1).                                    \tag{4}
\]
This is an upper bound, including when no mesh-independent heat count is assumed. A further consequence below will give an upper bound on this wall information.

### A plaquette estimate on even rectangles

**PROVED.** For any set \(J\) of distinct plaquettes,
\[
       \mathbb E_\mu\exp\!\left(\frac{\beta}{8}\sum_{f\in J}q_f\right)
            \le C^{|J|}.                                         \tag{5}
\]
This uses the argument of D 3180–3186, 3200–3208. Here is the extension needed for arbitrary even sides in the question. Gauge a spanning tree to one and constrain the remaining \(3V+1\) links to a ball of radius \(\beta^{-1/2}\) about one. The deficit at every plaquette is \(O(1/\beta)\), and such a ball has Haar volume at least \(c\beta^{-3/2}\) by local sphere coordinates. Gauge fixing amounts to multiplying remaining Haar variables on both sides by fixed elements given the tree. Thus \(Z(\beta)\ge e^{-CV}(c\beta^{-3/2})^{3V+1}\). For \(Z(\beta/2)\) retain just temporal plaquettes on an open cylinder. With temporal links fixed, integrate the last spatial slice, then its predecessor, and continue. Each integrated link now costs at most \(C\beta^{-3/2}\), by the quadratic cost on the sphere and compactness, giving this factor to power \(3(V-l^3)\). Consequently \(Z(\beta/2)/Z(\beta)\le C^V\) since \(\log\beta=O(n)\).

On each unit four-cube use the exponential of \(\beta/8\) times the sum of deficits on its two-faces. The full product has expectation \(Z(\beta/2)/Z(\beta)\), each plaquette occurring four times. Among subsets of cubes maximize log expectation of the partial product minus the fraction of cubes times log expectation of the full product. At any reflection through two opposite site planes, Cauchy–Schwarz conditional on tangential links in these planes shows that for a maximizer both doubled halves are maximizers. Indeed the two halves have independent, reflected conditional laws and the sizes of their doubles sum to twice the original size. If the maximum were positive, start at a marked cube and grow a marked rectangular block. In one direction of length \(N\), keep a half with its first face at the start of the marked interval. For interval length \(k\le N/2\) doubling makes a marked interval of length \(2k\). For \(k\ge N/2\) it fills the entire direction. Already filled directions stay filled. This gives the full set, a contradiction. Assign a containing cube to each plaquette of \(J\) and use nonnegativity to conclude (5).

### Matching two spatial fields at a cut

**PROVED.** Let \(D\) be one spatial box. Suppose two spatial link fields \(x,x'\) agree on its tangential boundary links. Put \(S=\sum_{f\subset D}(q_f(x)+q_f(x'))\) over spatial plaquettes. If \(r^2 S\) is sufficiently small there is a site gauge \(h=1\) on the boundary with
\[
             \sum_{e\subset D}|x_e-(h x')_e|^2\le C r^2 S .       \tag{6}
\]
Here \(h\) acts by left multiplication at the tail and inverse right multiplication at the head. The uniform boundary condition matters for the later integration over temporal links.

First use frames transported from the bottom face along axis 1, separately in the two fields. The transformed direction-1 links are identities. The frames, defined by the products on these columns starting at the bottom, agree on the bottom and lateral faces, and may differ at the top. For a transverse edge at height \(k\), its difference from the edge at height zero has norm at most the sum of the plaquette chords in the column up to \(k\). This follows by writing the plaquette in the new frames. Cauchy–Schwarz and summation give squared distance between transformed fields \(\le Cr^2 S\) in the box and \(\le Cr S\) on the top transverse edges. The same two bounds apply to the distances of either transverse field from the common bottom field copied up the columns.

Let \(D_z\) be the first top frame times the inverse second top frame at transverse site \(z\). It is one at the rim. On a top edge \(z w\), the second transformed link \(A'_{zw}\) and the first \(A_{zw}\) satisfy \(A_{zw}=D_z A'_{zw} D_w^{-1}\). Thus \(|D_z-A'_{zw}D_w(A'_{zw})^{-1}|=|A_{zw}-A'_{zw}|\). Telescoping to the rim along straight rows and applying Cauchy–Schwarz gives
\[
    \max_z |D_z-1|^2\le C r^2 S,\qquad \sum_z |D_z-1|^2\le C r^3 S .
\]
Interpolate the correcting gauge at height \(k\) by \(D_z^{k/L}\) where \(L\) is the column length. These powers on a fixed small ball are uniformly Lipschitz for exponents in \([0,1]\) by the smooth logarithm, and commute with conjugation. Squared changes of direction-1 links therefore sum to \(\le (C/L)\sum_z |D_z-1|^2\). For a transverse edge, first replace the second transformed link by its top value. The correction at that value costs at most \(C|A_{zw}-A'_{zw}|\), by conjugation equivariance. The replacement in the original and the corrected link costs at most twice the distance to the top value. The squared sum of those distances is \(\le Cr^2 S\) by the same column bound, now starting from the top. This proves the claimed order for the corrected fields. Transforming both back by the inverse first frame gives (6) since the corrected second frame agrees with the first on the entire boundary.


### The cost of a replica interchange

**PROVED.** Take an unmarked time join in the box, with wall variables fixed. For lower and upper spatial fields \(x,y\) write
\[
 K(x,y)=\int \exp[-\beta T(x,y,v)]\,dv,\qquad
 T=\tfrac12\sum_{e=zw}|x_e-v_z y_e v_w^{-1}|^2 ,
\]
where \(v\) consists of the interior time links at this join and uses the given links on the boundary. Omit terms supported entirely on the walls, or keep them as common factors. Use the latter convention in the estimates. There are \(d\le C r^3\) integrated links. Uniformly
\[
                      K(x,y)\le(C\beta^{-3/2})^d .                \tag{7}
\]
In fact retain just a spanning forest of interior vertices rooted at the boundary and integrate from the leaves. Conversely at any tuple \(v\),
\[
          K(x,y)\ge (c\beta^{-3/2})^d
                            \exp[-2\beta T(x,y,v)-Cr^3].          \tag{8}
\]
Restrict each variable to the ball of radius \(\beta^{-1/2}\) about its given value. Squaring the triangle inequality proves the bound since there are \(O(r^3)\) edges.

For actual samples \((x,y,v),(x',y',v')\) of two replicas sharing the walls, call this join inexpensive if
\[
       \beta\left[T(x,y,v)+T(x',y',v')
            +\sum_{f\subset D}\big(q_f(y)+q_f(y')\big)\right]\le K_0 r^3 ,
 \tag{9}
\]
where \(K_0\) is a sufficiently large absolute constant. For large \(n\) this permits (6) by \(r^5=o(\beta)\). Replacing \(y\) by \(y'\) and \(v_z\) by \(v_z h_z\) at the tuple in (8) costs at most \(C K_0 r^5\) in the exponent by (6) and the squared triangle inequality. The new boundary \(v\)'s are the required ones. Use the inverse gauge in the other join. From (7)–(8) all four integrated weights, including the two original ones, lie between \(\beta^{-3d/2}\exp(-C_1 r^5)\) and \(\beta^{-3d/2}\exp(C_1 r^5)\). Hence
\[
  \left|\log\frac{K(x,y)K(x',y')}{K(x,y')K(x',y)}\right|\le C_2 r^5.
 \tag{10}
\]
Condition (10) only involves the two unordered pairs of spatial states, with their fixed wall values. In particular it is invariant under exchanging the replicas at either end. The test (9) need not have this invariance.

In any of the replica experiments below, each single sample, averaged over its conditioning, has law \(\mu\). In a specified interval of \(h\) consecutive unmarked joins in the box, the probability that less than half satisfy (10) is at most
\[
                              2e^{-c h r^3}.                     \tag{11}
\]
Indeed then the sum of the left sides of (9) exceeds \(K_0 h r^3/2\), so one sample accounts for at least half that. Apply (5) and exponential Markov to the \(O(hr^3)\) distinct plaquettes of that sample. This proves (11) by fixing \(K_0\) large. Independence of the samples after averaging is neither needed nor asserted.

### From exchanges to conditional independence

**PROVED.** Take one box, its strip and its lateral walls \(W_i\). Condition on those walls and, optionally, all Gaussian data on its central mark in the box. Denote the conditioning by \(J_i\). Use the original prior for the remainder, leaving the time ends free to interact with the exterior. Let \(A_i\) be the variables of its central step and \(E_i\) the exterior, including the two end slices of the strip in the box. Here the exterior excludes every free link of the strip interior, and can include other data produced solely from exterior and wall links with independent randomness. Then
\[
 \mathbb E\,d_{\rm TV}\big(\mathcal L(A_i,E_i\mid J_i),
                     \mathcal L(A_i\mid J_i)\otimes
                     \mathcal L(E_i\mid J_i)\big)\le\epsilon_n ,
 \qquad \epsilon_n=o(n^{-D})\quad\text{for every fixed }D.         \tag{12}
\]
The same assertion holds for all the boxes at once with their combined wall record, the entire central step, and the exterior of the strip. In the whole-strip version a polynomial factor is absorbed in \(\epsilon_n\). The estimates are uniform in the optional powers because (11) uses the untilted Wilson marginal.

Here are the details of the exchange argument. Sample two independent replicas given \(J_i\). For the joint law in (12) read the central step and exterior from the first replica. For the product law read the central step from the second and exterior from the first. In both, retain the two **ordered** exteriors. Integrate out the interior temporal links on the \(H\) unmarked joins on each side. These joins now have exactly the kernels just estimated. Keep the two central spatial slices and their temporal links together as one variable. It has its own one-site weight, including the local observation likelihood if present. All other interior sites of this chain are spatial slices. No plaquette couples free interior and exterior across a lateral wall, because any plaquette involving a link off the wall inside is contained in the box or uses the time end. Positive Haar densities give this description also conditional on the prescribed data.

Keep only the unordered pair at each interior site and use a sign there to say which element is in the first replica, relative to a fixed measurable ordering. At the end slices the assignment is fixed. This disintegration can equivalently be carried out by averaging over all independent interchanges against the two-copy product Haar base. Ties can use a redundant fair sign. All single-site factors cancel from the conditional sign law. A join has weights \(k_+,k_-\), products of the two kernels with like or unlike signs. Up to a factor the weight is \(1+t s s'\) where \(s,s'\) are the signs and \(t=(k_+-k_-)/(k_++k_-)\). It follows by summing the intervening signs that the conditional mean sign at the central site is
\[
                   \frac{\sigma_L T_L+\sigma_R T_R}
                        {1+\sigma_L\sigma_R T_L T_R},
 \qquad  T_L=\prod_{\rm left} t,\quad T_R=\prod_{\rm right}t ,
\]
where \(\sigma_L,\sigma_R\) are the fixed end signs. Indeed averaging \((1+t s z)(1+t'z s')\) over a fair \(z\) gives \(1+tt'ss'\). On (10), \(|t|\le 1-e^{-C_2 r^5}\) after increasing \(C_2\) if needed. Off (10), \(|t|\le1\). Outside the exceptions in (11) on the two sides, the two products are bounded in modulus by
\[
                        \delta_n=\exp[-(H/2)e^{-C_2 r^5}].
\]
Thus the sign and its opposite differ in total variation by at most \(2\delta_n/(1-\delta_n^2)\). This bounds the difference of the two readings before removing the extra conditioning. On the exceptions use one. Taking \(A>C_2\) in (1) proves (12).

For the whole strip, first fix ordered exteriors of the two replicas and the common walls and data. Given these, the interior densities factor across the boxes. The same sign calculation holds conditionally on all the unordered interiors, now independently in the boxes. Bound the variation for reversing all central signs by the sum of the individual bounds, by telescoping the product of probability laws. The number of boxes is \(O(l^3)\). The bad-join estimate is averaged over the original experiment, with no conditioning on a chosen sign. This completes the proof of (12).

**PROVED — application to (2).** At fixed powers let \(L(\mathcal O)\) be any Borel test of absolute value at most one. For an off-wall \(i\) apply (12) with the optional data. Every other observation is determined by \(J_i\), the exterior and additional independent noises. This includes observations outside the box on the same step, since transporting an upper link uses only the two temporal links at its endpoints. Thus
\[
                |\mathbb E[(f_i-F_i) L(\mathcal O)g_j]|
                        \le 2\epsilon_n .
\]
Use the same estimate for \(g_j-G_j\), with \(F_i\) in place of \(g_j\) as exterior test, and use both estimates with the other reading replaced by one. Taking signs as functions of \(\mathcal O\) gives the \(L^1\) bounds for the joint conditional moment and each first moment. This proves (2) by the product rule for differences and boundedness. The wall cases are exact on that side. Since the two covariances have modulus at most one, squaring costs at most a factor two on their difference. This proves (3) even after the polynomial multiplier.

**PROVED — application to (4).** In (12) for the full strip omit the optional data. The mean conditional mutual information of the central step and exterior given the walls is \(o(n^{-D})\) for every fixed \(D\). To see this, remove the assigned wall coordinates from both readings. At any fixed wall the Wilson conditional density on the remaining links relative to product Haar is between \(\exp(\pm C\beta V)\), meaning the negative exponent is the lower bound. This follows from the total range of the action and holds also for marginals. The absolute log ratio of the joint law and product of marginals is at most \(C'\beta V\), so even the sum of the two divergences is at most \(2C'\beta V\) times their variation distance, by integration against the difference. Apply (12).

Now add the corresponding wall readings to both central steps. By the chain rule their joint information across the strips is at most the information between the two wall records plus the two mean conditional informations just bounded. In detail, for central readings \(X_0,Y_0\) of the full steps, use
\[
 I(W_X,X_0;W_Y,Y_0)
 = I(W_X;W_Y)+I(X_0;W_Y,Y_0\mid W_X)+I(W_X;Y_0\mid W_Y).
\]
Both rightmost terms use exterior readings. By data processing the left member dominates the information between the separately generated endpoint channels. This last quantity is \(B\) by the input R 1737. This proves (4).


**PROVED — an upper bound on the new term.** Let \(d=2H+1,\ k=n/2-d\). With \(M\) in step units on the same section,
\[
        I_\mu(W_X;W_Y)\le 2\log M(k)-\log M(n).                   \tag{13}
\]
For clarity, use the full-strip comparison of R 1461–1478, with \(d\) joins per strip. Write \(T\) for the top-normalized positive transfer with its gauge projection and half spatial weights (CITED R 69–78). Put \(G=T^k,\ L=T^d,\ w(x)=\sqrt{G(x,x)}\). Compare each strip to the law with endpoint mass \(c^{-1}w(x)L(x,y)w(y)\) and the ordinary interior bridge. Then \(c=\langle w,Lw\rangle\le\|w\|^2=M(k)\). After gluing the two strips by the two complementary kernels, their joint density against this product is bounded by \(c^2/M(n)\) since \(|G(x,y)|\le w(x)w(y)\). Relative entropy against a product dominates information. Restriction to walls gives (13). The logarithmic scale in (13) alone is insufficient.

**PROVED — the whole-cut comparison under an earlier count.** If \(M(\lfloor c_* n\rfloor)\) stays bounded for some fixed \(0<c_*<1/2\), then the wall information and the information between two exact opposite spatial slices differ by \(o(1)\). The lower comparison for the wall information is the proof of (4) retaining the exact lower slices. For the upper comparison use the same reference as in (13). By positivity of the kernel \(L\) and the diagonal bound on \(G\),
\[
   M(n/2)=\operatorname{Tr}(LG)\le c\le M(k),\qquad
             M(k)-M(n/2)=O(d/n)
\]
where the last estimate follows termwise from \(1-e^{-dE}\le dE\) and \(E e^{-(k-\lfloor c_*n\rfloor)E}\le C/n\) for energies in step units. In the Gram representation of \(G(x,y)/(w(x)w(y))\) by unit vectors, the reference mean squared distance between a strip's two vectors is \(2(1-M(n/2)/c)\). The joint density used in (13) is \(c^2/M(n)\) times the product of the two cross inner products. In reference \(L^1\) it changes by \(o(1)\) on replacing each upper vector by its strip's lower vector. Thus projection onto both lower slices changes that density by \(o(1)\) in \(L^1\), and likewise on each marginal. All the densities have a common bound. Uniform continuity of \(v\log v\) including at zero, and subtraction of marginal divergences from joint divergence, give the claim by data processing from the strips. This argument makes no inference of such an earlier bound from bare running.


## A comparison with much weaker Gaussian fields spread over time

**PROVED below.** It is possible to use a strip with **no exact pins** and endpoint power \(o(\beta)\) on its links. The increase in the number of observed slices is important. This does not assert a truncation of the power range in the original two-step experiment. The inputs here are just the ordinary Wilson measure, \(\beta\asymp\log n\), and, for the comparison with \(B\), the cited interpretation of (65).

Write
\[
 \eta=\log\beta,\qquad L=\lfloor\beta^{1/3}/\eta\rfloor,\qquad
 s=\beta^{1/3}\eta^2,\qquad R=\eta\sqrt{L/\beta}.                 \tag{14}
\]
Use sufficiently large \(\beta\). Take two collars around the two marks, each consisting of \(J\) successive time intervals of \(L\) **slices** each. Take \(J\) of order \(\eta\log n\) with the central marked step at distance at least \(JL/3\) from the ends. Fix temporal gauge inside each collar, with the site gauges of one whole time slice per collar retained. Record spatial links in these frames through independent standard Gaussian channels as in (64). Denote the two records at the following endpoint powers by \(D_X,D_Y\). Either convention works.
 
* Use power \(s\) on every spatial link in the collar.
* Use power \(sL\) on every spatial link of **one** selected slice of each interval and zero elsewhere. The choice of slice can be arbitrary, fixed in advance.

In fact one can use any powers \(s_{e,t}\) on spatial edge columns \(e\) at times \(t\) with
\[
              \sum_{t\in I}s_{e,t}=sL \quad\text{for each interval } I
                        \text{ and column }e,                     \tag{15}
\]
provided each nonzero power is at least \(s\). The result is
\[
   B\ \le\ I(D_X;D_Y)+o(1)\ \le\
           2\log M(n/2-(JL-1))-\log M(n)+o(1).                  \tag{16}
\]
With an earlier bounded count as after (13), \(I(D_X;D_Y)\) differs by \(o(1)\) from the information of the two exact opposite spatial slices. In particular neither a guess about polarization of signed means nor a comparison to a theory at modified plaquette couplings is required.

The proof uses cancellation in **temporally parallel-transported spatial plaquettes**. I give the underlying Wilson estimates first. They also give simultaneous tail bounds without any auxiliary lattice action or assumption about the thermal lists.

### A transfer estimate with moving frames

**PROVED.** In an axial gauge opened on one seam of a coordinate direction, let \(x,y\) be the transverse link lists on successive slices other than the closing join. Think of them as vectors in an ordinary Euclidean product. Take any sublist of coordinates \(B_0\) and form latent observations
\[
                  z_{B_0}=(x_{B_0}+y_{B_0})/2+
                                  N_{B_0}/(2\sqrt\beta)
\]
at each selected join, with independent standard Gaussian noises. A vector \(h=h(z_{B_0})\) at this join may be any bounded Borel function **supported off** \(B_0\). It may differ between joins, and is zero on unused joins. Then
\[
 \mathbb E\exp\sum_{\rm joins}
       [\beta\langle h,x-y\rangle-\tfrac{\beta}{2}|h|^2]\ \le\ 2  \tag{17}
\]
for large \(n\). The expectation includes the auxiliary variables. An empty \(B_0\) allows deterministic shifts.

To prove this let \(T_0\) be the unprojected transfer in this direction. Its kernel has the two half spatial factors times \(\exp(-\beta|x-y|^2/2)\). Use the positive square-integrable factors with rows
\[
       K(x,z)=W(x)(2\beta/\pi)^{d/4}
                                  \exp(-\beta|z-x|^2),
\]
where \(W\) is the half spatial factor, \(d\) is the ambient slice dimension, and the \(z\)-space uses Lebesgue measure. Then \(T_0=K K^*\). The gauge averaging operator \(P\) commutes with \(T_0\). The original partition function is \(\operatorname{Tr}(P T_0^N)\) for axial length \(N\), because the final closing has the remaining axial links averaged. On inserting the exponential at a join, its operator becomes \(K U K^*\) with \(U\) unitary. Indeed translate \(z\) off \(B_0\) by the vector \(h(z_{B_0})\), choosing sign so the squared chord in the integrated kernel becomes \(|x-y-h|^2\). This is a measure-preserving shear. The conditional density of the unshifted \(z_{B_0}\) is exactly the displayed Gaussian. Schatten Hölder gives \(\|K U K^*\|_N\le\|K\|_{2N}^2\). Applied to the whole cyclic product, including the closing projection of norm one, this bounds the numerator by \(\operatorname{Tr}T_0^N\).

Here is why the last trace costs a bounded factor, even though \(P\) has been discarded. This uses the same elementary smoothing idea as R 1362–1368. The trace ratio is the joint Haar density, at the identity array, of the straight axial holonomies. To see this use the first \(N-1\) axial links of each line for axial gauge and leave the product on the closing seam. Conditional on all links except one whole line of axial links, its factors are independent, since no plaquette involves two of them. Each has log density Lipschitz constant \(C\beta\) from its incident plaquettes. On a ball of radius \(b=c/(1+\beta)\) about a maximum the density is bounded below by a constant, and its maximum is at most \(C b^{-3}\) by integration over the ball.

Convolution by the normalized ball has norm at most \(1-c b^2\) on mean-zero Haar \(L^2\). In fact the loss of the squared norm is half the average of squared differences of two translates over the ball, which by the volume of intersections bounds below
\[
             c b^{-3}\int_{|z|\le b/2}
                        \|\tau_z f-f\|_2^2\,dz
\]
using geodesic distance. This average controls every difference at distance at most \(b/4\), by inserting and averaging an intermediate translate over the \(b/4\) ball. Any group element is a product of \(O(1/b)\) such increments along a geodesic. The integrated squared difference over the whole group is \(2\|f\|_2^2\) for mean zero, giving the assertion. A translated ball works by unitarity. Splitting off a ball component of mass at least \(cb^3\) gives norm \(\le1-c'b^5\) for each line factor. Use the first and last densities in \(L^2\) and all others by this contraction to get a sup norm error \(C b^{-6}e^{-c N b^5}\) from constant one in the product density. This holds uniformly over all the conditioning. Conditioning just on previous holonomies preserves the bound by averaging. There are \(V/N\) factors in the chain rule for the joint density, so its upper bound is \(1+o(1)\) by \(\beta\asymp\log n\). The identity point is included by continuity of the joint density from the Wilson integral. This proves (17).

### Time averages of a matrix-valued plaquette difference

**PROVED.** Inside a collar in temporal gauge write \(U_e(t)\) for a spatial link at time \(t\). For a spatial plaquette based at \(z\) with axes \(i,j\), set
\[
 D_f(U(t))=U_j(z,t)-U_i(z,t)U_j(z+\hat i,t)U_i(z+\hat j,t)^{-1}.
 \tag{18}
\]
Thus \(q_f=|D_f|^2/2\). In an interval \(I\) of length between \(L\) and \(2L\), the following bounds hold with exceptional probability at most \(C e^{-c\eta^2}\) per specified local list (one plaquette column and its links):
\[
 \begin{split}
 \sup_{t,t'\in I}|U_e(t)-U_e(t')|&\le C R,\\
 \sup_{t\in I}|D_f(U(t))|&\le C\eta/\sqrt\beta,\\
 \sup_{I'\subset I}\Big|\sum_{t\in I'} D_f(U(t))\Big|&\le C R .
 \end{split}                                                       \tag{19}
\]
Here \(I'\) ranges over intervals. For \(k\) specified lists separated in space-time so that their involved link and plaquette columns on those intervals and their one-step neighborhoods are disjoint, the probability that **each list has a failure** is at most \(C e^{-c k\eta^2}\). Time intervals in this assertion lie inside the temporal gauge and do not pass through its closing seam. Norms and tests do not depend on which slice supplied the common temporal frame.

For the first line, telescope along time. For disjoint specified strings of increments, (17) with deterministic \(h\) gives the sub-Gaussian exponential bound for the sum of any chosen real unit components, with variance parameter at most \(2kL/\beta\) and prefactor two. A vector with large norm has a large signed component. Markov's inequality with optimized exponential parameter bounds the simultaneous large norms by \(2C^k e^{-c k\eta^2}\) for any prescribed subintervals. There are only polynomially many choices in \(\beta\) per list. The middle line follows from (5) with the same simultaneous convention.

For the last line a time-dependent choice of axes in the quaternion coordinates cannot just be inserted in the deterministic shift estimate. Instead open axial gauge in **spatial direction \(i\)**. At that join the transverse links include all time links, which we take for \(B_0\) in (17). Write \(x_j(t),y_j(t)\) for the two compared links. In this gauge \(D_f=x_j(t)-y_j(t)\) before transporting in time. To compute the norm in the last line of (19) one transports these differences on the left and right using the two time columns in the **lower axial slice**, starting at the beginning of the time interval. This is the gauge transformation back to temporal gauge at the two ends of the link. The norm is invariant under the unused initial site gauges.

In the transports temporarily use the time columns of \(z_{B_0}\) normalized separately to unit length, with any measurable convention at zero. For each real component of the transported sum, the coefficient for \(x_j(t)-y_j(t)\) is now a unit vector depending only on \(z_{B_0}\) of this same axial join. Thus (17) applies to the simultaneous sum of the selected components, with the same variance parameter as above. For this argument one can keep a fixed fraction of any specified lists with common axes \(i,j\) and a common choice of an unused closing seam for their joins. For example choose the seam used by the fewest lists of those axes and omit those lists. The desired exponential in \(k\) only loses an absolute factor in the exponent. No periodicity of a single site frame around an axial circle is being asserted.

To estimate the replacement, the difference between the observed, normalized time link and the lower true one is \(O(\eta/\sqrt\beta)\) except for a large Gaussian component or a plaquette chord \(>C\eta/\sqrt\beta\) in the \(i,0\) plane. Indeed normalization changes the distance to a unit vector by at most a factor two, and the two true time links in these frames differ by that chord. Control also the \(i,j\) chords by the same threshold. Products of at most \(2L\) unit factors then have error \(O(L\eta/\sqrt\beta)\). On multiplying by the individual bounds on \(|x_j-y_j|\), the total change of the sum is
\[
                    O(L^2\eta^2/\beta)=O(R)
\]
by (14). For simultaneous failures, among the lists in question at least a fixed fraction have the same failure type, including the option of failure of the estimate with the latent transports. For that type use (17), (5) or independence of the auxiliary noises as appropriate. Choices of witnesses, types, components and sublists cost at most \(\exp(C k\log\beta)\), absorbed by \(\exp(-c k\eta^2)\). This proves (19). In particular the last line is a bound on a signed matrix sum **before** squaring or taking norms.


### The difference of two posterior samples

**PROVED.** Sample two conditionally independent configurations with the same collar observations, denoted \(Z\) here. Away from antipodal pairs, write their spatial links in the collar uniquely as
\[
                 U_e^\pm(t)=\exp(\pm v_e(t))w_e(t),\qquad
                 |v_e(t)|<\pi/2.                                  \tag{20}
\]
The \(w\)'s are the normalized sums and \(v\) is imaginary quaternion valued. Ties have zero probability by Haar absolute continuity. Product Haar for a pair becomes a constant times
\((\sin(2|v|)/(2|v|))^2\,dv\,dw\) by first using \(U^+(U^-)^{-1}=\exp(2v)\) and the round sphere polar element. Conditional on all midpoints and data, the pair density on the \(v\)'s is invariant under simultaneous negation when the two exteriors are interchanged. The observation cost at an observed edge is, up to a constant,
\[
                    -2\sqrt{s_{e,t}}\,\langle Z_{e,t},w_e(t)\rangle
                                                  \cos |v_e(t)|.
 \tag{21}
\]

We use the following marks, all unchanged by interchanging the two replicas. A link is restricted if \(v_e(t)\) is in the cube \([-C_0 R,C_0 R]^3\) in the chosen coordinates. Keep this bit at each link, without retaining the directions of \(v\). Check on each time interval the following additional conditions, using fixed sufficiently large constants.
 
1. The midpoints satisfy the three tests in (19) with \(w\) in place of \(U\). Use the drift test also on unions of successive intervals, so it includes the adjacent joins.
2. At observed links, \(\langle Z_{e,t},w_e(t)\rangle/\sqrt{s_{e,t}}\) is between \(1/2\) and \(2\).

A local failure means a link is unrestricted or one of these additional conditions fails. For disjoint well-separated neighborhoods involving a fixed polynomial in \(\beta\) number of sites each, simultaneous local failures in \(k\) such neighborhoods have probability \(\le C e^{-c k\eta^2}\), with the temporal and spatial enlargements used in (19) included in the separation. This probability is averaged over the true data.

To see this, each sample and the data have the original signal-and-noise law. For a column in one interval, compare each sample to the vector
\[
                 \frac{\sum_{t\in I}\sqrt{s_{e,t}}\,Z_{e,t}}{sL}.
\]
The signal part is an average with weights summing to one. By (19) it differs by at most \(C R\) from any true link there. Its noise part is Gaussian with variance \(1/(sL)\) per component. Since \(sL^2\asymp\beta\), the \(O(R)\) noise test has the required tails. Apply this argument separately in the two marginals. It gives the cube condition for sufficiently large \(C_0\), by the chord formula in (20). It also gives the drift bound on \(w\). The normalized observation test follows using individual noise tails and \(s\gg\eta^2\) on observed links. Finally the smooth polynomial-in-quaternions map (18) satisfies
\[
          D_f(w)=\tfrac12(D_f(U^+)+D_f(U^-))+O(R^2)
\]
on the restricted links. Here \(R^2=O(\eta/\sqrt\beta)\) and \(L R^2=O(R)\), so the other two tests on \(w\) follow from (19). For the simultaneous assertion, select a witness of failure in each neighborhood. A fixed fraction charge the same marginal and the same type of estimate. Apply the joint bounds above and absorb the polynomial choices per neighborhood as for (19). This uses no independence of the two samples after the data have been averaged out.

**PROVED — local Hessian.** In a region with all those tests passing, consider any free set of \(v\)'s there, keeping the rest fixed at admissible values. Surround the free region by at least one interval of good sites in time and a spatial layer large enough to include every incident plaquette. For every touched column and interval use the good bounds on the whole interval. On the product of the free cubes the negative log density \(V_*\), including the Jacobian, satisfies
\[
    \nabla^2 V_*\ge c s\,1,\qquad
    \sup_i\sum_j |(\nabla^2 V_*)_{ij}|\le C\beta                  \tag{22}
\]
with bounded interaction range in lattice steps. The result holds for any interpolation by convex combinations of two such costs that vary only through the exterior assignments. On-site derivatives are \(O(\beta)\). The notation \(i,j\) in (22) refers to real coordinates of \(v\).

Here is the proof. Extend a variation \(\xi\) by zero on all fixed coordinates. Write \(N_I=\sum_{t\in I}|\xi_t|^2\), \(D_I=\sum_{t,t+1\in I}|\xi_{t+1}-\xi_t|^2\) in each column, and sum these over the columns as needed. The temporal quadratic form from the two copies is bounded below by
\[
         c\beta\sum_{e,t}|\xi_e(t+1)-\xi_e(t)|^2
                                -C\beta R^2\sum_{e,t}|\xi_e(t)|^2 . \tag{23}
\]
Indeed at \(v=0\) differentiate the squared chord between successive links. The positive term controls the difference of velocities since \(|w_t-w_{t+1}|=O(R)\). The acceleration term pairs \(w_t-w_{t+1}\) with a combination of \(|\xi_t|^2w_t\) and \(|\xi_{t+1}|^2w_{t+1}\); its cost has the extra factor \(|w_t-w_{t+1}|^2\) by the unit norm. The pair cost is even in all varied and pinned \(v\)'s together on each face. Its Hessian differs from the one at zero by \(O(\beta R^2)\) in that face, by bounded fourth derivatives after stripping \(\beta\). Evaluate this Taylor comparison before restricting the variation to the free coordinates. This proves (23). The same Hessian error applies to the spatial plaquettes.

At \(v=0\) in a spatial face, discard the nonnegative first-differential square of (18). Up to a fixed factor the possibly negative term is
\[
       \beta\sum_{t\in I}\langle D_f(w(t)),\,
                                  Q_t(\xi(t),\xi(t))\rangle ,
\]
where \(Q_t\) is the second derivative of (18) in the exponential coordinates, a bounded bilinear map on the four link velocities. Replacing \(Q_t\) by its initial value \(Q\) in that interval costs \(C\beta R(\eta/\sqrt\beta) N_I\) since \(w\) drifts by \(O(R)\); here the sums \(N_I,D_I\) are for the four links. The partial sums of \(D_f(w(t))\) have norm at most \(C R\). Summation by parts and Cauchy–Schwarz give the upper bound in absolute value after replacement
\[
             C\beta R\big(L^{-1}N_I+\sqrt{N_I D_I}\big).            \tag{24}
\]
In detail, the total variation of \(Q(\xi_t,\xi_t)\) on the interval is \(\le C\sqrt{N_I D_I}\) by bilinearity. Its terminal value has norm at most the average norm plus this variation. This proves (24), even with arbitrary zeros on pinned coordinates. Each edge is counted a bounded number of times. Absorb the mixed term into an arbitrarily small fixed fraction of the positive difference form in (23), paying \(C'\beta R^2\sum N_I\).

The observation Hessian is at least \(c s_{e,t}\) at observed links by (21) and the small cube radii. It works also with the incomplete coverage in (15), because for one column
\[
             N_I\le (2/s)\sum_{t\in I}s_{e,t}|\xi_t|^2+2L^2 D_I .
\]
Compare every value to each measured one by telescoping, average with weights \(s_{e,t}/(sL)\), and sum. Thus the remaining positive temporal and observation terms control \(cs\sum N_I\). By (14)
\[
              \beta R^2+\sqrt\beta\,R\eta+\beta R/L+1=o(s).
\]
These errors include any bounded Jacobian Hessian. This proves the lower bound in (22). The row and derivative bounds follow directly from bounded incidence, smoothness on the cubes, and \(s_{e,t}\le sL=O(\beta)\). This proves the claim.

### A finite-range comparison on cubes

**PROVED.** I include the analytic comparison to specify which uniformity in pins is needed. This is the Euclidean interval version of D 3750–3793. If a smooth density \(e^{-V_*}/Z_*\) on a product of real intervals has Hessian \(\ge\lambda>0\), absolute row sums \(\le B_0\) and fixed interaction range, then for \(C^1\) functions \(F,G\) with gradients supported on coordinate sets \(S,T\),
\[
        |\operatorname{Cov}(F,G)|
          \le (2/\lambda)\|\nabla F\|_2\|\nabla G\|_2
               \exp[-c\sqrt{\lambda/B_0}\,d(S,T)].                 \tag{25}
\]
The distance is in lattice steps, allowing several coordinates at the same site, and \(c\) can depend on the fixed range.

Use \(L_i=\partial_i^2-(\partial_i V_*)\partial_i,\ \mathcal L=\sum L_i\). For a finite product cosine expansion \(u\) with Neumann boundary, integration by parts in the individual intervals gives
\[
 \int (L_i u)(L_j u)
     =\int \big[(\partial_{ij}u)^2+(\partial_{ij}V_*)\partial_i u\,\partial_j u\big].
\]
All integrals here use the weighted probability. For \(i=j\) the boundary term has \(\partial_i u=0\) there, and for \(i\ne j\) the \(j\)-normal derivative of \(\partial_i u\) vanishes at the \(j\)-boundary. Put \(a_i=\exp(\rho d(i,S))\), \(\rho=c\sqrt{\lambda/B_0}\). Multiply by \(a_i^2\) and sum. On symmetrizing in the variables \(a_i\partial_i u\), each Hessian entry acquires the factor \(\cosh(\log(a_i/a_j))=1+O(\rho^2)\) within the fixed range. The absolute row bound gives
\[
           \int(\sum a_i^2 L_i u)\mathcal L u
                     \ge(\lambda/2)\int\sum a_i^2|\partial_i u|^2.
\]
It applies to the weak Neumann solution of \(-\mathcal L u=F-\mathbb EF\). Indeed at each fixed finite model the density is bounded above and away from zero. The ordinary product Poincaré inequality follows by cosine series, and comparison gives a finite weighted one. Hilbert space representation in the mean-zero \(H^1\) gradient norm gives the weak solution. Testing with the density removed gives the ordinary weak Neumann equation with right side \(F-\mathbb EF-\nabla V_*\cdot\nabla u\) in unweighted \(L^2\). Testing on the product cosines shows convergence of finite expansions with all individual \(\partial_i^2\) in \(L^2\), since each nonnegative frequency square is bounded by their sum. First derivatives converge by integration by parts. This justifies the inequality and weighted integrations by parts for the weak solution. Its left side is \(\int\sum a_i^2\partial_i u\,\partial_i F\). Since \(a_i=1\) on \(S\), we get \(\|a\nabla u\|_2\le(2/\lambda)\|\nabla F\|_2\). Pair with \(\nabla G\) to obtain (25).


### Exceptional cells and the information bound

**PROVED.** Let \(A\) be the central step in one collar, \(E\) its exterior including the two end slices, and \(Z\) the data of just that collar. Choose the retained frame on the lower slice of the mark. These variables can be realized on one common Wilson sample by fixing a forest of temporal links, independently in the two collars. Given the forest links this changes all remaining Haar variables by translations and preserves product Haar. In particular the central variables have the stipulated joint law in the two-step experiment. Exterior variables below may include the other collar and all its readings, generated independently given its links.

We claim
\[
   \mathbb E\, d_{\rm TV}\big(\mathcal L(A,E\mid Z),\,
                    \mathcal L(A\mid Z)\otimes\mathcal L(E\mid Z)\big)
                                  =o(n^{-D})\quad(D>0).           \tag{26}
\]
For the comparison sample a pair conditional on \(Z\). Fix also the ordered exteriors, all interior midpoints and the restriction bits above. In the interior compare this pair law to the law with the two exteriors exchanged. The latter is its image by \(v\mapsto-v\) simultaneously. All mark constraints in the interior after this conditioning are products of the indicated cubes or their complements in the coordinate balls. The additional tests on midpoints and \(Z\) are already determined. The only interactions have bounded range. To avoid discussing midpoints involving the end slices one can keep the two end intervals in the ordered exteriors, enlarging \(E\) and then projecting.

Here are details of a disagreement coupling, following the exploration in D 8341–8364. Use cells of side lengths between \(b\) and \(2b\), with \(b=L\lceil\eta^2\rceil\), in lattice units. Choose time cells to be unions of whole \(L\)-intervals. Integer tilings of this size exist for large \(n\) by distributing any remainder, in units of whole intervals in time. Use maximum distance of cell indices with spatial wrapping. Treat a fixed number of end layers as exterior seeds of possible disagreement. A cell is defective if a local test fails anywhere within four cell layers of it. Work far enough from the ends that these tests are inside the collar, by including a sufficient fixed number of layers among the seeds. If necessary condition also on the ordered seeds before exchanging the exteriors. This is consistent with leaving the midpoints and sign-invariant bits unchanged.

For a nondefective cell with no differing assignments in its immediately surrounding cell layer, its two conditional marginals can be coupled with failure probability at most \(\exp(-c\eta^2)\), uniformly in earlier assigned whole cells. To see this, temporarily fix the exterior of the cell and its one-cell layer, respecting all earlier assignments. Free coordinates inside are on cubes, and previously fixed pins in this layer are identical. The surrounding good cells allow (22) for every pin choice and for interpolation between any two temporary exteriors. For a central event integrate its indicator over the free coordinates of the cell conditional on the rest. The resulting function \(F\) on the full free domain is the same for both costs and their interpolation. Its derivatives, supported just outside the cell, are conditional covariances with cost derivatives, hence polynomially bounded in \(\beta\) even for a measurable event. The derivative of the interpolated expectation is minus the covariance with the difference of costs. The gradient of the difference is supported at the outer rim, at distance at least \(b-O(1)\) from the gradient of \(F\), with norm bounded by a polynomial in \(\beta\). Apply (25) and integrate in the interpolation parameter. The resulting variation bound is
\[
                  C\beta^C e^{-c b\sqrt{s/\beta}}\le e^{-c'\eta^2}.
\]
If no free average is needed the event was already decided by the common assignments. Mixtures over the temporary exteriors preserve the uniform comparison. In particular no future exposure decisions must be conditioned upon.

Starting with the seeds, select an unassigned cell at index distance exactly two from the possible-disagreement set by a fixed rule. All assignments within distance one of it agree, by construction. In a defective cell couple arbitrarily and add the cell to the set. Otherwise use a preassigned independent Bernoulli permission of probability \(\exp(-c'\eta^2)\) for this cell, independent of all the fixed data and marks. With no permission use the common part of the two conditional marginals, scaled to mass one minus that probability before normalization. With permission use residual marginals and add the cell to the set, whether or not the values happened to agree. Such a coupling exists by the variation bound. The procedure samples the correct marginals even though the exploration is adaptive. Conditional on the history at a choice, the fresh permission has its original distribution, and the conditional marginal sampled on either side is exactly the target one given its own previous assignments. The conditional expectation of any final test under that marginal, evaluated at the assignments so far, is therefore a martingale. At termination all cells at distance two are assigned and matched. The unassigned cells at greater distance can be sampled identically by finite range, since a single factor meets only cells at index distance at most one. This also shows why no global convexity on the defective cells was needed.

Among \(k\) specified distinct cells one can retain at least \(c k\) having disjoint enlarged neighborhoods by greedy removal of a bounded number each time. For these, the simultaneous failure estimates after (21) apply to defects, and the permission coins are independent. Summing over choices of which failures are defects gives probability \(\le C e^{-c k\eta^2}\) that all the specified cells are defective or have permission. For a possible disagreement to reach the mark or its immediate neighbor layer there must be a path of distinct such cells with steps at most two from near the seeds, of length at least \(cJ/\lceil\eta^2\rceil\). Retain just a prefix of that order. There are at most \(C V C_1^k\) paths of length \(k\). Since \(J\) is of order \(\eta\log n\), the total probability is \(o(n^{-D})\) for every fixed \(D\). The bound uses the distribution of the marks in the original two-copy experiment, which suffices since the extra conditioning and swaps do not change the marks. On the good outcome the central readings coincide in the original and exchanged comparisons. Pairing each with the same original first exterior compares the first central reading to the second central reading paired with that first exterior. Averaging proves (26).

To pass to information, conditional on \(Z\) the full negative log density has oscillation bounded by
\[
                 C\beta V+2\sum_{e,t}\sqrt{s_{e,t}}\,|Z_{e,t}|.
\]
This has \(L^2\) norm bounded by a polynomial in \(n\), since \(s_{e,t}\le sL\) and the noises have fixed second moment per link. The symmetrized divergence argument of (4) with this random bound, Cauchy–Schwarz and (26) show that \(I(A;E\mid Z)=o(n^{-D})\) for every \(D\). The chain rule used for (4) now works with \(D_X,D_Y\) in place of the exact walls. The upper bound in (16) follows by strip restriction as in (13). For that restriction one can first take the complete un-gauged strip with temporal links, then form its frame and generate its observations locally. The earlier-count assertion follows from the proof after (13), retaining the lower slice in each central step. This proves (16).

**PROVED — a link-covariance consequence.** In the equal-power collar let \(m_c=3l^3 JL\), and use independent uniform powers in \([0,s]\) on the respective lists. Write \(\widetilde C_{ij}\) for the posterior scalar covariance for uniform indices, in the common frame of each collar. Then
\[
                         B\le 8s^2 m_c^2\,\mathbb E\widetilde C_{ij}^2
                                             +o(1).               \tag{27}
\]
For one measured slice per interval replace \(s,m_c\) by \(sL,3l^3J\). This follows from (16) using the Gaussian differentiation formula cited in R 1737. Its symmetry step applies since a site rotation is still available at each spatial vertex of each collar, acting at all times there, independently of the rotations on the other collar. It permutes the four components up to signs by quaternion multiplication. In the sparse version indices run only over measured links.

**ARGUED — distinction between the bounds and the target.** The collar endpoints can be reached with a vanishing fraction of the original maximum power per measured link. Their total power summed across a column is larger. The unsuppressed cost in (27) is information **between the two records**, which is not an error in (26). In particular posterior independence of the central steps conditional on enough data cannot be used to conclude that the data themselves are independent.


## A part of the original power integral that tends to zero

**PROVED below.** Return to exactly the two marked steps, powers and links of (65). If
\[
                   a_0=o(\beta^{3/2}m^{-1/2}),
\]
then the contribution to \(B\) from \(\min(a,b)\le a_0\) tends to zero. The multiplier \(32\beta^2m^2\) is included. This is a statement on the matched lattices, uniform in the two-stage limit at each fixed shape. Its power range still shrinks to zero. I will use the following local estimate, which also concerns conditioning on **all** distant raw links.

### A plaquette against an arbitrary exterior

**PROVED.** Let \(f\) be a specified elementary plaquette and \(\mathcal E\) the links outside a lattice box of radius \(C\beta^{1/8}\) centered at it, with \(C\) sufficiently large. For any fixed \(1\le q<\infty\),
\[
             \big\|\mathbb E[\beta q_f\mid\mathcal E]
                           -\mathbb E[\beta q_f]\big\|_q
                        \le C_q \beta^{-1/2}.                      \tag{28}
\]
The left norm uses the Wilson probability of the conditioning, not a supremum over exterior assignments. The mechanism is to telescope squares of spatially and temporally averaged curvature using both the lattice integration-by-parts equation and the cube identity. Estimate (17) supplies a bound on the final average and on the test in the nonlinear error at **each** scale.

Relabel axes so the tested plane is \(0,1\), and put its base at the origin. In a box large enough for the proof use the tree frames \(g_x\) given by transporting from zero to \(x\) along the coordinate directions in order \(0,1,2,3\), with signed coordinate steps. Thus \(\bar U_{xy}=g_x U_{xy}g_y^{-1}\) and
\[
              B_p=\sqrt\beta\,\operatorname{Im}(\bar U_p)
\]
is an imaginary quaternion at the root, for the positive oriented plaquette \(p\) starting at its specified lattice base. This \(B_p\) with a plaquette subscript is a local vector, distinct from the scalar target \(B\). At all distances \(\le C_3 r\), \(1\le r\le C_4\beta^{1/8}\), one has
\[
 \|\bar U_e-1\|_q\le C_q\sqrt{r/\beta},\qquad
 \|\sqrt\beta\,|\bar U_p-1|\|_q\le C_q.                            \tag{29}
\]
The second bound is (5). For the first, a rectangle of width one and length \(k\) has holonomy chord of \(L^q\) norm at most \(C_q\sqrt{k/\beta}\). In axial gauge in its long direction it is the chord between two links, and the difference telescopes in (17) with deterministic component shifts. This gives Gaussian tails at that scale by exponential Markov. To compare a link to its tree value, move the link back along each later coordinate in reverse order, using one such rectangle per later coordinate. At the end it is on the tree. The chord triangle inequality proves (29), also for signed displacements.

We need a sharper estimate than (29) for an average. If \(h\) is supported on plaquettes of orientation \(0,1\) in this box with \(\|h\|_\infty\le C r^{-4}\), set \(B(h)=\sum_p h_p B_p\). Then
\[
                         \|B(h)\|_q\le C_q(r^{-2}+r/\sqrt\beta).
                                                                    \tag{30}
\]
Use temporal gauge on the chart, with the closing seam outside it. This does not change the norm of the sum, since the prescribed root transports make it covariant only by one common rotation. The root time path is now identity. At a join write \(x_e,y_e\) for lower and upper links. In a time slice the tree runs in directions \(1,2,3\) in this order. Direction-1 edges used by the tree occupy just one line, so over the box and times their contribution to the sum in (30) is \(O_q(r^{-2})\) by (29). Here \(O_q\) denotes an \(L^q\) bound.

For the other edges \(e=zw\) compare \(B_{0,1}\) to
\[
              \sqrt\beta\,\operatorname{Im}
                                      [g_z(y_e-x_e)g_w^{-1}] .
\]
Indeed \(\bar U_p-1=g_z(y_e-x_e)g_w^{-1}\bar U_e^{-1}\) at that join. Omitting \(\bar U_e^{-1}\) costs \(O_q(\sqrt{r/\beta})\) by Hölder and (29). In the two frame paths replace the spatial tree links by the normalized Gaussian observations of (17) on those tree slots. Each replacement costs \(O_q(\beta^{-1/2})\) by (5) and Gaussian moments, including for inverses, and hence the extra error per scaled expression is \(O_q(r/\sqrt\beta)\) by Hölder. The \(\ell^1\) sum of \(|h_p|\) is bounded. Crucially the directions now multiplying \(y_e-x_e\) in each component depend only on the auxiliary tree slots of that join, and **all joins use the same root axes in temporal gauge**. Thus (17) applied to the whole weighted sum gives a sub-Gaussian tail with constant prefactor and variance parameter \(\sum_p h_p^2\le C r^{-4}\) after the \(\sqrt\beta\) scaling. This proves (30). The estimate does not require independent true increments.

**PROVED — deterministic tests for telescoping.** Use real lattice cochains on \(\mathbb Z^4\), one entry per increasing coordinate tuple at each base. Let \(d\) be the exterior forward difference with usual signs and \(d^*\) its counting-measure adjoint. Write \(k\) for the unit cochain of the tested plaquette. We use \(k_0=k\), then \(k_r\) for dyadic \(r\ge1\) with the support and size for \(h\) in (30). There are scalar 1- and 3-cochains \(y_r,z_r\) in the same order of box with
\[
                k_r-k_{2r}=d y_r+d^* z_r,\qquad
                          \|y_r\|_1+\|z_r\|_1\le C r .            \tag{31}
\]
The initial difference \(k_0-k_1\) uses size one.

Here is a construction. The Laplacian \(d d^*+d^*d\) is componentwise with symbol \(\lambda(\theta)=\sum_\mu |e^{i\theta_\mu}-1|^2\) by the exterior and interior product relation. Let \(G\) be the inverse Fourier coefficient array of \(1/\lambda\), which is integrable. It satisfies \(|G(x)|\le C(1+|x|)^{-2}\), \(|\nabla G(x)|\le C(1+|x|)^{-3}\) for first unit differences. To see this, partition frequencies near zero by differences of dilated smooth cutoffs. On an annulus of radius \(\rho\) the symbol with \(j=0,1\) difference factors has derivatives of order \(a\) bounded by \(C_a\rho^{-2+j-a}\), by the quadratic lower bound and product rule. Integration by parts in the largest spatial component gives a bound \(C\rho^{2+j}(1+\rho |x|)^{-5}\) per annulus, summable as stated. The smooth remainder is handled by the same integrations away from zero.

Take \(P_r\) to have just the \(0,1\) component \(\chi(x/r)G(x)\) for a fixed smooth compactly supported cutoff equal to one near zero. Set \(P_0=0,\ k_r=k-(d d^*+d^*d)P_r\). The scalar Laplacian of \(G\) is the unit point mass. The difference product formula, the first derivative bound above and the second differences of the cutoff give the size \(C r^{-4}\) for \(k_r\) on its annulus and zero elsewhere, enlarging constants for small \(r\). Use \(y_r=d^*(P_{2r}-P_r),\ z_r=d(P_{2r}-P_r)\); the first differences here are \(O(r^{-3})\) on \(O(r^4)\) sites. This proves (31) and the initial assertion.

**PROVED — the local equations.** The ordinary cube difference of \(B_p\) on the chart has
\[
                              \|(dB)_c\|_q\le C_q\sqrt{r/\beta}.
                                                                    \tag{32}
\]
Indeed the six plaquette products, transported to one vertex along cube edges and given boundary orientations, have a product equal to one in an appropriate order. For an explicit verification take all six positive three-step paths between opposite cube corners, visiting permutations in cyclic order by adjacent transpositions (the orders \(ijk,jik,jki,kji,kij,ikj\) and back to \(ijk\)). Multiply each path by the inverse of the next. The product telescopes, and each ratio is one face or its inverse conjugated by the common prefix. The signs agree up to overall reversal with the exterior difference. In the tree frames a transport of bounded length changes a face deviation by \(O_q(\sqrt{r/\beta}\,\beta^{-1/2})\) by (29), using Hölder. Expanding the product around identity costs \(O_q(1/\beta)\) for the terms with at least two deviations. Take the scaled imaginary part to obtain (32).

For a positive link \(e\) at \(x\), vary by left multiplication in its tree frame along a unit imaginary basis vector \(a\), with derivative \(D_e^a\) on the actual links before any gauge fixing. This direction is divergence free for Haar. If the path to \(x\) does not contain \(e\), its frame is independent of that link. If it does, the last step is the reversed \(e\); the variation becomes right multiplication in the frame of the other endpoint independent of \(e\). In differentiating a transported face, a derivative of its base frame costs \(O_q(1)\) in the scaled imaginary part because it acts by a commutator, the path uses the edge at most once, and \(\sqrt\beta|\bar U_p-1|\) has bounded moments. The direct derivative of a face containing \(e\) is the oriented insertion of \(a\), conjugated by a bounded-length frame path. Consequently for the log weight \(\mathcal S=-\beta\sum q_p\), in the relevant chart,
\[
 \begin{split}
 -\beta^{-1/2}D_e^a\mathcal S
       &=\langle (d^* B)_e,a\rangle+O_q(\sqrt{r/\beta}),\\
 \beta^{-1/2}D_e^a B(h)
       &=(d^*h)_e a+O_q(\sqrt{r/\beta}) \qquad(\|h\|_1\le C).
 \end{split}                                                       \tag{33}
\]
For the first line the cost derivative on a face is its imaginary part paired with the inserted generator, with sign positive on a positively traversed link. Replacing this generator by its tree-frame value costs a factor \(O_q(\sqrt{r/\beta})\) against a bounded-moment scaled face by (29). For the second line approximate the short products beside each direct insertion by identity using (29), and sum the base-frame errors with \(|h_p|\). This derivation only needs the generators in the three-dimensional imaginary quaternion space. In particular it does not require differentiating a choice of logarithm near the antipode.

Apply conditional Haar integration by parts in (33) with test \(\langle B(h),a\rangle\), \(h=k_r+k_{2r}\). All varied links are strictly inside the omitted box if the largest scale is chosen as below. Sum over \(a\) and multiply by \(y_r(e)\). Use (32) for \(z_r\) and (31) for the difference of the two fields. This gives
\[
 \left\|\mathbb E\!\left[ |B(k_r)|^2-|B(k_{2r})|^2
                                \ \middle|\ \mathcal E\right]
              -3\langle d y_r,h\rangle\right\|_q
       \le C_q\sqrt{r/\beta}
                   \left(1+r\big(r^{-2}+r/\sqrt\beta\big)\right).   \tag{34a}
\]
In using the second line of (33) there is in fact a better bound on the **first term** on the right. The short-product error of that line before summing over \(e\) is bounded by
\[
       C_q\sqrt{r/\beta}\sum_{p\ni e}|h_p|.
\]
All base-frame commutator derivatives in the traced expression
\(\sum_a\langle D_e^a B(h),a\rangle\) vanish. At an occurrence of the varied link in a tree path, the derivative of the path times its inverse in the root frame is \(a\) or \(-a\), by the prefix property of the paths; a commutator with \(a\) is orthogonal to \(a\). Thus summation with \(|y_r(e)|\) costs at most \(C_q r^{-3}\sqrt{r/\beta}\) since \(\|h\|_\infty\le Cr^{-4}\). For the other errors the factor \(r(r^{-2}+r/\sqrt\beta)\) follows from (30)–(33), conditional Jensen and Hölder with doubled exponents on the unconditioned law. This also justifies (34a) with the stated coarser first term. In particular
\[
 \left\|\mathbb E\!\left[ |B(k_r)|^2-|B(k_{2r})|^2
                            \ \middle|\ \mathcal E\right]
                    -3\langle d y_r,h\rangle\right\|_q
       \le C_q\big(\beta^{-1/2} r^{-1/2}+r^{5/2}/\beta\big).        \tag{34}
\]
For the initial step the right side at \(r=1\) works by (29) and the size-one version of (31).

Sum (34) up to a last dyadic scale \(r_*\asymp\beta^{1/8}\). The errors sum to \(O_q(\beta^{-1/2})\) by geometric summation. The square of the final average is \(O_q(\beta^{-1/2})\) by (30). The deterministic sums in (34) cancel on subtracting the unconditional estimate. Finally \(|B(k)|^2=\beta(2q_f-q_f^2)\), with \(\beta q_f^2=O_q(\beta^{-1})\) by (5). This proves (28).


### Returning to the same two scalar covariance readings

**PROVED.** With the original \(m\) links, let \(J(a)=I(Z_a;Y)\) where \(Y\) is the exact opposite list and the single collar here is just the step of (64). The Gaussian derivative identity gives
\[
 J'(a)=\tfrac12\sum_i\mathbb E
       |\mathbb E[X_i\mid Z_a,Y]-\mathbb E[X_i\mid Z_a]|^2 .        \tag{35}
\]
For instance this follows by subtracting the two scalar entropy derivatives for \(X+\xi/\sqrt a\), with and without conditioning on \(Y\), as in D 19991. In detail the densities solve the heat equation at time \(1/a\) with generator \(\Delta/2\). Integration by parts gives the entropy derivative in heat time as half the mean squared score. The conditional scores average to the unconditional score given the output, and the scores equal \(a\) times posterior mean minus \(a\) times output. Changing time gives (35). All operations at fixed dimension and positive times use Gaussian tails and compact signals. Also \(J(0)=0\) by the bound \(am/2\) against pure noise.

Let \(i'\) be the corresponding link on the other face of the **same** marked step and \(q_i=1-X_i\cdot X_{i'}\). This is precisely the incidence plaquette deficit in (28). For \(\mathcal H=(Z_a,Y)\) or \(Z_a\) alone we have for \(0\le a\le1\)
\[
 \mathbb E[X_i\mid\mathcal H]
     =\frac{\sqrt a}{4}
                \left(Z_{a,i}+Z_{a,i'}\big(1-\mathbb E[q_i\mid\mathcal H]\big)\right)
                    +\mathcal R_i,\qquad \|\mathcal R_i\|_2\le C a .
 \tag{36}
\]
Indeed average over the two independent residual site gauges of this link. Only the data terms incident to these two sites enter the group integration. Conditional on a field orbit, the reweighting is \(\exp(\tau L)\) at \(\tau=\sqrt a\), with \(|L|\le\sum_{\rm incident}|Z_{a,k}|\). Equivalently one may use the normalized reweighted group mean inside the posterior expectation, by invariance of the original measure under the group and integration over its Haar probability. Its second derivative in \(\tau\) has norm at most \(C\sup |L|^2\) by differentiating the normalized mean. At zero the mean vanishes. In the first derivative only \(i,i'\) survive, since changing sign at an unpaired endpoint kills the other terms. Joint left and right Haar multiplication sends a pair \(x,y\) of quaternions to a pair with mean outer product \((x\cdot y)1_4/4\). Indeed this product average commutes with all left and right multiplications, hence is real scalar (a commuting map is determined by the image of one, which is central), and its trace is \(x\cdot y\). This proves the displayed terms. The number of incident slots is bounded absolutely and their fourth moments are uniformly bounded, proving the remainder assertion. The orbit averages at the opposite step are unaffected.

Set \(N_{\rm loc}=C(1+\beta^{1/8})^3\). Remove for the moment those at most \(N_{\rm loc}\) observations at the step whose raw stencils meet the box of (28). Then for either choice of \(\mathcal H\) the conditional mean of \(q_i\) given the remaining data differs from its unconditional mean by \(O_4(\beta^{-3/2})\) by (28) and conditional Jensen. The opposite list is outside the box. Restoring the local observations changes this conditional mean by at most \(C(a N_{\rm loc})^{1/4}\) in \(L^4\). In fact the conditional information from the restored observations about the entire field is \(\le a N_{\rm loc}/2\) by comparison with independent standard Gaussians, since the noises are fresh and all signals are unit length. For a bounded variable the squared change of conditional mean is bounded in expectation by a constant times this information. One proof compares posterior and previous densities \(f,g\) by Cauchy–Schwarz on \((\sqrt f-\sqrt g)(\sqrt f+\sqrt g)\), using \(\int(\sqrt f-\sqrt g)^2\le \int f\log(f/g)\) from \(-\log v\ge1-v\) applied to \(\sqrt{g/f}\). The integrand of the fourth moment of the change costs only a bounded factor more than that of the second.

In (36) use Hölder with the fourth moment of \(Z_{a,i'}\), subtract, and apply (35). This yields
\[
          J(A)\le C m\left(A^2\beta^{-3}
                          +A^{5/2}N_{\rm loc}^{1/2}+A^3\right)
                                  \qquad(0\le A\le1).              \tag{37}
\]
By the same Gaussian identity used for (65) in R 1737, integration on the rectangle \([0,A]\times[0,2\beta]\) of powers, with the original normalization, gives the information at that corner, at most \(J(A)\) by data processing. The exchanged rectangle obeys the same bound. The integrand is nonnegative. Thus
\[
 \boxed{\quad 32\beta^2m^2\,
       \mathbb E\!\left[C_{ij}^2\,{\bf1}_{\{\min(a,b)\le A\}}\right]
              \le C m\left(A^2\beta^{-3}
                          +A^{5/2}N_{\rm loc}^{1/2}+A^3\right).\quad} \tag{38}
\]
The asserted negligibility follows because a fixed power of \(\beta\) is subpolynomial in \(m\). This is an absolute bound on a part of (65). It uses the square rather than an averaged signed covariance.


## A larger part of (65) using the actual construction

**PROVED below from the indicated additional inputs.** Take a matched Run as in D and the heat bound (H) below. For every fixed \(\alpha>3/4\) the part of (65) with \(\min(a,b)\le n^{-\alpha}\) tends to zero. The conclusion is uniform on the refining tails at fixed \(u,p\), also when conditioning on the *exact* other list in the information upper bound. It saves a power of the mesh compared with (38). The mechanism is dilution of individual signed marks by the source estimates of the construction, nested reflection bounds at different distances **in the same product**, and an orthogonal expansion of the joint Gaussian output density. Only the heat cost of macroscopic strips is needed. The claim here remains conditional on the sources. In particular I do not infer (H) from the public MatchedRun fields.

**CHECKED by the row 2474 assistant.** N below is the directory lean/YM of the November source at [c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), in _out/dl/november/src. The archive SHA-256 agrees with D 8410. All 37,673 entries in the release manifest verified, log _out/scratch/november-manifest.log. I use statements as citations, without building that project.

**CITED — inputs.** Use the Run and family of N/FullVolume/Cross.lean 30–54,65–75, with Makes, tabs, scrim and fridge on that very family. For the identification and schedule see D 8410–8425,9851–9863. Write \(h_j\) for the level spacing, \(\ell_j=\log(1/h_j)\), \(\Delta=h_N\) for the final mesh, and \(P\) for the supplied physical period. Thus \(n\asymp\Delta^{-1}\) at fixed shape. We use \(\ell_{j+1}/\ell_j\to1\), \(h_j/h_{j+1}\) integral and at least three, and \(P/h_j\) even. See D 30343–30353 for the scale selection, N/Lattice/Scale.lean at the definition of scale (108), N/Cells/Packing.lean 19–41 for the tilings. I take as a separate hypothesis that for some \(q_*>0\) and \(K<\infty\),
\[
          \log M(T;L_1,L_2,L_3)\le K L_1 L_2 L_3
                 \qquad (T,L_i\ge q_*),                         \tag{H}
\]
with **physical** lengths on the mesh, at the actual coupling, including during changes of shape. Use \(q_*\) small enough compared with \(u\), as specified below. D 8990–8998,9025–9040 gives this claim on its matched choice for one lower length, sufficient at large \(u\). D 17284–17293 gives it for each fixed positive lower length on the further choice there. Both are citations to the unrefereed draft. We do not need the constant to be small. In (H) all axial transfers during a shape change are ordinary Wilson transfers.

### A source estimate for a moving chamber

**PROVED from the cited source statements.** Let \(F\) be a fixed polynomial in the fundamental matrix elements and their conjugates on a fixed finite stencil, invariant under site gauges. At a chamber of physical side \(h_j\) on the reference cube, use the centered signed root \(r_j\) of D (599) with one copy per chamber. For a *single* scalar \(c_F\) depending on the final parameters but independent of \(j\),
\[
              r_j(F-c_F)\le
                \exp\{-(3+\gamma)(\ell_N-\ell_j)+o(\ell_N)\},
              \qquad \gamma=1/8,                                \tag{39}
\]
if \(j\to\infty\) with \(\ell_j/\ell_N\) in a fixed compact subinterval of \((0,1)\). In particular we can take finitely many such sequences simultaneously. We will need just the single face \(F=q_f\), in finitely many orientations. For real \(F\) take the real part of \(c_F\), by triangle inequality for the root and conjugation. If the center for a reflected orientation changes, one can reflect the whole estimate with its center.

Here are details obtaining the moving-scale assertion. They matter since an estimate only for every **fixed** \(j\) after refinement would not suffice for the use below. Use the trial \(F_N=\Delta^{-3}F\), with its literal translates at every site, at degree \(d=3\).

* In N/FullVolume/Hits.lean 30–49 the conditions Stencil and Tucked hold. The first follows from the fixed local polynomial, with continuity. For the second the unpriced function is exactly \(F\), by N/Push/RELAY_DIFFERENCE/{Matching.lean 26, RawTop.lean 22–30}. In N/RG/Masks.lean 126–143,155–166 the conditions for Regular are locality, measurability, invariance and the indicated ordinary smoothness and derivatives, which follow from finite products and the matrix exponential. For the directional supremum let \(L,D_0\) be the order and power in the budget point. Every allowed direction on the stencil has norm at most \(C^{D_0}\) since the threshold is at most one and its separation from the origin bounded. In \(s\) iterated left derivatives each successive generator can be put at one of a fixed number of matrix occurrences per monomial. Products and inverse products have the same type of bound by unitarity. Thus the supremum for \(s\le L\) costs at most \(C^{1+L D_0}\), with \(D_0\ge2\). This is subpower in \(\Delta^{-1}\) by the shifts clause of fridge, N/MergeProof/Portions.lean 16–21, N/Push/RELAY_DIFFERENCE/RawTop.lean 53,220 and N/FullVolume/Sluggish.lean 13–19,37–42,98,122–127 (use a fixed power of the jump). The all-configuration bound on \(F\) is constant.
* Apply N/FullVolume/Forward.lean 15–16, newPersist, with the inputs of N/FullVolume/Paid.lean 47–49, prepared_rows. This gives the Cream hypothesis of readyCoin with \(E_{N,P}=\exp(o(\ell_N))\) as an upper bound on the positive expense. The mesh quantifier here means all sufficiently fine \(N\) uniformly in the supplied period index. Use the **intermediate bound** in Paid.lean 35–46, just before specializing to fixed scales. More explicitly, apply N/MergeProof/Biscuit.lean 38–57, pudding, to this Cream at the given final parameters. Its one vector \(v\) gives simultaneously for \(k<N,\ k\ge\operatorname{ref}(3)\) and every opening from \(j\) to \(k\), taking the identity motion,
\[
 r_j(O_3(v)-F_N)
    \le {\rm stakes}(j,k)\,h_k^{-3}
          \big({\rm fly}(3,k)/4\big)^{-1}
             E_{N,P}\exp\{-\gamma(\ell_N-\ell_k)\}.               \tag{40}
\]
Here \(O_3\) is the calibrated literal insertion, not a continuum field. The factors are cider in Biscuit.lean 49 and flight in N/Push/RELAY_DIFFERENCE/Rates.lean 31, with gamma in Estimate.lean 68. The conversion using the norm of alto is also given in N/Integration/WilsonSignedReportPrice.lean 15–18,31–37,90–96.
* Take \(k={\rm Stock.Tabs.chosen}(1,j)\) as in that file, lines 38–63. It opens by N/Overlay/Prior.lean 61–64. We have \(\ell_j/\ell_k\to1\) by N/OPE/Prices/Stock.lean 27–50, hence \(k<N\) eventually. The product of stakes and the reciprocal fly factor in (40) is \(\le e^{o(\ell_k)}\) by calendar in WilsonSignedReportPrice.lean 38–63. This use of a root at the finer cutoff has no hidden choice of a subsequent refining tail depending on \(j\).
* The degree-three coefficient space is one dimensional. Indeed, by N/Labels/Polynomial.lean 38–53,97–109 the jet coordinates have weights at least two. Through weight three an invariant polynomial is a constant plus a linear functional. Haar averaging conjugation on each jet gives zero. The Taylor components take values in the Lie algebra with the adjoint action, N/Labels/Jet.lean 22–41,58–64, and the adjoint has no invariant vector by simplicity. Thus the invariant linear part is zero. The frame is a basis starting with the unit by N/Labels/Basis.lean 50–57, Reference.lean 17–28. Its calibrated reference unit gives exactly one as a function by N/Source/Construction.lean 35–44,61–63,116–118 and N/Source/Insertion.lean 82,121–130. Consequently \(\Delta^3 O_3(v)\) is a scalar. Multiplying (40) by \(\Delta^3\) proves (39).

The root here is the power \(1/\#\mathrm{cells}\) of the absolute expectation of the product of the reflected copies, with complex conjugation for each reflection. It never puts absolute values inside this product. We use N/Push/RELAY_DIFFERENCE/Placement.lean 228–240, offset, in exactly the following form. On the same reference cube, a coarser tiling, also with **site** seams, can use the bound at \(j\) if \(h_j\) divides its width and the translated center has at least \(3h_j\) clearance in every direction. The hypotheses use N/Cells/Packing.lean 29–41,76–79 and the interior of the centered mark. For fixed stencils the latter holds here since \(h_j/\Delta\) tends to infinity. The ordinary root product and triangle estimates for such interior functions are N/Cells/Chess.lean 79–110. Below I also give the site-seam argument for products which can touch chamber boundaries.


### Many distances in one product

**PROVED using (39) and (H).** In this section it suffices to have \(q_*\le u/100\), taking the supplied \(P\) sufficiently large. Index the pairs of corresponding links, one on each face, by the \(m/2\) directed positive spatial edges \(e\) on the lower face. The whole raw stencil of such a pair is the boundary of its temporal plaquette. Write \(\widehat q_e=q_e-\mathbb E_\mu q_e\), centered in the **destination** torus. For a subset \(S\) of the pairs let
\[
 D_e=\max\!\left(1,\min\!\left(n,\min_{g\in S-\{e\}}
               {\rm dist}_\infty(x_e,x_g)\right)\right)
\]
in spatial mesh steps, using distance on the section between bases, with inner minimum \(+\infty\) for a singleton. Let \(L\subset S\). For \(e\in S-L\) take arbitrary real continuous functions \(f_e\) of the four links of that pair's plaquette. Then for every \(\epsilon>0\),
\[
 \left\|\mathbb E_\mu\left[
       \prod_{e\in L}\widehat q_e\prod_{e\in S-L}f_e
                                    \,\middle|\, Y\right]\right\|_2
 \le C\, (C_\epsilon n^\epsilon)^{|L|}
              \prod_{e\in L} D_e^{-2}
              \prod_{e\in S-L}\|f_e\|_\infty.                      \tag{41}
\]
Constants outside the products may depend on the shape and (H), never on the number or arrangement of the marks. The same statement holds for a single marked step without conditioning. The exponent 2 is chosen for convenience. The strength needed below is square summability on a three-dimensional section.

**PROVED — reflection for the conditional norm.** Write \(A\) for all raw links of one step, and identify the raw links of the opposite step by time reflection. For functions of these steps let \(K\) be the corresponding conditional expectation operator on \(L^2(A)\). It is a self-adjoint contraction by reflection invariance and conditional Jensen. Also \(K\ge0\). Indeed if \(W_F\) is the raw one-step transfer with a test \(F\), the quadratic form is the trace of \(W_F T^{n/2-1}W_F^* T^{n/2-1}\) divided by the partition function, where \(T\) is the ordinary nonnegative Wilson transfer. This is a squared Hilbert–Schmidt norm divided by the partition function. Bounded tests suffice by density. In particular \(K^2\le K\). The square of the norm on the left of (41) is bounded by the expectation with the product at the first step and its reflected conjugate at the opposite one. Here one first enlarges the conditioning to all the raw opposite-step variables. This argument uses no inverse probability of a received signal.

**PROVED — moving a whole array, allowing unpriced factors at the cuts.** We give the argument for the above one or two layers. It is a variant of D 30240–30314. Use closed cubes with seams through the sites. A plaquette, including a plaquette on a seam, can be put wholly into one chamber, by assigning boundary factors to either incident interval on the tied axes. This is why we use site seams in transferring to the reference. The transverse links on any boundary slice are true common integration variables.

Choose a coarse width \(h=h_{j_0}\to0\) with \(h/\Delta\to\infty\), to be specified. On each spatial circle of length \(T_0\), take \(\lfloor(19/20)T_0/h\rfloor\) consecutive closed intervals of width \(h\), called retained intervals, and one leftover interval. Thus the leftover length is at least \(T_0/20\). A common integer translation can be made on each axis. In time choose one retained interval of width \(h\) around each marked step, so the mark is at least \(h/4\) from its ends, with complementary intervals making up the rest. Allow a longer or shorter central margin within that constraint. Write \({\cal A}\) for the set of products of retained intervals. For any product of the one-plaquette factors \(F_b\), including the reflected ones if present, let \(F_D\) denote the product assigned to \(D\in{\cal A}\). The cost of the estimate is
\[
 \left|\mathbb E_\mu\prod_b F_b\right|
       \le C\,
         \prod_{b\ {\rm outside}\ {\cal A}}\|F_b\|_\infty
         \prod_{D\in{\cal A}} r_{P,h}^{\rm site}(F_D).             \tag{42}
\]
Use root one for an empty cell. The time intervals and the spatial grid can be chosen independently. Here cells have the stated physical widths in all axes. The constant is uniform even when the number of occupied cells diverges.

To verify this, change one axis at a time. On an axis of length \(T_0\) take the transfer normalized by the top eigenvalue. Write \(M(t)\) for its trace at time \(t\). The transfer of any gap of length \(s\) with the assigned factors is bounded in absolute kernel by the free transfer of length \(s\) times their sup norms, since the Wilson integrand is nonnegative. The factors can use the endpoint fields. For even integer \(r\ge2\), raising the Schatten \(r\)-norm to power \(r\) and composing alternating kernels with their adjoints therefore costs at most \(M(rs)\) times the \(r\)-th power of those sup norms. For one gap one can use the trace norm bound by splitting the gap into two parts of lengths differing by at most one step and using the two Hilbert–Schmidt norms. This works with the actual insertions by the closed-cut convention. In time with two gaps use the two Hilbert–Schmidt norms directly. The resulting free times are all \(\ge q_*\) eventually. Thus trace Hölder bounds the normalized expectation by the product of the gap sup norms, a factor \(\le\exp(C V_\perp)\) by (H) for the current transverse physical volume \(V_\perp\), and the product of **operator** norms of the retained layers. The original trace denominator is at least one.

Each such layer \(W\) satisfies, with \(b_0=P/h\) even,
\[
            \|W\|^{b_0}\le {\rm Tr}(W^*W)^{b_0/2}
              = M(P)\,\mathcal R ,
\]
where \(\mathcal R\) is the normalized expectation with just that layer copied, alternating with its reflected conjugate on an axis of circumference \(P\). The factor from all \(M(P)\)'s after taking these roots has logarithm at most \(K V_\perp T_0/P\), by (H). The same procedure in the next direction applies to every resulting expectation. To see uniformity of all costs, after changing axes with original lengths \(T_i\) the sum of the outer powers is at most \(\prod_{\rm changed}(T_i/P)\). The new transverse volume includes one factor \(P\) for each changed axis. These cancel in the bound for each next logarithmic cost. Thus the total logarithmic cost is bounded at fixed shape, uniformly also as the supplied period grows. An original factor discarded in a later gap has been copied once per cell of each changed axis on its own branch, exactly compensating the outer powers. At the end the other factors appear in the fully reflected site arrays of (42). This proves the estimate, including for marks which are not themselves invariant under gauges. The transfer composition is just integration of the common slice variables with the spatial plaquette weights split into halves.

On the reference cube one can subdivide **independently in each parent chamber** into cells of any finer common level for that parent. The root of the product in the parent is at most the product of the children’s roots. In fact, tile with the parent and reflect the subdivision as well. On this whole tiling use trace Hölder with exponent equal to the even number of children’s widths in \(P\) along the axis, successively on each axis. Each trace of alternating layers is exactly the corresponding normalized array after cancellation of the unmarked partition function. Every factor in a closed child cube is allowed here by the same transfer formula. The copies of a child reflected with the parent have identical root by translating the array and interchanging its starting parity on each flipped axis. Taking the parent root removes the multiplicities of copied children. This proves the subdivision assertion and allows different stopping depths for different branches. At any leaf one can always bound its root by the sup norm. This nested use requires only the one volume comparison (42).

**PROVED — placement and the loss in the exponent.** Fix a small \(\delta>0\). At any fixed exponent \(0<t<1\) take the level first crossing \(\ell_j\ge (1-t)\ell_N\). Its width in steps is \(n^{t+o(1)}\). This follows from the successive-log ratio stated above. Use a finite grid of \(t\)'s spaced by \(\delta\) from near \(\delta\) up to \(1-\delta\), taking \(1/\delta\) integral for convenience. Take the largest width for (42). By (39), offset and (42) on just the single mark \(q_e-c_F\), choosing spatial and temporal intervals to center it, one obtains
\[
           |\mathbb E_\mu q_e-c_F|
              \le C n^{-(3+\gamma)(1-2\delta)+o(1)} .
\]
Here the root for \(1-2\delta\) applies in the chamber for \(1-\delta\). Thus on every site chamber for exponent \(t\ge 2\delta\), at centers with at least three times the next finer width of clearance, the root of \(\widehat q_e\) is at most
\[
                       C n^{-(3+\gamma)(t-\delta)+o(1)} .         \tag{43}
\]
For this use subadditivity also follows by expanding an array of a sum and applying the site product inequality to all terms. The input (39) is applied at the next finer width. The reference root of a constant is its modulus.

If \(\log_n D_e\ge4\delta\), assign the factor to a target level \(t\) with
\(\log_n D_e-2\delta\le t\le\log_n D_e-\delta\) on the grid. At that level its cell contains no other factor from the same or the opposite step, since the width is \(o(D_e)\). This refers to original positions inside each retained parent, before reflection. If the mark is inside a retained coarse cell and has the required clearance at its target level, use (43). In all other cases use the sup bound. These instructions apply simultaneously. In a branch with a successful singleton stop there. Subdivide all other branches as necessary, assigning every factor on a boundary once. No condition on the relative positions of the unpriced factors is needed.

For clarity, choose the common spatial translations uniformly among integer translates and choose the time origins independently for each retained time interval over the middle half permitted above, rounding in steps. Each spatial coordinate falls within retained intervals with probability \(19/20+o(1)\). The forbidden margins at the target level, counted over the retained intervals, have total relative length \(o(1)\), since consecutive grid widths have ratio \(n^{-\delta+o(1)}\) going from coarse to fine. The same margin estimate holds in time, where the coarsest level already has clearance and for every finer level the integer origin ranges over order \(h/\Delta\) choices. The estimates are uniform in positions and in the finite grid. Thus each eligible mark succeeds with probability at least \(3/4\) for all sufficiently fine meshes. No independence between marks is assumed.

Take logarithms of the product upper bounds from (42) and their subdivisions and average these **upper bounds on the logarithm** over the translations. Zero factors can be handled separately. Each designated mark then costs at most
\[
                 C n^{C'\delta+o(1)}D_e^{-2}
\]
after exponentiating, since \((3/4)(3+\gamma)>2\). For the short distances \(D_e<n^{4\delta}\) use the trivial bound and enlarge \(C'\). Taking \(\delta\) small depending on \(\epsilon\) proves the one-layer bound. For the conditional bound the two identical lists of distances give twice the logarithmic saving, and the final square root gives (41). All these constants can be chosen independently of \(S,L\).


### An expansion with a summable cost per pair

**PROVED from (41).** Fix the power \(a\le1\) on the first step. Write \(z_e=(z_e^-,z_e^+)\) for its two Gaussian observations at edge \(e\) and \(x_e^*=(x_e^-,x_e^+)\) for the corresponding signals (the star here distinguishes the pair from the spatial base). Take as reference measure on all outputs the product \(\nu=\bigotimes_e\nu_e\) of their **true one-pair marginal laws**. Define
\[
  L_e(x_e^*,z_e)=
  \frac{\exp(\sqrt a\, x_e^*\cdot z_e)}
       {\mathbb E_\mu\exp(\sqrt a\, X_e^*\cdot z_e)},\qquad
                      H_e=L_e-1.
\]
This is the conditional density relative to \(\nu_e\), before subtracting one. Both signals have unit length. In particular \(\int H_e\,d\nu_e=0\) for every signal. For the joint law of the data and the exact opposite list, relative to \(\nu\otimes\mathcal L(Y)\), expand its density as the conditional expectation of \(\prod_e(1+H_e)\). Distinct subsets use orthogonal summands by the zero integral in each used variable. Consequently
\[
  J(a)\le
   \chi^2(\mathcal L(Z_a,Y)\Vert\nu\otimes\mathcal L(Y))
      =\sum_{\varnothing\ne S}
      \left\|\mathbb E_\mu\left[\prod_{e\in S}H_e
                              \,\middle|\,Y\right]\right\|^2_{L^2(\nu,Y)} .
                                                                    \tag{44}
\]
Indeed the relative entropy on the right reference is the information plus the divergence of the output from \(\nu\), and is at most the chi-squared divergence by \(\log v\le v-1\). Conditional expectation in (44) treats the output arguments as parameters.

Split \(H_e\) into the even and odd parts under \(x_e^*\mapsto-x_e^*\). For the respective sup norms over signals one has
\[
         |H^{\rm ev}_e|\le C a R(z_e),\qquad
         |H^{\rm od}_e|\le C\sqrt a\,R(z_e),\qquad
               \sup_{e,a\le1}\int R^2\,d\nu_e<\infty .            \tag{45}
\]
One can use \(R(z)=C(1+|z|)^6 e^{C|z|}\). In fact the denominator is the average of the cosh by sign symmetry and is at least one. The bounds follow from the exponential series and uniform Gaussian moments with bounded translations. An odd set \(T\subset S\) can contribute only if it is an even-degree subgraph of the spatial lattice. A gauge \(-1\) at either endpoint flips both twins, leaving all nonincident data factors unchanged and preserving the Wilson conditional law given \(Y\). Such a nonempty subgraph has components of at least four edges, since the spatial graph on the refining tail is simple and has no triangles.

For an even factor with \(D_e>2\) both endpoint Haar actions can be integrated out independently of all other factors in that summand. The result has the form
\[
        a A_e(z_e)\widehat q_e + a^2 U_e(x_e^*,z_e),
                    \qquad |A_e|,\ |U_e|\le C R(z_e).              \tag{46}
\]
To verify it expand the cosh in numerator and denominator through degree two in \(\sqrt a\), with remainders bounded by \(C a^2(1+|z|)^4 e^{C|z|}\). The two diagonal second moments after Haar averaging are deterministic. By the pair identity used in (36) the cross term gives \(A_e(z)=-z^-\cdot z^+/4\) before dividing by the common denominator. Replacing the denominator there by one is absorbed into the remainder by (45) and the same Taylor bound, enlarging the constant in \(R\). This derivation uses the centering on the destination torus. When \(D_e\le2\), simply keep (45).

For fixed \(S\) expand over the allowed odd sets and choices in (46), using Cauchy–Schwarz with at most \(3^{|S|}\) summands. This exponential is charged by a constant per edge. Apply (41) to each term, put the remaining sup norms into the product, and integrate (45) in the product measure. After summing the choices from (46), (44) is bounded by the following nonnegative sum, with a constant independent of the set sizes. For
\[
      b=C_\epsilon a^2 n^{2\epsilon},\qquad
      v=C_\epsilon a^4+b n^{-4},\qquad
      w_{eg}=(1+{\rm dist}_\infty(x_e,x_g))^{-4},
\]
one has
\[
 J(a)\le C\!\sum_{\substack{T,U\ {\rm disjoint},\ T\ {\rm even\ degree}\\
                                  T\cup U\ne\varnothing}}
       (C_\epsilon a)^{|T|}
       \prod_{e\in U}\left(v+b\sum_{g\in(T\cup U)-\{e\}} w_{eg}\right).
                                                                    \tag{47}
\]
In detail the cost of an even factor is bounded by \(C_\epsilon(a^4+a^2 n^{2\epsilon} D_e^{-4})\), including when \(D_e\le2\). The weight in (47) dominates this by the nearest other edge or the \(n^{-4}\) term, adjusting constants. The row sums of \(w\) are uniformly bounded, say by \(W\ge1\), since the number of bases in a shell of radius \(r\) is \(O((1+r)^2)\) and the direction multiplicity is bounded.

**PROVED — summation.** For small \(a,b\) the right side in (47) is at most
\[
                  C\{\exp[C_\epsilon m(a^4+b^2+v)]-1\}.          \tag{48}
\]
Expand each parenthesis by choosing either a root at cost \(v\) or one arrow \(e\to g\) at cost \(b w_{eg}\). Vertices of \(T\) have no outgoing arrows. Each path must end at a root, a \(T\)-vertex, or a directed cycle of length at least two. Trees pointing into any specified vertex, with that vertex uncharged, sum to at most \(D=(1-4bW)^{-1}\). For a proof, order the children by a fixed total order on edges. With \(j\) additional vertices the number of rooted plane tree shapes is at most \(4^j\) by recording the outward and return moves in depth first order. Summing the child locations successively costs at most \(W\) per arrow, even allowing repetitions.

A component at a root costs in total at most \(m v D\). A cycle of length \(j\ge2\), including attached trees, costs at most \(m(b D W)^j\), by marking a starting vertex and bounding the closing weight by \(W\). A connected component of the even subgraph with \(j\ge4\) edges costs at most \(C m (C_\epsilon a D)^j\), since it has a closed traversal using each edge once, with bounded branching at each step. For existence of this traversal follow unused edges until returning to the start, which is forced by even degree, and splice in further such circuits at touched vertices until all edges are used. The trees pointing into its edges cost at most \(D\) per edge. These three bounds sum to \(O_\epsilon(m(v+b^2+a^4))\). Exponentiating counts any unordered collection of components, with the distinctness and exclusion restrictions safely dropped after ordering the components and dividing by their number factorial. Remove the empty choice. This proves (48).

For \(a=n^{-\alpha}\), \(\alpha>3/4\), choose \(0<\epsilon<\alpha-3/4\). Then \(m(a^4+b^2+v)\to0\), as \(m=O_p(n^3)\). Applying (44)–(48) to both rectangles as for (38) proves
\[
 \boxed{\displaystyle
         32\beta^2m^2\,
         \mathbb E[C_{ij}^2\,{\bf1}_{\{\min(a,b)\le n^{-\alpha}\}}]
                          =o(1) \qquad(\alpha>3/4).}             \tag{49}
\]
In fact the bound here is \(O_{\epsilon,u,p}(n^{3-4\alpha+4\epsilon}+n^{-1-2\alpha+2\epsilon})\). The comparison with a product of true one-pair marginals pays even for local correlations of the first output with itself. The cost \(m a^4\) for neighboring pairs or elementary cycles therefore gives no evidence for a lower bound of this order on the information with the opposite step.


## Dilution against a full microscopic boundary

**PROVED below with further cited inputs from D.** Under the slower schedule specified below, let \(F\) be a fixed real gauge-invariant polynomial on a fixed finite stencil at the mark, with no dependence on the powers. At fixed \(0<t<1\), omit all the links inside a box of radius \(n^t\) in mesh steps around the stencil. Use any convention assigning boundary links to the exterior, leaving at least the box of half the radius unobserved. Write \(\mathcal E_t\) for that exterior. Then
\[
       \boxed{\displaystyle
          \mathbb E_\mu\big|\mathbb E_\mu[F\mid\mathcal E_t]
                                      -\mathbb E_\mu F\big|
                 \le n^{-(3+1/8)t+o(1)} .}                       \tag{50}
\]
The same bound holds for any smaller exterior data obtained by a channel. One may take every other mark in such data, provided it is outside this box. This estimate has a different purpose from (41). It tests a single microscopic insertion against a **joint arbitrary function** of all distant links, including products or signs with no control of their complexity. The cost in (50) is an \(L^1\) cost under the actual Wilson law. It does not give the displayed exponent for an \(L^2\) norm.

**CITED — additional hypotheses for (50).** Take the simply connected case and grant D's results on the represented history, including the selection of D 12282–12296 (Lemma 323), at the actual bare coupling. We need the following on the **reference** cube only.

* D 8083–8124,8410–8425 gives the level density and schedule. Write \(b=\bar\beta+g_G\ell_j,\ z=\log\log b,\ H=\exp(z^2),\ B_0=\lceil(\log b)^2\rceil,\ \tau=H/\sqrt b\) at level \(j<N\). Letters in this subsection are local. In particular \(b\) is not an observation power. The density up to a scalar is \(e^{-V}g\), with \(V\) the cost called \(F\) in D (494). The gas \(g>0\) uses disjoint families of forced labels whose inventories partition the flags. These are the vertices touching a face with chord \(>\tau\). A nonzero label has its nonempty inventory equal to all flags in its support. The absolute label bounds \(k_i\) obey (495), i.e.
\[
        \sup_x\sum_{i:x\in S_i} k_i e^{c\nu_i}
                         \le e^{-H^{1/5}} .                       \tag{51}
\]
Here \(\nu_i\) counts radius-\(B_0\) boxes in a connected cover of the support \(S_i\). The label values use only the support, with a bounded extension for flag tests. We use the pointwise cost (497) and the hole erasures D 8434–8459, including (510).
* Write \(a_f\) for the face chord and \(E_f=b\min(a_f^2,\tau a_f)\). We use D 12302–12317, (752) **on the reference cube**, with no volume prefactor. For any distinct specified faces with thresholds \(v_f\ge H^{1/4}\), their joint upper-tail probability is at most \(\exp(-z^{-o(1)}\sum v_f)\). Throughout this part \(z^{-o(1)}\) denotes a positive coefficient with reciprocal bounded by every fixed positive power of \(z\) eventually. It can change between inequalities.
* Mark vertices touching faces with chord \(>\eta=H^{1/2}/\sqrt b\). Use the modification of D 12404–12460 (Lemma 328), for components \(C\) at joining distance \(D_b=\lceil b^{20h}\rceil\), with \(h\) a sufficiently large fixed integer in the range there. If \(k=|C|\le\lceil b^h\rceil\), its flags can be removed with none added, on \(s\le C_1 b k\) links within distance \(b+1\). Every perturbation there within radius \(1/b\) of the prescriptions satisfies, for any fixed \(C_2\) at sufficiently large \(b\),
\[
 V(U')-V(U)\le -z^{-o(1)} E_{\rm hit}
                           +z^{-2+o(1)} E_C-C_2 s\log b+o(1).
                                                                    \tag{52}
\]
Here \(E_C\) sums the energies of faces above \(\eta\) incident to \(C\), and hit refers to those using a changed link. In passing from the truncated to the full cost on the reference we can use the same path and support tails as D 8206: truncation lengths at least \(b^{50}\) cost \(e^{-b^{40}}\) in the whole exponent for \(\log P\le b^2\). We take \(P\) fixed during refinement.
* We use the two reverse transition bounds of D 8902–8924, Lemma 205, at the supplied period itself. In particular \(r_i=\lceil b_i^{90}\rceil h_{i-1}\), \(\sum_{i>j}r_i\le 4r_{j+1}\). On descending one level, separated finer regions at distances at least \(5r_i\) are independent to mean TV cost \(C e^{-b_i^3}\) conditional on the full next field. The reverse expectation of a bounded test in a region can be replaced in mean by the reverse expectation given the next field within \(6r_i\), with that same order of error times the bound on the test. A one-block enlargement for the endpoint convention is harmless. In particular we do not use propagation of (50) by a conjectural spatial mixing property of a coarsest level.

The following proof deals with two difficulties. In a signed activity representation one cannot estimate a normalized insertion by dividing separate pointwise bounds of the same sign. Also a comparison of boundary events to a fractional power of their probabilities would lose a fixed fraction of the exponent. We handle the first by integrating local gas denominators and the second by estimating finitely many copies jointly before changing the volume.

### A corrected insertion at a level of the history

**PROVED from the source statements.** Use the input to (40) **before** the extensive estimate for the final root. At level \(j\), the conditional expectation of \(F-c_F\) given the entire coarse field \(U_j\) is the sum of a uniformly bounded regular part and a gas quotient, with both charged at
\[
             d_j^*=\exp\{-(3+1/8)(\ell_N-\ell_j)+o(\ell_N)\}.
                                                                    \tag{53}
\]
More precisely the regular part is bounded by \(d_j^*\). The gas quotient is \(g_Z/g\). In each allowed family in \(g\), replace one label value in turn by \(Z_i\) and sum. These replacements retain the inventory and support rules, their supports must contain the insertion point, and
\[
                    \sum_i e^{c\nu_i}\|Z_i\|_\infty\le d_j^* .    \tag{54}
\]
Bounds for a complex correction imply the real bounds by taking real parts. Formula (53) allows a common enlargement by a subpower.

For the proof, N/MergeProof/Antilles.lean 43–55 gives the corrected coefficient sequence \(P'\) called the dualized sequence in the proof of pudding in Biscuit.lean 56–77. More explicitly its top density is \({\rm eval}_N(F-c_F)\) by adding the negative calibrated column to the top input for \(F_N\). The density sum is the bar identity in antilles, followed by the top identities in Biscuit (booking and the top column) and the identity \({\rm initial}(-a)=-O_3(v)\) there. The factor \(\Delta^3\) is already included. In this argument use the scalar obtained by the column itself before taking real parts. N/Extra/SOURCE_HISTORIES/Counter.lean 23–27 puts the marked site at zero. N/Bid/Loan.lean 107–122 gives the exact transfers and prices of Woke, with one factor \((h_{i-1}/h_i)^3\) in the push from \(i\) to \(i-1\). The final inequality of antilles gives
\[
   {\rm cost}_j+\|x_j\|_{\rm coeff}
                   \le E_{N,P} e^{-(\ell_N-\ell_j)/8}.
\]
Indeed its right side before absorbing constants is \(4(1+{\rm columns}_N)Q\le E_{N,P}\) by Cream. Dividing the marked density by the positive vacuum density, then multiplying by \((\Delta/h_j)^3\), gives the conditional expectation asserted here by the exact vacuum pushes. Equivalently integrate after each transition against the next field's tests. Any normalization common to the two pushes cancels.

Finally, N/Source/Insertion.lean 26–71 defines density, Format and remBound. The nonunit column vanishes in degree three. The absolute regular remainder after masking is bounded by the sum of its zero-derivative bounds, controlled by cost. The forced bounds in remBound carry an extra square root of the forced allowance, at most one. Together with N/RG/Masks.lean 142–166 and N/RG/Activities.lean 77–86,103–130 this is precisely (54) and the quotient prescription above. One may use the pointwise numerical bounds in place of literal suprema. These statements hold also at translated origins embedded from level \(j\), and under the coordinate reflections of the entire experiment, by the block covariance in D 8107–8109. In particular we will not assume that blocking commutes with translation by an arbitrary fine step.


### Integrating the marked denominators

**PROVED under the cited D estimates.** Put \({\cal G}\) equal to the event that all \(D_b\)-components of marked vertices have size at most \(\lceil b^h\rceil\). In the application \(\ell_j\asymp\ell_N\) and \(P\) is fixed. By (752) in D,
\[
                    \mathbb P({\cal G}^c)\le e^{-b^h} .           \tag{55}
\]
In fact a connected witness with \(\lfloor b^h\rfloor+1\) vertices costs at most \(\exp(O_P(b)+O_h(b^h\log b))\) choices including an incident face for each, by a doubled tree traversal. At least one fourth as many distinct faces have energy \(>H\), proving the bound with slack.

Write \(a_C\) for the short gas covering the flags in \(C\), with short meaning \((2B_0+1)\nu_i<D_b/10\). For a cluster without flags take \(a_C=1\). On \({\cal G}\) we have
\[
    e^{-2b^6|C|}\le a_C\le2,\qquad
       g=(1+O(e^{-b^{2h}}))\prod_C a_C .                           \tag{56}
\]
Here are the details, following D 8173–8202 and 12461–12487. Short labels which can occur cover flags of only one component. Their supports and reads are within distance \(D_b/5\) of that component, by the connected cover and bounded extra read distance. The unrestricted absolute sum over such families is at most \(\exp(|C| e^{-H^{1/5}})\le2\) by (51), assigning a label to a flag it covers. Erase the holes of all other components by D (510). Short reads for \(C\) are unchanged. Erasing \(C\) also would leave no flags, so the gas after the first erasure is \(\ge e^{-b^6|C|}\). With just the flags of \(C\) remaining, terms containing a long label cost at most \(2 |C|\exp(-cD_b/[10(2B_0+1)])\) by marking that label and applying (51). This proves the first part.

For a long label of support \(S_i\) let \(h_i'\) count components within \(D_b/5\) of the support. This is \(\le C(2B_0+1)\nu_i/D_b\). Indeed points of the support close to different components are separated by at least \(D_b/2\), and a doubled traversal of the connected cover joins them with length \(O((2B_0+1)\nu_i)\), allowing the initial point by the long-label threshold. Freeze a nonempty set of long labels. Components not counted for any of them supply their full short gas. In every counted component even the restricted short sum costs at most two in absolute value. Dividing by \(\prod_C a_C\) charges the \(i\)-th long label an extra \((2 e^{2b^6\lceil b^h\rceil})^{h_i'}\le e^{c\nu_i/2}\) eventually. The sum of long weights so enlarged is at most the site count times \(\exp(-cD_b/[20(2B_0+1)])\). Here the site count is \(\exp(O_P(b))\). The product bound on all nonempty sets proves (56). The same proof holds with any collection of whole components' flags erased, provided all remaining flag positions and their short reads are unchanged. This last assertion needs no size estimate on the new components of vertices at the lower threshold \(\eta\): use the old partition of the remaining flags throughout the expansion. Convergence of the sums follows from (51) and the product bound even before regrouping.

For a specified marked origin \(x\), at most one component has distance \(\le D_b/5\) from \(x\). Set
\[
               L_x=1+\sum_{{\rm dist}(x,C)\le D_b/5} a_C^{-1}
                   \quad\text{on }{\cal G}.
\]
The corrected conditional expectation \(f_{j,x}\) of (53) satisfies
\[
                    |f_{j,x}|\le C d_j^* L_x \quad\text{on }{\cal G}.
                                                                    \tag{57}
\]
To see this, in \(g_Z\) distinguish the replaced label. If short and nonzero it belongs to the indicated component and the absolute sum for that component with this label costs at most \(2\|Z_i\|_\infty\). All untouched components give their signed short sums. The long-label estimate still applies, allowing also the inverse for the indicated component. If the replaced label is long, include it among the frozen long labels, using (54) instead of (51) for this one and summing the remaining label sets including the empty one. This costs \(O(d_j^*)\) after division. This proves (57), including the regular part.

For any fixed number \(d'\) of specified origins separated by more than \(10D_b\lceil b^h\rceil\) in level units,
\[
                      \mathbb E[{\bf1}_{\cal G}\prod_x L_x]
                                    \le C_{d'} .                  \tag{58}
\]
This estimate uses **one inverse per touched component**. Repeated inverse powers at the same component would not be justified. Expand the product. In a nonconstant term the indicated components are distinct. Fix their vertex sets for the moment, with total size \(k\). Modify them by (52) simultaneously. The modifications have disjoint \(b^2\) neighborhoods and leave the remaining flag positions and short reads unchanged. The cost changes in (52) add with an \(o(1)\) error, by truncating the cost at \(b^{50}\) as above and using \(D_b\gg b^{50}\). Thus for the actual level density \(\rho\), by both versions of (56),
\[
 \frac{\rho(U)}{\prod_{\rm indicated} a_C(U)}
 \le 2\rho(U')\exp\!\left(-z^{-o(1)}E_{\rm hit}
                  +z^{-2+o(1)}\sum_{\rm indicated}E_C
                                             -C_2s\log b\right).   \tag{59}
\]
All hit energies and changed link counts are now totaled. If an indicated component contains no flags it can equivalently be omitted from the product before using (59), or the modification (52) for that component can still be used.

Integrate as follows. Fix the lists of faces in these \(E_C\), the dyadic energy bins starting at \(H\) with lower ends \(v_f\), and the changed link set. The right side holds for every perturbation in the balls of (52). Average with uniform Haar on those balls. The density cost is \(e^{C_9s\log b}\) by the small-ball volume. Change the order of integration, bounding this density by that constant and using Haar probability for the former values on changed links. The unchanged faces of the lists still satisfy \(E_f\ge v_f\) at \(U'\). Hence (752) charges them with a negative \(-z^{-o(1)}\sum_{\rm unhit} v_f\) in the logarithm, just as (59) charges the hit faces. Together these absorb \(2z^{-2+o(1)}\sum v_f\). We are left with a bound
\[
                  2\exp[-z^{-o(1)}\sum v_f-(C_2-C_9)s\log b] .
\]
This uses the same integration idea as D 12500–12517. In the present use there is no factor for a box comparison, and there is **no unrestricted sum over a first vertex in the torus**. For each indicated component its first vertex must lie within \(D_b/5\) of a specified origin. Including all the vertex sets, incident faces and bins therefore costs \(e^{O_{h,d'}(k\log b)}\) choices by doubled traversals. Changed sets of size \(s\) have at most \(b^{C_{h,d'}s}\) choices because all changed links are in the specified neighborhoods and \(k\le d'\lceil b^h\rceil\). Take \(C_2>C_9+C_{h,d'}+2\). Since \(\sum v_f\ge kH/4\), the sum is bounded also for components of size one. This proves (58).

Combining (55)–(58), for any fixed number of mutually macroscopically separated copies, at level-\(j\) embedded origins,
\[
                   \mathbb E\prod_x |f_{j,x}|
                         \le C_{d'} (d_j^*)^{d'}+O_{d'}(e^{-b^h}).
                                                                    \tag{60'}
\]
We used the original bounded conditional expectations on the exceptional event. The centering constants stay bounded by (39) and the ordinary reference chessboard bound on the one-mark mean. All estimates here are also valid for the reflected polynomials, using the reflected coefficient representations. Alternatively transform each single inequality (57) through the corresponding signed-coordinate symmetry. The unmarked short gas of every component transforms with it by the whole-label permutations, N/RG/Activities.lean 87–111.


### Taking the absolute value before changing the torus

**PROVED under the same hypotheses.** Take the radius \(R=\lfloor n^t/2\rfloor\). Let the boundary data be a fixed-thickness shell of links around the box at \(R\), wide enough that no plaquette can use both a link strictly inside the shell and one strictly outside it. The inside conditional law given shell and exterior equals that given just the shell, by factorization of the Wilson density. Thus its value as a function of the shell is the same on both tori. It suffices by Jensen to bound the mean absolute value of the shell expectation of \(F-c_F\). Indeed the data in (50) are contained in the shell and its exterior, and centering by the true mean costs at most a factor two.

First use an array at the **fixed** supplied period \(P\), with one copy of
\[
                     (F-c_F)A,\qquad |A|\le1,                    \tag{61'}
\]
at each of finitely many locations separated by a fixed positive physical distance. Here \(A\) is any real measurable test of the shell and the array is allowed to have reflected copies. Use embedded centers as in (60'). Choose \(0<s<t\) and \(j\) with \(h_j/\Delta=n^{s+o(1)}\) by the crossing rule. The number of levels from \(j\) up to \(N\) is \(O(\log n)\), \(b_j\asymp\log n\), and \(\sum_{i>j}r_i=o(R\Delta)\). The expectation of this array differs by less than any inverse power of \(n\) from the expectation after replacing all its factors, treating \(F-c_F\) and \(A\) separately, by their conditional means given \(U_j\) and multiplying those means. The constants in this assertion can depend on the fixed number of factors.

For detail, start with the finer tests and integrate one reverse step given the next coarser field. Their supports are separated by order \(R\Delta\) or more. Conditional mixing in Lemma 205 permits factoring the expectation to mean error \(C_{d'}e^{-b_i^3}\), by taking one region against the union of the remaining ones and iterating. Replace each conditional mean by its localized version from the second part of that lemma. All tests stay bounded by their original bounds, and each support grows by at most \(10r_i\) at this step. Thus the separations needed at every step persist. The past fields on the coarser side do not alter the reverse kernel given the current coarser field. The same recursion for just one factor approximates its full reverse expectation in \(L^1\) by the localized iteration, by contraction of the intermediate kernels. Telescoping the bounded product gives the assertion, since \(\sum_{i>j}e^{-b_i^3}\) is smaller than every inverse power. This last error could be too large for a diverging number of copies. Here the number at fixed \(P\) is finite and independent of the mesh. The shell means are bounded by one. Apply (60') to the rest to obtain the absolute bound
\[
          C_{d'} (d_j^*)^{d'}+o(n^{-D})\quad\text{for every fixed }D
                                                                    \tag{62'}
\]
when the number of copies is \(d'\).

To pass to the destination, take one fixed width \(h_0'=h_{j_0'}<u/20\), choosing \(j_0'\) fixed. Put the entire mark (61') in just one retained closed chamber of that width, centered up to rounding to level \(j\). More explicitly choose the interval starts in the destination so that the offset of the mark from the chamber corner is in \(h_j\mathbb Z\) in every coordinate and is within \(h_j\) of the half-width. These are valid mesh translations. The chamber width is a multiple of \(h_j\) for all sufficiently fine meshes, so every reflected center in the reference array is embedded. The site version of (42), now just one interval per axis and a large free gap, applies to this bounded measurable mark by the same kernel proof. In using (62') one takes \(d'=(P/h_0')^4\), fixed in the inner limit. After the root the result is
\[
                 |\mathbb E_\mu[(F-c_F)A]|
                             \le n^{-(3+1/8)s+o(1)} .
\]
Use the sign of the conditional mean as \(A\). Take \(s\) arbitrarily close to \(t\) to get (50), in the sense of the logarithmic upper rate. The argument works at each sufficiently large fixed supplying period, with constants possibly depending on that period. This is enough for the ordered limit. It would not justify taking \(P\) arbitrarily large on a common mesh threshold.

**ARGUED — limitation of this estimate.** The exponent is above the spatial dimension three. Nevertheless, conditioning on every observed link except a distant exterior is not the experiment in (50). In (65) at positive powers there are also data immediately adjacent to the tested link. In particular applying (50) to a posterior obtained by arbitrary such tilts is unjustified.


## Removing the fixed power threshold

**PROVED below subject to the cited construction inputs.** There is a stronger result on a slow matched selection. In (49) we can take **every** \(\alpha>0\). In fact, at each such power the conditional variance in (35), summed over the entire array, tends to zero uniformly on \([0,n^{-\alpha}]\). This includes all the immediately neighboring observations. The gain over (49) is from working with connected correlations of a *normalized* conditional law. At fixed positive powers of \(n^{-1}\) only finitely many marks have to be screened at once, although the number needed in the proof depends on that power.

Here is a precise statement of the intermediate estimate. Work at fixed shape and supplying period as in (50). Fix \(t_0<1,\ t_0>0\). Take any fixed number \(k\ge1\) of bounded real tests \(F_i\), of absolute value at most one, on stencils of bounded radius in mesh units around \(x_i\). Even repetitions are allowed. Assume the locations lie in a box of diameter \(O_k(n^{t_0})\). They may be chosen afresh at every cutoff. Let \(1\le R_0\le n^{t_0}\). Condition on the exterior \(\mathcal E\) of the union of boxes of radius \(R_0\) about the locations. It suffices to leave their half-radius boxes unobserved. Write \(d_{ij}=1+{\rm dist}_\infty(x_i,x_j)\) in mesh steps. Add one vertex \(*\), of distance \(R_0\) to every \(i\), and put
\[
       D_{R_0}(S)=\min_{\mathcal T}
                       \prod_{e\in\mathcal T}d_e,\qquad
            \sigma=3+\tfrac25 ,
                         \tag{63'}
\]
using spanning trees on \(S\cup\{*\}\) for \(S\subseteq\{1,\ldots,k\}\). The empty product is one. For a disjoint partition of \(S\), multiplying the corresponding \(D\)'s gives an upper bound on \(D_{R_0}(S)\), by joining at \(*\).

Define the Wick polynomials \(W_S\) by the identity
\[
        \sum_S z^S W_S =
           \frac{\prod_i(1+z_i F_i)}
                {\mathbb E_\mu\prod_i(1+z_i F_i)} .             \tag{64'}
\]
Here and in the proof use commuting variables with \(z_i^2=0\), and \(z^S=\prod_{i\in S}z_i\). Division by a polynomial with constant one is a finite geometric series. In particular \(W_\varnothing=1\). For each fixed \(q<\infty,\ q\ge1\), the estimate is
\[
       \boxed{\displaystyle
       \|\mathbb E_\mu[W_S\mid\mathcal E]\|_{q}
              \le n^{o(1)}D_{R_0}(S)^{-\sigma}.}                \tag{65'}
\]
For this statement \(S\) can be the whole set. The bound for any subset then follows by conditional Jensen. The estimates are uniform in the locations, in the tests subject to the specified support and bound, and in \(R_0\). Constants may depend on \(q,k,t_0\), the shape, and the supplying period. Upper bounds written with \(n^{o(1)}\) mean that every fixed positive exponent loss is allowed on a sufficiently fine tail.

There are three main points in the proof.

* A single marked term can be propagated at an arbitrary site, with its derivative bound measured **there**. When marked terms merge, a separate mixed estimate supplies the distance bound. We use the construction at the actual vacuum throughout.
* One gas denominator suffices even for a product at coincident locations. A surgery in (59) leaves the test outside the boxes unchanged. This gives an exterior estimate with arbitrarily high fixed moments.
* To apply (65') in the presence of data inside the boxes, turn observations off in order of distance, using the derivative of a conditional cumulant. A finite stopping argument controls the distance at which to use (65').

The claims in this section use (H), the history and exterior inputs for (50), and the one-step source inputs specified next. They do not require an external theorem asserting (65').

### Precise one-step inputs and the choice of levels

**CITED.** In the rest of this section N has the same meaning as above. Abbreviate N/MergeProof by M₀ and N/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP by P₀ in file references. The matched Run has the following data. These are citations to internal statements in the pinned source. I have not built or independently verified that project.

1. Use N/FullVolume/Cross.lean 30–54 and N/FullVolume/Forge.lean at Ahead (lines 52–55), N/FullVolume/Unlatch.lean 25–34. Apply the latter to the Run's own choices, using tuning.receipts for Nest and the supplied accepts, makes, carries and books. In particular there are the data of M₀/Almandine.lean 24–35 (Chateau). Use its motion data, i.e. Climbs of M₀/Escarp.lean 23. Each one-step door is the actual one given by the step, with the two representations identified at that step. This permits the same door in the linear and mixed statements. The inputs to the individual estimates include the fields of Bandage, P₀/Stage/Iris.lean 21–35, in particular its r, clock, stamp, tunes, furthering.
2. All levels used are from \(N\) down to a level with \(h_m/\Delta\le n^{t_0+o(1)}\). Thus \(b_m\asymp\log n\) throughout. Write \(L=h_m/h_{m+1}\) for one blocking ratio, \(p_m\) for the budget point, \(B_m=\lceil(\log b_m)^2\rceil\), \(\rho_m\) for the support exponent, and \(\nu_m(X)\) for the connected cover number at \(B_m\). Use \(\rho_m=100\) as in D 8416–8425 and the slower schedule of D 12282–12296. It would suffice to have \(100\le\rho_m\le (\log\log b_m)^{o(1)}\). Let \(y_m\) be the forced allowance \(\exp(-H_m^{1/5})\) of N/RG/History.lean 67–78. Use the bound on activities in N/RG/Activities.lean 98–111 at the **full** \(\rho_m\). For a support \(X\) the mass of a bound \(v\ge0\) is \(v\exp(\rho_m\nu_m(X))\). All sums over supports and inventories themselves are finite at fixed volume. Where the construction uses countable lists on these finite sets one sums absolute bounds before grouping coincident addresses.
3. We use one more slow-stage requirement. In the notation of M₀/North/Morsel.lean 62–69, with \(d=3\), require the left side of its hypothesis heH to be at most \(\exp(\sqrt{b_{m+1}})\). This is the last inequality of Hymen, M₀/North/Tibetan.lean 25–31, specialized to the actual stages. It is the rough-input price, not used at every step of a long linear propagation.

**PROVED from the selection inputs.** The last requirement can be included on the same type of matched selection. Here is a way that does not infer extra fields from the conclusion of a theorem about a specific terminal observable. As in D 12289–12296, include a predicate on the physical factor, using N/Integration/WilsonLimitConstruction/FundedCompanySelection.lean 22–24 and N/Integration/WilsonFundedWindowMenu.lean 27–48,66. For fixed stage \(j\), the adjacent profiles, targets, prices and \(L(j)\) are fixed before the delay in Prepared. For all applicable preceding \(i\le j\), the required inequality holds eventually in \(x=b_m\). Indeed the inverse goal is \((x+g_G\log L(j))^{-{\rm rate}}\) with \(0<-{\rm rate}<1/2\) by N/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/OptionCost.lean 62–81. The factor volt has at most a fixed power of \(1+\log x\) at fixed stages by P₀/Mercury/Assure.lean 23 and the shift computation in M₀/North/Tibetan.lean 44–53. The other factors independent of \(x\) are finite, P₀/Graces/Aspire.lean 20–27. Equivalently use the last inequality in shopping of Tibetan.lean. Thus raise the stage entrance threshold by a finite amount simultaneously for those finitely many pairs. Taking the maximum as in D 12296 works for every later delay, with a zero first length request. This adds a conjunct to the same selection. For (H) at small \(u\) take the additional fixed-length conclusion as in D 17284–17293, with the stage entrance thresholds enlarged before that selection. The argument below can also just use (H) at large \(u\). No requirement on a random realization at a later period enters this choice.


### Two estimates on the same one-step expansion

**CITED — notation and mixed theorem.** Write \(K\) for the unmarked gas aggregated by support and inventory. Thus the coefficient for \((X,I)\) is the sum over old labels with that pair. Multiplying together disjoint labels and summing over exact covers of the flags, as in (51), is denoted \(g(K)\). With square-free sources consider the unnormalized densities
\[
     e^{-V}\exp\left(\sum_{S\ne\varnothing} z^S E_S\right)
                      g\left(K+\sum_{S\ne\varnothing}z^S Z_S\right).
                                                               \tag{66'}
\]
Here \(E_S\) can be a sum of functions on supports \(X\) and \(Z_S\) an array on \((X,I)\). In a term called rough below the former only contributes on a healthy \(X\), the latter only with \(\varnothing\ne I\subset X\) or \(I=X\ne\varnothing\), with \(I\) exactly the flags in \(X\). Functions are measurable and gauge invariant, local in the links on their support and the flags there. All supports contain the designated anchors. A rough price is the sum of masses of uniform bounds on the individual terms in \(E,Z\). The two kinds use the *same* exponent \(\rho_m\). Paying an individual coefficient at one of its anchors is sufficient when all its terms contain that anchor.

The polynomial convention used here is that of N/Marker/Console.lean 22–41 and N/Overlay/Terminal.lean 25–26, choosing **all** subsets. See also N/Push/GRID_APPROXIMATION/Nil.lean 26–30,46–60,77 for exponentiation, scoping and prices. A monomial's weight is the product of the variable weights. In M₀/Accent.lean 12–49, (66') is restore if the singleton coefficients are supplied separately, and the terms of total degree at least two are H and K in that file. The latter satisfy Carton when they have the above rough form, with the additional requirement that *every* projected anchor of the monomial belongs to the support. Towed at weights \(w\), exponent \(\rho\), bound \(C\), pays the sum of coefficient bounds times monomial weights times \(\exp(\rho\nu(X))\) on the supports containing each fixed site. Bounds can come from separate termwise bounds by addition. Served requires this of the higher-degree terms only.

We use M₀/Temper.lean 19–27,43–64 (Duty.pre), including its proof through M₀/Copse.lean 15–25 and stroke at 51–72, and M₀/Close.lean 24–59. Here is the specialization. The input has the indicated form, with higher-degree terms Towed at weights \(I_i>0\), exponent at least \(\rho_{m+1}-4\) and bound one. For each singleton there is a specified output singleton pair giving exactly the push of that linearized density, together with a matching Tale on the **same** door, at scale factor one, prices \(s_i,r_i\) with
\[
                     2 I_i s_i\le1,\qquad I_i r_i\le1 .
\]
The output singleton gas arrays must be profiles of summably bounded replacements. Then the exact push has (66') with these specified linear coefficients, anchors projected by the block parent, and higher terms of the rough form, Towed at weights \(\delta I_i\), bound one. We may use exponent \(\rho_m+1/2\) here. Indeed in the application of stroke in Duty.pre take \(t=\rho_m+1/2,\ \eta=0\) instead of \(t=\rho_m,\ \eta=1/2\). Only the sum occurs in the other hypotheses, and Repegs at zero with unchanged weights holds by equality, M₀/Stretch.lean 31. The input pruning in Duty.pre is unchanged. The constants in Duty are those below. This use of the theorem includes the correction to the linear gas profile, simultaneously with corresponding higher terms. Merely replacing individual linear densities in a product by other representations of the same linear densities could lose the interactions with other labels.

**PROVED — occupancy and size of \(\delta\).** We may use any fixed upper bound \(J_0\ge1\) for the number of variables. In particular no growth of the original occupancy allowance is being assumed. For clarity, at the given step let \(v=b_{m+1}^{-1},\ \delta_0=b_{m+1}^{-2}\). The original \(N_0\) in the step is at least one by Scrim.back, M₀/Biscuit.lean 29–34. The original one-step assertion is M₀/Wax.lean 44–64, with the Tariff in M₀/Revenue.lean 30–43 supplied by Chateau.wall, M₀/Groom.lean 23–27. Read its proof before inserting the particular occupancy in Many.ripe, M₀/Tanger.lean 51–82. That statement is for variable \(N'\) and input bound \(v'\ge0\). The hypothesis depending on them is shipPrice, M₀/Permit.lean 35–36, linear in \(N'v'\). Take \(N'=J_0,\ v'=v/J_0\). The other hypotheses are exactly the same. The coefficient called straw at output does not change. For Duty take
\[
                           \delta=\delta_0/J_0^2 .
\]
In its copper inequality \(T=N'{\rm siteFactor}(B_{m+1})\delta+4\delta\) is at most \(1/J_0\) times the original, so \(T+e^TT\le v/J_0\). In its stakes inequalities \(N'\delta\le N_0\delta_0\). The other inequalities are unchanged or immediate. This proves the claimed use of Duty.pre, including for repeated locations, since the number over any one site is at most \(J_0\) on both sides. See N/Extra/MULTISOURCE_BOUNDS/Root.lean 93–97,134. The factor \(1/\delta\) is subpower in \(n\).

**PROVED from the one-step source estimates — linear terms.** A second type of pair will be called smooth. At its anchor \(x\) it is the degree-three remainder of N/Source/Insertion.lean 33–71 with the scalar removed. Its regular terms are masked, with smooth unmasked functions vanishing at identity and satisfying Format and the derivative bounds relative to \(x\). Its gas functions use eligible labels and have uniform bounds. Use the remBound price \(u\), paying the mass of the derivative bounds plus the mass of the forced bounds divided by \(\sqrt{y_{m+1}}\) at input. Thus it also has a rough price \(\le u\). In all linear statements let \(x'\) be the actual block parent of \(x\). There are the following prices for pushing **one pair**, for its resulting scalar in the exponential, its remaining smooth price at \(x'\), and the Tale required above.
\[
\begin{array}{c|c|c|c}
 \text{input price }u &|\text{scalar}|,\ \text{smooth price (each)}
     & s_i & r_i\\ \hline
 \text{smooth} & L^{-\sigma}u & 2u & L^{-\sigma}u\\
 \text{rough} & 2L^{-3}\exp(\sqrt{b_{m+1}})u &4u
                  & 2L^{-3}\exp(\sqrt{b_{m+1}})u
\end{array}                                                       \tag{67'}
\]
The second line uses only one fine anchor, even if the input has additional anchors in its supports. One can choose any one of them. The scalar is removed after computing the higher terms. Its exponential then factors out of (66') exactly.

Here are details establishing the linear assertion, including the off-centre case. They are needed because a transfer only from the embedded sublattice would be insufficient. We retain the notation for the internal source statements to make the adaptations reproducible.

* By the degree-three observation following (40), only the scalar coefficient is present. With scalar zero, the only regular inputs needed are those in Format. Their projections are required at their own sites. A rough input needs neither smoothness nor vanishing. By the blank and forced slots of the Run each rough exponential term can be put on a blank log address with that support, and each rough gas term on a forced address with that support and inventory allowing every assignment realizing the inventory. This is exactly Arsenal as supplied in M₀/Tanger.lean 63–72, or M₀/North/Freckles.lean 49–55, using the step's HasSlots. Forced terms can always be aggregated by support and inventory before selecting a slot, since equal nonempty supports cannot occur twice in a disjoint family. This preserves single and multiple replacement formulas. Regular terms already on a countable list can use the same blank address for identical supports and site, retaining their own functions. There are only finitely many necessary distinct address names in a finite volume.
* Translate the entire step by minus the embedded \(x'\). In these coordinates the output site is zero, the input is \(a=x-\mathrm{embed}(x')\), with parent zero. This follows from N/Lattice/Subdivision.lean 93–126. The input need not be at zero. Translation back preserves every price and exact push. For the transported source data use N/RG/Activities.lean 87–97, the translation case of M₀/Cashew.lean 34–42 and M₀/Memo.lean 25–31, with SoundDoor, M₀/Gallery.lean 26–39. Derivatives with the translated origin are unchanged. No independent translation of a fine insertion within the same block is used.
* For a smooth regular term on \(X\ni a\), use P₀/Blush/Sails.lean 18–43,77–78 at site \(a\), and the regular estimate M₀/Elder.lean 48–113 as follows. Its chosen regular address is now \((a,X)\). The output plate site equals the parent of that address site, hence zero. In the two real components of the input the hypothesis Peak.lit holds by P₀/Peak/Rays.lean 20–30 at \(a\), using the projection in Format, on nonwrapping sets. The small-degree restrictions hold eventually since \(J(m)\to\infty\). Apply P₀/Graces/Momentum.lean 35–49, crowning, with this regular address. Its input directional bound, locality and lit hypotheses all refer to the **address site**. Its bound is at the plate site, and is at most
\[
       {\rm winG}\, e^{\rho_{m+1}\nu_{m+1}(X)} v_X
\]
in the reserved output mass for each of the two real parts, where \(v_X\) is the input derivative bound. Just as in Elder, the only prince index is the icon of this address, its support the plate support. The two terms and the factor \(L^3\) cost at most \({\rm coinFee}\, e^{\rho_{m+1}\nu_{m+1}(X)}v_X\) by P₀/Graces/Crowns.lean 27. This is the hypothesis in M₀/Cloudlet.lean 90–109, sendsCard. The site hypothesis of that lemma (lines 41–47) is **zero in the image of the support under the parent map**, true by \(a\in X\). All other estimates in that application only use the unchanged step and the given term. In particular the uses of zero in Elder for the input, the plane address and the lit condition are replaced by \(a\), while all uses for the output remain zero. This proves Fancy with lead zero and both prices at most \({\rm Doors.rate}(L)\) times the input mass.
* For a forced term use the proof M₀/Beacon.lean 52–74. The input is a Blush.fan at \(a\), the support contains \(a\), its parent image contains zero, and there is no prince for the gas address. Hence the zero regular bound works in sendsCard. Its price is bounded by \({\rm Doors.rate}(L)\) times the input mass divided by \(\sqrt{y_{m+1}}\). In fact the bound before weakening there uses the undivided input mass. The rate used in both cases is precisely \(L^{-2/5}\), N/Extra/SOURCE_HISTORIES/Reserve.lean 23–31.
* For an arbitrary rough term use P₀/Lotus/Postcards.lean 21–61 to put each real component on a Leaf, and use the proof of M₀/North/Morsel.lean 66 to the end, respects. Its second leaf is the zero ingredient at the same address. The hypothesis \(0\in{\rm crest}\) in that proof gives the parent-image membership for shelves and suppliesLeaf, and the input membership for thunder. The parent-image statement still holds. Use \(a\in{\rm crest}\) for the latter membership as detailed next. The price in the unconverted estimate for the resulting pair and scalar is \(\exp(\sqrt{b_{m+1}})\) times the input mass for each real component, by the imposed heH. This argument does not use a smoothness estimate on a newly generated mixed term.
* To spell out the last conversion for **all** these cases, use M₀/Chalet.lean 19–51, grow, as in M₀/Thimble.lean 85 to the end. Its Gig uses only the output site zero. It gives the exact density push times \(L^3\), Format, and bounds for the coefficient and for remBound by M₀/Sonata.lean 23–27. Its resulting forced profile is the raw profile plus the hook of the stated correction, with Attainment at zero. For the simultaneous Tale use cloudDrop, M₀/Thimble.lean 53–83. In the Odyssey defining Tale (M₀/Gallery.lean 25–34, M₀/Memo.lean 12–16), the **only** condition using the fine site is membership in every leaf's crest. Supply \(a\) there for both real leaves. The lyric and old identities are simply the decomposition into those two parts. The grants identity is the same profile identity just given, using the raw forced terms equal to \(L^3\) times the two door images with multipliers \(1,\mathrm i\), as in Thimble. Thus we obtain Tale from \(a\) to zero, with purchase \(2\) times the input mass, and output price as above. The identification of representations by Climbs changes none of these equalities. Divide all output coefficients by \(L^3\), and use M₀/Cashew.lean 25–29 with \(z=1,\ s=L^{-3}\) to get Tale at factor one. The term \(L^{-3}\) is essential here.
* Sum the termwise statements. For the countable case the proof of M₀/Sonata.lean 33–64 and M₀/Memo.lean at Tale.upon applies with the given input site throughout. The sums of the prices converge. On the fixed torus the vacuum gas and the absolute sum with one replacement are bounded by the product bound from (51) times, for the latter, the sum of replacement bounds. The exponential part is bounded on that torus. This supplies domination and permits summing the pushes. Output derivative prices are summed as in remBound, without taking derivatives of a mask. The finite set of input addresses suffices as the common set of wings. Finally the unit coordinate can be split off exactly, since the degree-three core is zero. These operations give (67').



### Iterating finitely many source variables

**PROVED.** Let \(r_m=h_m/\Delta\) in this subsection, so \(r_N=1\). The notation \(r_m\) here measures lattice spacings and does not denote the much longer buffers of (535) in D. In the reference torus insert the product of \(1+z_i F_i\), averaged over the independent site gauges. This does not change an expectation tested against any function of the exterior as soon as there is sufficient clearance. One need only average at the vertices of the marked stencils. In particular, the exterior test need not be gauge invariant.

The logarithm of that averaged product has coefficients bounded by a constant depending only on \(k\). They vanish on a subset whose stencil vertex overlap graph is disconnected. Indeed, setting the other variables to zero, the gauge average factors across disconnected components, so that the formal logarithm is a sum. Thus each coefficient is a bounded gauge-invariant function on a set of bounded diameter containing the original anchors, enlarging the stencils by a bounded amount as needed.

Use the following initialization of (66'). For a term in that logarithm keep the healthy restriction in \(E\). For its complementary restriction expand its exponential as one plus the term. This identity holds since each nonconstant monomial squares to zero. With any set of selected complementary terms in the expansion of the product, and a family of gas labels, form the intersection graph on their supports. Each selected complementary term meets some gas label since a flag in its support is covered. Keep isolated gas labels unmarked. Collapse each other component to one new gas term on the union, with inventory the union of its gas inventories, and value the product including the selected terms and gas values. Require exact inventory in the union. Conversely expanding these new terms in a disjoint family recovers the original expansion uniquely, term by term. Healthy restrictions need no disjointness, and remain in the exponential. The new terms are local on their supports and satisfy the inventory and scope conditions. This also handles gauge overlaps among several individual measurements.

The total marked rough price on this first level is \(n^{o(1)}\) for fixed \(k\). To check it, for an intersecting connected family the union has cover number at most the sum of the individual cover numbers, by joining their connected covers. Each selected mark costs at most \(\exp(O_k(\rho_N))\) times a constant. All gas labels in a collapsed component meet the union of the selected marks since gas labels are mutually disjoint. That union has bounded cardinality, so the sum of mass bounds of all available individual labels is \(O_k(y_N)\), and the sum over their families is bounded by the exponential of that sum. The number of groupings of the marked terms is bounded in terms of \(k\). This proves the price assertion, including for the higher terms at the first step.

Apply (67') and Duty.pre for this first step, using sufficiently small common weights \(I_i=n^{-o(1)}\) so that the higher input terms have Towed bound one and the singleton conditions hold. Here and below a positive weight of this size means that the logarithm of its reciprocal is \(o(\log n)\) in absolute value. This is possible by the preceding bound, \(b_m=O(\log n)\), and (67'). The singleton output consists of a scalar and a smooth pair. Each nonsingleton coefficient on output is a rough pair whose supports contain all the corresponding parent sites, with price
\[
         n^{o(1)}
            \exp\left[-\frac{\operatorname{diam}\{x'_i:i\in S\}}
                                {2(2B_m+1)}\right].             \tag{68'}
\]
Indeed the Towed estimate at one participating site at exponent \(\rho_m+1/2\) pays the total for this monomial. Divide by its monomial weight and use the diameter bound of D 8115–8119. The bound is for each coefficient separately, with no factor for a choice of a site in the whole volume.

Here is the iteration after that step. At level \(m+1\) keep a scalar polynomial \(c\) in the exponential and, for each nonempty subset \(S\), a smooth and a rough pair (either may be absent). The common anchor is the ancestor of the least index in \(S\). For each such pair introduce a **separate** temporary variable. Substitute its monomial \(z^S\) back only after the step. This is an algebra homomorphism since \((z^S)^2=0\). Thus the input in the temporary variables has only singleton terms in the exponential and gas arrays. There can of course be higher terms in their **density**. The old scalar exponential is kept outside the push. The number of temporary variables is at most \(2(2^k-1)\).

For a variable of positive price \(u_i\) use \(I_i=c_m^*/u_i\), with \(0<c_m^*\le1,\ (c_m^*)^{-1}=n^{o(1)}\), small enough for both singleton inequalities by (67'). Zero terms can be omitted. The singleton outputs, including the new scalars, are given by (67'). For a term with \(a\ge2\) distinct temporary variables, the analogue of (68') gives
\[
   n^{o(1)}\exp\left[-\frac{\operatorname{diam}\{x'_1,\ldots,x'_a\}}
                                   {2(2B_m+1)}\right]
                            \prod_{i=1}^a u_i .                   \tag{69'}
\]
Here \(x'_i\) are the projected **child anchors** for that term. The product of the \(u_i\)'s follows by dividing by \(\prod_i(\delta I_i)\). On substitution, overlapping subsets give zero. For disjoint subsets the support contains the parent of the least index of the union. Sum the rough pairs of the same new monomial, and likewise the smooth ones, by addition of bounds. Splitting off all scalar terms gives exactly the same form for the next step. Normalizations of the vacuum pushes cancel by dividing by the unmarked density. The use of prices depending on the actual inputs causes no change of measure.

We give the bookkeeping explicitly. Fix \(j<N\) with \(r_j\le n^{t_0+o(1)}\). After removing the scalar exponential, let \(u_j(S)\) be the sum of the smooth and rough prices for \(S\) at level \(j\). Put \(T(S)=\min_{\mathcal T\ \mathrm{tree\ on}\ S}\prod_{e\in\mathcal T}d_e\), the spanning product **without** the extra vertex, with value one for a singleton. Then
\[
          u_j(S)\le n^{o(1)}\, r_j^{-\sigma} T(S)^{-\sigma}.
                                                                  \tag{70'}
\]
This is an upper bound even for subsets which have not had space to merge by \(j\). To see it, expand the price inequalities additively back to the original singleton leaves. A first-step nonsingleton can be treated as a merger at \(m=N-1\) using (68'). Each merger has at least two children, disjoint and exhausting its subset. Between mergers a propagated smooth price is multiplied by **exactly the upper bound** \(L^{-\sigma}\), with no other constant. The first step of a rough pair on a branch costs at most \(n^{o(1)} L^{-\sigma}\), as \(L=n^{o(1)}\) uniformly. After one such step its linear output is smooth. If the branch ends in a merger, its last step uses (69') instead of a smooth multiplier. Losses of a bounded number of powers of \(L\) at each merger cost \(n^{o(1)}\). There are at most \(|S|-1\) mergers and at most \(2|S|-1\) maximal branches. The number of tree shapes, allocations of subsets and types is bounded in terms of \(k\), with \(O_k((1+\log n)^k)\) choices of merger levels. No subpower loss is being raised to a power of order the total number of levels.

Telescoping the linear factors gives \(r_j^{-\sigma}\) and for each \(a\)-child merger at \(m\) the additional \(r_m^{-\sigma(a-1)}\). A fine point is within \(O(r_m)\) mesh steps of its ancestor, by geometric summation using N/Lattice/Subdivision.lean 93–126. Therefore the original representatives of the children can be connected by \(a-1\) edges of lengths at most \(C r_m(1+D)\), where \(D\) is the diameter in (69') in level-\(m\) units. The exponential in (69') absorbs \((1+D)^{\sigma(a-1)}\) at cost \((1+B_m)^{O_k(1)}\). Connect in this way also for (68'). The union is a spanning tree of \(S\), proving (70'). A scalar freshly produced has no larger bound than the corresponding linear output estimate. Hence the coefficients of \(c\), accumulated over at most \(O(\log n)\) steps, are \(n^{o(1)}\). In particular the same holds for the supremum of each coefficient in
\[
                  e^{-c(z)}\prod_i(1+z_i F_i)
                              =\sum_S z^S U_S .                   \tag{71'}
\]
Here \(F_i\) in (71') are the original tests. Use their joint gauge average when conditioning on the coarser field. The scalar and the choices of representation can depend on the placements and on \(j\).

The iteration has the following consequence on \(\mathcal G\) at \(j\). With superscript av denoting the site gauge average, we have
\[
 \left|\mathbb E[U_S^{\rm av}\mid U_j^{\rm field}]\right|
 \ \le\ n^{o(1)}D_{r_j}(S)^{-\sigma}
                 \prod_{C\ {\rm near}}\big(1+a_C^{-1}\big).
                                                                  \tag{72'}
\]
Here \(U_j^{\rm field}\) is the blocked field, and near includes at most \(k\) **distinct** components, those within \(D_b/5\) of one of the level-\(j\) anchors. Indeed the conditional mean is the coefficient of (66') with the scalar removed, divided by the vacuum. Any contributing product partitions \(S\). Each part contributes one price (70'), from either an exponent term or a replaced label. Attaching one edge of length \(r_j\) to \(*\) per part proves the displayed distance bound. For the gas use the proof of (57) with all the replacements in the *same family*. A short replacement lies in a near component. For each such component pay at most twice the product of the individual marked bounds for its residual sum in absolute value, and divide by its short gas only once. Unmarked short sums of untouched components cancel. Long labels, including any of the marked ones that are long, pay for all components they touch as in (56), using the exponential masses and summing the remaining unmarked long weights. In detail the extra factor from such components is bounded by the product over long labels of \((2 e^{2b^6\lceil b^h\rceil})^{h_i'}\), absorbed by half the exponent as before. The remaining marked sums use their respective price bounds, and the remaining unmarked long product is bounded by a constant. This proves (72') without taking multiple powers of a small denominator. On the exceptional event use the \(n^{o(1)}\) bound of (71') and conditional Jensen.


### An exterior test with its probability retained

**PROVED.** Still on the reference torus, let \(0\le A\le1\) depend only on the level-\(j\) links at distances exceeding \(4D_b\lceil b^h\rceil\) from every designated anchor (enlarge the constant if necessary). For every fixed \(q>1\), (58) has the following version, without any separation condition on the anchors,
\[
       \mathbb E\left[{\bf1}_{\mathcal G} A
                      \prod_{C\ {\rm near}}(1+a_C^{-1})\right]
                    \le C_{q,k}(\mathbb E A)^{1-1/q}.             \tag{73'}
\]
Indeed expand the product over distinct indicated components and apply (59). The factors \(A(U)\) and \(A(U')\) are identical, since the indicated components live in their designated neighborhoods. For fixed records in the integration following (59), the remaining integral at \(U'\) is bounded by
\[
       (\mathbb E A)^{1-1/q}
       \mathbb P\big(E_f\ge v_f\text{ for the unhit faces}\big)^{1/q}
\]
by Hölder and \(0\le A\le1\). Thus the exponent on unhit faces can be reduced by the fixed factor \(1/q\). It still absorbs the \(z^{-2+o(1)}\) term and all enumeration costs as in (59). For this argument a first vertex need only be near one of \(k\) specified anchors. A component near more than one is still selected at most once. This proves (73'). This step differs from estimating a high moment of an inverse gas, for which the surgery would have removed too few denominators.

**PROVED — shell estimate.** Fix a sufficiently small \(\epsilon>0\). If \(R_0\ge n^{2\epsilon}\), take \(r_j\le R_0 n^{-\epsilon}\) maximal among the spacings, so \(r_j\ge R_0 n^{-\epsilon-o(1)}\). The estimates (53) onward concerning the rare set and reverse transitions use \(b_i\asymp\log n\), which holds along all these steps. Surround the union of boxes of radius \(\lfloor R_0/3\rfloor\) by a shell of fixed thickness greater than the interaction range. One can take the vertices at maximum distance within four steps of that radius from the nearest mark, and record all links on that band. No plaquette can meet strict interior and strict exterior across the band. All stencil vertices lie well inside. Inside conditioning on the shell is therefore exactly conditioning on shell and exterior. Let
\[
                    \varphi_S=\mathbb E_{\rm ref}
                                      [U_S\mid\text{shell}].
\]
This function of the shell is specified by a finite interior Wilson integral, with the same scalar coefficients \(c\) as above. Its sup norm is \(n^{o(1)}\).

Let \(A_0\) be any shell event. Take a multiplier supported there of modulus at most one, with phase making its pairing with \(\varphi_S\) equal to \(\mathbb E|\varphi_S|{\bf1}_{A_0}\). Site gauge averaging on the stencil vertices leaves that pairing unchanged. Use the iteration preceding (62') on **two** regions, the entire list of marks and the shell. The first test can have bound \(n^{o(1)}\). The localized reverse iteration on the multiplier is dominated in modulus by the same iteration on \({\bf1}_{A_0}\). The latter is a function \(A\) between zero and one, with expectation \(\mathbb P(A_0)\), since the localized kernels are the actual conditionals on the smaller lists. An error smaller than every inverse power here would also suffice. Its support stays at distance at least \(R_0/(5r_j)\) in level units on the fine tail, since all enlargements total \(O((\log n)^{90}r_j)\) in mesh steps. This distance exceeds the fixed polynomial in \(b_j\) required in (73'). For the marks use the full level-\(j\) conditional expectation by the \(L^1\) comparison in the same iteration, and apply (72'), (73'). This gives for arbitrarily large fixed \(D\)
\[
     \mathbb E|\varphi_S|{\bf1}_{A_0}
       \le n^{o(1)}D_{r_j}(S)^{-\sigma}
                        \mathbb P(A_0)^{1-1/q}+O_D(n^{-D}).       \tag{74'}
\]
All errors are uniform in the event and the marked locations under consideration.

For each fixed \(q'<q\), this implies the same bound on \(\|\varphi_S\|_{q'}\) with the probability factor removed. In fact with \(B=n^{o(1)}D_{r_j}(S)^{-\sigma}\) denoting the front bound, apply (74') to \(\{|\varphi_S|>v\}\) to get probability at most \((2B/v)^q+O_D(n^{-D}/v)\). Integrate the tail above \(B\) up to the sup norm, taking \(D\) arbitrarily large and using \(B\ge n^{-O_k(1)}\) after enlargement. Below \(B\) use one. This proves the assertion, for any desired \(q'\) by choosing \(q\) larger.

**PROVED — changing the torus and removing \(c\).** Use a single retained chamber of the fixed width in the proof of (62'), containing the entire configuration including the shell in its interior. This is possible since \(t_0<1\). Place the marks first in this chamber of the reference, using their exact relative positions, and use this reference calculation for \(c\). The function \(\varphi_S\) on the same shell in the destination is the identical conditional mean of \(U_S\) there. This follows by cancellation outside the shell in the positive finite Wilson integral. No representation of histories on the destination is needed.

Apply (42) to the single nonnegative test \(|\varphi_S|^p\) for any fixed \(p\ge1\) (this \(p\) is a moment order). For \(d'\) reflected copies in the reference, Hölder bounds their expectation by \(\mathbb E_{\rm ref}|\varphi_S|^{p d'}\) since they have the same distribution. Taking the \(1/d'\) power and then a \(p\)-th root, we have
\[
           \|\varphi_S\|_{p,\mu}
         \le C^{1/p}\|\varphi_S\|_{p d',{\rm ref}}
         \le n^{o(1)}D_{r_j}(S)^{-\sigma}.                      \tag{75'}
\]
We can take \(p d'\) arbitrarily large **fixed** since \(P\) is fixed in the refining limit. This avoids having to compare the probabilities of any thin shell event between two different tori. The same bound holds given just \(\mathcal E\), by conditional Jensen.

The left side of (64') is exactly the quotient of (71') by its destination mean. The coefficients of that mean on nonempty sets obey the bound in (75'), as do the coefficients of its reciprocal by the geometric series and the joining inequality after (63'). Taking the conditional expectation of the quotient therefore proves (65') with \(r_j\) for \(R_0\). Replacing \(r_j\) by \(R_0\) loses at most \(n^{\sigma k\epsilon+o(1)}\) since each spanning tree uses at most \(k\) edges. For \(R_0<n^{2\epsilon}\) the bounded coefficients in (64') suffice with loss \(n^{2\sigma k\epsilon}\). Taking \(\epsilon\) arbitrarily small proves (65') in the stated logarithmic sense. All uses of lower powers or of bounded support in this argument refer to fixed parameters before this last choice of \(\epsilon\).


### Turning observations off in the normalized law

**PROVED from (65').** Fix \(3/\sigma<t_0<1,\ R_*=\lfloor n^{t_0}\rfloor\). The following bound is for the original single-step experiment of (35), with the exact other list \(Y\). For every fixed \(\alpha>0\), uniformly in \(0\le a\le n^{-\alpha}\) and \(i\), and every one of the four real components \(f\) of \(X_i\),
\[
    \mathbb E\left|\mathbb E[f\mid Z_a,Y]-\mathbb E[f\mid Z_a]\right|
                             \le n^{-\sigma t_0+o(1)} .          \tag{76'}
\]
The proof uses the three-dimensional geometry of this list. It does not assume that the posterior is in the class of unmarked Gibbs laws used in (65').

For received values \(z=(z_i)\) use weights \(0\le\theta_i\le1\) and let \(\mu_{\theta,z}\) be the Wilson law reweighted by
\[
                   \exp\left(\sqrt a\sum_i
                                    \theta_i z_i\cdot X_i\right)
\]
and normalized. Use \(A=\{i:\theta_i>0\}\). For a fixed list \(S\) of component tests (a list of occurrences, so that distinct occurrences can agree), consider
\[
         K_\theta(S;H)
             = {\rm cum}_{\mu_{\theta,z}}(F_i:i\in S,\ H(Y)),
                       \qquad |H|\le1 .                         \tag{77'}
\]
Here cumulant means the coefficient of the product of all square-free variables in the logarithm of the joint moment polynomial, i.e. the expectation of the product of one plus variable times test is taken **before** its logarithm. At \(\theta=\mathbf1\), \(S=\{f\}\), taking the supremum over \(H\) of the absolute value gives the conditional mean absolute difference in (76') at that output, by the sign of the conditional difference as a function of \(Y\). One can equivalently use a bounded measurable \(H(z,Y)\) throughout, keeping its dependence on the entire output fixed as \(\theta\) changes.

Give a test the spatial base point of its link, using \(d=1+{\rm dist}_\infty\) on the three-dimensional section. For the two faces use the same base point, measuring all centres at the lower time. The raw stencils have uniformly bounded radius. For fixed \(S,A\) put
\[
        R=\min\big(R_*,\min_{i\in S,\ j\in A}d_{ij}\big).
\]
For \(\theta={\bf1}_A\), and locations of \(S\) within \(O_{|S|}(R_*)\) of one another, the terminal estimate is
\[
        \mathbb E_z \sup_H |K_\theta(S;H)|
                              \le n^{o(1)}D_R(S)^{-\sigma}.       \tag{78'}
\]
The output law in this estimate is always the **original** experiment. Only the marginal on \(A\) matters for the bound. It is the correct output law for the partially observed experiment with exactly \(A\) retained.

For the proof let \(W_T\) be as in (64'), and use the quotient
\[
 \frac{\displaystyle \sum_{T\subset S} v^T
               \mathbb E[W_T H(Y)\mid Z_{a,A}]}
      {\displaystyle \sum_{T\subset S} v^T
               \mathbb E[W_T\mid Z_{a,A}]}.                      \tag{79'}
\]
The coefficient at \(S\) is (77'), since differentiating the conditional log moment with respect to the variable of \(H\) gives this ratio and the unconditional Wick denominator cancels. For a nonempty \(T\), the numerator coefficient is bounded uniformly in \(H\) by
\[
       \mathbb E\left[
        \big|\mathbb E[W_T\mid Z_{a,A},Y]\big|
                                             \mid Z_{a,A}\right].
\]
The denominator coefficient has the same bound. The bound for the empty set is one. All the data in this display are obtained by a channel from the exterior for \(T\) at radius \(cR\), with \(c>0\) fixed small, except possibly for \(R\) bounded when (78') is trivial. This uses \(R_*=o(n)\) to include \(Y\). Conditional Jensen and (65') therefore bound every fixed moment norm of the displayed majorant by \(n^{o(1)}D_R(T)^{-\sigma}\), with the constant rescaling of \(R\) harmless. Expand (79') by the geometric series. Each product on the full set uses a partition. Hölder with at most \(|S|+1\) factors and the joining inequality following (63') prove (78'). The pointwise majorants just used also justify the bound for an \(H\) depending on discarded outputs. No conditional centering relative to those outputs is required.

The identity used for nonterminal steps of the proof is
\[
 K_\theta(S;H)
    =K_{\theta^{j,0}}(S;H)+
      \sqrt a\sum_{\lambda=1}^4 z_{j,\lambda}
        \int_0^{\theta_j}
                 K_{\theta^{j,v}}(S\cup\{X_{j,\lambda}\};H)\,dv,  \tag{80'}
\]
where \(\theta^{j,v}\) changes the \(j\)-th weight to \(v\). In the union append a fresh occurrence. This follows by differentiating the log of the unnormalized moment integral. The subtracted log normalizing constant has no test variables. The derivative is exactly insertion of one additional variable in the log moment as in (79'). At fixed output all differentiations and integrations here concern bounded random variables and finite generating series. In particular (80') has **no term closing off a disconnected pair of neighboring observations**.

### A finite stopping argument

**PROVED.** Always choose \(j\) nearest to the current \(S\) among \(A\), using a fixed order for ties except that a partially weighted observation has priority. There is at most one of these, and if present it belongs to the list of locations of \(S\), so the minimum is one. Start at all weights one, with \(S\) a singleton. The first term of (80') just deletes a site. Call use of the integral term an addition and write \(m'\) for the number of additions already made. The locations of \(S\) are within \(m' R_*\) of the initial one, since we stop at \(R=R_*\) without applying (80'). In this case use (78') with the radius \(R_*\). This stopping rule includes an empty \(A\).

Use a second stopping rule as follows. Choose
\[
        0<\eta<\min(1/10,\alpha/100),\qquad
                    \alpha m_0/4>\sigma+1
\]
with \(m_0\) integral. Bin distances \(u\in[1,R_*]\) by \(\lfloor\log_n(u)/\eta\rfloor\). For each addition record the bin of its distance to the list immediately before adding. Stop also at any node with \(m'\ge m_0\) at which at most \(\eta m'\) of the previous additions had bin **strictly higher** than the bin of the current \(R\). Use (78') there. If the node has a partial weight, \(R=1\) and we use just the universal bound on a cumulant of that fixed number of bounded variables. This equals the form of (78') since \(D_1(S)=1\).

The number of additions is bounded by a constant depending only on these parameters. Indeed, after the first \(m_0\) additions, a new addition in the highest bin is impossible. If the total possible number in strictly higher bins is at most \(C\), an addition in the next bin is possible only while \(m'<m_0\) or \(m'<C/\eta\). This inductively bounds the number in each bin down through zero. There are at most \(1+\lfloor1/\eta\rfloor\) bins. Deletions introduce no multiplicity in counting a path by its ordered list of additions. Given that list, until the next indicated addition each preceding nearest choice is deleted. The final deletions continue until a stop. Except at integration endpoints of measure zero, the partial-weight status depends only on this discrete history. Each sequence of the nested integrals has volume at most one. Thus each ordered list of locations and component choices contributes at most once, even though there may be a very long intervening sequence of first terms in (80').

Restrict the original output to \(\max_i |z_i|\le\log n\). The omitted probability is smaller than every inverse power of \(n\) by the Gaussian tail and \(m=O_p(n^3)\). We can make this restriction before expansion since the initial covariance is bounded. In the expansion at a node with \(m'\) additions we pay at most \((4\sqrt a\log n)^{m'}\) for the coefficients and the component choices. After this bound we can use the unrestricted estimate (78') at the leaves. No change of the law of *all* outputs as powers change is involved.

For completeness here are the location sums of the leaf bounds. For a fixed number of vertices, replace \(D_R(S)^{-\sigma}\) by the sum of the corresponding products over all trees on \(S\cup\{*\}\). Delete \(*\) from such a tree. Each component has **one** charge \(R^{-\sigma}\). Given one position in a component, sum all other positions along its tree, using
\[
              \sup_x\sum_y(1+{\rm dist}_\infty(x,y))^{-\sigma}
                                      \le C_p                    \tag{81'}
\]
on the section, because \(\sigma>3\). The bounded number of orientations and copies per site, including repetitions of a link, costs just a constant per occurrence.

At stops with \(R=R_*\), all locations lie in a ball of radius \(m'R_*\). The initial position is fixed, so its component retains the full \(R_*^{-\sigma}\). Each other component can start at cost \(O_{m'}(R_*^3)\), absorbed by its charge. Thus the total for each \(m'\), before the observation factors, is \(n^{o(1)} R_*^{-\sigma}\).

At another stop write the final bin as \([n^s,n^{s+\eta})\). There are \(e\le\eta m'\) exceptional additions of higher bin. For each choice of their indices pay \(O_{m'}(n^{3e})\) to specify their positions. All other positions lie in the union of \(e+1\) balls of radius \(m'n^{s+\eta}\) about these and the starting position. Indeed each nonexceptional addition lies within \(n^{s+\eta}\) of some earlier position, and one can trace this back to one of the specified positions. Bound \(R^{-\sigma}\) by \(n^{-s\sigma}\). Each tree component containing a specified position can be summed at bounded cost by (81'), dropping further restrictions. For any other component choose one point in the union of balls at cost \(O_{m'}(n^{3(s+\eta)})\), then use (81'). Its cost including its charge is \(O_{m'}(n^{3\eta})\). There are at most \(m'\) such components. All choices of exceptional indices, bins and trees have bounded multiplicity at these fixed orders. Including the observation factors, the total at these stops is at most
\[
                 n^{(-\alpha/2+6\eta)m'+o(1)}
                      \le n^{-\alpha m'/4+o(1)} .
\]
By the choice of \(m_0\) this is negligible even compared to \(R_*^{-\sigma}\). The two stopping bounds give (76').

**PROVED — original powers.** The difference in (76') has modulus at most two. Bound its second moment by twice its first, then use (35), summing the four components and the \(m\) links. In particular \(J'(a)\le n^{3-\sigma t_0+o(1)}\) on this interval. Integrating and applying the two-rectangle argument of (38) gives, for each fixed \(\alpha>0\) and each \(3/\sigma<t_0<1\),
\[
  32\beta^2m^2\,
      \mathbb E\!\left[C_{ij}^2\,{\bf1}_{\{\min(a,b)\le n^{-\alpha}\}}\right]
                       \le n^{3-\sigma t_0-\alpha+o(1)} .
\]
Taking \(t_0\) as close to one as desired proves the rate
\[
  \boxed{\displaystyle
  32\beta^2m^2\,
      \mathbb E\!\left[C_{ij}^2\,{\bf1}_{\{\min(a,b)\le n^{-\alpha}\}}\right]
                       \le n^{-2/5-\alpha+o(1)} .}                \tag{82'}
\]
This is an inner-limit estimate for each fixed sufficiently large supplying period. In particular it contributes zero in the stated order of limits. The proof does not substitute \(\alpha=0\). In (80') each addition then loses the small factor that paid for the terminal sums in the second stopping rule.


## A subpower cutoff with explicit rate

**PROVED below with the same inputs.** The loss at each addition in (80') can in fact be allowed to go to zero as a power exponent. Put
\[
        v_n=\log\log\log n,\qquad
        Q_n=\exp(v_n^{\,2-\epsilon}),\qquad
        a_n=\exp[-(\log n)/Q_n],\qquad 0<\epsilon<1 .
\]
For \(\sigma=17/5\),
\[
   \boxed{\displaystyle
    32\beta^2m^2\,\mathbb E[C_{ij}^2
                      {\bf1}_{\{\min(a,b)\le a_n\}}]
                       \le n^{-2/5+o(1)}.}                       \tag{83'}
\]
The estimate allows, for example, every cutoff \(n^{-1/(\log\log n)^D}\) with \(D\) fixed positive. It excludes no fixed positive power setting from the unresolved region. We give the quantitative details because simply taking a diagonal in (82') would give no explicit such cutoff.

### Improving the surgery loss

**PROVED from the cited geometric input.** We may replace the positive error coefficient \(z^{-2+o(1)}\) of (52) by
\[
                         \exp(-z^{2-o(1)}),\qquad z=\log\log b . \tag{84'}
\]
Here \(z^{2-o(1)}\) is bounded below by \(z^{2-\delta}\) eventually for each fixed \(\delta>0\). We only use this on the reference. The point is to give somewhat more weight to larger truncation thresholds.

In detail, use D 12320–12335 and 12404–12460, in particular the estimates there **before** taking the minimum. For any \(\lambda\) in the indicated list range from \(H^{5/8}/\sqrt b\) to \(H^{7/8}/\sqrt b\), (753), (754) and the proof of (758) give, with \(S_\lambda\) the changed set and \(e_\lambda\) the hit energy,
\[
 V(U')-V(U)+C_2 |S_\lambda|\log b
        \ \le\ -c_b e_\lambda+
            C_b b\lambda\sum_{f\in\mathcal P_C:\ a_f>c\lambda}a_f
                         +o(1).                                 \tag{85'}
\]
Here \(c>0\) is fixed small, \(1/c_b,C_b\le z^{o(1)}\), and as in (52) a truncation error can be kept exponentially small in \(b\). The hit set contains every face of the component with \(a_f>\lambda\), by taking radius zero at its vertices. All these inequalities are for every permitted perturbation.

Take thresholds \(\lambda_i=\lambda_0\,2^{-i}\), \(0\le i\le M\), from the upper end to the last one in range, so \(M\asymp z^2\). Give them weights \(w_i=e^{-\omega i}\), \(0<\omega\le1/4\). For an individual face with \(a_f>c\lambda_M\) let \(i_0\) be the first index with \(a_f>c\lambda_{i_0}\). The total positive term contributed by that face after weighting and summing is at most
\[
                    C C_b w_{i_0} E_f ,
\]
by the geometric sum and \(\lambda_{i_0}\le\min(a_f/c,\tau)\). If \(i_0\le M/2\), every index from \(i_0+j_0\) onward counts its full hit energy, for a fixed \(j_0\) with \(2^{-j_0}<c\). Thus for \(\omega M\) sufficiently large these indices give total hit weight at least \(c' w_{i_0}/\omega\), with \(c'>0\) absolute for fixed \(j_0\). Choose \(\omega\) a sufficiently small fixed multiple of \(\min(1,c_b/(1+C_b))\). Then half the negative weighted term absorbs all these earlier faces' positive terms, and \(\omega M\ge z^{2-o(1)}\). The remaining positive terms are at most \(C C_b e^{-\omega M/2}\mathcal E_C\). Divide by \(\sum w_i\ge1\) and select an index minimizing the right side of (85') with half the hit term set aside. This proves (84') with the other half retained. The threshold choice depends only on the original field and the component, and the geometric and counting properties of (52) are unchanged.

### Quantitative range of the conditional estimates

**PROVED.** In (65') take \(k\le 10 Q_n+10\), and \(q\le (10 Q_n+10)^2\), at fixed \(t_0<1\), allowing the diameter to be at most \(C(k+1)n^{t_0}\). The estimate continues to hold. For clarity its extra multiplicative cost may be taken to have logarithm at most \(O((\log n)^{3/4})\) on a sufficiently fine tail. Any fixed power of \(k+1\) times this logarithm is still \(o(\log n)\). We justify this uniform version of the preceding proof.

Write \(b_*=\log n\). Along the levels involved \(b\asymp b_*\), \(z=v_n+o(1)\), \(k,q\le b_*^{o(1)}\), and every fixed power of \(k+1\) and of \(\log b_*\) is \(H^{o(1)}\) uniformly. The following accounting uses absolute bounds throughout.

* The log of the initial gauge average has at most \(2^k\) coefficients, each of modulus at most \(\exp(O(k\log(k+2)))\) by expanding the log and counting ordered partitions. A contributing support is the union of at most \(k\) bounded stencils with a connected intersection graph, of cover number \(O(k)\), taking a bounded enlargement at each mark. In the initialization after (67') a monomial before collapse involves only partitions of its variable set. For each such choice and connected grouping, the sum of vacuum masses for sets of decorated labels is bounded by \(\exp(O(k)y_N)\) by the earlier bound on the union. Thus the logarithm of an upper price bound is at most a fixed polynomial in \(k+1\) and \(1+\rho_N\). One need not count arbitrary subsets of the set of monomials.
* Take \(J_0=2^{k+1}\) in the occupancy argument. It was an exact one-step rescaling using the already given shipPrice, so does not require a mesh threshold depending on \(J_0\). The log of \(1/\delta\) is \(O(k+\log b_*)\). In (67') the rough cost relative to \(L^{-\sigma}\) has log \(O(1+\sqrt{b_*}+\log L)\). At each later application one can take \((c_m^*)^{-1}=8(1+\exp(\sqrt{b_{m+1}}))\). At the first step increase this inverse further by a factor larger than one plus the total initial price. Accordingly, the front costs of (68'), (69') have logs bounded by \(O((1+\sqrt{b_*})\,{\rm poly}(k+1,\log b_*))\), where poly denotes some fixed polynomial with nonnegative coefficients. This use of Towed selects a single coefficient and divides by its weight. It introduces no constant depending on the dimension of the temporary polynomial ring.
* The trees in (70') have at most \(2k\) nodes before specifying levels. For instance specify at each node its subset, its parent index in a numbered list, one of two types and its level or the end of a branch. This costs \(O(k^2+k\log b_*)\) in the log count. The absorption of diameter powers uses \(\sup_{D\ge0}(1+D)^j e^{-D/s}\le (1+js)^j\) for \(j\ge1,\ s>0\). Thus the costs up to (72'), including the scalar exponential and the partition sums, have log \(b_*^{1/2+o(1)}\) at most. In (72') each short component is divided out once, and the number of near components is at most \(k\). The long-label estimate has the same absolute constants per replacement, with at most \(k!\) possible orders. The exceptional term has the sup norm of (71') times the probability in (55).
* For (73') allow moment orders up to \(10(d'+1)(k+q+1)^2\), where \(d'\) is the fixed number in (75'). The weakened negative coefficient \(z^{-o(1)}\) divided by any of these orders still dominates (84') with any fixed multiple, since \(\log Q_n=v_n^{2-\epsilon}\). The remaining coefficient times \(H\) is \(H^{1-o(1)}\). This dominates the log enumeration cost per marked vertex. Indeed if \(l\) vertices are specified altogether, they can be listed by rooted trees with root within \(D_b/5\) of one of \(k\) anchors, at most \(k\) components, and total log cost \(O_h(l(\log b+\log(k+1)))\). Recording a subset of the indicated components can also be charged \(O(k)\) in the logarithm. For the changed sets the count per changed link costs \(O_h(\log b)\) since \(l\le k\lceil b^h\rceil\). The simultaneous cost error from truncation is still negligible. This gives (73') with log cost at most polynomial in \(k+1,\log b_*\), including the empty choice.
* In the shell proof use the largest spacing below \(R_0/b_*^M\), with a fixed \(M>100h+200\). For \(R_0\le b_*^{2M}\) use the trivial bound instead, losing \(O(k\log b_*+k\log(k+2))\) in the log. Otherwise the cut exists and \(r_j\ge R_0/b_*^{M+1}\) by the slow ratio bound. The distance to the multiplier support suffices in (73'). There are still just two regions in Lemma 205, with error bounded after iteration by \(\exp(-c b_*^3)\) since (71') costs \(\exp(b_*^{1/2+o(1)})\). In passing from (74') to an order \(q'\) use a Hölder order at least \(2q'\). Even after taking the required roots, errors of this size are negligible since \(D_{R_0}(S)\le n^k\) and the moment orders are \(b_*^{o(1)}\). All marked stencils and the shell still fit in the single fixed chamber because \(kn^{t_0}=o(n)\). Thus (75') and the series division following it apply, costing at most polynomially many factors of log size \(b_*^{1/2+o(1)}\) and \(\exp(O(k\log(k+2)))\) summands. This proves the stated uniformity.



### A different radius for every occurrence

**PROVED.** For a list \(S\) of \(k\le 9Q_n+5\) occurrences at any stage of (80'), define
\[
       R_i=\min\left(R_*,\ \min_{j\in A}d_{ij}\right)
                 \quad(i\in S).
\]
Let \(D_{\bf R}(S)\) be the spanning product with length \(R_i\) on the edge \(i*\). Then for all the powers under consideration we have, restricting the expectation to \(\max_j|z_j|\le\log n\) if a partial weight is present,
\[
                 \mathbb E_z \sup_H |K_\theta(S;H)|
                      \ \le\ n^{o(1)}D_{\bf R}(S)^{-\sigma}.     \tag{86'}
\]
The centres may all lie within \(k R_*\) of the initial one. As before, occurrences retain their multiplicities.

Here is the proof. Put an edge between two occurrences when \(d_{ij}\le\max(R_i,R_j)/(10k)\) and take connected components \(G\). Along any edge the smaller radius is at least \((1-1/(10k))\) times the larger, since the distance to the remaining list, capped at \(R_*\), is one-Lipschitz. Radii in a component are thus within a factor two. Write \(R_G=\min_{i\in G}R_i\). Take a sufficiently large absolute \(C_0\) and in each group with \(R_G>C_0 k\) use the union of interiors with radius \(s_G=R_G/(100k)\) about its sites. These interiors are separated from those of every other such group by more than the plaquette interaction range. They also stay far enough from the stencils in smaller groups and from all active data, by the lack of edges between groups and the definition of \(R_i\). Increase \(C_0\) to allow whole stencils and boundary conventions. For smaller groups leave their raw variables exposed.

Given all links outside these interiors, including the links of the small groups, the Wilson measure factors over the interiors by the plaquette action. Use in (79') the product of the Wick polynomials **normalized separately by group**. This is legitimate since it multiplies numerator and denominator by the same invertible scalar polynomial relative to the previous normalization. For a coefficient at \(T\subseteq S\), its conditional expectation on the raw exterior is now exactly the product of the individual conditional means for \(T\cap G\). In a large group the conditional mean depends only on its own exterior band, as follows either from the same factorization or by filling in the other interiors by integration. Use (65') at \(s_G\) with its quantitative constants. A small group uses the trivial sup bound and \(s_G=1\). Thus products appearing in the estimate of the quotient (79') are bounded by Hölder and conditional Jensen, using moment orders at most \(k^2+k\) on the raw exterior. For clarity, first bound the \(L^k\) norm of each coefficient majorant by contraction to the outside observations from that exterior, and bound its raw product in \(L^k\) using \(k\) groups and order \(k^2\). Apply Hölder once more across the at most \(k\) nonconstant factors in a term of the quotient. Empty numerator coefficients cost at most one.

Each of the resulting spanning trees for \(T\cap G\) has edges to \(*\) of length \(s_G\). Replace these by the actual radii, losing a factor at most \(C k\) per edge before taking the power. The union across groups and across the parts of the quotient is a tree at those actual lengths. It has product at least \(D_{\bf R}(S)\). All multiplicities and losses, including the moment bounds just proved, cost \(n^{o(1)}\). If there is a partial observation \(j\), average first under the law having mean \(\theta_j\sqrt a X_j\) for that observation and the original means for the other active ones. This gives exactly the required posterior, since the squared signal lengths are constant. Relative to this law the original density on the active outputs costs at most \(\exp(2\sqrt a\log n+a)\) on the indicated restriction, by comparing the single Gaussian before integrating over inputs. It suffices to keep the restriction at that one coordinate. This proves (86').

**PROVED — charging the whole history.** Here we stop at \(R=R_*\) as before, or simply after \(K=\lceil 8 Q_n\rceil\) additions. Write \(r_t\) for the distance from the new occurrence to the previous list at addition \(t\), \(1\le t\le k-1\). Then
\[
               D_{\bf R}(S)\ \ge\
                   (2k)^{-k}\prod_{t=1}^{k-1}r_t
                 \begin{cases}
                     R_* &\text{if stopped at } R=R_*,\\
                     1   &\text{otherwise}.
                  \end{cases}                                   \tag{87'}
\]
To prove this, for any threshold \(s\le R_*\) with \(s>1\), mark the initial location and all additions of distance at least \(s\). They are pairwise separated by at least \(s\) in the \(d\)-convention. If there are \(h_s\ge1\) marked additions, every marked occurrence before the last one has final \(R_i\ge s\), since at that last addition *every* previously present point was at least \(s\) from the entire remaining list and the list of active outputs only shrinks. In the case \(R=R_*\) every occurrence has final radius \(R_*\).

In an arbitrary spanning tree delete the edges of length \(\ge s/(2k)\). A remaining component not containing \(*\) has at most one marked point, by the triangle inequality and the path length. The component of \(*\) cannot have any marked point of radius at least \(s\), by applying the Lipschitz bound to the path up to its one edge to \(*\). Hence at least \(h_s\) edges were deleted, or at least \(1+h_s\) at a full-radius stop, including when \(h_s=0\). Compare sorted lists of lengths at these thresholds, using that all edge lengths are at least one. This proves (87').

By (81') the sum for adding the \(t\)-th location with charge \(r_t^{-\sigma}\) is bounded by \(C t\), since the maximum of the \(t\) individual inverse powers is at most their sum. The number of locations in the section does not enter. Ties and repeated locations are included. As in (80'), a list determines all the intervening deletions. Thus at each length \(k-1\) the additional count and integration cost in the bound is at most \((2k)^{\sigma k}(C\log n)^k k!=n^{o(1)}\), besides the powers \(a^{(k-1)/2}\). At full radius (87') has already given \(R_*^{-\sigma}\). At order \(K\) we have \(a^{K/2}\le n^{-4}\). The omitted Gaussian tail and the number of possible lengths are harmless. This proves (76') with \(a\le a_n\) and the same \(t_0\). Applying (35) and then taking \(t_0\) arbitrarily close to one proves (83'). In fact there is the additional factor \(a_n\) on the right before the subpower convention.

**ARGUED — scope.** The extra radius estimate and (87') avoid a loss at each return to a short distance after an earlier distant addition. The remaining order restriction here comes in particular from the cost of the inverse-gas integration at high moments. At fixed positive power the factor \(a^{K/2}\) in this proof does not control the enumeration or the source costs.


## A real likelihood on an entire part of one slice

**PROVED below, subject to the stated construction inputs and the slow selection in this section.** A different argument replaces the cutoff in (83') by a constant times \(1/\beta\). There is a \(c>0\), independent of the mesh and of the supplying period, such that
\[
 \boxed{\quad 32\beta^2 m^2\mathbb E\!
     \left[{\bf1}_{\{\min(a,b)\le c/\beta\}} C_{ij}^2\right]
                         \le n^{-2/5+o(1)} .\quad}              \tag{88'}
\]
Here and below a logarithmic-rate inequality at each fixed supplying period suffices. In particular a constant in the \(o(1)\) is allowed to depend on that period. We prove this directly from real perturbations. The number of observations allowed in the perturbation is unbounded. The proof uses no passage from finitely many formal moments to a function by assertion of analyticity.

The important points are as follows.

* The site gauges have their own high-temperature expansion. Its local small quantity is quadratic in the received fields, even on the exceptional plaquettes. On healthy sets there is another gain of order \(\tau^2\), including in the regular-function bounds.
* At one step the occupancy loss in (66') can be made linear in the multiplicity. This makes it possible to replace a real activity by many labeled copies. We use the polynomial statement for arbitrarily many variables, with uniform estimates, and remove variables of large individual cost before passing to real activities.
* We retain the small output price one line before it is bounded by one in the source proof. This and the linear decay in (67') are needed in different parts of the iteration.
* We use two cell sizes for the reverse comparison. This allows **nonsmooth** perturbations costing much more than the reciprocal of the volume of the cells in D 8343. The margins in D are useful for the larger of the two sizes.

As before, all calculations with the transition history take place on the **supplying** torus. Denote a real observation vector by \(\zeta\), to distinguish it from the source variables. A likelihood on just a specified subset of the first marked step will be used. All indices in this subset have their base on a single three-dimensional lattice section. The projections of these bases to a coarser level also lie in one section. Thus no more than \(L^3\) distinct fine bases in this section have the same parent.

### A strengthened one-step estimate

**CITED and PROVED from the cited declarations.** Keep the one-step notation of (66')–(67'), writing \(x=b_m,\ b=b_{m+1}=x+g_G\log L\), \(Q\) for the target in the step, and
\[
              \lambda=-Q.{\rm rate}\in(0,1/2),\qquad
              W(b)=\exp(\sqrt{\log b}).
\]
We will impose the following bounds by stage delay. All powers of \(W\) appearing here are fixed. We may require
\[
 b^\lambda,\ b^{1/2-\lambda}\ \ge W(b)^{1000},
 \qquad L^{20}+(1+\log b)^{100}\le W(b),
 \qquad {\rm heH\ left\ side}\le b^\lambda W(b).               \tag{89'}
\]
The last is a strengthening of the condition preceding (66'). The arguments there show this at every fixed pair of stages, since at each such pair all costs besides \(b^\lambda\) in that bound are at most a fixed power of \(1+\log b\). The first two conditions also hold eventually at each such pair. In inequalities with \(W\), any fixed constants independent of the mesh can be absorbed by one additional \(W\). Below the symbol \(\lambda\) is step dependent.

Here is the more precise mixed estimate we need. For an integer \(J\ge1\) use at most \(4J\) source variables at each base of that section and occupancy bound \(N'=4JL^3\) at either end. The variables have arbitrary positive weights \(w_i\). Suppose the input to (66') has singletons with specified linear outputs as before, with prices \(s_i,r_i\) in Tale satisfying
\[
       2 w_i s_i,\ w_i r_i \le d,\qquad d= b^{-\lambda}W^{-4}/J .
\]
The higher input terms are Towed at \(w_i\), exponent \(\rho_{m+1}-4\), bound \(Jd\). Then the specified linear terms can be used and the higher output terms are Towed at the **same** weights, exponent \(\rho_m+1/2\), bound
\[
                              b^{-\lambda}W^2 .                 \tag{90'}
\]

We give the proof since neither sending \(J\) to infinity in the previous occupancy bound nor using the conclusion of Duty.pre unaltered would give (90').

1. In M₀/Tanger.lean 73–94, Many.ripe, the use of the occupancy and shipPrice hypotheses is at Photo.bidding. In M₀/Tinder.lean 36–49 the application of Palette.deck may use a different map and sets. Take for that lemma's index set of roots **all fine sites**, map the identity, and for each leaf its entire crest as the set of roots. Every crest has a point by the nonempty monomial and Offer.sites. Then Rooted for the new data follows directly from the per-site Hit in Offer.budget, by commuting the two factors in the bound. Occupancy after projection is \(L^4\). See M₀/Fruit.lean 19–22 and M₀/Permit.lean 35–57. This is just a choice of data inside the proof of Plot. It does not change any polynomial, anchors in Offer.sites, or scoping of any output. In particular it is valid for unbounded \(J\). For the shipping hypothesis take the Offer bound \(M=b^{-\lambda}/W\). Indeed the ribbon is \(b^{-\lambda}\exp(Q.{\rm relative}\,{\rm preCost})\), P₀/Daisy/Solvent.lean 24. After cancellation we need \(L^4\,{\rm siteFactor}(B_m)\exp({\rm preCost})\le W\), true by further delay since only the site factor grows at fixed stages, polynomially in \(\log b\). This proves availability of the same Volant calculation at \(M\).
2. In that calculation take the price for the exponential entries before the last shrinking to one. By M₀/Stage.lean 74–86 and M₀/Shaded.lean 31–39 it is
\[
       2\, {\rm pledgeA}(L,Q,\mu,x,B_*,j_*,k_*)/(1-{\rm sailUp}).
\]
Here the three starred parameters are those of the chosen Captain and Bikes, not a support radius or component bound. One can require this price to be at most \(b^{-\lambda}W\). Indeed use P₀/Daisy/Corral.lean 20–26,33–51,64–84, in particular scaleHome and within. In the proof of P₀/Daisy/Sparks.lean at rocketsC and awakening, lines 36–41,64–73, \(B_*\) is a function of rate zero, \(j_*,k_*\) fixed, before taking the eventual intersection. The rate bound alone gives every fixed positive loss in the exponent. If using only that bound, replace \(W\) **in (89')–(90') and below** by a larger subpower as specified in the next paragraph. Keep this extra inequality in the intersection in awakening. Use P₀/Mallow/Eco.lean 23–35,55–77 to keep the resulting strengthened amnesty. More explicitly, the lower bound on \(L\) in awakening depends on the target and teller alone. Take the maximum at each \(j'\) over the finitely many permitted partners, as in yearEnd. This length request is made at N/Integration/WilsonFundedWindowMenu.lean 27–32 before the rolls are chosen. At fixed roll, weights, register and adjacent stages the existential choice of patch in adopter fixes the patch for all actual steps at these indices. The dummy case with no such patch admits no such Cash. Thus the bound can be imposed for **all** the actual Cash data by the eventual intersection in brevity, entering at lines 33–39 of the menu. The later choices at lines 40–48 leave this bound intact. All the estimates are on the very same Cash. The proofs requiring only the original amnesty can continue to use it by forgetting this conjunct. In particular using this witness in the proof of Many.ripe has not prescribed a new transition or changed the selected representations. Its gas price straw is at most \(b^{-2}\) eventually, by the arbitrary negative rate estimate P₀/Mallow/Stove.lean 20–25 applied as in M₀/Revenue.lean 49–52 (use a strictly smaller rate). A bound by \(b^{-3/2}\) would suffice.


For definiteness use the following convention throughout this section, so that a rate-zero assertion is always enough. Write \(W_0=\exp(\sqrt{\log b})\). At a pair of stages with fine index \(j'\) replace \(W\) by \(b^{\epsilon_{j'}}\), where \(\epsilon_{j'}>0\) is at most \(1/(10^6(j'+1))\) times the minimum of \(\lambda,1/2-\lambda\) over the finitely many applicable pairs ending at \(j'\). Use \(W\ge W_0^{10}\). In (89') and for the shipping cost use this same \(W\). Both this domination and the price bound in item 2 hold eventually for the finitely many pairs. All requirements are included as in the proof following (66'), making any extra roll choice **before** the delays. This convention only uses \(W=b^{o(1)}\), (89'), and domination of \(W_0\). It does not require comparability of \(W\) across an index change. We also include any fixed-stage constants in the regular-function bound below in the entrance delays.

3. Now apply M₀/Copse.lean at stroke, lines 51–72, directly at the given weights, with the price for the input higher terms equal to \(Jd\). Both occupancies are at most \(N'\). In its notation take \(c'=d,\ W_{\rm stroke}=d,\ a_{\rm stroke}=1,\ \eta=0,\ t=\rho_m+1/2\), with the gas exponent \(\rho_m+1\). The cap argument of inventory gives
\[
  T=N'\,{\rm siteFactor}(B_{m+1})d+4Jd,\qquad T+e^TT\le M .
\]
Also \(u+N'{\rm siteFactor}(B_m)d\le b^{-\lambda}W^{-2}\), where \(u\) is the straw just bounded. Thus multiplying this last sum by \((2B_m+1)^4\) costs less than \(1/2\), and exponentiating it and subtracting one costs less than \(b^{-\lambda}W^2\). The other output cap is exactly item 2 with slack. Repegs at zero holds with unchanged weights. These verify the inequalities of stroke, using the kernel, nonvanishing and linear identities as in (66'). This proves (90').


### Using a real parameter in a square-free calculation

**PROVED.** The following elementary observation will let us use (90') with actual numbers. Keep the volume, level, likelihood and mesh fixed in this argument. Use one dual number \(w\), \(w^2=0\), to track the derivative of interest. Prices for dual numbers at any fixed radius \(r>0\) are \(|a|+r|b'|\) for \(a+wb'\). This norm is submultiplicative. When using polynomials in square-free variables, give monomials the product weights and sum these costs, as in (66').

Suppose there is an identity as in (66') on both sides of one push, for every \(J\). Denote the formal variables by \(z_\ell\). Let the desired evaluation be \(z_\ell\mapsto t_\ell\) with \(t_\ell\) an ordinary or dual number, \(\|t_\ell\|_r\le w_\ell/2\). Evaluation here is a linear map on monomials. It need not preserve products. Suppose on each side the sums of weighted uniform bounds in the **exponential and gas entries** are bounded uniformly in \(J\), including the scalar entries. The bounds can depend on the fixed system. Suppose also that on the input side the sum of bounds involving any one variable is \(O(1/J)\) at the desired evaluation. We can delete \(O(\sqrt J)\) variables, evaluating them as zero, so that ordinary evaluation in the entries, followed by forming the exponential and gas with dual-number arithmetic, gives the desired identity with uniform error tending to zero. Specifically the input entries may use **all** the original evaluations. The output entries use the retained variables.

To verify this, charge a monomial's bound at the desired radii to each variable it uses. The total charge is bounded on account of \(|S|2^{-|S|}\le1\). Delete the variables with output charge exceeding \(J^{-1/2}\), using the uniform bounds, so the decision applies simultaneously at every configuration. This produces the asserted negligible change of input. In a product of two entries the cost of terms incorrectly retained by evaluation is bounded by the sum over variables of the products of their charges, by the union bound for an intersection. In a product of \(k\) entries use this bound for each pair, with the other \(k-2\) factors paid by their total norms. It tends to zero since one charge list has small maximum and the other has bounded sum. The exponential series is controlled by the series with the extra factor \(k^2\), also convergent. The gas is a finite polynomial in the aggregated addresses. All bounds are uniform in the fields. The linear push commutes with evaluation and is bounded for the uniform norm on this finite system. This proves the assertion. Merely knowing a bound for the total output charges would not suffice to claim that collisions of labels are negligible.

We use arbitrarily accurate uniform approximants in the following sense. At a finite system all vacuum densities are bounded, and the actual positive tilted density also has a positive lower bound, by the bare formula and the strictly positive noise kernels. We can start from an exact representation and at each step take the new estimate with arbitrarily small error. The previous error is carried forward by the bounded push. A scalar factored out before the next step is a nonzero exponential with a bounded inverse for the fixed system, since the total prices of the scalar terms for all steps are finite with bounds independent of approximation. Thus at **all** levels we can arrange an error as small as desired relative to the unperturbed-in-\(w\) positive tilted density, in both coefficients. Only finitely many steps are used before taking a refining limit. There is no need to pass to a limit of the individual functions appearing in the priced expansions.

### A perturbation and its response

**PROVED.** Consider a representation
\[
        \exp(-V+E+wE_*)\, g(K+Z+wZ_*)                           \tag{91'}
\]
up to a scalar exponential, relative to the unmarked data. Take sums of pairs \(E,Z\) based at the section sites. Each pair is a sum of a smooth and a rough pair, as in (67'). Only one site carries \(E_*,Z_*\), and it is of the same form. Define the cost of the sum at a base to be
\[
                    u+b^{1/2}v
\]
for smooth price \(u\), rough price \(v\) at the **full** support exponent. Denote by \(A\) an upper bound at every base for the ordinary cost, and by \(A_*\) the bound at the one special base for the derivative. Positive upper bounds can always be used. Let \(x=b_m\) as before. For \(A\le b^{-1}W_0^2\), the new bounds, using \(x^{1/2}\) for the rough multiplier on output, can be taken as
\[
 \begin{split}
 A'&\le L^{3-\sigma}A+C L^3 b^{\lambda-1/2} W A
                   + b^{\lambda+1/2} W^{20} A^2,\\
 A_*'&\le L^{-\sigma}A_*+C b^{\lambda-1/2}W A_*
                   + b^{\lambda+1/2} W^{20} A A_* ,
                          \qquad \sigma=17/5 .                    \tag{92'}
 \end{split}
\]
In each inequality an arbitrarily small extra slack is allowed. The new derivative anchor is the parent of the old. An added derivative scalar in the exponential costs at most the linear part of the second bound.

Here is the proof. At each base take one variable for its smooth and one for its rough pair, omitting zero pairs. Do the same separately for the derivative. Make \(J\) copies of each, each multiplying the **whole** indicated pair. They are singletons in the exponential and gas. Give an ordinary variable weight \(d/(20 A)\), a special variable \(d/(20 A_*)\), where \(d\) is as in (90'). Use (67') with \(b^\lambda W\) in place of the rough loss \(\exp(\sqrt b)\), justified by (89') and M₀/North/Morsel.lean 66–91. Then the two required singleton inequalities hold. Indeed \(b^\lambda W v\le b^{1/2}v\). Evaluate ordinary variables at \(1/J\), special variables at \(w/J\), with \(r=A/A_*\) for this calculation. Each ratio of evaluation norm to weight is at most
\[
                            \theta=20b^\lambda W^4 A .
\]
This tends to zero. The desired input after evaluation is (91'), and the individual charges are \(O(1/J)\) for the fixed system. The bounds just proved supply the uniform total bounds on both sides, including the \(O(J)\) singleton terms with weights of order \(1/J\).

Use the deletion argument. On output the surviving singletons give the linear terms shown, by (67'), since each family retained has fraction at most one. Factor the new scalar out of the exponential. Every evaluated higher term costs at most \(\theta^2\) times its priced bound at the weights in (90'). For an ordinary term assign the result to a projected base of one participating variable. For a term contributing to the derivative use the projected **special** base, dividing the price by \(r\). Monomials with two special variables evaluate to zero. Every support contains the assigned base by scoping. Thus the per-base sum of prices, for either the exponential or the gas, is at most
\[
             b^{-\lambda}W^2\theta^2,\qquad
             b^{-\lambda}W^2\theta^2/r
\]
respectively for ordinary and derivative terms, before the rough multiplier. These are within (92'). There is no summation over possible distant partners in these estimates. It has already been paid by Towed at the indicated site.


There is a useful variant just at the first step. Allow in addition rough terms of exponent \(\rho_N-3\) with prices at most \(b^{-20}\), ordinary per section base and special at its designated base. Here take \(A=A_*=b^{-1}W_0\). Introduce these rough terms as **pairs of variables** at the same site with product multiplying the whole term in each of \(J\) copies. One can increase the constant 4 in \(N'\) to 8 throughout, since the same inequalities hold by (89'). Take weights for each pair with product \(1/(J\theta^2)\). Evaluate each of the two variables at \(1/\sqrt J\), except for one of each special pair evaluated at \(w/\sqrt J\). The norm radius here is one. The ratios are again \(\theta\). Give the individual variables zero singletons, using M₀/Memo.lean 17–24 (taped) at zero for the Tale. In verifying the higher-input cap at a general site, decrease the input exponent of these new terms by one for summing over anchors. The unit of slack pays \(C(1+B_N)^4\) for the sum over possible bases, by the diameter estimate in D 8116–8121. Thus at exponent \(\rho_N-4\) the higher input price is at most \(C(1+B_N)^4 b^{-20}/\theta^2\le Jd\), using \(\theta\ge b^{-1}\). The evaluation argument applies as before. In assigning derivative terms use the site of the variable actually carrying \(w\). No assertion that the two members of a pair always occur together on the output is needed. We have proved the same (92') for this variant with the indicated one unit of slack. 

In particular, starting with \(A=A_*=b_N^{-1}W_0(b_N)\) and iterating to \(r_j=h_j/\Delta\le n^{t_0+o(1)}\), the ordinary bound at level \(i\) stays below \(b_i^{-1}W_0(b_i)^2\), the derivative scalar accumulated after initialization is bounded by a constant, and the residual derivative price at \(j\) is at most
\[
                               r_j^{-\sigma} n^{o(1)} .           \tag{93'}
\]
Indeed the two error terms in each line of (92') divided by its leading term are \(o(1)\) uniformly on this tail, by (89') and \(A\le b^{-1}W_0^2\). For the ordinary bound \(L^{3-\sigma}\le3^{-2/5}<1\) and adjacent \(b\)'s have ratio tending to one. For the derivative the product of factors \(1+o(1)\) over \(O(\log n)\) steps is \(n^{o(1)}\), and the actual derivative bounds decrease at least geometrically. The ordinary and special scalar contributions are summed separately, not multiplied together, since both are in an exponential.


### Integrating the site gauges at the top

**PROVED.** Work in the ordinary field \(\widetilde U\) and apply independent Haar gauges \(g_v\) at sites of the lower time slice of the first marked step. The ordinary law is unchanged. For both the lower and transported upper links this is exactly a left-right action at the endpoints of the corresponding spatial edge. In particular the two face readings have the **same** endpoint gauges. The other marked list \(Y\) is unaffected. For observations on any subset \(I\) of the first step put
\[
 t_e=\sqrt a\,|\zeta_e|,\qquad
 {\cal L}(\widetilde U)=
       \int\exp\left(\sum_{e\in I}\sqrt a\,\zeta_e\cdot
                   X_e(g\widetilde U) + w f(g\widetilde U)\right)\,dg .
                                                                   \tag{94'}
\]
Here \(f\) is one component of a specified \(X_i\), and \(w^2=0\). Write \({\cal L}=\Lambda(1+wF)\). Thus \(F\) is real and \(|F|\le1\). Without \(w\) this is the actual likelihood up to a factor depending only on the data. All terms after gauge integration are invariant under the full gauge group, by change of variables in \(g\) and the transportation convention.

We will use the following event for the observations. For every spatial box of radius \(10B_N+20\) in the first step let
\[
                  \sum_{e\ {\rm based\ in\ the\ box}} t_e^2
                                      \le\delta^2 ,               \tag{95'}
\]
where \(\delta>0\) is a sufficiently small absolute constant (allowed to depend on the fixed support exponent). For any fixed prescribed \(D_0\) this has probability at least \(1-n^{-D_0}\) for \(a\le c/\beta\), choosing \(c\) sufficiently small depending on \(D_0,\delta\) and the asymptotic slope. Indeed \(t_e^2\le2a^2+2a|G_e|^2\), with \(O((1+B_N)^3)=o(\log n)\) readings per box. The moment generating function of each \(|G_e|^2\) at \(1/4\) is a fixed finite constant, by direct Gaussian integration. Apply the exponential bound and a union bound over \(O(n^3)\) spatial boxes at each fixed volume. The same estimate holds on either torus. The slope is common by the matched tuning. We will need just a fixed \(D_0>10\), even though a later transfer between tori uses large fixed moments. We take bad-data terms to be zero in the test which is transferred.

We give details of the expansion used on (95'). For formal bookkeeping call a term of degree \(k\) one with \(k\) occurrences of edge fields, counting the occurrence of \(w\) if present. With the one derivative distinguished, use either zero or one such occurrence. There is an absolutely convergent expansion of \(\log{\cal L}\) in terms supported on connected sets of spatial edges (connect at common endpoints), with both planes and intervening links included in the reading. A degree \(k\) term uses at most \(k\) edges counted with multiplicity. It is invariant term by term. The expansion admits numerical majorants \(m_\alpha\) for the uniform norms on independent complex polydiscs of fixed positive radius about **all** link values in the reading, with inverses written as quaternion conjugations extended linearly. After subtracting the values at identity, use twice these majorants. For any preassigned fixed large \(A_0\), by taking \(\delta\) small, the following estimates hold.
\[
 \begin{split}
 &\sum_{\alpha\ {\rm ordinary},\ {\rm support\ meets}\ D}
                      m_\alpha e^{A_0 k_\alpha}\le C_{A_0}\delta^2,\\
 &\sum_{\alpha\ {\rm derivative}} m_\alpha e^{A_0 k_\alpha}
                                                    \le C_{A_0}.
                                                                  \tag{96'}
 \end{split}
\]
Here \(D\) is **any one** radius-\(B_N\) box. For \(k\le B_N/20\) the support may include a full box of radius \(4k+4\) about a participating base. At larger \(k\) use just the connected union of the link stencils, with their endpoints. Derivative supports always contain the distinguished base.

To verify these facts first majorize the analytic coefficients with fields of a common small size \(t_0>0\) on every edge and an extra edge of the same size for the test. The test may be treated as an independent continuous complex variable near zero, differentiating only once at the end. Write the integrand as \(\prod_e(1+v_e)\) with \(v_e\) the exponential minus one. The sum of absolute power series bounds for \(v_e\), including an arbitrary fixed exponential weight in each power, is at most \(C t_0\) for sufficiently small \(t_0\), since the linear readings are bounded on the complex polydiscs. On expanding the product, gauge integration factors on disjoint vertex components. It is therefore the sum over vertex-disjoint families of nonempty connected edge sets \(P\), of products of \(\int\prod_{e\in P}v_e\), with the same power series bounds multiplied. Coincident geometric edges are allowed with distinct names. The degree of the underlying graph counting these names is bounded.

Here are elementary convergence details for its logarithm. On ordered lists of \(s\) such sets, with repetition allowed, multiply the activities and divide by \(s!\). Disjointness is the product over all pairs of \(1-{\bf1}_{\rm overlap}\). Expanding and decomposing into connected graphs on the \(s\) indices gives the exponential formula, so the log uses just connected graphs with sign \((-1)^{\#\text{edges}}\). The absolute value of this signed graph sum is at most the number of spanning trees of the overlap graph. In fact order the possible edges and group connected subgraphs by their increasing greedy spanning tree. In each group the additional edges allowed are exactly those later than every edge in their tree path, independently optional. The signed sum vanishes if there is any such edge. For one vertex use the empty tree.

For a numerical activity majorant \(p_P\), suppose \(\sup_v\sum_{P\ni v}p_P e^{|V(P)|}\le1\), where \(V(P)\) is the vertex set. This holds with room at small \(t_0\), by enumerating a connected \(k'\)-edge set from an incident vertex with a walk of length \(2k'\) on doubled edges. The total weighted rooted trees with specified root \(P\), using \(1/(s-1)!\) for the other ordered vertices, are at most \(p_P e^{|V(P)|}\). For bounded tree height this follows inductively by summing the children as an exponential of their total rooted bounds with roots touching \(P\), at most \(|V(P)|\). Dropping the height bound is monotone. This proves absolute convergence per incident vertex and the log identity, first as series about zero then on the smaller polydiscs. Gauge invariance follows for each gauge-integrated product, including its homogeneous coefficients, on group-valued inputs.

The degree-one ordinary term is zero by Haar integration. In an ordinary term of degree \(k\ge2\), restoring the actual fields in place of \(t_0\) costs at most
\[
                t_0^{-2} (\delta/t_0)^{k-2}
                          \sum_{e\ {\rm occurring}} t_e^2 .
\]
This follows by using a largest occurring magnitude twice as an upper bound for any two factors. The estimates per incident vertex with an extra exponential in \(k\), and (95') on \(O((1+k/B_N)^3)\) boxes about \(D\), give the first line of (96') by summing first at the charged edge. The derivative uses the extra edge as root and at most \(t_0^{-1}(\delta/t_0)^{k-1}\) in place of this cost. These arguments allow any fixed further factor polynomial in \(k\). They also show that changing the list of observations at distance \(d\) from the distinguished base changes \(F\) by at most \(C e^{-c' d}\), since all terms with fewer than \(d-O(1)\) edges containing the test are unchanged.

Subtract the values at identity in these log terms, keeping the scalar and its derivative outside. On healthy supports of size parameter \(k\le B_N/20\), the new terms have smooth price per term, before the exponential support weight, bounded by
\[
                   C_j(1+k)^{C_j}\,\tau_N^2\,m_\alpha .          \tag{97'}
\]
Here \(j\) in \(C_j\) is the top stage, not the level of (93'). To prove this, choose the axial tree frame in the enlarged box. Each link in the reading is within \(C(1+k)^2\tau_N\) of identity there, by contracting its tree loop by coordinate commutations. The first differential at the flat configuration is zero by invariance under constant conjugation and absence of an invariant linear functional on the Lie algebra. The constant has been subtracted. Thus Taylor's formula gives (97') at order zero, and a first derivative of size \(O(C(1+k)^C\tau_N m_\alpha)\) before the directional size. All higher derivatives through the prescribed order cost \(C_j(1+k)^{C_j}m_\alpha\) before inserting directions, by the complex polydisc estimate, the product rule in left increments and the chain rule for the fixed group charts. More explicitly a partial derivative of order \(r\) in the link entries costs at most \(r! C^r m_\alpha\) by Cauchy's estimate. The contractions of the \(r\) derivative positions use at most \((C(1+k)^4)^r\) choices of links times constants for the charts and the partitions of the \(r\) positions. Gauge changes conjugate the left directions and preserve their norms. Each allowed direction costs at most \(\tau_N(1+Ck)^{{\rm power}}\) by N/RG/Masks.lean 141–166. Since the order and power are fixed at fixed stage, this proves (97'). For PiVanish in Format, N/Source/Local.lean 21–34,52–74, the test links through degree three are smooth functions of the scale variable \(h\) and differ from identity by \(O(h^2)\). Indeed the connection along a link has a leading factor \(h\) and its Taylor fields start at degree one in \(h\). Use the convergent iterated integral series of the matrix transport equation on the fixed path. The zero of order at least two in the links gives a zero of order at least four in \(h\). This verifies the required projection. The functions are globally defined before masking.

Increase the stage delay so that the fixed-stage factors in (97') after summing against (96'), including \(H^2\) and the mass of a single cover box, cost less than \(W_0\), with slack. This is possible since \(\log H^2=2(\log\log b)^2=o(\sqrt{\log b})\) and, for every fixed stage, the polynomial in \(k\) is absorbed by a fixed exponential in \(k\) times a finite constant. The healthy short terms are the smooth inputs to (92') with \(A=A_*=b_N^{-1}W_0\). Their ordinary anchors can be chosen among their bases, and derivative terms use the marked base. At \(k>B_N/20\), keep the healthy terms as rough. Even paying \(\exp(100\nu)\), where \(\nu\le C k\) by the connected stencil, their total price per base, or for the whole derivative, is smaller than every inverse power of \(b_N\). We chose \(A_0\) in (96') sufficiently large. This choice is fixed, independent of the mesh.


**PROVED — top gas.** It remains to treat the complementary restrictions for (97') and the long terms, that is, all subtracted terms on a support \(S\) with some flag in it. Multiply their exponential into the old gas. Use the same component rule as in the initialization after (71')'s source formula (66'), now expanding in lists of occurrences with the exponential factorials. Connect all intersecting supports. Each nonzero selected term meets an old gas support because it contains a flag. Each component containing any selected terms is made into one new gas term. Its inventory is the union of gas inventories in it. Retain only exact inventory on the union support and disjointness of old gas labels. Internal occurrences of selected terms need not be disjoint. The components are disjoint from one another and from untouched labels. Conversely these operations reproduce each old expansion, with the usual multinomial cancellation of factorials on grouping the lists. A special component includes the test anchor. Ordinary components use the base of one selected term, chosen by a fixed rule. This gives (91') as a density identity, with scalar factors as above.

Here are details of absolute convergence and the price for the resulting new arrays. Write \(\rho=\rho_N,\ y=\exp(-H_N^{1/5})\). For every component the cover number of the union is bounded by the sum of the cover numbers of the constituents. Pay each constituent a weight consisting of its absolute bound times \(e^{(\rho-3)\nu}\). Enlarge the old gas weights by \(y^{-1/2}\) and multiply derivative weights by a small fixed positive constant. With a further \(e^\nu\) the sum of these weights **meeting any one radius-\(B_N\) box** is at most \(1/2\). For the old gas it is at most \((2B_N+1)^4 y^{1/2}\) by (51). For selected terms this follows from (96'), taking \(\delta\) and the derivative multiplier sufficiently small. On a support of cover number \(\nu\) the sum over all possible overlapping children therefore costs at most \(\nu/2\). Apply the rooted-tree estimate proved for (96'), using \(\nu\) for the cost allowed at each root in place of \(|V(P)|\). In this case we simply bound a connectedness indicator by the number of trees. Old disjoint unordered sets can be enumerated by lists with the inverse factorial for their length. Allowing repetitions after bounding increases the sum. With the exponential lists of selected terms these are just the ordered two-type lists with inverse total factorial, by interleaving. Take as root a selected term based at the site being charged, or the unique derivative term for the derivative bound. The sum of the rooted bounds is bounded by a constant, by (96') once more. Each contributing tree contains at least one gas label. Undo the enlargement of the weights and the one possible derivative multiplier. This gives cost at most \(C y^{1/2}\) at exponent \(\rho-3\), smaller than \(b^{-20}\) on the late tail. The factorial expansions and the grouping by support and inventory are now justified absolutely. This completes the verification of the first-step variant of (92').

### The tilted marginal on an intermediate weak level

**PROVED.** In what follows, for fixed \(\zeta\) satisfying (95') the marginal at any level \(i\) is always the **actual positive** marginal with the tilt (94') at \(w=0\). Sample the levels down from the ordinary top using unchanged transition kernels. Multiplying (94') through the kernels shows that the first-order coefficient divided by the ordinary tilted term is the conditional mean of \(F\) given the field at that level and the data. On this fixed system use the relative approximants of (91')–(93') with error \(<e^{-b_N^{1000}}\), or arbitrarily smaller if needed. At the initial level use the bare density and the integrated likelihood itself for pointwise comparisons.

For noninitial levels write \(g'=g(K+Z)\). On all configurations the log of the positive density up to a scalar is
\[
                 -V+\operatorname{Re} E+\log|g'|
                              +O(e^{-b_N^{1000}}).                \tag{98'}
\]
In particular \(g'\ne0\). A change of \(k\) links costs at most \(C b_i k\) in the actual log by the positive noise formula, irrespective of the previous tilt, as in D 8110–8114. It costs at most \(b_i^{1+o(1)}k\) in \(V\). For \(\operatorname{Re}E\) it costs at most \(b_i^{-1+o(1)} k\), since the per-anchor bound (92') at the full exponent gives a per-hit bound with half the exponent by the distance sum in D 8116–8121. That argument includes a fixed enlargement for flag and link reads. Likewise, for every site \(v\),
\[
             \sum_{S\ni v,I}\| (K+Z)_{S,I}\|_\infty
                       e^{\rho_i\nu(S)/2}\le b_i^{-1+o(1)} .     \tag{99'}
\]
Here the notation for uniform bounds includes any termwise bounds being used. The possible countable lists were summed absolutely. Thus the log of the modulus of the gas changes by at most \(b_i^2 k\) when \(k\ge1\).

Write \(b=b_i\) locally. We use the two partitions into exceptional components in D 8154–8206 and in (55), respectively. In either case, on the specified component-size event the short gas now satisfies
\[
   e^{-2b^6 |C|}\ \le\ |a'_C|\ \le\ \exp(b^{-1+o(1)} |C|)
            \quad\hbox{for the partition in (55)},              \tag{100'}
\]
and the lower bound can be replaced by \(e^{-2b^{30}}\) for D 8154. Also \(g'\) is approximated with the same relative accuracy as in (56) or D 8173–8202 by the product of the corresponding \(a'_C\). The same is true after the indicated component erasures, for the original grouping of the remaining flags. To verify these assertions, use (99') to pay the unrestricted absolute sum of short families by \(\exp(b^{-1+o(1)} |C|)\), assigning each label to one covered vertex. This replaces the constant two used earlier. Isolate a component by erasing the others. The modulus of the gas with just its flags present has the lower bound from (98') by erasing that component too, using D (510) or Corollary 175 and the cost \(b^2\) per changed link. With no flags the gas equals one. In subtracting the long terms, the absolute bound for one component is multiplied by at most
\[
          |C|\exp(-cD_b/(2B_i+1))
\]
for the marked long label, with the corresponding \(D\) of D 8156 if using that partition. This is negligible compared with the lower bound. In the final expansion freezing long labels, the extra cost per touched component, including its inverse, is at most \(\exp(3b^6\lceil b^h\rceil)\) or \(\exp(3b^{30})\), respectively. The counting of \(h'_i\) in (56) still absorbs this in a fixed fraction of the exponent of (99'). This proves the assertions. It is essential here to keep the exponential in \(|C|\) in the short-family bound. For (99') the constant two would not follow for all allowed sizes.

Let \(c(\zeta)\) denote the accumulated scalar in the derivative of the log up to level \(j\), including the value at identity subtracted in (97'). It is bounded, by (96') and (93'). Take real parts if necessary. On \({\cal G}\) of (55), with \(v_*\) the level-\(j\) designated anchor, we obtain
\[
 \left|\mathbb E[F\mid U_j,\zeta]-c(\zeta)\right|
 \le r_j^{-\sigma}n^{o(1)}
     \left(1+\sum_{{\rm dist}(v_*,C)\le D_b/5}
            \frac{\exp(b^{-1+o(1)} |C|)}{|a'_C|}\right)
                  +O(e^{-b_N^{1000}}).                           \tag{101'}
\]
Indeed use one derivative replacement as in (57). A short replacement meets just the indicated component. The remaining restricted short sum for that component costs at most the numerator displayed. A long replacement is paid from its derivative price with its exponential weight as in (56). The regular derivative entry and the scalar present no denominators. The use of relative approximants is legitimate also for the coefficient ratio, since the true ratio is bounded by one.

There is a minor measurability issue in using arbitrary choices of these representations with continuous data. It can be avoided as follows. At the fixed system the good-data set is compact for \(a>0\). For \(a=0\) use \(\sqrt a\,\zeta=0\) everywhere. Both coefficients at every level are continuous functions of the received fields in uniform norm, by boundedness at fixed size, the explicit likelihood and the bounded linear pushes. The zeroth-order term has a positive lower bound uniform on this compact set for the fixed system. At the top one can use the true integrated likelihood directly. Partition the good set into finitely many Borel pieces and use representations from one representative per piece for all intermediate estimates, with arbitrarily small additional relative error in both coefficients. The pieces can be made sufficiently small even when the target error depends on the fixed system. Take \(c=0\) off the good set. This supplies Borel versions of all choices used in (98')–(101') without any uniform continuity in the mesh being assumed.


### The reverse estimate in this experiment

**PROVED from the clean and sparse inputs of D.** The two reverse estimates used in (62') hold with the extra conditioning on \(\zeta\), in mean with indicator (95'), with error \(C e^{-c b_i^3}\) at step \(i\). The observations \(\zeta\) are held fixed during the reverse transitions, and the mean here and in the following surgery is taken in the **original joint experiment** on the reference torus. In particular the marginal of the entire ordinary history, with \(\zeta\) averaged, is unchanged. Restricting a nonnegative bound on an event by the indicator of (95') does not cost a reciprocal of its probability.

Here is the proof. Use D 8255–8323, 8329–8364 and 8916–8923 as the clean coercivity, unsuccessful-block and comparison inputs, with the following changes. At all noninitial levels, for each good \(\zeta\), take the modulus of the short product of (100') for the partition of D 8154. Use the component-size indicator \({\cal T}\) of D 8167, truncate \(V\) as in D 8206 and \(\operatorname{Re} E\) at the same support range. This gives a product of nonnegative factors of range \(\le b^{52}\) in fine units, with relative error \(O(e^{-b^{30}})\) on \({\cal T}\) and zero off it. The support tails follow from (99') and its exponential-entry analogue. At the initial level take the same indicator and the bare cost, truncating the integrated log likelihood to range \(b^{50}\), valid with this accuracy by (96'). Throughout the proof the range of a factor may be enlarged by a fixed constant number of blocks for endpoint and gauge conventions. The construction of local factors for \({\cal T}\) and for the components uses exactly the diameter tests in D 8202, taking \(|a'_C|\) as the nonnegative factor. Removing normalization errors and the discarded event therefore costs at most \(C e^{-b^4}\) in good-data mean TV, by D 8212–8216 and the traversal count in (55) with \(D=\lceil b^{40}\rceil,\ k_*=\lceil b^4\rceil\). The approximation may keep the true data marginal, using normalized approximate kernels at each good \(\zeta\). This also bounds the change for two copies given any common observations by \(5C e^{-b^4}\), by the disintegration inequality of D 8337.

Use the root-fixed tree gauge of D 8255–8264. The gauge variables still separate, as the new likelihood and approximating factors are gauge invariant. Use the same two conditional samples, symmetric success indicators, cells of sides in \([R,2R]\), \(R=\lceil b^{80}\rceil\), and defective cells as in D 8341–8345. Both samples have the same \(\zeta\). In the comparison of a nondefective cell condition temporarily on everything outside it and its surrounding layer and retain any common pins from earlier assignments. The free coordinates are on the same product of balls as in D, with the same tag law. On the entire product, with the four-cell good buffer, all active gas factors are constant, since every relevant plaquette stays below \(\eta\). The occurrences of \(\operatorname{Re}E\) need not be differentiable even here. We establish the following uniform comparison of the central cell for two external assignments,
\[
                             d_{\rm TV}\le b^{-1/4}.             \tag{102'}
\]
The power \(1/4\) is inessential.

First restrict attention to the free cell and layer problem of polynomial size just described. Truncate all terms of the **clean unperturbed** cost that use those free variables to range \(r=\lfloor b^{1/30}\rfloor\) in blocks, and truncate the added cost at the same range. This costs \(o(b^{-D})\) in oscillation, for every \(D\). Indeed the tails per link for paths and regular supports at that range are bounded by \(b^{O(1)}\exp(-b^{1/30-o(1)})\), using D 8095–8108,8116–8121 and the absolute estimates in D 8321. For a squared row truncate the row before squaring. Keep tests are constant on the clean product for terms involving the free region, and their possible read distances before specialization are \(b^{o(1)}\). The added terms have the same tail assertion by (96') or (92'), (99'). One may use a small fixed fraction of \(r\) for the individual lengths to ensure the range of the resulting factors is at most \(r\). Multiply the tail bound only by the polynomial number of variables in this comparison, as constants independent of them cancel. This gives a negligible TV error by comparison of normalized densities. The shorter truncation is **local to this comparison**, never made in the full volume with a polynomial error per site.

We need the clean Hessian bounds from the proof of (502) before the last weakening. They are
\[
          K\ge b^{1-o(1)} I,\qquad
                   \sup_i\sum_j\|K_{ij}\|\le b^{1+o(1)} .        \tag{103'}
\]
Indeed (503) and the first estimate of D 8319 give the lower bound before errors, and the only negative errors in D 8319–8323 cost \(b^{1/2+o(1)}+b^{o(1)}\). For the upper bound the first and second differentiated squared terms use at most \(bH^{o(1)}\), by the polynomial path moments, fixed local charts and overlap of predictor stencils. The regular contribution is at most \(b^{-11/10}H^{o(1)}(\tau^{-1}+\tau^{-2})\) as there. Uniform first derivative bounds by \(b^2\) suffice. These same estimates apply with the shorter truncation since the two local coercive terms, direct and noise, are retained, the row differential square remains nonnegative, and all absolute moment estimates only decrease. Alternatively the clean Hessian tails themselves have the stated superpolynomial bound with two more polynomial length factors. These assertions hold with arbitrary common pins and with convex interpolation of costs.

Subdivide the clean cell problem into smaller cells of sides between \(s=\lceil b^{1/12}\rceil\) and \(2s\), using a tiling of the torus and pinning or excluding sites outside the problem as needed. For a small cell with an unimpeded neighborhood of one small layer within the large cell problem, consider two conditional marginals with previous assignments agreeing throughout that layer. Temporarily fix the exterior of the small cell and layer. In this product of balls drop the added cost for this **small** comparison. Its oscillation is at most
\[
                  C s^4 L^4 b^{-1+o(1)}=b^{-2/3+o(1)} .
\]
Here \(L^4\) allows all fine sites per block. At the initial level the per-hit bound on the clean domain follows from (97') at order zero and (96') for the large supports, since all the retained local supports are healthy there. Elsewhere it follows from (92'). There is no division by the volume of the whole observed section.

Apply the comparison proof of D 8347–8352 to the resulting unperturbed small domain. The central test averaged over the central variables has gradient supported in its \(r\)-rim and is identical for the two exterior conditions. Its gradient and the gradient of the difference of exterior costs are bounded by a polynomial in \(b\) and have supports separated by at least \(s/2\). The covariance estimate D (243), 3750–3793 on the ball product, with (103') and range \(r\), gives \(b^{O(1)}\exp(-b^{1/12-1/30-o(1)})\). Together with the cost just dropped and taking mixtures over the temporary exterior, the small-cell failure probability can be bounded by \(b^{-1/2}\).

Use the matched-layer exploration of D 8354–8356 **inside** the large cell and layer, for this short-range problem, treating a boundary strip of two small cells as seeds and retaining the common pinned coordinates. There are no defective small cells. To reach the central large cell takes at least \(cR/s\) distinct failures, with at most a polynomial number of starting positions in \(b\) and bounded choices per next cell. Independent permissions of probability \(b^{-1/2}\) make this probability smaller than every inverse power. Common assigned cells contribute no failures. For clarity the rule is to expose an unassigned cell at distance two from the possible-disagreement set, adding it to the set only on a permission. Its immediate previously assigned neighbors therefore agree, as required for the comparison. At termination the matched layer separates the remaining target from any exterior difference for a law of range \(<s\). Conditional marginals in the adaptive procedure are the ones given each sample's own past assignments, so the conditional expectation of any final test in each marginal is preserved at every step. This proves (102') on restoring the local truncation errors. The product for the two replicas costs at most a fixed factor. There is ample slack in (102').

Finally use the larger-cell exploration of D 8354–8364 with the new permission bound (102'). For \(k\) specified defective cells one still has the joint estimate \(\exp(-k H^{1/9})\) in the true pair experiment with the good-data indicator. This follows from D 8278–8286, Lemma 181, by choosing witnesses on a disjoint sublist and retaining the larger of the two replica lists. Each replica has the ordinary history marginal after averaging the common conditioning data. For a path of length \(\lceil b^3\rceil\) use \((e^{-H^{1/9}}+b^{-1/4})^{\lceil b^3\rceil}\) and sum over at most \(\exp(O(b^2)) C^{\lceil b^3\rceil}\) choices. Pay the initial TV error for the entire event at once. This proves the first reverse estimate since the margins allow such a path before the inner set is reached. D 8921–8923 gives the second by using the distant unobserved outputs from the exterior kernel. The proof also works with just the smaller list of coarse observations there. Throughout, \(\zeta\) is a common parameter in all local comparisons. No test has been charged for the number of these data.


### Retaining the probability of a shell event after the tilt

**PROVED.** Write \(G_\zeta\) for (95'). At level \(j\) in (101'), for \(0\le A_0'\le1\) depending on \(\zeta\) and on links at distance greater than \(4D_b\lceil b^h\rceil\) from the designated anchor, the mean of the right side of (101') times \({\bf1}_{G_\zeta\cap{\cal G}} A_0'\) is bounded by
\[
          C_q r_j^{-\sigma}n^{o(1)}
                     (\mathbb E {\bf1}_{G_\zeta}A_0')^{1-1/q}
                                   +O(e^{-b_N^{1000}})            \tag{104'}
\]
for every fixed \(q>1\). To prove it repeat (59) with (98')–(100'), at the **same** \(\zeta\) on both sides, dividing by \(|a'_C|\) for the indicated component. The joint data factor cancels. Erase the flags by (52). The added exponential cost changes by at most \(b^{-1+o(1)}s\) for \(s\) changed links and the numerator from (101') costs \(b^{-1+o(1)}|C|\) in the logarithm. These are absorbed by the slack in \(C_2 s\log b\) and by the face price \(\ge z^{-o(1)}|C|H/4\) in the integration, where \(z=\log\log b\). Neither the data nor the exterior test has changed. After averaging the prescribed balls, integrate the right hand side over **both** the modified level field and \(\zeta\). Hölder as in (73') retains \((\mathbb E {\bf1}_{G_\zeta}A_0')^{1-1/q}\) and requires just the unhit-face probability to power \(1/q\) in the true field marginal. Here we may discard the data restriction for the latter probability, so D (752) applies. The same counts as in (59) finish the estimate. This proof would have a gap if it used (752) at every specified external field. On \(G_\zeta\setminus{\cal G}\) the true conditional mean and \(c\) are bounded, and the unrestricted probability bound (55) suffices.

Now use a fixed \(t<1\) with \(3/\sigma<t\). Write \(R_*=\lfloor n^t\rfloor\) and choose \(I\) to consist of all first-step readings based within distance \(2R_*\) of the distinguished base. Place this experiment inside one of the fixed chambers of (75') in the reference. Take as shell all latent ordinary links on the band of radii from \(4R_*/5\) to \(6R_*/5\), with endpoints rounded outward by a fixed number of lattice steps. Define
\[
       \varphi(\text{shell},\zeta_I)=
                    \mathbb E_{\rm ref}[F\mid \text{shell},\zeta_I].
\]
The \(F\) and \(\Lambda\) here are for the data in \(I\). For any fixed \(p'\ge1\),
\[
 \|{\bf1}_{G_{\zeta_I}}(\varphi-c(\zeta_I))\|_{p',{\rm ref}}
                               \le n^{-\sigma t+o(1)} .           \tag{105'}
\]
To see this, take any shell-and-data event \(A_1\), and a multiplier supported there and on \(G_{\zeta_I}\) of modulus at most one, with sign chosen to test the absolute value in (105'). In \(F\) keep only terms of size less than \(R_*/10\), at exponentially small uniform error on \(G_{\zeta_I}\) by (96'). This test and the multiplier are separated by order \(R_*\) in mesh steps for each fixed \(\zeta_I\). Take \(0<s<t\) fixed and a level \(j\) with \(r_j=n^{s+o(1)}\). Apply the reverse iteration of (62') to the two tests with common parameter \(\zeta_I\), using (102') and its consequence just proved. The fitted scalar is only a function of that parameter. The expectation with the multiplier can be computed, up to an error smaller than any inverse power, with the full conditional mean for \(F-c\) at \(j\) and the localized reverse iteration for the multiplier. Indeed the errors telescope in \(L^1\) with the common good-data indicator, and the separation persists by (535) of D. The latter iteration is dominated by the same operation on \({\bf1}_{A_1}\) and stays supported, as a function of links, beyond the distance in (104'). Its mean with the indicator is the true probability of \(A_1\cap G_{\zeta_I}\) by conditioning. Thus
\[
 \mathbb E\,{\bf1}_{A_1\cap G_{\zeta_I}} |\varphi-c|
          \le n^{-\sigma s+o(1)}
                      \mathbb P(A_1\cap G_{\zeta_I})^{1-1/q}
                   +O_D(n^{-D})
\]
for arbitrary fixed \(q,D\). Taking \(A_1\) to be a level set at height \(v>0\) gives probability at most the sum of \((2n^{-\sigma s+o(1)}/v)^q\) and \(O_D(n^{-D}/v)\), capped at one. Integrate using boundedness, \(q>p'\), and \(D\) sufficiently large. Taking \(s\) arbitrarily close to \(t\) proves (105').

### Returning to the actual observed step

**PROVED.** Regard the same function \(\varphi\) as a function of the local shell and data on the destination torus. Apply (42) in one fixed chamber to the nonnegative function of the underlying links obtained by averaging \({\bf1}_{G_{\zeta_I}}|\varphi-c|\) over the independent gauges and noise producing \(\zeta_I\). This function uses only links in the chamber. Its \(d'\)-th moment on the reference is bounded by the \(d'\)-th moment in (105') by Jensen. Thus (75')'s argument gives
\[
                 \mathbb E_{\mu}{\bf1}_{G_{\zeta_I}}
                                |\varphi-c|\le n^{-\sigma t+o(1)}
                                                                  \tag{106'}
\]
on the destination. Only fixed moments have been used, regardless of how many data there are.

For precision about the conditional means, let \(G_{\rm all}\) be (95') for the whole first step. On this event let \(F_{\rm all}\) be computed using the whole step in (94'). The difference from \(F\) is \(O(e^{-c'R_*})\), uniformly in the ordinary field. On **either** torus, in the log of the zeroth-order likelihood discard terms with at least \(R_*/10\) edges. The total cost of this change is \(O(n^3 e^{-c''R_*})\), by (96') summed over sites. Discard the same tail for the distinguished derivative. In the two resulting calculations, one with just \(I\) on the reference and one with the full step on the destination, the terms meeting the strict interior of the shell are identical. Indeed they use only observations in \(I\), have identical connected gauge integrals, and cannot meet the strict exterior. This is also true for all Wilson interactions meeting the strict interior. The retained derivative is entirely inside. It follows by a positive finite conditional integral that its expectation given the latent shell and exterior and all data is the same function of the shell and \(\zeta_I\) as the expectation given only the shell and \(\zeta_I\) in the truncated reference experiment. Returning to the true experiments changes both means by less than any inverse power, by uniform likelihood ratios for the discarded tails. This proves the identity needed for (106') up to those errors. It does not assert exact finite range of the gauge-integrated likelihood.

The independently gauged generation of the first step has not changed the original joint distribution of \(f,Z_a,Y\). Given the latent field and \(Z_a\), the mean of \(f\) is \(F_{\rm all}\), and \(Y\) is a function of the exterior there. On the good event condition first on the shell and exterior. Equation (106') and the preceding comparison, followed by conditional Jensen, bound the \(L^1\) distances of both \(\mathbb E[f\mid Z_a,Y]\) and \(\mathbb E[f\mid Z_a]\) from the same \(c(\zeta_I)\) by \(n^{-\sigma t+o(1)}\) on this event. Its complement costs \(O(n^{-D_0})\) by (95') and boundedness. We have proved (76') uniformly for \(0\le a\le c/\beta\). Apply (35), the two rectangles of (38), and \(t\uparrow1\) as in (82') to obtain (88').

**ARGUED — outstanding obstruction.** Equation (88') concerns the original integral of the positive quantity in (65) and includes the entire multiplicity. It is still a strip shrinking to zero in the *unscaled* power. The high-temperature expansion only treats the site gauges at small received fields. Its hypothesis (95') is not typical throughout the range up to \(2\beta\). Neither the activity argument nor the reverse estimate proves decorrelation between the two lists at those powers.


## Allowing exceptional observations at many locations

**PROVED below, under the construction inputs of (88') and the choice of a sufficiently large fixed lower bound on the late blocking ratios.** There is a further extension. For every fixed \(\alpha>0\),
\[
 \boxed{\quad 32\beta^2m^2\mathbb E
   \left[{\bf1}_{\{\min(a,b)\le \beta^{-\alpha}\}}C_{ij}^2\right]
                              \le n^{-2/5+o(1)} .\quad}           \tag{107'}
\]
The assumptions can be made on the same selection for all these \(\alpha\). The estimates are for the original two-step experiment. No observation is clipped in (107').

The idea is to use the **independence of the magnitudes** of the outputs from the Wilson field. Postpone conditioning on the directions of unusually large observations. Their joint conditional likelihoods are tracked as coefficients, even before these directions are observed. At a sequence of spacings, turn some sets of the coefficients into actual likelihoods. These operations must retain the activity form of the density. In particular, merely bounding the total probability of having any exceptional observations would give the wrong estimate.

Here are the conventions in this section. Write \(b_*=\log n\), and keep \(\sigma=17/5\). Work first at scales with spacings \(r=h_i/\Delta\) in mesh units up to \(\log r=o(b_*)\). All \(b_i\asymp b_*\) there. Use the support, smooth and rough prices of (66')–(67'), (89')–(92'). We require \(L\) larger than an absolute fixed constant specified by geometric estimates below. This can be included in the roll choice. In the selection proof after (66') a lower bound for the rolls is imposed before the delays. Add a fixed lower bound to the length request by taking a maximum, with the initial exception if required, and make all subsequent choices with the resulting rolls. Only late steps are involved. See D 12289–12296 and N/Integration/WilsonFundedWindowMenu.lean 27–48,66 for the order of these choices. All thresholds below may be increased on a fixed early segment of a schedule. No additional delay dependent on the volume or on a chosen list of observations is used.

### A deterministic schedule given the magnitudes

**PROVED.** It suffices to take \(0<\alpha<1/4\). As in (105'), only data in \(I\) are needed on the reference. Conditional on all \(t_e=\sqrt a|\zeta_e|\) there, the ordinary latent law, including the independent gauges before any directions are observed, is unchanged. The \(t_e\) are independent because the Gaussian noises are independent and the inputs have norm one. For \(a>0\) write \(n_e=\zeta_e/|\zeta_e|\) for the directions. The density with respect to uniform directions is the product of
\[
          e^{t_e n_e\cdot X_e(g\widetilde U)}/M(t_e),\qquad
          M(t)=\int_{S^3} e^{t v\cdot e_0}\,dv                      \tag{108'}
\]
with \(e_0\) any fixed unit vector and \(dv\) probability measure. The normalizers are independent of the signals. The zero-power case uses independent uniform directions.

Call a reading exceptional if \(t_e>b_*^{-\alpha/4}\). Use costs
\[
                  h_e=\log b_*+t_e .
\]
For sufficiently large \(b_*\), uniformly for \(a\le\beta^{-\alpha}\),
\[
 \mathbb E\,{\bf1}_{\{e\ {\rm exceptional}\}}
            \exp(b_*^{\alpha/3} h_e)\ \le\ \exp(-c b_*^{\alpha/2}).
                                                                    \tag{109'}
\]
In fact \(t_e\le a+\sqrt a\,|G_e|\); exception forces \(|G_e|\ge c b_*^{\alpha/4}\). Complete a square in the exponential tilt, paying \(O(b_*^{\alpha/3}\log b_*+b_*^{2\alpha/3}a)=o(b_*^{\alpha/2})\) and leaving a Gaussian tail. Nonexceptional readings satisfy (95') with a left side tending to zero since \(B_N=O((\log b_*)^2)\).

Fix \(0<d<\alpha/50\) and a finite \(J_1\) with
\[
             1-\alpha/4<J_1 d<1-\alpha/8.
\]
Take activation spacings \(r_s\), \(1\le s\le J_1\), by crossing \(\exp(b_*^{sd})\) in the history. Here \(s\) enumerates the activations in increasing spacing, and subscripts on \(r_s\) in this construction are not history indices. Put \(r_0=1\). Then \(\log r_s=(1+o(1))b_*^{sd}\) and \(\log r_{s-1}=o(\log r_s)\). This follows from (89') and the crossing rule. Let \(M_0>0\) be a sufficiently large fixed constant, specified by inequalities below, and \(C_0=300\).

At \(s=1\) start with all exceptional readings. At each \(s\), on the remaining ones form components for the adjacency of original bases within distance \(r_s b_*^{C_0}\). Activate every component \(G\) with \(\sum_{e\in G}h_e\le(\log r_s)/M_0\). Remove it from the list for the next activation. The event used below is that every component before each activation has
\[
                            \sum_{e\in G} h_e\le b_*^{1-\alpha/4}.
                                                                    \tag{110'}
\]
Its complement has probability smaller than any inverse power of \(n\). In fact a component of total cost in \([H,2H]\) has a spanning tree assembled from the earlier stages. At stage \(j\ge2\) every child component has mass greater than \((\log r_{j-1})/M_0\). Thus at most \(2M_0 H/\log r_{j-1}\) of the edges of the tree are newly used at stage \(j\). There are at most \(2H\) edges overall. To count trees take a first site at cost \(O_I(n^3)\) (the whole section suffices), ordered rooted tree shapes with stage labels, and positions for each child in the prescribed ball about its parent, including the possible choices of channel. Shapes cost at most exponential in the number of vertices, by listing depth-first traversals with outward and return symbols. Use only distinct channel indices. Each edge at \(j\) contributes \(O(b_*^{jd})\) to the log of the count. This gives the upper bound
\[
                        O(b_*)+O_{M_0,J_1}(H b_*^d)
\]
on the log count, including the possible tree sizes. The mass event for a specified list, every member exceptional, costs at most \(\exp(-b_*^{\alpha/3}H)\) by (109'). Sum on dyadic \(H\ge b_*^{1-\alpha/4}\). This proves (110'). In particular every component has fewer than \(b_*\) vertices on this event, all exceptional readings have been activated by the last spacing, and the diameter of a component at \(s\) is at most \(r_s b_*^{C_0+1}\). The construction can equally be run on a subset of the tested data, with the same counting constants.

### Formal labels before observing a direction

**PROVED.** Use one square-free variable \(\xi_e\) per exceptional reading and one more, \(w\), at the designated base, for \(f\). At the top replace the integrand in (94') by
\[
 \exp\left(\sum_{e\ {\rm ordinary}}t_e n_e\cdot X_e(g\widetilde U)\right)
       (1+w f(g\widetilde U))
                \prod_{e\ {\rm exceptional}}
                     (1+\xi_e e^{t_e n_e\cdot X_e(g\widetilde U)}).
                                                                   \tag{111'}
\]
In this formula ordinary means nonexceptional. The word ordinary for a coefficient below means its constant term in *all* the remaining variables. At activation take the coefficient of the product of the indicated variables, removing them. This is exactly the likelihood of the directions so far observed, up to the harmless constants in (108'), with unobserved directions still present in the other coefficients. The pushes commute with this operation. The inactive variables are algebraic bookkeeping. They make no change to the law at which the reverse estimates are used.

At each level maintain (91') with \(E,Z\) now polynomials in the remaining variables and a separate scalar polynomial \(c\) in the exponent. The support of each term has a base on the section as in (91'). For a monomial with nonempty index set \(S\), choose one of its participating bases, giving priority to \(w\) if present. Other bases in \(S\) need not belong to the support. Put \(P_i(S)\) equal to the set of projected sites of these variables at level \(i\), and introduce the cost
\[
       D_i(S)=(\nu_i(P_i(S))-C_1 |S|)_+,\qquad D_i(\varnothing)=0.
\]
Choose \(C_1\) large as below. For weights use
\[
              \omega_e=\exp(-D_0 h_e),\qquad
              \omega_w=\exp(-D_0\log b_*),\qquad
              \omega(S)=\prod_{e\in S}\omega_e .                 \tag{112'}
\]
Here \(D_0\) denotes a sufficiently large fixed cost constant in this section. We allow it to increase by a fixed constant at each activation. Denote by \(A_i\) an upper bound, at each base, for the **sum** over all its pairs of the (92') cost times
\[
                           \omega(S)\exp(D_i(S)/4).               \tag{113'}
\]
This includes the constant pair. As before its cost is the smooth price plus \(b_i^{1/2}\) times the rough price, at the full exponent. A separate collection of small extra rough pairs at exponent \(\rho_i-3\) is allowed on initialization and immediately after each activation.

Here are geometric facts used to maintain these bounds. For a finite set \(P\) at the input and its projection \(P'\) by one step,
\[
        \nu_m(P')\le C_2 |P|+(C_2/L)\nu_{m+1}(P).                 \tag{114'}
\]
Take a doubled traversal of the connected cover and include visits to all points of \(P\). In fine units the length is at most \(C(2B_{m+1}+1)(\nu_{m+1}(P)+|P|)\). Join successive projected visits in order by shortest paths of length at most \(C\) plus the previous length between visits divided by \(L\). Cover these paths by connected radius-\(B_m\) boxes. Adjacent \(B\)'s have ratio at most two eventually. This proves (114') with an absolute \(C_2\), also on the torus. Take \(C_1\ge4C_2\), and \(L\ge 10^5(1+C_2)^2\), increasing these absolute constants if necessary. Then \(D_m(S)\le D_{m+1}(S)\). In a merger of disjoint child sets \(S_a\), with output support \(U\) containing a projected participating site of every nonempty child, we have
\[
 \begin{split}
 D_m(S)&\le \nu_m(U)+(C_2/L)\sum_a D_{m+1}(S_a),\\
 \nu_m(U\cup P_m(S))&\le \nu_m(U)+C_1|S|
                              +(C_2/L)\sum_a D_{m+1}(S_a),
                        \qquad S=\bigcup_a S_a.                 \tag{115'}
 \end{split}
\]
This follows by adjoining the individual projected covers, which meet the cover of \(U\). The second line applies also to a singleton child. For a scalar produced from one input pair, use (114') directly. A useful consequence is that the costs on actually **enlarged supports** can be paid in the last step at the full exponent, with another \(\exp(D_m(S)/4)\) at exponent \(\rho_m-1/2\), by charging \(e^{C_3|S|}\) besides (113') on the inputs. Indeed \((\rho_m+1)C_2/L<1/4\). This explains the large absolute roll floor. No such \(e^{C_3|S|}\) is charged on repeated linear steps.

At the top take the gauge logarithm of (111'). The proof of (96') works with the extra leaves of costs at most \(\omega_e e^{C t_e}\) on the complex polydiscs, and \(\omega_w C\) for \(w\). The same edge name cannot be selected twice in a surviving monomial. Use the convergent expansion with some fixed extra exponential in the total degrees and allow the cost \(e^{D_N(S)/4}\) since all participating bases lie on the connected stencil of that term. Every term involving any extra variable can be given a gain \(b_*^{-100}\) by using sufficiently large \(D_0\) in (112'). For example multiply each extra leaf weight by \(b_*^{100}\) in the majorization, retaining uniform smallness and the estimates per vertex. The ordinary short terms are unchanged and use (97'). Keep all terms with extra variables as rough, taking their entire healthy restriction, including its value at identity. For the flagged restrictions the component construction after (97') applies with the weighted costs. The union covers the participating bases, so \(e^{D_N(S)/4}\) costs at most \(e^{\nu/4}\) on the union; the spare two units between \(\rho_N-3\) and \(\rho_N-1\) allow this in the same tree proof. Consequently the extra rough list costs at most \(b_N^{-20}\) per base in the weighted sum at exponent \(\rho_N-3\). We may start with \(A_N=b_N^{-1} W_0(b_N)\). The only scalar needed at this initial stage is ordinary.


### Propagation between the activations

**PROVED.** Starting at spacing \(r_{\rm in}\) equal to 1 or an activation spacing, take \(A_{\rm in}=b_i^{-1}W_0(b_i)\) with an extra rough list of cost at most \(b_i^{-20}\) as above. Until the next activation we have
\[
              A_i\le 2 A_{\rm in}(r/r_{\rm in})^{-1/3},
                                \qquad r=h_i/\Delta.              \tag{116'}
\]
Scalar terms freshly produced at a step cost at most the linear part of the bound (92') for the ordinary pair, applied with the input \(A\) for that step, in sum per projected base with (113'). Scalars here and below are charged for estimating their coefficients, independently of the retained pairs. To treat formal series on surviving variables, use uniform approximants as before. All estimates are independent of their precision.

For details, use the proof of (92') with the following allocation. For all singleton inputs at one base, indexed by \(l\), write \(u_l\) for unweighted cost, \(S_l\) for the index set, \(\gamma_l=\omega(S_l)e^{D_{m+1}(S_l)/4}\). Allocate \(J_l\ge J u_l\gamma_l/A\) copies (rounding up, and omitting zeros), so at most \(2J\) are needed for sufficiently large \(J\) on this fixed finite system. One may group countable lists of terms of a fixed coefficient, type and base into a single input pair. Use weight \(d_{\rm step}/(20u_l)\), where \(d_{\rm step}\) is the \(d\) of (90'), and evaluate each copy at \(\xi^{S_l}/J_l\), using 1 for the empty monomial. The ratio of evaluation bound to weight, **including** the travel factor \(e^{D/4}\), is at most \(\theta=20 b^\lambda W^4 A\). At an initial step with extra rough terms use the two-variable variant after (92'). For each such term use \(J_l\) pairs of variables, with total at most \(J\) pairs per base, every \(J_l\) proportional to \(J\) with a positive proportion at the fixed system. Evaluate one member of a pair at \(\xi^{S_l}/\sqrt{J_l}\), the other at \(1/\sqrt{J_l}\), and give them weights \(\gamma_l/(\theta\sqrt{J_l})\) and \(1/(\theta\sqrt{J_l})\). The higher input bound follows from the same unit of slack as for (92') since \(\theta\ge b^{-1}\) at this initial step. The two members can be placed at the same base. As in (90'), a fixed increase in the occupancy constant is immaterial.

The deletion and evaluation proof works in the finite algebra on the remaining \(\xi,w\), with norm the sum of absolute coefficients times the products of the weights (112'). This norm without the travel factor is submultiplicative. The asserted input charge per variable is \(O(1/J)\) also for the paired variables because the inputs use them in pairs. For the output estimates only disjoint \(S_l\) in a product can survive. For linear outputs use the inequality for \(D\) following (114'). Higher terms on support \(U\) have \(\nu_m(U)/2\) in reserve in (90'). Thus by the first line of (115') the evaluated terms with (113') still cost at most \(b^{-\lambda}W^2\theta^2\) per hit for each kind, before multiplying the rough cost by \(x^{1/2}\). Assign a base of a participating child, preferring the one carrying \(w\). A term with empty index set just uses a projected base in its support. As in (92') the total cost satisfies its **first** line, scalar costs its linear part. The last two contributions in that line are \(o(1)L^{-2/5} A\). This gives (116') with slack, since the leading multiplier is \(L^{-2/5}\). We use only a fixed positive decay here. In particular, between activations we have never taken the number of all coefficient subsets as an occupancy loss.

Two strengthened consequences at an activation of spacing \(r=r_s\) will be used. In these two estimates one may increase \(D_0\) of (112') by a fixed amount.
 
1. For ordinary or nonempty coefficients in \(E,Z\), price the terms as rough on \(U\cup P_i(S)\), with exponent \(\rho_i-1/2\) and the extra factor in (113'). For now use these sets in the **costs** only, with no new masks or inventory constraints. The weighted bound per base is at most \(r^{-1/4}\). This is the last-step estimate (115'), paying the extra \(e^{C_3|S|}\) by the weight change, and (116') since \(\log r_{s-1}=o(\log r_s)\). More explicitly, for the linear output its price on \(U\) is available at the full \(\rho_i\), and for a higher term at \(\rho_i+1/2\). The enlarged support and the travel factor at \(\rho_i-1/2\) in either case cost at most that available price times \(\exp(C_3|S|+\sum_l D_{i+1}(S_l)/4)\), by (115'). The same proof works with just \(\rho_i\) and without the extra travel factor.
2. Partition the projected sites of the remaining variables, **including \(w\)**, into groups by adjacency at distance \(\le4B_i+4\). Consider scalar monomials whose variables span at least two groups. They can be assigned to their projected bases of production, and given support \(P_i(S)\), with the very same estimate \(r^{-1/4}\) per base at exponent \(\rho_i-1/2\) including (113'). This assertion includes scalar terms from previous stages that have not been used up in an activation.

For the second assertion, a nonempty scalar newly made at a step uses a single child \(S\) with projected base in \(P_i(S)\) at its level of production. We retain its projected address through subsequent levels. Terms previously retained purely in \(w\) can never span different groups. Temporarily call the production spacing \(r'\le r\). There is a paid factor \(e^{D_{\rm old}(S)/4}\) from the input to that step. The direct analogue of (114') from its input to the present level has coefficient \(C r'/(L_{\rm old} r)\) on the old cover number, where \(L_{\rm old}\) was that step's ratio. Indeed use the same path argument for projections through many steps. Rounding costs \(O(1)\) in final units per visited point, and the two support radii have bounded ratio on this part of the trajectory. Enlarge the absolute roll floor for this geometric constant if needed. Thus we can pay for the requested support and travel and retain \(e^{c\nu_{\rm old}(P_{\rm old}(S))}\) in reserve at the cost \(e^{C_4 |S|}\) absorbed by increasing \(D_0\). Two projected sites in different groups have actual separation \(>4B_i+4\), hence the old cover number is at least \(c r/r'\), by the diameter bound with rounding errors. This leaves \(e^{-c' r/r'}\) in the estimate. The sum over production sites per present base costs at most \(C(r/r')^3\). If \(r'\le r/b_*^3\) this is negligible after summing over \(O(b_*)\) possible ages. For \(r'>r/b_*^3\), production occurred in the present interval of (116') at a spacing \(r^{1-o(1)}\), so its cost before the new weights is at most \(r^{-1/3+o(1)}\) per site. This proves item 2. This estimate will also justify retaining the scalars on still unactivated variables. All changes of weights just decrease their absolute values.

### Recovering a density of the same type at an activation

**PROVED.** We give the reorganization explicitly. It uses only finite systems and absolutely converging series majorized per box. In the groups defined in item 2, put \(L_0\) equal to the set of variables to be activated at this stage. Every group intersecting \(L_0\) is contained in \(L_0\) except possibly for \(w\). Indeed a chain of links at the group distances projects back into a single component of the activation rule, allowing two steps across the extra site \(w\) if necessary. Call these groups selected. Their exceptional members have total \(h\)-cost at most \((\log r)/M_0\) per group. In this paragraph and the next let \(G\) denote such a group, \(G_0=G\cap L_0\).

Split the scalar exponent into its constant term, the nonempty terms entirely in each selected group (sum \(c_G\) for that group), the other terms on remaining variables alone, and the rest. The rest must span different groups, hence obey item 2. A pure \(w\) term, if \(w\) is in a selected group, is included only there. Write \(p_G=\exp c_G\). We have
\[
 \begin{split}
  \big|[\xi^{G_0}]p_G\big|_{w=0} &\ge \tfrac12 e^{-\sum_{e\in G_0}t_e},\\
  R_G(T)&=\frac{[\xi^{G_0\setminus T}]p_G}
                      {[\xi^{G_0}]p_G},\qquad
         \|R_G(T)\|_{\omega_w}\le \exp\big(C(1+\textstyle\sum_{e\in G_0}h_e)\big).
                                                                  \tag{117'}
 \end{split}
\]
The bracket extracts just the indicated variables in \(G_0\), setting all other exceptional variables of the group to zero. It may leave the two coefficients of \(w\). If \(w\) is absent, use ordinary absolute values. In particular \(R_G(\varnothing)=1\).

For the proof evaluate the entire representation with other variables set to zero at the **flat coarse field**. There are no flags there, and no gas replacements can occur. Divide by the value at zero variables. The true answer is the polynomial of joint conditional moments of the factors in (111') given that field and the previously observed directions. The kernels and integrals give this formula pointwise by a positive integral, also at a single specified field. Each coefficient on \(T\subseteq G_0\) with \(w=0\) lies between \(\exp(\pm\sum_{e\in T} t_e)\). The corresponding coefficient with \(w\) has modulus at most the upper bound. In the representation this moment polynomial equals \(p_G\) times the exponential of the nonconstant regular contribution at the flat field, up to arbitrarily small error. By item 1 the sum of absolute values of the latter contribution before exponentiating, **without** its weights, is at most
\[
                (1+|G_0|)\, r^{-1/4}
                   \exp(D_0(\log b_*+\textstyle\sum_{e\in G_0}h_e)).
\]
There are at most \(1+|G_0|\) possible bases. This is at most \(r^{-1/5}\) if \(M_0\) is sufficiently large. Thus even after multiplication by the inverse exponential the errors in the individual moment coefficients are at most \(O(r^{-1/5})2^{|G_0|+1}e^{\sum t_e}\), besides arbitrarily small representation errors. These are negligible compared with \(e^{-\sum t_e}\). This proves (117') by division in the two-dimensional algebra. It also bounds the derivative of the factored scalar log, when present, by a constant. Scalar factors independent of the fields throughout can be complex in the approximants. A nonzero complex constant can be put back in a scalar exponential by any choice of logarithm.

We now extract \([\xi^{L_0}]\), dividing out all the \([\xi^{G_0}]p_G\). Keep the other scalar terms in the remaining variables as specified above. Put the cross-group scalar terms of item 2 that involve eliminated variables into the list of exponential entries for this calculation, with support \(P_i(S)\). Expand the exponential entries in lists with inverse factorials, and the gas as disjoint families of old labels and replacements. Treat \(K\) itself, with no polynomial, as the old gas. All other entries, including any ordinary perturbations in \(E,Z\), are called additions in this calculation. Each entry may be expanded into its monomials before forming the lists. The following rules give the exact result.

* Discard repeated eliminated indices. For a selected group touched in the list at the eliminated indices \(T\), multiply by \(R_G(T)\). Use square-free multiplication on all surviving indices. This is coefficient extraction from \(p_G\) by (117'). All constraints on the original gas labels refer to their original supports at this point.
* For book-keeping enlarge each addition's support to include \(P_i(S)\) and the projected sites of each selected group it uses at an eliminated index. These groups have connected covers of size \(\le C(1+|G_0|)\) by their adjacency rule. The original gas labels keep their original supports. In the list of all entries take components of intersection of these enlarged supports. Any two entries using eliminated indices in the same group lie in the same component, so all the factors \(R_G\) are local to components. A \(w\) produced by such a factor is supported at its projected site. The restrictions and possible nonzero values are functions only of the new supports and the usual flag queries there.
* In a nonzero term, a component containing no gas entries has healthy union. A component containing gas entries has nonempty inventory equal to the flags of the union. Use these as restrictions when defining its value. Indeed every flag had to be covered somewhere by an original gas entry. If it belongs to the enlarged union, the entry covering it intersects that union. Conversely, taking such components on disjoint enlarged supports, with full coverage required in the final gas, recovers exactly the expansion including all original disjointness constraints. Components with no gas are optional. Lists and components use the ordinary factorials, since interleaving the occurrences of distinct components cancels the multinomial denominators. The same argument works by treating gas occurrences as ordered with their own inverse factorials and rejecting every incompatible pair.

Thus we have at this point a hard-core sum, with both optional healthy and obligatory gas components. We describe how to transform it back into (91') and verify convergence. On the current finite set of sites introduce another collection of square-free variables \(y_v\), one per site, attaching \(y^I\) to each nonempty inventory. The required gas value is the coefficient for the set of all flags. Take the logarithm of the hard-core sum by the connected overlap formula used for (96'), without extracting the coefficient yet. Each connected log term is supported on the union of its supports. Each with empty inventory is healthy on that union. Each nonzero monomial with nonempty inventory again has that inventory exactly equal to all flags on its union: the inventories add disjointly, and every constituent lists all flags in its own support. Put the first kind of log term into \(E\). Expand the exponential of the second kind with its factorials and group by components of intersecting supports. This gives disjoint families with a nonempty inventory per component, hence precisely a new gas on extracting the full flag coefficient. In these manipulations labels on the surviving \(\xi,w\) simply multiply as square-free monomials. All their projected sites are in the corresponding enlarged supports. Locality, measurability and gauge invariance are preserved.

To see that the part of the new gas involving **no addition at any point** is exactly the old \(K\), label each old occurrence temporarily, with distinct variables in an ordinary exponential generating series. For a fixed list of old occurrences the logarithm retains only connected overlap graphs on their indices. In exponentiating and collecting by connected supports, a connected input list contributes a single component, since every partition into connected sublists has connected intersection graph of their unions. Its total coefficient is therefore that of the original hard-core sum on this list, by the log-exponential identity. For lists of size greater than one which are connected, that coefficient vanishes by overlap. For a singleton it is exactly the original entry. Disconnected lists have more than one component and supply no individual new label. This also proves the identity after grouping the equal supports and inventories, including on fields on which an inventory test fails.


**PROVED — size of the transformed entries.** We detail this step because a bound for a single coefficient would not control all the extra terms just introduced. Use absolute coefficient sums with the surviving weights. First price the additions on the enlarged supports at exponent \(\rho_i-3/4\), allowing a charge for \(R_G\) at **each** occurrence touching a selected group, and dropping the weights on the eliminated indices. Repetitions in one monomial have already been excluded. For one addition, the total charge due to enlarging by whole groups, dropping weights, and allowing (117') is at most
\[
                         \exp\left(C_5\sum_G
                                   \sum_{e\in G_0} h_e\right),     \tag{118'}
\]
where each group used by this addition is counted once. The constant can depend on the fixed weight choices. The sum over all those groups **in one component of the activation rule** is at most \((\log r)/M_0\). Components of that rule are separated by \(r b_*^{C_0}\) in fine units. If \(d'\ge2\) such components are touched by one addition, its support before enlarging by whole groups, already including \(P_i(S)\), has cover number at least \(c d' b_*^{C_0}/(2B_i+1)\). Take a point in each touched component and use the doubled traversal argument of (56). Thus for multiple components the decrease by \(1/4\) in the support exponent absorbs (118'), with slack. For one component it costs at most \(r^{C_5/M_0}\). This is why the activation rule used a much larger adjacency distance than the coefficient extraction.

Take \(M_0\) large enough that this last power is at most \(r^{1/100}\), as well as for (117'). The constants in (112') can be fixed first, successively for the finite \(J_1\) steps. Their required increases depend only on the geometry and the support exponents. They need no dependence on \(M_0\). The total bound for additions meeting any one radius-\(B_i\) box at exponent \(\rho_i-1\) is then at most \(r^{-1/5}\). Indeed from the per-base bounds in items 1 and 2 use the extra quarter unit for summing over the bases, at cost a fixed polynomial in \(1+B_i\), as in (98'). Every enlarged support contains its charged base. The ordinary old \(K\) entries have a bound at that box at most \((2B_i+1)^4 y_i\) by (51).

For clarity about the three series operations, increase every initial addition majorant by \(r^{1/10}\). The preceding per-box bounds, after that enlargement, are \(o(1)\). Use up \(1/2\) unit of support exponent for each of the following operations.
 
1. Sum connected components of the enhanced lists.
2. Take the logarithm of the resulting hard-core sum.
3. Sum connected components when exponentiating the log entries of nonempty inventory.

For either component operation the connectedness indicator is bounded by a sum over trees, and for the logarithm this is the signed bound proved at (96'). At each operation pay the output union by the product of prices on the inputs to that operation. For the rooted-tree proof, the sum over possible children meeting a parent of cover number \(\nu\) is bounded by \(\nu\) times the per-box sum with the extra \(e^{\nu_{\rm child}/2}\). Once that sum is at most \(1/2\), the exponential for all children is at most \(e^{\nu/2}\). Rooting at an entry meeting a specified box bounds the new per-box sum by the old one with that extra half unit. This works also for infinite decompositions by absolute sums and finite truncation of the majorants. The \(\xi,w\) coefficient norm is submultiplicative, and inventory variables have weight one. Restrictions on disjointness and exact inventories only decrease the majorants. Thus all three series converge absolutely, including with the enlargement of additions. Each entry left after cancellation of the pure \(K\) terms contains at least one addition, gaining \(r^{-1/10}\). The remaining half unit down to exponent \(\rho_i-3\) more than pays the \(e^{D_i(S)/4}\) in (113') on a surviving monomial, since its support now contains all its projected sites. We obtain a per-base extra rough bound smaller than \(b_i^{-20}\), because \(r\ge\exp(b_*^{d}/2)\).

For a monomial on remaining variables assign the base by any one of them, preferring \(w\). For an ordinary term, choose the base of some constituent addition. Such a base is present in its support and lies on the section. Hence the per-hit bound suffices. This places **all** the resulting perturbations into the extra list at the new initial step for (116'). Only the old unmarked \(K\) and the separately retained scalars are outside that list. In particular ordinary zeroth-order perturbations at the activation level itself have the absolute local estimates for (98'), (99') with a small reduction of exponent, still above \(\rho_i/2\). Nothing requires a derivative estimate on a newly grouped occurrence.

All the operations just used can be done at any fixed system to arbitrarily small error in both ordinary and marked coefficients, even with the extraction of many variables. For detail, the desired unnormalized coefficients are positive bounded likelihood integrals or first variations thereof, with positive lower bounds for the ordinary coefficients at each specified activation. All subsets at a fixed system are finite in number. Coefficient extraction is a linear map of finite norm, possibly very large if measured with the weights (112'). The multipliers and inverses used in approximating a factored scalar can be bounded at the fixed system by (117'), and the accumulated remaining scalar coefficients by the preceding estimates divided by the positive monomial weights. Zeroth-order scalar bounds are allowed to be extensive. All these bounds are independent of the approximation accuracy. The operations giving the new arrays are exact identities in an approximating representation; they have not replaced the true law by a limit of componentwise extractions. Choose each approximation with enough slack for the finitely many successive bounded pushes and extractions. This proves the claimed error control. As for (101'), compact data subdivisions on each specified pattern of exceptional readings and activations give measurable choices when needed. One can use the closures of the patterns with their membership convention fixed, since all the estimates with strict thresholds may use weak inequalities there. In particular the magnitude and direction domains on (110') are bounded, so all relative errors below can be taken smaller than \(e^{-b_*^{1000}}\). At a stage before a direction is observed one can use the representation with its variable set to zero. The positive law obtained does not depend on unobserved directions. If needed for a Borel choice at that stage, fix these unused directions once and for all. Estimates when they are later taken up are statements on the actual joint experiment.

We have proved (116') through all activations, recursively. In this induction a scalar crossing groups at the next activation is either a previous retained scalar on surviving variables or one freshly made by a linear output. The only additional scalar from (117') is ordinary or pure \(w\). Hence the proof of item 2 included every case. At the last activation only \(w\) remains. Its weighted cost in the extra list is at most \(r_{J_1}^{-1/10}\). Removing \(\omega_w\) costs a fixed power of \(b_*\), so the unweighted extra list is still below \(b_i^{-20}\). A pure \(w\) scalar after extraction is bounded, for example by evaluating at the flat field where the true conditional expectation is bounded by one and the residual prices are small. We can now use (92') with the special base and its derivative through all further levels, starting at \(r_{J_1}=n^{o(1)}\). This gives exactly the logarithmic rate in (93'). At intervening levels use (98')–(100') for the field conditioned only on magnitudes and the directions activated up to that point, including the nonexceptional directions from the outset. This last assertion follows by setting all still formal variables, including \(w\), to zero. Only the per-hit bounds are used in (98')–(100'). At an activation boundary the same level can be used with fewer directions for the arriving reverse comparison and with more for the departing one.


### Conditional locality while revealing the exceptional directions

**PROVED.** We need a reverse estimate in which the data change during the argument. It is not valid simply to use conditional mixing for the weak directions after revealing arbitrary others in the same comparison. In this subsection fix the magnitudes satisfying (110'). They are independent of the latent history, so the ordinary marginal estimates used with (98')–(104') are unchanged after averaging the directions alone.

There is a useful locality fact about the initial gauges. Even given **all** directions, their density for a fixed latent field is proportional to the product of the factors (108') on the spatial graph. At a vertex not incident to an exceptional edge the conditional law given the neighbors is within \(C b_*^{-\alpha/4}\) of Haar, uniformly over the neighbors and latent field. Indeed, its log weight has oscillation at most twice the sum of the incident magnitudes with the fixed bounded incidence. Regard vertices incident to exceptional edges as allowing failure with probability one. The same comparison holds if only a subset of the directions is used.

Here and in this paragraph a test region for the gauges is enlarged by a buffer of width \(b_*^{10}\). Exterior assignments of gauges, or changes of data and latent links beyond that buffer, affect the conditional law in the region by at most \(e^{-c b_*^3}\) in TV. To prove it, expose possible disagreements from the exterior in the nearest-neighbor graph. The good-site conditional densities share the lower bound \(1-C b_*^{-\alpha/4}\) relative to Haar, also after any assignments of other sites by averaging. Use a common part with independent failure permissions, exposing an unassigned neighbor of the possible-disagreement set at each step. When no such sites remain, every unassigned component is separated by common pins and can be coupled identically. Any reached site of the target has a path of distinct possibly disagreeing sites from the exterior. Take a last segment of length \(\lfloor b_*^{10}/2\rfloor\). All exceptional sites meeting that segment belong to edges of a **single** first-stage component, since its length is less than \(r_1 b_*^{C_0}/2\). They number at most \(2b_*\) by (110'). All other steps were independent permissions with the small bound above. The count of paths starting anywhere in the section is at most \(O(n^3) C^{b_*^{10}/2}\). This proves the estimate. It is uniform in the latent field and also holds with arbitrary common interior pins. For separated sets use disjoint buffers and condition on their exterior, whereupon the interiors have independent kernels. Arbitrary fixed exterior values at the buffers give localized approximating kernels. All these kernels are finite positive integrals. The same statement holds for a list which includes unobserved directions at the locations, by generating them from the gauges and latent links using (108').

Now let \({\cal D}_s\) consist of all magnitudes, all nonexceptional directions and those through activation \(s\). At \(s=0\) use just magnitudes and nonexceptional directions. Let \(U^{(s)}\) be the field at spacing \(r_s\), initially the ordinary field. Consider lists of top variables supported in specified sets, allowing both the latent field, its additional gauges and any still unobserved directions. We claim for any fixed number of such sets that, given \(U^{(s)},{\cal D}_s\), their joint conditional law is within mean TV \(O(e^{-c b_*^3})\) of a product of kernels, each using \({\cal D}_s\) and only the field \(U^{(s)}\) within
\[
                            l_s=r_s b_*^{C_0+6}                   \tag{119'}
\]
mesh units of its set. We require pairwise distances at least \(10l_s\), measuring base or endpoint positions in the top mesh. Allow the constants to depend on \(\alpha\) and the number of sets. As throughout, the sets may be chosen given the magnitudes. The field kernels in the comparison can be taken to be the actual conditionals on the indicated smaller field lists and \({\cal D}_s\), with a fixed-factor increase of the error. Indeed from mean TV closeness to a kernel of a smaller list, averaging to that list and applying the triangle inequality gives at most twice the original error. This also supplies positivity, contraction and retention of event probabilities when we use the localized iteration.

For \(s=0\) this was just proved. Given the claim at \(s-1\), first pass from \(U^{(s-1)}\) to \(U^{(s)}\) with the old \({\cal D}_{s-1}\). In this passage we get the assertion **before** revealing directions at \(s\), with localization radius
\[
                              l_s'=r_s b_*^{150}.
\]
The induction's input separation and enlargement requirements hold with room since \(l_{s-1}=o(l_s')\). Conditional on the current field the later forward outputs are independent of the top variables and the data. For each step use the two reverse estimates proved using (102') on the field law with \({\cal D}_{s-1}\) fixed in the conditional comparisons. The estimates are in mean as required. At the top of this first interval the integrated likelihood uses only nonexceptional directions, so the clean per-hit bounds follow from (97'). At every other input use (116') or the just-activated extra list. The sum of reverse enlargements is \(O(b_*^{90}r_s)\) by (535) of D. The sum of the error bounds over \(O(b_*)\) steps is still \(O(e^{-c b_*^3})\). This reasoning applies to arbitrary bounded joint tests of the lists: conditional product TV errors telescope by contraction under kernels, exactly as for the bounded products in (62').

To pass from \({\cal D}_{s-1}\) to \({\cal D}_s\) with the same field, take the separated sets in (119'). Attach the entire newly activated components coming within \(20l_s'\) of a set to that set, and put all unattached newly activated directions into one additional set. Attachment uses the larger components of the activation rule, not the groups for (117'). No component can attach to two sets by (110') and (119'). These enlarged sets are mutually at distance \(\ge10l_s'\), using also that two different components are separated by \(r_s b_*^{C_0}\). Their enlargements by \(l_s'\) fit inside the \(l_s\) neighborhoods of the original sets, except for the additional set which needs no localization afterwards. Apply the assertion just proved before observing the newly activated directions. Now condition on the latter in each kernel of the product. In the approximating product this gives independent conditionals, using just their indicated local field lists and data. Mean TV error is at most twice the original one by disintegration, and the additional set can be dropped. This proves the induction. The increase in number of comparison sets per stage is bounded, because the unattached directions are **one** list regardless of its cardinality.

### Finishing the estimate with exceptional readings

**PROVED.** Use the lists for \(f\) itself, including its gauges, and for the ordinary shell of (105'). Their separation is of order \(n^t\). Apply (119') through the last activation and then use the reverse estimates with the full data down to \(r_j=n^{s'+o(1)}\), \(0<s'<t\). The separation allowances include \(l_{J_1}=n^{o(1)}\). Consequently in the proof of (105') we have the localized product approximation with the **actual test \(f\)**, even when the complete data have large individual readings. Its full conditional expectation at \(j\) has the estimate (101') by (93') and (111'). Apply (104') to the localized shell multiplier. The data factors cancel in the same surgery at fixed data; the marginal face bound uses averaging over the directions. We get (105') with \(G_{\zeta_I}\) replaced by the event (110') and with the conditional mean of \(f\), taking \(s'\) arbitrarily close to \(t\). The transfer (106') is unchanged.

For the last comparison use the original latent variables **including the gauges** at the top. Conditional on the latent links on and outside the shell, and the data on the full step in the destination, we can in addition condition on the gauges on a middle band of the shell. Within the shell the other latent links are fixed. The conditional mean inside is the same finite integral in both tori for the same central boundary gauges, since the Wilson interaction and the unintegrated factors (108') are local and agree there. It remains to bound the change as those boundary gauges vary. To do this, use a subband strictly within the recorded shell of width at least \(R_*/10\) separating the free interior from the central boundary. For fixed gauges on its inner edge, let \(L(g_{\rm in})\) be the partition function of this subband at those gauges for a specified choice of outer boundary gauges, retaining the fixed latent links. If a single inner gauge is changed, the ratio of the two values of \(L\) is the expectation of the exponential of the change of the incident costs under the old subband law. The integrand and its reciprocal are bounded by \(\exp(C b_*)\) by (110') and the bounded incidence. The localized gauge comparison above, allowing common pins of inner gauges, shows that this expectation for any two outer boundary choices differs by \(O(\exp(Cb_*-c b_*^3))\). The same proof uses a last path segment lying fully in \(I\); no hypothesis on data beyond \(I\) is necessary. Thus the change of **log** ratio is \(O(e^{-c' b_*^3})\). Telescope over the inner boundary gauges, at most \(O(n^3)\) variables. For two external assignments the log of the ratio of the two subband partition functions has negligible oscillation as a function of the entire inner gauge list. Any factors using only that list cancel in the ratio. There are no free latent links in this subband. This proves that the two interior laws, after normalizing, are within \(O(e^{-c'' b_*^3})\) in TV uniformly in the exterior assignments. We used a log-ratio comparison to allow the interior integration to be very far from a product.

It follows by mixing over outer assignments that the conditional mean given the latent shell and exterior and the full data on the destination agrees, up to this negligible error, with the conditional mean in the reference given the latent shell and \(\zeta_I\) alone. This also holds with the exact \(Y\) since it is exterior. The good event depends only on the local list \(I\), and its complement has superpolynomially small probability directly on the destination by (109')–(110'). Thus (106') gives (76') throughout \(0\le a\le\beta^{-\alpha}\), and (35) and (38) prove (107').

**ARGUED — scope.** A per-edge likelihood budget of order \(\log b_*\) and the tail gain \(b_*^{\alpha/3}\) in (109') are used separately. A fixed \(\alpha>0\) also allows the logarithm of the final activation spacing to be \(o(\log n)\). These conditions matter in passing back to the last, one-mark propagation at rate \(17/5\). The argument so far supplies no control at a positive fixed power.


## A fixed positive power

**PROVED below, subject to the indicated construction inputs.** We can take a **fixed** \(a_0>0\) on the left of (107') in place of \(\beta^{-\alpha}\). More precisely for the ordinary fundamental \(SU(2)\) list \(X\), with \(Y\) the exact opposite list,
\[
           I(Z_{a_0};Y)\le n^{-2/5+o(1)},\qquad
 32\beta^2m^2\,\mathbb E\!\left[
            {\bf1}_{\{\min(a,b)\le a_0\}}C_{ij}^2\right]
                         \le n^{-2/5+o(1)} .                     \tag{120'}
\]
Here the constants \(a_0\) and the cutoff of the bounded-channel expansion below are absolute for the fixed construction conventions. They do not shrink with the period. No comparison of powers on particular realizations of the Gaussian fields is asserted.

There is a shorter method for this improvement. It dispenses entirely with (107')–(119'), including the extra lower bound on the rolls, and with the estimates using a growing number of cumulants. It uses (89')–(106') at **uniformly small analytic likelihoods**, the actual top packet weights, and an information comparison valid under arbitrary side information.

### A bounded channel more informative than a small Gaussian channel

**PROVED.** Use the four real coordinates of \(x\in S^3\). For a word \(j=(j_1,\ldots,j_k)\) of length \(k\ge1\) on four symbols let
\[
                   P_j(x)=\prod_{i=1}^k x_{j_i},\qquad
                   f_j(x)=s^k P_j(x).
\]
Take a fixed small \(s>0\) so that \(|f_j|\le1\) uniformly on the complex polydiscs of link entries used in (96'), including the three-link transportation and endpoint gauges. Such an \(s\) exists since each quaternion reading there is a product of a fixed number of matrices with entries in bounded sets. Take \(0<\delta<1/2\). A channel \(Q\) first draws \(j\) independently with probability \(8^{-k}\) for each word. These weights sum to one by the geometric series. It reports the word and a sign \(\epsilon\) drawn with probabilities
\[
                          (1+\epsilon\delta f_j(x))/2 .           \tag{121'}
\]
For **every** two probability laws \(\mu,\nu\) on \(S^3\), the Gaussian channel \(G_a:x\mapsto\sqrt a x+G\) satisfies, for all sufficiently small \(a\ge0\) depending only on \(s,\delta\),
\[
                D(G_a\mu\Vert G_a\nu)\le D(Q\mu\Vert Q\nu).       \tag{122'}
\]

Indeed let \(d_j=\int P_j\,d(\mu-\nu)\) and \(T=\sum_j 8^{-|j|}s^{2|j|}d_j^2\). The right side is at least \(\delta^2 T/2\), since binary relative entropy as a function of the first success probability has second derivative \(1/(p(1-p))\ge4\), and value and first derivative zero at equality. For the left side use \(D\le\chi^2\), immediate from \(\log x\le x-1\). Relative to standard Gaussian measure the density of \(G_a\nu\) is at least \(e^{-a/2-\sqrt a |z|}\). The density difference is
\[
        e^{-a/2}\sum_{k\ge1}\frac{a^{k/2}}{k!}
                   \sum_{|j|=k} z_{j_1}\cdots z_{j_k} d_j .
\]
Cauchy–Schwarz with the weights in \(T\) bounds its square by
\[
            e^{-a} T\sum_{k\ge1}
                    \frac{(8a|z|^2/s^2)^k}{(k!)^2}.
\]
These series converge absolutely at every \(z\). The last sum is at most \(v e^v\), \(v=8a|z|^2/s^2\). For \(8a/s^2\le1/8\) integration against \(e^{\sqrt a|z|}\) times standard Gaussian measure costs at most \(C_s a\), by completing the square or the Gaussian second exponential moment. Thus the left side of (122') is at most \(C_s a T\). Take \(a_0>0\) so \(C_s a_0\le\delta^2/2\) and the preceding smallness condition holds.

Apply (122') conditionally with and without an extra input-dependent variable \(H\). For any common data \(D_1\), provided the channel noise is independent of everything else given the input,
\[
                  I(H;G_a(X_i)\mid D_1)
                         \le I(H;Q(X_i)\mid D_1).
\]
This follows by averaging (122') for the conditional input laws given \(D_1,H\) and given \(D_1\). In the list experiment keep every other channel output as the common data, and use the information chain rule. Replacing the channels one at a time gives
\[
             I(H;Z_a)\le I(H;Q(X_1),\ldots,Q(X_m)) .              \tag{123'}
\]
The full input law and the variable \(H\) may have arbitrary correlations. Equation (123') has **no factor growing with \(m\)**. No exact simulation of the Gaussian output from the binary one is required.

### The stronger bound on forced terms at the bare level

**CITED.** We use the Campaign and Plato inputs of D 8851–8853 on the same Run. In N/FullVolume/Stage/Crests.lean 20–27,35–36 the history competes for the indicated tunes. By N/FullVolume/C/Songbook.lean 71–80,89–92 and N/FullVolume/Gain/Motion.lean 49–59, its top representation is the start at its actual bare coefficient and that start is launch. N/FullVolume/Rise/Lemon.lean 21–34, N/Planned/RECIPE_STARTUP_PORT/Layout.lean 25–29,54–70 and N/Progress/DIRECTED_RECIPE/Recipe.lean 65–66 identify the dictionary and payload. In this paragraph abbreviate N/Extra/WILSON_STARTUP by \(S_0\). By \(S_0\)/Labels.lean 70–79, \(S_0\)/Gas.lean 12–32 and \(S_0\)/Packets.lean 19–27,70–108, the actual nonzero forced labels at the top have the following description.

* The inventory \(D\) is nonempty, connected by overlaps of radius-\(2B_N\) boxes about its sites, and the support is their union. See N/Ac/Nodes.lean at Spark, line 49. There is at most one nonzero address per inventory in the startup payload, with padding zeros allowed.
* Its value has absolute bound \(\exp(-c\beta\tau_N^2 |D|)\le\exp(-c' H_N^2 |D|)\) with \(c'>0\) fixed. In fact it is zero unless \(D\) is made of flags. In the definition of charge the price per inventory vertex is at least the positive constant share times \(\tau_N^2/16\), by charge_price. Only the one-orientation lower bound on the large chords is used there. The hypothesis Decent for this application is the one in the startup estimates, \(S_0\)/Funds.lean 20–37 and the receipt and radius hypotheses in Layout and Lemon just cited.

This uses the particular top representation. The per-hit bound (51) on unspecified later levels would not by itself imply the bound per **inventory vertex** needed in the next argument.

### Conditioning on any sublist of the bounded observations

**PROVED.** Choose \(\delta>0\) in (121') sufficiently small but fixed. For any sublist of channels used on the first step let \({\cal D}\) be their reports. At any specified link take \(f=f_j(X_i)\), for any fixed word \(j\) of any length. Uniformly over these choices, for \(3/\sigma<t<1\),
\[
          \mathbb E\big|\mathbb E[f\mid{\cal D},Y]
                             -\mathbb E[f\mid{\cal D}]\big|
                                  \le n^{-\sigma t+o(1)}.         \tag{124'}
\]
The proof of (94') through (106') applies with modifications detailed here. In particular, this proof treats \(\delta\) fixed **before** taking any limits.

Replace the exponential of the observed fields inside (94') by
\[
                   \prod_{e\ {\rm observed}}
                       (1+\epsilon_e\delta f_{j_e}(X_e(g\widetilde U))) .
\]
Use \(1+w f\) for the test. The connected log proof of (96') applies with \(v_e=\epsilon_e\delta f_{j_e}\), with a root for the test. Each factor has analytic majorant \(\delta\) on the fixed complex neighborhoods, apart from the distinguished test of bound one. Now the ordinary majorants summed at a **site** are \(O_{A_0}(\delta)\) including the factor \(e^{A_0 k}\), with \(k\) the number of occurrences. This is also true for the full enlarged supports at \(k\le B_N/20\), by summing over the possible bases at distance \(O(k)\), absorbing a polynomial in \(k\) in the initial exponential choice. The derivative has total bound \(O_{A_0}(1)\). There need not be vanishing of a first-order term for a general bounded channel. Subtraction of its value at identity and gauge invariance suffice for (97'). These estimates prove (97') and the conclusions for the healthy terms, with the same choices of \(b^{-1}W_0\) budgets after increasing thresholds. Uniformity in the word lengths follows directly from Cauchy bounds on the fixed complex neighborhood. They also give the exponentially small tails in the final shell comparison. Here and at (96') one may fix the word and sign lists while constructing the local integrals. All pairings with likelihoods use the law with the independent word choices and the sign probabilities (121').

We check the complementary restrictions at the top separately. A fixed small bound per site is not a small bound on the sum over a radius-\(B_N\) box. Use the component decomposition after (97'), summing terms **short** at \(k\le B_N/20\) as follows.

In any nonzero expansion every selected complementary short term meets an inventory vertex of an old label. Assign it to one such label for the purpose of an absolute upper bound. Allow all such assignments when summing, so this cannot miss a term. First collect each label of inventory \(D\) with all short occurrences assigned to it. The resulting support is contained within distance \(C B_N\) of \(D\), has cardinality at most \(C(1+B_N)^4 |D|\) and cover number at most \(C |D|\), since the radius-\(2B_N\) boxes on \(D\) are connected. The sum of absolute short-term bounds touching \(D\) is at most \(C|D|\), by the per-site bound. One derivative occurrence can be included with a fixed small multiplier, restored at the end. Hence the decorated label costs at most
\[
                \exp(-c' H_N^2 |D|+C |D|)
\]
before support weights, by the exponential factorials. Indeed assigning a list to several labels splits its inverse factorial exactly into the inverse factorials at these labels by summing the interleavings. Use the same convention for separating short and long lists.

For a specified vertex the number of possible inventories of size \(q\) with enlarged support reaching it is at most \((C(1+B_N))^{Cq}\), by a choice of a nearby first point and traversal with steps \(\le4B_N\). Thus even with the two extra weights
\[
                         e^{\rho_N\nu(S)}e^{|S|}
\]
on the decorated support \(S\), their per-site sum is at most \(e^{-c''H_N^2}\), since \(H_N^2\) dominates every fixed power of \(1+B_N\). For the remaining long complementary terms use just their connected stencil, of size at most \(C k\), as in (96'). With the same extra weights their per-site sum is at most \(C e^{-c B_N}\) by choosing \(A_0\) sufficiently large. Consider connected components of intersection of these decorated labels and remaining long terms. Every component originally required is included since a decoration touches its assigned label. The connected tree bound used in (96'), this time with the extra weight \(e^{|S|}\) for the children on a support \(S\), bounds the sum meeting any vertex by \(O(e^{-c B_N}+e^{-c''H_N^2})\) at exponent \(\rho_N\). One possible derivative multiplier can be restored by a fixed factor. A derivative support includes its initial test site. Ordinary marked components are assigned to a base of a contributing log term, and unmarked singleton labels are the original gas. This proves the requisite rough bounds, including the slack for the first-step variant. No enlargement of a long stencil to a four-dimensional box of volume \(k^4\) was used.

We have now verified the initial estimates for (91')–(93') at the full list of possible outputs of \(Q\) on any sublist. All likelihoods are strictly positive. For fixed mesh the possible word and sign lists are countable, so the approximant choices used with (98') are measurable. The field marginal after averaging all these outputs is exactly the ordinary Wilson marginal. Thus (98')–(104') apply unchanged, with no exceptional data event. For the shell experiment use only those previously chosen observations within the box of radius \(2R_*\). The integrated log expansions for this sublist and the whole chosen list agree on terms meeting the interior with fewer than \(R_*/10\) occurrences. Connectedness is still tested by common gauge vertices. The bounded complex-domain estimates give precisely the uniform tail used in (106'). Hence the proof of (105')–(106') and the final conditional comparison give (124'). A high-degree word has the same fixed stencil as a single component, independently of its degree. All integrals here are on the original latent Wilson torus with the two endpoint gauges per spatial edge.


### Information increments, with the square retained

**PROVED.** In fact (124') holds in \(L^q\) for any fixed finite \(q\ge1\), in the same logarithmic-rate sense. In the transfer of (105') apply (42) to the local test obtained by averaging \(|\varphi-c|^q\) over the reports, with \(d'\) copies. Jensen costs just the \(qd'\)-th moment on the reference, as in (75'). The discarded tails in the comparison of the two conditional experiments have uniform exponentially small error, so conditional Jensen gives the same \(L^q\) comparison on the destination. The same proof applies if \(Y\) is replaced by any data generated from the latent field strictly outside the band, with fresh noise. In the original gauge picture such exterior data may also be used here provided their channel does not use any of the independent new site gauges introduced on the first step.

Reveal the independent channels (121') one at a time. The next word is independent of \(Y\) and the preceding reports \({\cal D}\). Given the word, the difference in the probabilities of a positive sign with and without \(Y\) equals \(\delta/2\) times the conditional mean difference in (124'). The probabilities lie in \([1/4,3/4]\), so the relative entropy is bounded by a constant times the square of this difference by \(D\le\chi^2\). With \(q=2\) each information increment is at most \(n^{-2\sigma t+o(1)}\), uniformly in the sublist and word. Sum over the \(m=O_p(n^3)\) increments, apply (123'), use both rectangles as in (38) and let \(t\uparrow1\). This proves (120') with the stronger right hand side
\[
                         n^{3-2\sigma+o(1)}=n^{-19/5+o(1)}.       \tag{125'}
\]
It includes the multiplicity and is an absolute error. By a logarithmic-rate estimate \(L_n\le n^{c+o(1)}\) I mean \(\limsup \log L_n/\log n\le c\), with \(\log0=-\infty\), in the refining limit at each fixed supplying period. The vanishing consequence persists in the ordered limit.


**PROVED — two small powers.** With \(Z'_b\) generated from \(Y\),
\[
 \boxed{\quad
       I(Z_{a_0};Z'_{a_0})=
       32\beta^2m^2\mathbb E\!\left[
           {\bf1}_{\{a\le a_0,\ b\le a_0\}}C_{ij}^2\right]
                      \le n^{6-4\sigma+o(1)}=n^{-38/5+o(1)} .
 \quad}                                                         \tag{126'}
\]
The equality uses the rectangular form of the input identity. To prove the bound replace both channel lists by (121') using (123') twice. The chain rule in the two lists gives a sum over pairs of next signs of conditional mutual information given the preceding reports in both lists and the two next independent words. Write \({\cal D}\) for these conditioning data. For each pair let \(H_1,H_2\) be the two word functions of the signals. The difference of the conditional joint probability of two positive signs from the product probability equals \((\delta^2/4)\operatorname{Cov}(H_1,H_2\mid{\cal D})\). The other differences have the same absolute value. The product probabilities are at least \(1/16\). It suffices by \(D\le\chi^2\) to bound the mean squared conditional covariance.

Introduce independent site gauges on **both** steps. For each word take the shell and interior of (105') about its own location, disjoint for large \(n\). Let \({\cal L}\) contain the latent links on both shells and outside the two strict interiors. In the gauge-integrated calculation, discard the exponential tails on each step as in (106'). Given \({\cal L},{\cal D}\) the truncated interior laws are products, and each conditional word mean is given by its own local comparison. More explicitly, the gauge integrals for the two words factor at a fixed latent field since the gauges are independent. Each truncated gauge mean depends only on its own interior, and no interaction in the truncated density joins the interiors. The same uniform ratio estimate as in (106') gives
\[
    |\operatorname{Cov}(H_1,H_2\mid {\cal L},{\cal D})|
                                            \le O(n^3 e^{-cR_*}).
\]
For \(i=1,2\), \(h_i=\mathbb E[H_i\mid{\cal L},{\cal D}]-c_i\) has \(L^4\) norm at most \(n^{-\sigma t+o(1)}\), with \(c_i\) measurable in \({\cal D}\) alone. In this assertion each local fourth moment after using the uniform comparison involves just the one shell and its own reports. The other reports integrate out of that marginal even though they belong to \({\cal D}\). Finally
\[
 \|\operatorname{Cov}(h_1,h_2\mid{\cal D})\|_2
                          \le 2\|h_1\|_4\|h_2\|_4
\]
by conditional Jensen and Hölder. The conditional covariance decomposition, the sum over \(m^2\) pairs and \(t\uparrow1\) give (126').


## How much of the power interval could be lost by a transfer argument alone?

**PROVED below — a limitation, not a counterexample to the question.** Keep the same \(SU(2)\) links, the same temporal Wilson plaquettes, the same \(\beta\asymp\log n\), site gauge projection, sizes and observations. For this section **only**, replace the spatial Wilson weight on each time slice by a strictly positive continuous gauge-invariant spatial weight, the same on each slice. Permit it to depend on size. Write \(\widehat M\) for the resulting normalized count and \(\widehat I_\theta\) for the information of the two noisy lists at powers \(2\theta\beta\) on each. For every fixed positive integer \(r\) there are such weights with
\[
 \begin{split}
     \widehat M(\lfloor c n\rfloor)&\longrightarrow 2^r
                               &&(c>0),\\
     \widehat I_1 &\longrightarrow r\log 2,\qquad
     \widehat I_\theta\longrightarrow0
                               &&(0\le\theta<1).
 \end{split}                                                     \tag{127'}
\]
Even information between **one** such weakened list and the opposite **exact** step tends to zero. The weights use nonlocal functions of disjoint spatial plaquettes. They do not have the specified four-dimensional Wilson action, rotation symmetry between space and time, or the matched history. Taking \(r=p^3\), for instance, has no implication for the actual matched tori. This example addresses an attempted general method for omitting a fixed fraction of the upper range of powers. The weak signals of (120') cannot be substituted for the high signals just by using the temporal kernel, even with an earlier count and even if the endpoint information stays bounded.

The mechanism is an amplification using products of signs. One elementary measurement can have mean square predictability only **slightly below** a temporal correlation. Passing to products makes the ratio small. Very many independent products transmit a label from one exact slice to the next while making it invisible to the reduced-power data. I give the details including the gauge integral.

### A single plaquette channel

Fix \(0<\theta<1\) first. Take one spatial square and use cyclically oriented links on it. Inverting a positive link is an orthogonal change of quaternion coordinates, harmless to the channel and temporal weight. On two copies of the four-link space the unprojected temporal kernel is
\[
   k(x,y)=\exp[-(\beta/2)\|x-y\|^2] .
\]
All four links are in the norm. A frame is a field on the square up to no identifications, with the class angle \(\phi=\arccos(\operatorname{ReTr} U_f/2)\) prescribed. Let \(m_\phi\) be orbital probability, obtained by independent uniform site rotations of a representative. On \(0<\phi<\pi\) this is the conditional probability under product Haar. In fact a gauge on a tree leaves only the product to be conjugated, and the Haar density of the angle is proportional to \(\sin^2\phi\) by spherical coordinates. The orbit is transitive. There is a common smooth frame space for angles near \(\pi/2\). Use all four links equal to \(\exp({\bf i}\phi/4)\) as representative and act by four site rotations. Its stabilizer is the common circle commuting with \({\bf i}\), since commuting with the loop product is necessary and determines the recursion around the square. Equivalently the three tree links and the imaginary direction of the product give \( (S^3)^3\times S^2\) with product probability and smooth maps both ways.

For a constant \(d>0\) to be taken large, restrict the two angles to
\[
                \phi_\sigma=\pi/2+\sigma d/(2\sqrt\beta),
                       \qquad \sigma=\pm1 .
\]
This initially uses a singular spatial measure. It will be removed below. For \(x\) in class \(\sigma\), put
\[
            k_{\sigma\tau}=\int k(x,y)\,dm_{\phi_\tau}(y).
\]
This is independent of the frame of \(x\) by transitivity. The matrix is symmetric. Simultaneously multiplying one edge of both frames by \(-1\) exchanges the classes, so the row sums agree and the diagonal entries agree. With \(k_+=k_{++}\), \(k_-=k_{+-}\), one has
\[
   k_-/k_+\longrightarrow e^{-d^2/8},\qquad
   R_\beta=\frac{k_+-k_-}{k_++k_-}
                  \longrightarrow R=\frac{1-e^{-d^2/8}}{1+e^{-d^2/8}}.
                                                                  \tag{128'}
\]
To check the limit, fix \(x\) at its representative. The velocity for changing just \(\phi\) in that representative has squared norm \(1/4\). Its inner product with any orbit velocity is zero. Indeed the contribution at an edge is a constant times the difference of the two endpoint velocities along \({\bf i}\), which sums to zero. Use local coordinates on the common frame space about the identity frame. The derivative of the map into the four links has full rank in the eleven frame directions, and adjoining the angle direction keeps full rank by this orthogonality. The smooth positive local Haar density in these coordinates is independent of the angle. In the integral rescale the frame offsets by \(\sqrt\beta\). The exponent tends to minus half the same positive quadratic form in the rescaled offsets for either class, with the added constant \(-d^2/8\) for opposite signs. On a fixed small chart the full rank and a Taylor remainder give an integrable Gaussian bound in the rescaled offsets. Off that chart injectivity and compactness give exponential decay. This proves (128') and \(k_{\sigma\tau}\asymp_d\beta^{-11/2}\). It also shows tightness of \(\sqrt\beta\|x-y\|\) on each equal-sign transition.

In the elementary unweighted pair law draw the first sign uniformly and the second by the stochastic matrix obtained by dividing \(k_{\sigma\tau}\) by its row sum. Then draw the first frame uniformly in class, and the next by the density \(k(x,y)/k_{\sigma\tau}\) relative to its class probability. The signs have correlation \(R_\beta\). Let \(O\) be the two frames measured through independent Gaussians at power \(2\theta\beta\) per link. We claim
\[
              T_\beta=\mathbb E\left(\mathbb E[\sigma\mid O]^2\right)
                         \le T<R,\quad\text{eventually}.           \tag{129'}
\]
The same holds for the second sign by symmetry.

Indeed consider the two conditional frame-pair laws for \(++\) and \(--\). Move both \(++\) frames to \(--\) by changing the angle in the common frame coordinates, keeping their rotations. The map is well defined by the common stabilizer. It preserves the orbital reference measures. On any set \(\sqrt\beta\|x-y\|\le C\) the resulting temporal kernel ratio tends uniformly to one. This follows since the change of the embedding of the common compact frame manifold is \(O_d(\beta^{-1/2})\) in \(C^1\) and the inverse coordinates are locally Lipschitz uniformly in \(\phi\). The equal-sign normalizers agree. Thus the laws can be coupled to use this map on mass \(1-o(1)\), by taking the common part after the change and using tightness. Each of the two frames moves by at most \(d/(2\sqrt\beta)\) in the four-link norm. The mean observation vectors in this coupling are at distance at most \(d\sqrt\theta\). Two unit-covariance Gaussian densities at distance \(D\) have integral of the pointwise minimum \(2\Phi(-D/2)\), where \(\Phi\) is the scalar standard Gaussian distribution function. This follows by cutting on the perpendicular bisector. Integrating the density on an interval of length \(1/(1+D)\) past \(D/2\) gives a lower bound \(c(1+D)^{-1} e^{-D^2/8}\). Overlap is concave under joint mixing of pairs by the minimum inequality.

The \(++\) and \(--\) cases have equal prior probabilities at least \(1/4\) eventually. Consequently the optimal sign error from \(O\) is at least \(c(1+d)^{-1} e^{-\theta d^2/8}\), by keeping just these cases in the integral of the minimum. For a posterior on two signs the variance is at least twice the smaller probability. Thus \(1-T_\beta\) is bounded below by a constant times this last expression. Since \(\theta<1\), choose \(d\) fixed so large that the bound exceeds \(1-R\) strictly. This proves (129').


### Many plaquettes and the transfer spectrum

Choose a small fixed \(\gamma\in(0,1)\). Take \(N_1=\lfloor n^\gamma\rfloor\) blocks of \(k_1=\lceil c_1\log n\rceil\) disjoint plaquettes each. With \(0<T<R<1\) as in (129'), take
\[
   \frac{\gamma}{-\log T}<c_1<\frac{\gamma}{-\log R},
   \qquad
   N_1 T_\beta^{k_1}\longrightarrow0,\qquad
   N_1 R_\beta^{k_1}\ge n^{c_2}                                  \tag{130'}
\]
eventually for some \(c_2>0\). This is one group. Use \(r\) such groups, with all plaquettes vertex disjoint, possible by taking separated plaquettes in a coordinate plane. All unchosen links are spectators with unweighted Haar reference. On every chosen plaquette use \( (m_{\phi_+}+m_{\phi_-})/2\) as reference. This product reference is gauge invariant. In the unprojected temporal kernel divide each plaquette kernel by \((k_++k_-)/2\) and each remaining link kernel by its Haar row integral. These constant normalizations have no effect on a probability or a normalized count.

For one group, write \(P\) for the product sign transition so obtained and \(\pi\) for uniform product signs. Write \(H_j(\sigma)\) for the product of signs in block \(j\). For fixed \(0<\lambda<1/2\) set
\[
 F_b(\sigma)=\prod_{j=1}^{N_1}(1+b\lambda H_j(\sigma)),\qquad
 F=F_++F_-,\qquad w=F/(P F),\qquad b=\pm1 .
\]
Here \(b\) denotes a label, unrelated to an observation power. Use the product of the \(w\)'s on a time slice as the added spatial weight. The symmetric sign transfer is \(\sqrt w P\sqrt w\). It has top eigenvalue one with eigenvector \(\psi=\sqrt{F(PF)}\), as is seen by substitution and conjugation to a stochastic matrix. It is nonnegative as an operator since \(R_\beta>0\). Its stationary pair law, meaning the one obtained by multiplying this transfer on both sides by \(\psi\) and normalizing, is
\[
 \Pi(\sigma,\tau)=
       \frac{\pi(\sigma)P(\sigma,\tau) F(\sigma)F(\tau)}
            {\langle F,PF\rangle_\pi} .                          \tag{131'}
\]
We use ordinary signed matrices on counting or probability spaces with consistent reference measure. The orthogonal projection statements below can equivalently be read in \(L^2\) of the first marginal after ground-state conjugation.

Expanding \(F\) gives four terms with labels \(b,b'\) of unnormalized masses \((1+bb'\lambda^2 R_\beta^{k_1})^{N_1}\). Given the labels, the blocks are independent. Opposite labels have total probability \(O(e^{-c n^{c_2}})\) by (130'). On equal labels the products \(H_j\) at the first end are independent with mean \(b\lambda(1+R_\beta^{k_1})/(1+\lambda^2 R_\beta^{k_1})\), and likewise at the second end. Hence loss in predicting the label at either end by the majority of the products is at most \(e^{-c N_1}\). For example use the exponential moment of the negative signed sum at a small fixed positive parameter, since each summand is bounded and has signed mean bounded below. Break ties arbitrarily. Write \(h(\sigma)\) for that prediction, so its mean is exponentially close to zero and
\[
      \mathbb E_\Pi(h(\sigma)-h(\tau))^2=O(e^{-c n^{c_3}})           \tag{132'}
\]
for some \(c_3>0\).

The second eigenvalue is therefore \(1-O(e^{-c n^{c_3}})\) by the centered test in the variational principle. The third and all following ones are \(\le1-c_4\) for fixed \(c_4>0\). Here are details to exclude further near-one modes. In each diagonal \(b,b\) term the one-block pair law and both marginals have densities bounded above and below by positive constants relative to the corresponding unweighted ones. The one-block Dirichlet form is half the mean square difference. It bounds the variance times a positive constant independent of block length, by comparison with the unweighted form, whose gap is \(1-R_\beta\) by the product of the two-state transitions. The variance comparison uses minimization over constants. All single-block transfers after conjugation are nonnegative because their kernels have positive weights on the two ends of a nonnegative operator. The product over blocks therefore retains that gap by tensoring eigenbases. The full unnormalized marginal \(F(PF)\pi\) is at most twice the sum of the diagonal marginals pointwise. Indeed \(PF_b=\prod_j(1+b\lambda R_\beta^{k_1} H_j)\), so
\[
                    (F_+-F_-)(PF_+-PF_-)\ge0
\]
by counting positive and negative \(H_j\)'s. On the subspace of functions with mean zero in each diagonal marginal, the two diagonal energies alone therefore control the full squared norm with a fixed constant. This subspace has codimension at most two, proving the spectral assertion. It also follows by (132') and the gap that the rank-two spectral projection is within \(O(e^{-c' n^{c_3}})\) in operator norm of the projection onto the span of \(1,h\) in the stationary marginal space. Indeed the component of centered \(h\) outside the first two eigenvectors has squared norm bounded by its energy divided by \(c_4\), and its variance tends to one.

Consequently for any step count \(s\ge c n\), \(s=O(n)\), the sign trace tends to two for a group, and the sign transition in \(s\) steps has stationary kernel
\[
                   1+h(\sigma)h(\tau)+o_{L^2}(1).               \tag{133'}
\]
The errors are smaller than every inverse power. The dimension is \(2^{N_1 k_1}=\exp(o(n))\), so even the trace norm of the part after the first two positions tends to zero exponentially. The kernel in (133') is relative to the stationary first marginal of (131'), and the \(L^2\) uses two independent such marginals. We used the exponentially small mean of \(h\) to write the projection this way. Independent products give the corresponding assertions for \(r\) groups.

### Frames, gauge projection and two steps on the torus

For precision, the unprojected transfer in the full space uses the temporal kernel above with the spatial half weights. It commutes with site gauges. Integrating temporal links exactly projects it to invariant functions, since the spatial weight and the reference measure are invariant. Conditional on any cyclic sequence of the signs, the frame integrations in a trace are independent walks, one per chosen plaquette and one per spectator link, except for the final gauge twist. For a plaquette, the one-step transition is the kernel \(k/k_{\sigma\tau}\) between the two frame probabilities, hence doubly stochastic by transitivity. On a spectator the corresponding transition is just normalized convolution. The final gauge twist acts separately by rotations on each of these factors, preserving their reference measures. Rotations on different factors may use some of the same gauge variables. It suffices to keep the estimates uniform at each fixed twist. Equivalently fix temporal gauge except on one seam disjoint from the two steps and integrate the remaining seam rotations.

All these frame transitions have mean-zero \(L^2\) norm at most \(1-c_d(1+\beta)^{-C}\) and density sup norm at most \(C_d(1+\beta)^C\), uniformly in the signs. To see the contraction on the common frame space, lift to the compact group of four rotations with its product Haar measure. The joint transition density there is at least \(c_d>0\) when the two group points have distance \(\le c/(1+\beta)\), since then the two fields differ by \(O_d(1/\sqrt\beta)\) and \(k_{\sigma\tau}\le1\). The same applies on one spectator group. A translated ball component of polynomial mass gives the contraction by the difference argument after (17), in dimensions twelve and three respectively. In that argument small balls have volume comparable to radius to the dimension and intersecting translates at distance within half the radius share a ball of half the radius. These facts follow from bounded smooth metric coefficients in a fixed local chart and translation. Lifting and restricting to functions constant along the stabilizer cosets gives the claim on the quotient. The density sup bound follows from (128') or directly from the same ball bound.

Thus any product of at least \(c n\) successive frame kernels, with any signs on the intervening steps, has density \(1+O_D(n^{-D})\) uniformly for every \(D\). Use the polynomial sup bounds at the first and last kernel and the contraction in between on the mean-zero space, as at (17). A twist is an isometry preserving constants. Products over the \(O_p(n^3)\) factors still give the same assertion, including on diagonals. The total trace at \(s\) therefore differs from the sign trace by relative \(O_D(n^{-D})\). The top eigenvalue is exactly one, since the product of the positive sign eigenvectors is an invariant positive eigenvector lifting to the whole space and yields a stochastic conjugation there. This gives the first claim in (127') for the singular measure.

The same uniform calculation at the **two gaps** shows that the joint marked-step law is, to \(o(1)\) in total variation, obtained from the periodic sign law by sampling frames at the two steps independently in the stationary one-step conditionals given the signs. This includes spectators. Each such conditional uses uniform initial frames and the stated transitions. There is no estimation of the sign based on an unobserved global gauge in this procedure.

By (133') the periodic sign law on the two steps is in turn, to \(o(1)\) in total variation, a uniform mixture over a **common** label \(b\) per group, with independent steps each distributed according to the normalized \(b,b\) term in (131'). Indeed, relative to independent stationary sign pairs, the density in a group is the product of the two gap kernels divided by the sign trace. Replacing both by (133') costs \(o(1)\) in \(L^1\) by Cauchy–Schwarz, because each gap sees independent stationary endpoints under this reference. On the expanded terms (132') and the majority estimate allow replacing each \(h\) by its own pair's equal label after discarding the opposite-label terms. The resulting multiplier is \((1+bb')^2/2\), equal to two for matching step labels and zero otherwise. This is the claimed mixture.


### Reading the label

The information comparisons just made via total variation need a qualification, as total variation alone does not control information. In this calculation the errors **up to the common-label mixture** are \(O_D(n^{-D})\) for every \(D\), and the two laws have densities bounded by \(\exp(C n^C)\) against a common product of probabilities on the two steps. Use the stationary sign-and-frame one-step laws independently. The actual sign ratio is bounded by the inverse square of the smallest stationary sign mass times a bounded factor, and the latter mass is at least \(\exp(-C_r N_1 k_1)\) by the formulas for \(F\) and \(PF\). The frame factors are controlled by the uniform estimate on both gaps. Diagonal-label pair laws are summands of the stationary law with probabilities bounded away from zero, so the same density bound holds for the idealized mixture. Both bounds persist under any channels separately on the steps, including retaining exact data, by conditional Jensen and contraction of total variation. If \(v,w\in[0,L]\), \(L\ge2\), then
\[
      |v\log v-w\log w|
         \le C\sqrt{|v-w|}+(1+\log L)|v-w|
\]
by integrating \(|1+\log x|\) on the interval between them. Thus the change in the joint divergence against the product and in either marginal divergence tends to zero. Subtracting gives an \(o(1)\) change in information. This argument uses no bound on the sizes of the Gaussian outputs.

In a block in a diagonal-label step, take as reference the independent observations \(O_i\) from its \(k_1\) unweighted pairs of (129'). Put \(u_i=\mathbb E[\sigma_i\mid O_i]\), \(v_i=\mathbb E[\tau_i\mid O_i]\), \(z_i=\mathbb E[\sigma_i\tau_i\mid O_i]\) under that elementary law. The density for label \(b\) is exactly
\[
       \frac{1+b\lambda(\prod_i u_i+\prod_i v_i)+\lambda^2\prod_i z_i}
            {1+\lambda^2 R_\beta^{k_1}} .
\]
Its squared chi distance to the probability obtained by deleting the linear term is at most \(C_\lambda T_\beta^{k_1}\), by independence, (129') and the lower bound \(1-\lambda^2\) in the new numerator. Consequently the divergence on all blocks of one group against the common product is at most \(C_\lambda N_1 T_\beta^{k_1}=o(1)\) by additivity. This bounds the information about the label by comparison with a fixed reference. Spectators carry no information in the mixture. Since the two steps are conditionally independent given the labels, even one weakened step and the other exact step have information \(o(1)\).

At full power retain just the average of the two observations per edge, rescaled to be
\[
                      (x+y)/2+G/(2\sqrt\beta).
\]
In a diagonal-label pair law the endpoints \(x,y\) are identically distributed and independent given this midpoint. In fact the weight is the product of \(F_b\) at the two ends times the temporal kernel relative to orbital reference, and the elementary Gaussian factorization in (17) splits it into two equal factors at the midpoint. Under the stationary law using \(F\) in place of \(F_b\) this conditional independence holds as well. Thus the mean conditional variance of \(h(\sigma)\) given the midpoint in the stationary law is half the left side of (132'). Thresholding its conditional mean at zero predicts \(h\) with error \(o(1)\). This same rule works in each diagonal-label pair law by their bounded density ratios, hence predicts its label by (132') and the majority estimate. In the idealized mixture both steps now predict all \(r\) labels with probability tending to one. Their predicted-label pair has information tending to \(r\log 2\) by continuity on a fixed finite set. The opposite inequality is the entropy bound of the common labels. This finishes the information calculation for the singular measure.

### Removing singular weights

For each fixed \(n\), replace each angle atom in its orbital reference by the normalized restriction using a continuous nonnegative bump relative to the Haar angle law, shrinking to the atom. These probability measures converge weakly on the compact field space to the stated orbital probabilities by the continuous frame maps. Extend the bounded positive function of the finite sign pattern given by the product of the \(w\)'s to a positive continuous invariant function equal to those values on small disjoint angle neighborhoods. For instance interpolate with a partition of unity in the individual angles and take products of the weights of the interpolating partition. Multiply by the densities of the bumped references and add a positive constant tending to zero. The result is a strictly positive continuous spatial weight relative to product Haar on the full slice. The one-slice weighted measures converge weakly to the desired ones.

Here are details about which limits this permits. At fixed \(n\) the projected temporal kernel is a positive continuous kernel on a compact space. Its traces of powers \(s\ge2\) with these slice measures converge by the finite product integral, as do any fixed finite number of them simultaneously. Its largest eigenvalue converges too. Indeed the operators are positive semidefinite by expansion of the exponential dot product and gauge projection, with bounded Hilbert–Schmidt norms for fixed \(n\). If \(L\) is the top eigenvalue, then \(L^s\le\operatorname{Tr}T^s\le L^{s-2}\operatorname{Tr}T^2\). The limits of the traces at fixed \(s\), followed by \(s\to\infty\), squeeze every limit of the largest eigenvalues to the positive top for the limiting measure. Equivalence with the half-weight convention follows by multiplication by the square root of the density.

For two exact steps, after fixing the two temporal gauges the joint density relative to four copies of the weighted slice measure is given by the two unprojected temporal factors and the two integrated gap kernels divided by the trace. At fixed \(n\) all these densities converge uniformly as functions on the common compact space, with positive upper and lower bounds depending on \(n\). This follows by finite integration of continuous strictly positive kernels, with uniformity by compactness and uniform continuity in the remaining variables. The same holds for their marginal versions. After using Gaussian observations on one or both lists the densities against Lebesgue measure for the observations and the slice measures on any retained exact list converge uniformly on bounded output sets. The joint-to-product ratio stays between fixed positive bounds by averaging the original ratio. Gaussian tails are uniform since the input set is compact. Truncating the outputs, then passing to the limit in the integral of the density times the log ratio, proves continuity of the informations just used, also for a retained exact list.

Choose the approximation for each \(n\) to make the errors at both powers and on the normalized traces for \(\sqrt n\le s\le n^2\) smaller than \(1/n\), with integer rounding. This proves (127') at the specified \(\theta\). Finally use \(\theta_j\uparrow1\), with \(d,T,c_1\) and the construction chosen afresh at each \(j\). Start each choice late enough that the two information errors and the mixed weak-exact information are \(\le 1/j\), and the trace errors are \(\le1/j\) at all integral lengths from \(n/j\) to \(jn\), increasing starting indices strictly. The estimates above are uniform on each such range for fixed \(j\). Information is nondecreasing in the Gaussian power by independent degradation. The resulting single sequence satisfies (127') simultaneously at every fixed \(\theta<1\).

**ARGUED — meaning for the attempted proof.** In this example one cannot discard even the part where *both* powers exceed \(2\theta\beta\) using only an earlier count, the temporal factor and gauge invariance. The contributions with either power at most \(2\theta\beta\) are negligible by the Gaussian rectangle interpretation and the weak-exact estimate. The two observations at the full endpoint together still carry the label. This leaves open every estimate using further properties of the **spatial** Wilson action. The example does not supply a lower or upper bound for the missing part in the question.


## Individual covariances with one fixed weak field

Return to the **ordinary Wilson action**. We next prove a pointwise-in-power statement. It does not follow by differentiating an upper bound on the integrated information. The extra work concerns unbounded local likelihoods, even though the Gaussian power is small.

**PROVED below, with the slow construction inputs used for (107') and (120').** There is a constant \(a_*>0\) such that, for every fixed \(1\le q<\infty\), uniformly in individual locations and powers,
\[
 \begin{split}
  \| C_{ij}\|_q&\le n^{-\sigma+o(1)}
        &&\text{if }\min(a,b)\le a_*,\\
  \| C_{ij}\|_q&\le n^{-2\sigma+o(1)}
        &&\text{if }\max(a,b)\le a_*,
       \qquad \sigma=17/5 .                                     \tag{134'}
 \end{split}
\]
The norm is over the data at the specified powers. In the first line the other channel can have any nonnegative power. These estimates are for the random **conditional covariance**, with no randomization of \(i,j\) or the powers needed. In particular the integrand with full factor \(32\beta^2 m^2\) is bounded by \(n^{-4/5+o(1)}\) in the first region and \(n^{-38/5+o(1)}\) in the second. The first of these uniform bounds is weaker than (125') after integration. The one-sided conditional prediction estimate in the proof also gives (125') directly by (35).

The proof extends (107')–(119'). We will use \(b_*=b_N\asymp\log n\), \(B=B_N=\lceil(\log b_*)^2\rceil\) and \(H=H_N\), so that \(H\) exceeds every fixed power of \(1+\log b_*\) on the tail. For this argument a quantity called polylogarithmic is bounded by \(C(1+\log b_*)^C\) with a fixed \(C\). All constants in that usage are independent of the running stage. A factor \(C_j(1+\log b_*)^{C_j}\) needed only at a fixed stage \(j\) in a regular derivative bound will be indicated separately, with the same stage delay convention as for (97'). We use the top inventory price preceding (124').

### Random holes on the section

**PROVED.** Fix any sublist of the first-step measurements, setting other magnitudes to zero. Use the independent \(t_e\)'s and conditional direction law (108'). All geometry decisions are made with just these magnitudes. The sites of the three-dimensional gauge graph are the endpoints of spatial readings on the lower time slice. A face-pair has two parallel edges. Take a grid of spatial cells with integral sides between \(L\) and \(2L\), for \(L=\lfloor B/1000\rfloor\). Constants below are unaffected by nonuniform last cells or periodic seams. We work on the refining tail. Test a cell in its enlargement by distance \(20L\) in maximum distance. Call a vertex high if an incident \(t_e>\delta_1\), where \(\delta_1>0\) is a sufficiently small absolute constant. Mark a cell bad if either condition holds.

* A magnitude \(>\log b_*\) occurs at an edge incident to the cell.
* Some self-avoiding nearest-neighbor path with \(\lfloor L/2\rfloor\) vertices in the enlargement has at least half of them high.

Each edge with \(t_e>\log b_*\) is called heavy. Make components of the bad cells by adjacency within a sufficiently large **constant** grid distance, say 100. The union of the gauge vertices of the cells in one component is a hole \(c\). Its size \(q_c\) counts bad cells. Give it one base at a vertex of one of its cells. Every reading incident to any vertex of a hole belongs to that hole, uniquely since distinct holes are separated. Its charge is
\[
              h_c=q_c\log b_*+
                       \sum_{e\ {\rm heavy\ in\ }c} t_e .         \tag{135'}
\]
All other readings are ordinary. An inactive hole has its readings omitted and an active hole has them all present.

For any preassigned fixed \(A\), take \(a_*>0\) sufficiently small. For a list of \(Q\) distinct prescribed cells, and \(T_{\rm heavy}\) the sum of heavy magnitudes incident to them counted just once,
\[
 \mathbb E\!\left[
  {\bf1}_{\{\text{all listed cells bad}\}}
   e^{A\log b_*(Q\log b_*+T_{\rm heavy})}\right]
                       \le e^{-A Q(\log b_*)^2}.                  \tag{136'}
\]
Indeed for any fixed constant \(A'\), uniformly on \(0<a\le a_*\), making \(a_*\) sufficiently small gives
\[
   \mathbb E\,{\bf1}_{\{t_e>\log b_*\}}e^{A'\log b_*\,t_e}
                                 \le e^{-A'(\log b_*)^2}.
\]
This follows from \(t_e\le a+\sqrt a\,|G_e|\) by completing the square. It holds trivially at \(a=0\). For the path test a fixed positive fraction of the path vertices must have distinct incident witnesses, since an edge is incident to only two vertices. There are at most \(C^L\) choices of the path with witnesses per cell, absorbing a polynomial in \(L\), and the probability of each witness can be made arbitrarily small. Thus the single-cell probability is \(\le e^{-C'(\log b_*)^2}\) with \(C'\) arbitrarily large. Among \(Q\) cells one can retain a fixed fraction with disjoint tests, by a greedy choice. Cauchy–Schwarz separates this event from the heavy magnitude moment, which is bounded by \((1+e^{-A'(\log b_*)^2})^{C Q L^3}\) with \(A'\ge 2A\) by independence. This proves (136').

The following schedule replaces (109')–(110'). Fix a large constant \(K_0\) and a large constant \(K_1\ge 1000\). Cross the following spacings in the history, stopping at the first target with logarithm \(\ge b_*/\sqrt{\log b_*}\).
\[
             \log r_s^{\rm target}
                     =K_0 K_1^{s-1}\log b_*,\qquad
                     1\le s\le J_2=O(\log b_*).
\]
Write \(r_s\) for the actual spacing at the crossing. The logarithms have relative errors \(o(1)\) uniformly by (89') and S. The entire schedule is on the tail \(b_i\sim b_*\) and \(r_{J_2}=n^{o(1)}\). As in (110') form components of the remaining bases with adjacency distance \(r_s b_*^{300}\), and activate whole components of total charge \(\le(\log r_s)/M_0\). On an event of probability \(1-O_D(n^{-D})\) for every fixed \(D\), the components at every stage have total charge
\[
                       \le b_* /(\log b_*)^{3/4}.                 \tag{137'}
\]
This also implies that all holes are activated by the end, and each initial hole has diameter less than \(b_*^2\). The constants \(K_0,K_1,M_0\) can be fixed before the choice of \(A\).

Here is the counting proof. Count a component with total charge in \([J,2J]\) by a rooted ordered spanning tree of its bad cells. Within a hole use its constant adjacency. Between holes join the earlier components at each successive stage by a tree of edges between their representative bases. Use at most \(2J/\log b_*\) vertices. The starting cell costs \(\exp(O(b_*))\), shapes and stage labels at most \(\exp(O((J/\log b_*)\log(2+J_2)))\), by the traversal count in (110'). The first stage costs \(O_{K_0}(J)\) in the logarithm of the embedding count. At stage \(s\ge2\) the number of new edges is at most \(2M_0 J/\log r_{s-1}\), since every entering component was too heavy before. Their positions cost \(O(\log r_s+300\log b_*)\) in the log per edge. Thus the entire log count is \(O(b_*)+C J\log b_*\) with a fixed \(C\). We may overcount by ignoring maximality, since all heavy edges in the charge are included among the incidences in (136'). Apply (136') at \(A>C+2\) and sum on dyadic \(J\) starting at the right side of (137'). The exponent \(J\log b_*\) there dominates \(b_*\). This proves (137'), including the possible choices of stage. We henceforth work on this event. It depends only on the supplied sublist of magnitudes.

### Local expansion with arbitrary pins on the holes

**PROVED.** Write \(U\) for the latent ordinary links. Hold the gauge vertices of all holes fixed, and integrate the other site gauges. Take any activation set \(S\). The log of the resulting integral without the test can be obtained by multiplying all active edge exponents by \(\lambda'\in[0,1]\), taking the mean of each exponent under that law and integrating their sum in \(\lambda'\). Include also the exponents using only fixed gauges. For the extra factor \(1+w f\), \(w^2=0\), add \(w\) times the conditional mean of \(f\) at \(\lambda'=1\). This calculation is on a finite graph with real positive weights.

Here is a useful local representation for each mean. For an as-yet unintegrated test supported on a set of gauge vertices select one cell containing free test vertices, by a fixed rule. Condition on the other free test vertices as **pins**. In a ball consisting of that cell enlarged by \(3L\), condition also on all exterior gauges. The conditional probability for the free test vertices of the chosen cell differs in TV by \(\le e^{-c L}\) between any two assignments outside the ball, uniformly in the common pins, \(U\), all activation choices and \(\lambda'\). Indeed each low vertex has common density at least \(1-C\delta_1\) relative to Haar conditional on all its neighbors, also under arbitrary partial assignments by averaging. Use the possible-disagreement exploration in the proof preceding (119'), allowing failure at high vertices. A path reaching the chosen cell from the boundary has a terminal segment of \(\lfloor L/2\rfloor\) distinct vertices inside the cell enlargement. The chosen cell is good since its vertices are free. At least half the segment uses low vertices, each requiring an independent failure permission of probability \(C\delta_1\). Sum over the starting positions in the cell and paths, then take \(\delta_1\) small. Pins can only remove available vertices from a path. The proof does not estimate the probability of a low vertex given the other spins in an annealed law.

Replace this conditional probability by the one at a fixed exterior assignment plus the signed difference. The first term removes all free test vertices in the chosen cell, without introducing any new free test vertices. The second costs at most \(2e^{-cL}\) in total mass norm and can add free vertices in a bounded number of cells, on the outer rim of the ball. Fixed hole gauges used by either operation remain parameters, never free test vertices. The operation gives an exact identity for the unconditional mean by conditioning. Iterate the splitting on both terms, always keeping the **original** probability law on the still tested variables. This is possible because each step is an identity for the mean of its new test in that same law, with all its other test arguments retained.

Starting with one edge, in a branch with \(j\) uses of the signed difference there are at most \(C(1+j)\) operations, by the decrease in number of free test cells on a first term. The uncompleted remainders after \(k\) operations tend uniformly to zero, since each then has at least \(k/C-1\) differences and there are at most \(2^k\) branches. For fixed \(j\) the number of completed branches is \(\le C^{1+j}\). Their supports, including used readings, pins and underlying links in the two faces and the intervening transport, are contained in unions of \(C(1+j)\) cells and their bounded grid neighborhoods connected at bounded grid distance. This follows inductively because a new free argument was on the rim of an earlier ball. One can take the whole indicated neighborhoods for local dependence on activation statuses and include endpoints. Thus each support has a connected \(B\)-cover of size \(\le C(1+j)\). Each branch coefficient, without \(w\), is bounded by the original test bound times \((2e^{-cL})^j\). The same representation applies to the \(\lambda'\)-integral. The bound for a heavy exponent used as a test is \(t_e\), but such an edge has **both** ends pinned, so it needs no operation. All other exponent tests have bound \(\log b_*\). The resulting terms can individually be made equivariant under latent gauge transformations by averaging each over all latent gauges together with the compensating rotations of the retained hole gauges. The summed functions already have this invariance. Averaging does not enlarge the supports except for their endpoints and does not increase the stated sup norms.

Call the \(j=0\) terms local in the rest of this proof. Each is supported in a bounded neighborhood of its original reading, meeting at most one hole (the cell adjacency constant in the definition of holes can be increased once if necessary). Indeed without a difference at most the two original cells can be selected. At inactive holes omit all incident edge fields, so that the log without \(w\) has the following form before the last gauge integration:
\[
    A(U)+\sum_{c\in S} L_c(U,g_c)
                 +\sum_\alpha W_\alpha(S,U,g) .                  \tag{138'}
\]
Here \(A\) is the entire log with no active holes, \(L_c\) the changes of the local terms due to \(c\), and the last terms are the changes of \(j\ge1\) terms. In a given branch one needs just the statuses of holes meeting its bounded neighborhoods. Branch rules can be the same for every status, starting with all edges and giving omitted tests value zero. Inactive hole gauges are absent from the functions at that status. This follows from omission of all their incident exponents and the independence of the corresponding isolated gauge vertices. No assumption of weak interaction **within** \(c\) has been made. The \(w\) terms can use the same construction with their own marked base and without subtracting the empty status.

We record estimates used below. All terms in \(A\) at \(j\ge1\) have per-\(B\)-box sum \(O(e^{-c' L})\) even with an arbitrary fixed exponential weight in the number of cells in their connected supports. Indeed the possible roots reaching a box are in a region of radius \(C(1+j)L\), and the counts and difference estimates just proved apply. The same statement holds for the \(W_\alpha\)'s with \(j\ge1\), also when expanded in activation statuses by finite differences. In detail if \(\mathcal H_\alpha\) is the list of possibly touched holes, use
\[
 W_\alpha(S)=
       \sum_{\varnothing\ne T\subseteq S\cap\mathcal H_\alpha}
                   W_{\alpha,T},\qquad
 W_{\alpha,T}=\sum_{T'\subseteq T}(-1)^{|T\setminus T'|}
                                                  W_\alpha(T').
\]
This costs at most \(3^{|\mathcal H_\alpha|}\) with \(|\mathcal H_\alpha|\le C(1+j)\). For \(w\) allow \(T=\varnothing\) and also \(j=0\), with a total bound \(O(1)\) at fixed support exponent. In these test terms first average any inactive hole gauges that occur in the reading itself against their independent Haar law. This is exact since nothing else depends on them at that status. For a single component of a link the average is zero if either endpoint belongs to an inactive hole. Include those endpoint statuses in the test's local list. Each coefficient now uses the spins of just the corresponding \(T\), and may always keep its original support for the latent links. The total sup bound of the \(W\)'s changed by adding a list of holes is \(\le C e^{-c'L}\) times the number of cells in that list, by summing at the touched cells.


### Normalizing the cost of an active hole

**PROVED.** Integrate \(\exp L_c\) over the hole gauges and write \(l_c(U)\) for the log integral and \(m_c(dg_c\mid U)\) for the normalized probability. It is supported as a **function** of \(U\) in the fixed neighborhood of the \(q_c\) cells, with a connected cover of size \(O(q_c)\), since the grid distance for their adjacency is constant. Use the normalization
\[
                         D_c(U)=e^{l_c(U)-l_c(1)} .
\]
The positive scalar removed depends just on the directions and magnitudes used by \(L_c\) and on the fixed geometry. In particular it uses no directions of any other hole. Here and below multiplication by a positive data-only factor does not change the posterior. It must be kept the same for a specified hole in every combination in which that hole is active.

We show the following bound. There is a fixed polylogarithmic \(J_b\ge1\). To each hole one can assign predicates \({\cal B}_{c,D}\) on its **sparse** support, at most \(Cq_c\) of them. Each predicate has a corresponding filled box \(D\) of polylogarithmic diameter in the top lattice. It implies a flag in \(D\), and a top lattice site belongs to at most a polylogarithmic number of all these boxes, with multiplicity. Then
\[
        |\log D_c(U)|\le C h_c+
                            J_b\sum_D {\bf1}_{{\cal B}_{c,D}}.    \tag{139'}
\]
Both the predicates and the bound are gauge invariant.

Here are details. In \(L_c\) the heavy edges enter only by their own pinned exponents, with total oscillation \(\le2\sum t_e\) over them. All other local terms cost at most a fixed power of \(1+\log b_*\) per cell, both in value and in Lipschitz cost with respect to the used latent links in the maximum metric. For the latter estimate differentiate the conditional finite integrals in the first-term operations above. Each normalized derivative costs at most twice the sum of the incident coefficient magnitudes times a bounded derivative of a reading. There are \(O((1+L)^3)\) edge terms per ball, all of magnitude at most \(\log b_*\) in the varying conditional probabilities because a heavy edge joins pinned vertices. In a local branch only a bounded number of such differentiations and operations are needed at first order. The same bounds survive averaging. This proves the polylogarithmic assertion with an absolute exponent.

Divide the spatial grid into bins with sides between \(K\) and \(2K\) cells, \(K=\lceil(1+\log b_*)^A\rceil\) with \(A\) a sufficiently large fixed exponent. One may use regular intervals of such physical widths in top mesh units, between \(KL\) and \(2KL\), translated on each circle. For each hole separately choose a shift so that the sum of the nonheavy sup bounds for local terms meeting more than one bin is at most \(Cq_c\). This follows by averaging over independent uniform shifts, since a term has diameter \(O(L)\), hence probability \(O(1/K)\) of being cut. Use these chosen shifts also for the associated boxes \(D\), the spatial bins padded by a bounded number of cells and extended in time about the step to cubes of comparable width. In an uncut bin test whether the used links of the uncut nonheavy terms in it can be gauged, by rotations of their endpoints, to within \(C(1+KL)^2\tau_N\) of identity. The event of **failure** is \({\cal B}_{c,D}\). The test is measurable by minimization over a compact product and is invariant. All the used links can be included in the sparse support. In the absence of a flag in \(D\), tree gauge on the filled box proves success by the same coordinate commutations as in (97'). Thus each failure implies the claimed flag. There are \(O(q_c)\) nonempty bins. A site belongs to boxes from only polylogarithmically many possible nearby cells, regardless of the choices of shift. All bins fit inside the nonwrapping local charts of the lattice on this tail, allowing a translation across a seam.

Use the successful rotations simultaneously, since uncut terms in different bins have disjoint vertex sets (use a partition of vertices). The total log integral \(l_c\) is invariant, by changing the integrated hole rotations. Compare at the transformed field to identity with the **same** hole gauges in both integrands. The Lipschitz estimate costs \(o(1)q_c\) on successful uncut terms because \(\tau_N\) times any fixed polylogarithmic factor tends to zero. The cut terms cost \(Cq_c\), the heavy terms the charge already given, and terms in a failed bin at most a fixed polylogarithmic \(J_b\) since the number of cells there is polylogarithmic. This proves (139') by bounding the ratio of the integrals. Filled boxes are needed for the price **only at failures**. Charging their volume on every successful term would spoil the support estimate.

The same argument gives a bound for the ratio of the *entire* gauge-integrated likelihoods at a given \(U\), with any fixed earlier active set, on adding a disjoint set \(T\) of holes, after dividing each added factor by \(e^{l_c(1)}\). Without the test this bound is
\[
       e^{-C\sum_{c\in T}h_c-J_b N_T(U)}
       \ \le\ {\rm ratio}\ \le\
       e^{C\sum_{c\in T}h_c+J_b N_T(U)},\qquad
           N_T=\sum_{c\in T,D}{\bf1}_{\{\text{flag in }D\}} .
                                                                  \tag{140'}
\]
Indeed after extracting \(D_c\), use the probability measures \(m_c\) independently. Adding the holes to the last sum in (138') costs at most \(C e^{-c'L}\sum_{c\in T}q_c\) uniformly, and terms not involving these holes use none of their spins. The factors depending only on the old holes and common data are the same. This argument also handles finite overlaps of the sparse supports.

### The input polynomial with holes

**PROVED.** Use one square-free variable per hole, and \(w\) as before. Take the coefficient at \(\xi^S\) to be the gauge integral including precisely the directions of the holes in \(S\), as well as all ordinary directions and the factor \(1+w f\), divided by \(\prod_{c\in S}e^{l_c(1)}\). In particular extraction at an activation is exact. It leaves just a common factor for the directions already used. The cost (112') is defined using (135').

We will sometimes include additional square-free variables \(y_i\) for up to \(O(b_*^2)\) specified boxes \(D_i\) of the kind in (139'), with multiplicities allowed. The added factor before all the pushes is
\[
           \prod_i\big(1+y_i(e^{J_b{\bf1}_{\{\text{flag in }D_i\}}}-1)\big).
                                                                  \tag{141'}
\]
These are auxiliary estimates only, never part of the sampling law. Use the same polylogarithmic overlap bound as in (139'), counting multiplicities as well. Each such occurrence has its base on the section in or next to its box. It can be given any **fixed positive power** \(b_*^{A'}\) as a weight. The slack for this assertion is in the actual top inventory price. As with \(w\), no assertion on the law with these variables evaluated is needed for the reverse transition comparisons.

We verify that these polynomials permit exactly the same initial price bounds as (111')–(116'), including the first-step variant. First \(A\) of (138') has a scalar and the required ordinary perturbation. Subtract the flat values termwise. For its local terms use filled boxes of radius \(O(L)\) with a bounded \(B\)-cover. On healthy boxes we have (97') with \(C_j(1+\log b_*)^{C_j}\) in place of the pre-\(\tau^2\) factor, also in sum at one base. In fact the local terms are finite conditional means or their integrals over \(\lambda'\). On complex polydiscs of inverse polylogarithmic radius the total change of each local exponent is small, say at most \(1/10\), by the bounds on nonheavy readings and the number of edges. The normalizations there are bounded below in modulus by half the positive real normalizations. The finitely many first-term operations in a local branch preserve polynomial bounds in \(1+\log b_*\), including after real gauge averaging. Cauchy gives the indicated derivative bounds at each fixed stage. The required vanishing follows from constant conjugations and the subtraction, as in (97'). Increase the stage delays as there. The terms containing differences have exponentially small price in \(L\), including with a fixed extra support exponent, and can be rough. We detail the complementary restrictions below.

For the hole part after taking out \(e^A\), use (138')–(139') and the finite difference expansion. The log in the **formal** variables can be written as follows. Take distinct hole vertices with factors \(\xi_c D_c\) and integrations \(m_c\), and optionally a test vertex with factor \(w\). Put edges with endpoint sets \(T\) and values \(W_{\alpha,T}\) on them, these edges being allowed to meet more than two vertices. For the test put the corresponding mean terms on edges with endpoint set \(\{w\}\cup T\), including possibly just \(\{w\}\), with exactly one such edge if the test vertex occurs. Use the ordinary exponential factorials on lists of nontest edges. Keep the **connected** objects, including the isolated hole. This is exactly the logarithm. In fact upon exponentiating, the variables prohibit repetition of any vertex, and the integrals over distinct vertices factor over the connected parts. Interleaving lists gives precisely the original factorials. For a prescribed set of vertices this is the expansion of (138') after the normalized hole integrations, including its derivative. Add the separate log entries from (141'), which are just its individual \(y_i\) terms. Supports contain the participating bases, and the averaging and integrals give gauge invariance term by term. One can also average any such coefficient over the latent site gauges, since the full formal log is invariant.

Here are absolute estimates for the construction. Give every hole its sparse support including all links used in local terms in its neighborhood, enlarged if necessary by a constant number of cells so any incident edge in this expansion meets it. It has connected cover cost \(O(q_c)\). The support of each weak edge can include the touched cells at the corresponding holes, without all their other cells, still with cover cost \(C(1+j)\). The test vertex uses the marked stencil. For a first estimate leave out the exponential \(e^{J_b}\) per failure in (139') and the analogous costs of (141'). These costs will be paid **jointly** with the gas. Split each \(D_c\) by the exact pattern of failed bins in its test, at most \(2^{Cq_c}\) possibilities. The sparse support suffices to test the pattern. Only when a bin fails enlarge by the full corresponding box \(D\), with the added restriction of a flag in \(D\). This restriction is automatic. For now leave out also the extra support costs of these enlargements and of the filled boxes in (141').

After multiplying by the weights, each hole then costs at most
\[
      \exp[-D_0 h_c+C h_c+C' q_c],
\]
including any fixed exponential in its sparse cover and the splitting of patterns. We may multiply each by \(b_*^{100}\) and still have \(O(b_*^{-100})\) or smaller per \(B\)-box, by choosing \(D_0\) large. Indeed the bad cells are disjoint and their sparse supports are in bounded grid neighborhoods of those cells. The test weight \(b_*^{-D_0}\) permits the same enlargement. Edges of positive difference count \(j\) have per-box estimates \(O(e^{-c'L})\) from (138'). In the test calculation multiply all test-edge bounds by a fixed small constant, restored once, so even the \(j=0\) test edges have small per-box sum. To sum the connected objects, use the rooted-tree bound of (96') on the overlap graph of **vertices and edges as separate supports**. Incidence implies overlap. For fixed numbers of hole vertices and weak edges their separate inverse factorials are exactly the general list factorial after interleaving types. The optional test vertex and test edge can be treated as further types with multiplicity one. Integration against the independent \(m_c\)'s does not increase any product of sup bounds. This proves a per-box estimate \(O(b_*^{-100})\) for the resulting log terms with any fixed support exponent on the sparse unions. For example, to root at an arbitrary box take any constituent meeting it as root and undo the \(b_*^{100}\) enlargement on at least one vertex. If one counts terms by a box met only by an extra enlargement, the root can instead be taken in a polylogarithmic neighborhood of that box, costing a polylogarithmic factor. All these estimates have arbitrary fixed slack in the sparse cover exponent. They include the travel cost in (113'), since all participating bases are present.


For the gas step keep the healthy restrictions of all log entries, using (97') for the local terms of \(A\). On healthy supports none of the temporarily omitted costs is present. Multiply the exponential of the complementary restrictions into the startup gas by the component rule subsequent to (97'). A nonzero list contains each hole at most once, since the variable of the hole was retained. It contains each auxiliary variable at most once for the same reason. A necessary condition for every extra log entry in this exponential is a flag on its support.

Use the actual top cost \(e^{-c H^2 |I|}\) of an old inventory \(I\). In a nonzero component, each failed bin and each occurrence in (141') contains a flag covered by one of the old inventories **in that component**, since the box was included. Charge the omitted exponential size, the support exponent of its filled box and two further units in the cover exponent to such an inventory vertex. The cost in the logarithm per occurrence is polylogarithmic. For (141') include the factor \(b_*^{A'}\), a factor \(b_*^{100}\), and if needed a fixed exponential in its cover. In the application below the boxes in (141') form a **sublist of the boxes in (139')**, one copy per indicated bin. We require the same polylogarithmic overlap bound in using (141') with multiplicities. Thus the total number of charges at one vertex is polylogarithmic. Their entire log cost is \(o(H^2)\) per inventory vertex, including the cost for a hole and an auxiliary test of the same bin. The joint bound is used first, before dropping any variable or inventory restrictions in the majorization. Equivalently the omitted factors are bounded by the exponential of \(o(H^2)\) times the number of inventory vertices. In the ensuing separate tree bounds each auxiliary occurrence can then be priced by \(b_*^{-100} e^{-(\rho_N+2)\nu(D_i)}\) with its weight already included, increasing the polylogarithmic charge if necessary.

The local terms of \(A\) on the complementary restriction can have large sup bounds. As before (124'), assign each such occurrence to an inventory containing one of its flags. Summing all assignments and multiplicities with their factorials costs at most \(\exp(C (1+\log b_*)^C |I|)\) per decorated inventory and enlarges its support by at most \(C\) cover boxes per vertex, since all such terms are local. This is absorbed with the other costs, leaving at least \(e^{-c H^2 |I|/2}\) decay. The count of decorated inventories at a box, with the multiplicity sum just given, is therefore smaller than every inverse power of \(b_*\) at any fixed support exponent, by the count preceding (124'). The remaining complementary terms of \(A\) have the small per-box sum from their differences. Use the connected tree estimate of (96') on all remaining constituents, now using the actual enlarged supports and one cover unit for the children. The overlap sum for a parent is at most its cover number times the per-box bound. In this estimate the filled-box factors just paid supply the missing support exponents, and the possible roots at polylogarithmic distance were accounted for above. Each changed gas term has an old inventory. We obtain an extra rough bound \(\le b_N^{-20}\) per base at \(\rho_N-3\), with (113'), both for gas and for rough exponential entries, exactly as needed in (116'). Bases can be assigned among the participating variables, or for ordinary changes among the original reading bases. In all cases they lie in the section.

These constructions are identities on the formal algebra. In particular the gas reorganization was performed on the log entries **after** charging the large factors on joint lists with distinct activated variables. Treating the cost of every hole as an unweighted supremum over all its configurations would not establish this initial estimate.

### Propagation and the scalar normalizations at an activation

**PROVED.** Use (114')–(116') between successive activations. We detail the uniformities needed because the number of activations is no longer fixed. Apart from (117'), all of the per-step constants in the proof there use only the one-step estimates and the fixed geometric constants. At an activation the changes in the variable weights necessary to pay the extra factors of (115') and the cross-group scalar estimate are \(e^{-C}\) per variable, with fixed \(C\), as seen from the factors \(e^{C_3|S|},e^{C_4|S|}\) there. Apply these changes to the remaining variables, including \(w\), and to any auxiliary variables present. Since \(J_2\le C'\log b_*\) and every charge is \(\ge\log b_*\), all inverse weights for holes and \(w\) are bounded by \(\exp(D_1 h_c)\) and \(b_*^{D_1}\), respectively, with fixed \(D_1\). The auxiliary variables (141') may retain weight at least \(b_*^{100}\) throughout by taking \(A'\) sufficiently large. The per-order constants can be chosen without dependence on \(M_0,K_0\), taking \(K_1\ge1000\).

Here and in (116') use the following numerical slack. For \(s>1\), \(\log r_{s-1}\le(2/K_1)\log r_s\), and \(\log r_1\ge K_0\log b_*\). Hence on the last step into \(r=r_s\) the bound from (116') before the support changes is \(O(r^{-3/10})\), after the per-variable loss just described. For cross-group scalar terms the argument following (116') splits at \(r'=r/b_*^3\) as there. The older terms have the saved \(\exp(-c r/r')\) after paying the cover, so even after summation at most \(O(e^{-c'b_*^3})\) remains. Newer terms come from the present interval and have the same \(O(r^{-3/10})\) bound if \(K_0\) is large. Indeed their producing step has input spacing \(\ge r/b_*^4\) by (89'). Even a factor \(O(b_*^{11})\) for possible ages and projected bases is absorbed in the passage to \(r^{-1/4}\) by taking \(K_0\) large. Thus both of the strengthened bounds at (116') hold with \(r^{-1/4}\). These bounds also apply to auxiliary variables. In using the travel estimate for an old scalar its extra constant per participating variable is charged only at the activation at which the estimate is requested. The sharper old age bound can be derived anew from the production estimate at each use. A scalar retained on still formal variables does not otherwise increase. In the actual reorganization any scalar entering a group ratio or a new exponential list has already been priced.

The critical remaining input for (117') is now the following estimate at the field with all links equal to identity at spacing \(r_s\). Condition on this field and on the directions through the **previous** activation, including the ordinary directions. Use the pointwise version given by the positive integrals. For a selected group \(G_0\) about to be activated let \(\mathcal I\) list its boxes \(D\) of (139'), with their indicated multiplicities. Then
\[
   \mathbb E\!\left[
      \exp\!\left(J_b\sum_{i\in\mathcal I}
                  {\bf1}_{\{\mathrm{flag\ in\ }D_i\}}\right)
                    \ \middle|\ U^{(s)}=1,\ {\cal D}_{s-1}\right]
                                        \le 2 .                   \tag{142'}
\]
A flag here is in the **top** field. In particular this is not being deduced by conditioning a high-probability event on a field of measure zero.

We prove (142') by induction through the activations, using (117') for earlier activations only. Recompute the preceding estimates with the additional, still formal, variables (141') for this list, temporarily omitting \(w\) if desired. The number is \(O(b_*^2)\) by (137') and the bin counts. At an earlier activation at \(r_{s'}\), every previously selected component is separated from the present list of holes by \(>r_{s'} b_*^{300}\) in top steps, since the latter holes survived. The hole diameters are \(<b_*^2\) and bin widths polylogarithmic. In particular none of the additional variables belongs to a selected group at that earlier activation, and none can join it by a chain of adjacency at the group distance. For clarity, the additional bases lie within \(O(b_*^2)\) of holes in the present list. Their adjacency edges can be replaced by edges between the corresponding holes in the earlier large-distance rule. The enlargement is still far smaller than \(r_{s'} b_*^{300}\). An isolated test base \(w\), if retained, can be crossed as in the original group argument. All the small groups containing a previously selected hole are thus unchanged by these remote variables. At the earlier stage the true conditional coefficients with all extra variables set to zero satisfy the inductively established bounds. The proof of (117') uses only these coefficients in estimating the local scalar ratios, since none of these extra variables enters the selected group. All series operations in (118') preserve the estimates with the surviving weights. This proves that the formal estimates with (141') indeed pass up to the current spacing, before its activation. The first activation uses no earlier estimate in this argument.

Set all remaining variables other than the added ones to zero. On the flat field, the gas is one. The ratio to the value at zero variables in (91') is the exponential of the nonconstant scalar and regular terms in the new variables, up to arbitrarily small approximation error. Their total absolute coefficient sum **without** weights is \(o(1)\). For the regular terms this follows from their per-base estimates, since every surviving nonempty monomial has a base among the projected extra sites, and removing the weights saves at least \(b_*^{-100}\). For scalars freshly made by linear outputs, sum over \(O(b_*)\) possible producing levels and \(O(b_*^2)\) possible bases at each such level, with the same saving. There was no initial extra scalar, and no scalar that was factored out of an earlier selected group could contain an extra variable. These assertions use the rule of always charging a nonempty monomial at one of its variables, including after the enhanced support construction at (118'). In particular there is no factor of the volume of the torus.

In a square-free algebra the sum of absolute coefficients is submultiplicative. Consequently the sum of the absolute coefficients of the ratio is \(\le\exp(o(1))\) after passing to arbitrary accuracy at this fixed system. For the **true** ratio, summing all coefficients amounts to averaging the product (141') with every \(y_i\) set equal to one *after* computing the coefficients. This gives exactly the left side of (142'). No assertion that evaluation at one is a homomorphism on square-free variables has been used. This proves (142').

Apply (140') for every subset \(T\subseteq G_0\). The conditional moment at the flat level with the added directions and their indicated normalization is bounded above by \(2e^{C\sum_{c\in T}h_c}\) and below by \(\frac12 e^{-C\sum_{c\in T}h_c}\), by (142') and Cauchy–Schwarz between reciprocal positive factors. With an extra \(w\) the absolute coefficient is bounded by the same upper bound, since the test is bounded by one. Thus the proof of (117') applies with \(C(1+\sum h_c)\) in place of \(\sum t_e\) in the absolute moment bounds. In the error there, the inverse weights now use \(D_1\) and an extra factor \(b_*^{D_1}\) if \(w\) occurs. Take \(M_0\) and \(K_0\) sufficiently large in that order, so the error from the nonconstant regular terms at the flat field, including the unweighting and the subset sums, is \(o(1)\) times the lower bound. This gives the same ratio estimate of (117') and the same bounded log derivative for the factored \(w\) scalar. For this last assertion the true coefficient involving \(w\) is bounded also by the **corresponding** positive moment, and the relative errors just controlled tend to zero. All statements are first valid with arbitrarily small representation errors at fixed size, then as inequalities with the given slack.

We may therefore perform (118') with its fixed constants. Increase \(M_0\) once for its support costs and \(K_0\) for the final \(r^{-1/10}\le b_i^{-20}\) with slack. The constant bounding the inverse weights \(D_1\) is independent of those increases. Finally fix \(A\) in (136') for these choices and choose \(a_*\). This closes the induction. At the last activation the inverse weight for \(w\) costs at most \(b_*^{D_1}\), which is negligible against \(r_{J_2}^{-1/10}\). Hence (93') with the single derivative holds from this spacing onward with the \(n^{o(1)}\) loss, since \(r_{J_2}=n^{o(1)}\). The pure \(w\) scalar is bounded by the same flat-field evaluation as after (118').

All supplementary calculations used finite lists of measurements, fields on finite lattices and a finite number of activations at each fixed size. The uniform approximation convention following (118') applies without requiring a uniform rate of approximation in the number of activations. The geometry can be chosen by finite rules on each magnitude pattern, including the bin shifts (use integer shifts). Tests on compact portions of fixed patterns use the uniform bounds just proved, with harmless closure at thresholds by keeping the indicated pattern. As in (101') one can use the positive continuous conditional integrals and finite covers to make measurable choices for the scalar approximants. Direction-independent geometry and the exact coefficient interpretation ensure that the law used between activations is the true law with just those directions revealed.


### Reversing the transitions and taking both marks

**PROVED.** In the proof of (119') fix the magnitudes on the event (137'). The initial gauge comparison on a buffer of width \(b_*^{10}\) holds for any subset of the directions of the holes as well as the ordinary ones. Here is the change in its path count. A terminal segment of \(\lfloor b_*^{10}/2\rfloor\) distinct vertices can meet bad cells of just one first-stage component of (137'), since \(r_1 b_*^{300}\) exceeds that length even with both hole diameters added. It therefore encounters at most \(O(b_* L^3)\) vertices of bad cells. Partition the segment into consecutive subpaths of \(\lfloor L/2\rfloor\) vertices, discarding an end remainder. Only \(O(b_* L^3)\) such subpaths can start at bad cells. Every other subpath has at least half low vertices by the good-cell test at its start. Thus at least a fixed fraction of the entire segment needs independent permissions with probability \(C\delta_1\). Choosing \(\delta_1\) small at the start makes the count over all paths, even from all vertices, at most \(e^{-c b_*^3}\). This argument allows arbitrary common pins, changes in latent fields off the buffer and independent generation of still unseen directions in separated sets. Heavy edge exponents have magnitude \(O(b_*)\) by (137').

At the top before the first activation the added log likelihood is \(A\) of (138'), with the integral over all inactive gauges trivial. Its \(j\ge1\) terms have range tails \(O(e^{-cR})\) at distances \(R\) larger than a sufficiently large constant times \(L\), by the connected support construction. The local terms, after scalar subtraction, cost \(b_*^{-1+o(1)}\) per hit on the clean domain by (97') as used above. These are exactly the two bounds needed at the top for the proof of (102'). At every later comparison use the estimates just obtained at zero surviving variables, keeping only the observed directions. The marginal of the underlying history is the unmarked one after averaging those directions with the magnitudes fixed. This verifies the hypotheses for (98')–(104') on the intervening levels. Hole radii \(<b_*^2\) are negligible for the enlargements in (119'), and \(r_{s-1} b_*^{306}=o(r_s b_*^{150})\) by the choice of \(K_0,K_1\). When passing to the new data, attach every newly observed hole with its entire support as in (119'). The proof there uses one additional set of directions at each activation. For \(O(\log b_*)\) sets the two-set reverse estimate applies successively to one set and the remaining union, with a linear factor in that number by TV contraction. Even a fixed factor per disintegration and a polynomial factor in the number of sets at each of \(O(b_*)\) steps multiply the error by at most \(\exp(O(b_*\log b_*))\), harmless compared to \(e^{-c b_*^3}\). This proves the same final mean TV approximation. Averaging over magnitudes costs also the negligible failure probability in (137').

Fix \(3/\sigma<t<1\). As after (119') use the actual test \(f\) at the center of the shell experiment of (105'), with any chosen sublist of Gaussian observations in the \(2R_*\) box at powers at most \(a_*\). Carry out the activation calculation on this sublist. The proof works with unequal powers because it used just the individual independent magnitude bounds. At every fixed finite moment order we obtain (105') with the good event (137'), by the final reverse approximation and (104'). The comparison through the shell to the true step with data outside the box is the one after (119'), using the new terminal-segment estimate. The log of the subband ratio has the same negligible oscillation since the cost of one boundary change is \(O(b_*)\). The subband buffers lie inside the \(2R_*\) box, so the proof requires no good event on the other data. Transfer the \(q\)-th power exactly as for (124')–(125'), absorbing the exceptional data event even after taking fixed roots. We have proved for the actual Gaussian data \(D_X\) on the first step, and \({\cal L}\) consisting of the latent shell and **all** latent exterior links,
\[
     \left\|\mathbb E[f\mid D_X,{\cal L}]-c_X(D_X)\right\|_q
                                   \le n^{-\sigma t+o(1)} ,       \tag{143'}
\]
where the scalar uses only the local observed sublist and can be set to zero on the exceptional event. For clarity, the \(L^q\) bound follows on the reference first by using (104') with an arbitrarily large fixed probability-retention exponent and the level-set argument of (105'). The change of torus uses the \(qd'\)-th moment there. Both orders are fixed in the refining limit. All discarded probabilities admit arbitrarily large inverse powers, with the same fixed \(a_*\). The same conclusions hold on exchanging the steps.

To obtain (134') if just the first step is at weak power, the opposite exact readings are outside the box, and the opposite Gaussian noises are fresh. Conditional Jensen in (143') bounds the \(L^q\) difference of the test mean with and without \(Y\) given \(D_X\) by \(2 n^{-\sigma t+o(1)}\). Conditioning on \(Y\) first in the covariance with \(g_j\), use \(|g_j|\le1\), subtract the common scalar, and use conditional Jensen again to give this same order for \(C_{ij}\) even with all opposite observations. This argument is unaffected by introducing independent gauges on the first step. When both steps are weak, use independent site gauges on both. Condition on all latent links outside the two disjoint interiors including the shells. Given these links and both sets of data the interiors, with their own gauges, are independent. Indeed all Wilson factors split except for common exterior factors, and each set of data uses just its own step. The two conditional means are local to their respective shell experiments up to the uniform errors of the gauge comparison following (119'). Their deviations from \(c_X,c_Y\) have the bounds in (143') at order \(2q\), since the unneeded measurements integrate out of each marginal. The conditional covariance decomposition and Hölder, as in the proof of (126'), now give \(2 n^{-2\sigma t+o(1)}\). Let \(t\uparrow1\). This proves (134').

**ARGUED — remaining range.** This argument uses the smallness of the probability of a *path* of strongly observed sites in the three-dimensional graph. At powers comparable with \(\beta\) every site typically has a large received magnitude. The path estimate and the cost count (136') then give no control. The calculation proves no comparable prediction bound for two such sets of data.


## Recovering the power four for a single response

**PROVED below, with the construction choices just used and the further slow choice specified here.** One can replace \(\sigma\) in (134') and (143') by **4**. In particular upon decreasing \(a_*>0\) if necessary, the following bounds hold for the actual (65).
\[
\begin{array}{c|c|c}
 \text{powers} &32\beta^2 m^2\,\mathbb E_{\rm data} C_{ij}^2
                    \text{ at each specified pair}
 &32\beta^2m^2\,\mathbb E[{\bf1}_{\rm powers} C_{ij}^2]\\ \hline
 \min(a,b)\le a_* & n^{-2+o(1)} & n^{-5+o(1)}\\
 \max(a,b)\le a_* & n^{-10+o(1)} & n^{-10+o(1)}
\end{array}                                                       \tag{144'}
\]
Entries are upper bounds. In the first data column powers are fixed. In the last column the powers and pair are drawn as in the question. We use degree four **only at a single chosen site**, after the activations. This avoids assigning a fourth-degree leading coordinate at an arbitrary offset inside a coarse block. The ordinary perturbation can still use (92') with \(17/5\).

### The primary coordinates in one column

**CITED and PROVED from the indicated declarations.** Translate the reference calculation so the tested base is the origin of the history. In (105') and (143') we are free to do this. The conditional computations and (42) are then applied to the entire experiment translated as a whole. The only required agreement with the destination concerns the ordinary Wilson integral in the shell. Whenever \(w\) occurs always choose its own projected base for the term, as was allowed throughout the activation calculation. In particular after the last activation it has base zero throughout. At each step the parent of zero is zero.

Here are the additional one-step inputs and their prices. Use the frame of degree \(d=4\) and write \(j=J(m+1)\) for the stage on input to the step \(m+1\to m\) of ratio \(L\). The size of a coefficient vector is the sum of absolute coordinates by N/Labels/Reference.lean 128. Every nonunit frame vector has engineering degree four. Indeed the frame is homogeneous by N/Labels/Basis.lean 50–57. The argument after (40) eliminates every nonconstant homogeneous invariant of weight at most three. A constant belongs to the unit line, and the frame begins with that line. Thus the map vowel of N/Bid/Loan.lean 55 acts as identity on the nonunit coordinates. The primary insertion is the masked, threshold-scaled section of N/Source/Insertion.lean 33–49 and N/Push/LOCAL_SPLITTING/Atoms.lean 51–100. Its absolute value at nonunit vector \(v\) is at most \((1+\operatorname{authors}_{m+1})\|v\|_1\), by primary_price with Readable of M₀/Cloudlet.lean 59–60. The footprint is a fixed stencil for this degree.

We use the following extra roll choice. In each incoming stage \(j\) require the columns of all profiles of stages \(\le j\), the finitely many corresponding values of authors and the fixed constants for the degree-four section, increased by 2, each to be \(\le L^{1/(j+1)}\). Require also \(L\to\infty\). Here authors is the price in N/Planned/ATOM_GUARDED_LAYOUT/Assembly.lean 170 or P₀/Cub/Chant.lean 27, depending only on the profile at that level and the group. These are finite roll floors on the sheet before the delays, permissible by the order of choices in N/Integration/WilsonFundedWindowMenu.lean 27–48, as in the selection after (66'). Raising the floor does not change those profiles. Include (89') and the heH bound there for **both** \(d=3,4\). The proof by fixed-stage entrance delays is identical. We use \(L^{o(1)}\) for constants whose log divided by \(\log L\) tends to zero uniformly on the steps in question.

For precision about the primary estimate, use the Run of N/FullVolume/Cross.lean 30–49, the same Bandage (P₀/Stage/Iris.lean 21–35) and the same Climbs (M₀/Escarp.lean 23) as for (67'). Apply M₀/Crowding.lean 56–100, clocksHere, in the proof of M₀/Escarp.lean 27–42. The inputs are the step, parameter and endpoints of **that Climbs witness**. The proof after selecting such a witness in chorus uses just these data, Nest, the Bandage clauses and the stage and slot bounds. In particular one may use the displayed witness of Climbs directly, with \(D\) given by its duet identity. This gives Stampede for the same door at \(d=4\), on the late tail with \(d+3\le J(m)\). The finite set of wings can contain all needed blank addresses, as in that proof.

In M₀/Wallet.lean 18–31 this gives Coupon on each nonunit coordinate axis \(v\), with lead \(T.{\rm leads}(L,v)\), coefficient error budget \(L^{-2/5}\), remainder budget \(C(j)\) and Tale input budget
\[
                   2 e^{\rho_{m+1}}\operatorname{authors}_{m+1}.
\]
The Tale output budget is the remainder budget. The lead is \(T.{\rm map}\) applied to vowel, by N/Extra/SOURCE_HISTORIES/LocalDebt.lean 55–70, so has size \(\le C(j)\) by Stampede. The constant \(C(j)\) here is the Bandage price. It too is \(L^{o(1)}\), **without** assuming it was known when raising the roll floor. In fact the fits and room clauses of N/Extra/SOURCE_HISTORIES/Reserve.lean 65–72, funds of Replay.lean 47–51 and roomCost with monotonicity in N/Bid/Loan.lean 21–31 give
\[
      C(j)\le {\rm Worth}.K(j)
          \le {\rm Worth}.K(j+1)
          \le\sqrt{({\rm profile}(j)).{\rm columns}/64}.
\]
We used \(\operatorname{orbitCost}\ge1\), immediate from N/Extra/SOURCE_HISTORIES/Motion.lean 121. The scaled output has Format, a bound on its coefficient error and its remBound by Gig of M₀/Chalet.lean 30–38 and M₀/Sonata.lean 23–27. As in (67'), rescale the output and its Tale by \(L^{-4}\) to restore factor one. The scalar coordinate can be factored out after the mixed calculation.

Give a special smooth pair price equal to the size of its nonunit degree-four coordinate plus the degree-four remBound price, the scalar coordinate already removed. The regular and forced terms of the latter use (67')'s proof at \(d=4\), now **at zero**, or the regular and forced clauses of Stampede using all needed gas slots. For a rough pair use M₀/North/Morsel.lean 62 to the end at \(d=4\) as for (67'), with the additional heH bound. Add the terms by linearity and the Tale summation used after (67'). In particular the component zero of the new coefficient is bounded by its size and is a scalar. We have established the following estimates for special smooth price \(u_*\) and rough price \(v_*\):
\[
\begin{split}
 |\text{new scalar}|+\text{new smooth price}
      &\le L^{-4+o(1)}u_*+C L^{-4} b^\lambda W v_* ,\\
 \text{Tale input price}&\le L^{o(1)}u_*+C v_* ,\\
 \text{Tale output price}&\le L^{-4+o(1)}u_*+C L^{-4} b^\lambda W v_* .
\end{split}                                                       \tag{145'}
\]
Both coefficients of a complex input are allowed as before. The capacity to use these Tales together with degree-three ones comes from the fact that the mixed theorem just uses the exponential entries and gas profiles, the one common door and the bounds on the Tales. There is no requirement of a common degree in stroke, M₀/Copse.lean 51–72, or Duty.pre, M₀/Temper.lean 43–64. In particular ordinary contributions still have their three-dimensional placement and the same ordinary bound.

### Iteration of the distinguished pair

**PROVED.** There is no need for a fourth-order zero on the initial test. After (142') and the last activation use the first-step variant of (92') once at degree three. The bound at exponent \(\rho-3\) is thereby converted to prices at the full exponent. Regard the entire special output after scalar removal as a **rough** input to the next step. Its rough price is at most its previous degree-three cost, so the replacement costs at most the factor \(b^{1/2}\) in the weighted estimate. The support contains zero. The regular terms are simply used on their healthy restrictions. This costs \(n^{o(1)}\) at a spacing \(n^{o(1)}\). It also works for a test with no initial extra directions, allowing the same predetermined schedule with empty activations.

Use \(A_*=u_*+b^{1/2}v_*\) from then on. Take an upper bound \(C_L=L^{o(1)}\ge 1\) absorbing the extra Tale input and output factors in (145'). In the proof of (92') give each special copy weight \(d_{\rm step}/(20 C_L A_*)\), and give \(w\) norm radius \(A/(C_L A_*)\). The ordinary choices are unchanged. The evaluation ratios still have the common bound there, and the two inequalities on singleton prices follow from (145'), (89') and \(b^\lambda W\le b^{1/2}\). A special higher output is charged entirely as rough, always at the special base. Thus the second line in (92') becomes
\[
     A_*'\le
     \left(L^{-4+o(1)}+ C L^{-4} b^{\lambda-1/2}W+
                   C_L b^{\lambda+1/2} W^{20} A\right) A_*
                        \le L^{-4+o(1)}A_* .                     \tag{146'}
\]
The last inequality follows from \(A\le b^{-1}W_0^2\), \(W\ge W_0^{10}\), \(L^{20}\le W\) and \(b^{1/2-\lambda}\ge W^{1000}\). The derivative scalar has the same bound by the linear calculation alone. Iteration to \(r_i=n^{s+o(1)}\), \(0<s<t\), gives \(A_*\le n^{-4s+o(1)}\). The scalar can be taken bounded, since all subsequent linear costs decrease geometrically and the initial extra bound after the last activation was smaller than any fixed inverse power of \(b\) by the choice of final spacing. Alternatively at any such final level evaluate at the flat field, where the true conditional mean is bounded by one and the nonconstant entries have small absolute price.

In (101') and (104') the additional primary term is in the exponential, bounded by \(n^{o(1)}A_*\) by primary_price. It needs no new denominator. Nothing else in the surgery, the two-region comparison or the shell argument uses the degree of the special column. Applying that argument with (146') and \(s\uparrow t\) proves (143') with exponent four. Applying it twice as after (143') gives (134') with exponent four. This proves the pointwise column of (144'). Integrating (35) using the squared \(L^2\) consequence of (143') for each component and \(m=O_p(n^3)\), then using (38)'s rectangle argument, gives \(n^{3-8+o(1)}\) on the single weak strip. The corner uses the uniform estimate already proved. This proves (144').


## A part at the high end of the original powers

**PROVED below.** For this result suppose
\(M(\lfloor c_* n\rfloor)\le K\)
for some \(c_*<1/2\), \(c_*>0\). No assumption on the roll or source estimates is needed. Constants in this section may depend on \(K,c_*,u,p\). Set
\[
  d=4\cdot3 l^3=2m,\qquad
  \delta_n=2\sqrt{\lambda\log n/d},\quad 0<\lambda<1 .
\]
In (65) the following whole upper fringe tends to zero with the multiplicity included:
\[
 32\beta^2m^2\,\mathbb E\!\left[
       {\bf1}_{\{\max(a,b)\ge2\beta(1-\delta_n)\}} C_{ij}^2\right]
                \le n^{-(1-\sqrt\lambda)^2+o(1)}.                 \tag{147'}
\]
For any \(\delta_n\ge0\) with \(d\delta_n^2=o(\log n)\) the exponent can be taken to be \(-1+o(1)\). I give the proof with the exponent because discarding the fringe by its probability alone and bounding each covariance by one would lose several powers of the mesh.

The mechanism is stability of a row prediction under a change of the measurement noise. Only one face's worth of Gaussian variables per step will pay this cost. There is an additional gain from estimating the **square root** of a density, even with no lower bound on that density.

### Predicting transfer rows from imperfect measurements

**PROVED.** Apply the comparison after (13) with just the central steps. Denote their common reference law by \(\rho\) as there, in temporal gauge at the mark, with \(x_0,x_1\) the two faces. The row \(r(x)\) is a unit Gram vector for \(G(x,y)/(w(x)w(y))\). For instance in a real orthonormal spectral basis it has entries \((\lambda_i/\lambda_1)^{k/2}\phi_i(x)/w(x)\), \(k=n/2-1\). This is a gauge-invariant vector function because positive-eigenvalue eigenfunctions are invariant. The integral kernel is continuous, and the row representation also follows by factoring off one step at each end and taking the operator square root of the remaining nonnegative power. Thus with \(k\) large there is no need for parity of the half-period. From (13),
\[
 \mathbb E_\rho\|r(x_0)-r(x_1)\|^2\le C/n.                        \tag{148'}
\]
The law in these common frames has density proportional to
\[
 w(x_0)W(x_0)\,\exp(-\beta|x_0-x_1|^2/2)\,W(x_1)w(x_1)
\]
with \(W\) the half spatial weight. Indeed the projection in the integral for \(c\) can be dropped against the invariant \(w\). It is also legitimate to drop it at both marked steps for the true joint law with the other two kernels \(G\), by a change of upper frames. All measurements below are local channels of the resulting face lists, conditionally independent between the two steps.

Generate the \(d\)-dimensional variable
\[
             Z=(x_0+x_1)/2+N/(2\sqrt\beta),\quad N\sim N(0,1_d)
\]
under \(\rho\), with independent noise. The two faces given \(Z\) are independent with identical laws. This follows by completing the square as in (17). Hence the prediction \(h(Z)=\mathbb E_\rho[r(x_0)\mid Z]\), of norm at most one, has mean squared error at most \(C/n\) for **each** face. The Gaussian conditional formula gives a Borel version everywhere. This is a calculation in the reference measure, with no such conditional independence assumption under the actual two-step law.

Now use data at power \(2\beta(1-\delta)\) on each face, and average the two readings after dividing by their signal coefficient. The resulting \(Z_\delta\) has the same center and noise covariance increased by the factor \(1/(1-\delta)\). For fixed \(q>1,\ q\delta<1\), the \(q\)-th moment under the original joint law of the new-to-original density ratio for \((x_0,x_1,Z)\) is
\[
   (1-\delta)^{qd/2}(1-q\delta)^{-d/2}.
\]
This follows by integrating the exponential of \(q\delta |N|^2/2\). Use Hölder with this ratio and the old squared error bounded by four. For either end \(j=0,1\),
\[
 \mathbb E_\rho\|r(x_j)-h(Z_\delta)\|^2
  \le C_q n^{-1+1/q}
   \exp\!\left[\frac d2\left(\log(1-\delta)
                     -\frac1q\log(1-q\delta)\right)\right].       \tag{149'}
\]
The log penalty is \((q-1)d\delta^2/4+O_q(d\delta^3)\). At \(\delta=\delta_n\) use \(q=1/\sqrt\lambda\). If \(d\delta^2=o(\log n)\), take every fixed \(q\) and then let \(q\) increase. This proves the asserted powers of \(n\) for the prediction errors. More generally the exponents in (149') add over coordinates, so one can use different \(\delta\)'s on different corresponding links, with the same conclusion when the maximum tends to zero and the sum of their squares, counting the four coordinates, is at most \(4\lambda\log n\).

### The entropy estimate with no density floor

**PROVED.** Let \(P\) be the product of the two reference step laws with their respective channels included. Write \(D\) for the density of the true law with those same channels relative to \(P\). Thus \(D\) is independent of channel noise given the faces. Its value by the strip formula is
\[
 D=C_0\,\langle r(x_1),r(y_0)\rangle\langle r(y_1),r(x_0)\rangle,
 \qquad 1\le C_0=c^2/M(n)\le K^2 .
\]
The two inner products are nonnegative by the integral kernel, including after the changes of frame. If both faces at each step admit a common prediction from its own data with mean squared error at most \(e\) under the respective reference, we may project these predictions onto the unit ball. Denote them by \(h_x,h_y\), and put \({\cal Z}\) equal to the joint data. Then
\[
             \mathbb E_P{\rm Var}_P(\sqrt D\mid{\cal Z})\le C e .
                                                                    \tag{150'}
\]
Indeed predict \(\sqrt D\) by \(\sqrt{C_0}\,\max(0,\langle h_x,h_y\rangle)\). The geometric mean lies between the two nonnegative inner products. Each inner product differs from the predicted one before truncation by at most the sum of the corresponding row errors.

Here is the entropy inequality used with (150'). For any \(0\le D\le A\) of mean one let \(g=\mathbb E[D\mid{\cal Z}]\), \(v={\rm Var}(\sqrt D\mid{\cal Z})\) and \(\bar v=\mathbb E v\). Then
\[
 0\le\mathbb E[D\log D-g\log g]
   \le C\bar v(1+\log(A/\bar v)).                                \tag{151'}
\]
Zero terms use continuous values. For \(t\ge0\) one has
\(t\log t-t+1\le C(1+\log_+t)(\sqrt t-1)^2\)
by continuity of the quotient through one and its finite limit at infinity. On \(g>0\) apply this with \(t=D/g\). The conditional mean of \((\sqrt D-\sqrt g)^2\) is at most \(2v\) by expanding, and \(v\le g\). Use \(1+\log(A/v)\) in the bound and apply concavity. When \(g=0\), \(D=0\) conditionally. This proves (151').

The left side of (151') in our application is the loss in joint divergence to the reference product on observing the data. Subtract the two marginal losses, both nonnegative by conditional Jensen, to get the loss in mutual information. Thus the latter is at most (151'). Use (149') on both sides. Exact face information dominates \(B\), while information using the two degraded Gaussian lists dominates that of their averages. The difference between \(B\) and the information of those degraded lists is precisely the integral in (147') by the rectangle identity used in (38). This proves (147') and the assertion for smaller widths. In fact at the full endpoint the loss from the **exact** steps down to the two averaged readings is \(O((\log n)/n)\), directly by (148')–(151').

**ARGUED — limitation.** The Gaussian penalty here is a sum over a full face. Equation (147') treats the actual high end of the power integral but its relative width tends to zero. The construction in (127') shows why an extension to fixed relative width, if true for Wilson, needs another input.


## A dimension-free comparison in the temporal gauge

**PROVED below.** A noisy prediction of a function on one face has a small squared change when moved through a Wilson step, in terms of the prediction's **noise variance**. This controls an operator on the full face space, including functions supported on large sets. It gives a lower bound on lost information and a constraint on improving it by using a single face. The bound survives conditioning on common midpoint readings up to, but excluding, full power. It uses a creation and annihilation operator identity. All the calculations can be made with convergent power series.

**CITED — overlap with D.** The first estimate in (152') below at \(s=b=\beta\) is already D 19508–19532 (Theorem 579). Its proof also discusses the common frame. I include a derivation here with the exact square remainder and the operator version to cover the additional conditioning and variable powers.

Write \(x,y\) for the two spatial faces of one of the marked steps, in its common frames. First use the original Wilson law without any readings. Let \(Q f(x)=\mathbb E[f(y)\mid x]\), \(\pi\) the marginal of \(x\). A second option is to condition also on the observation
\[
           z=\sqrt{\theta\beta}\,(x+y)+G,\qquad 0\le\theta<1
\]
with standard Gaussian \(G\), and use the pair law conditional on any such \(z\) in all definitions and expectations below. This observation is obtained by averaging the two separate observations at power \(2\theta\beta\) as above. Put \(b=(1-\theta)\beta\) taking \(\theta=0\) in the first option. The reference \(\rho\) of (148') may also replace the Wilson pair. For \(0<s\le b\), let \(Z_x=\sqrt s\,x+N\) use fresh standard Gaussian noise. Put
\[
 Rg(x)=\mathbb E[g(Z_x)\mid x],\qquad S_s=RR^*
\]
using the two probability spaces, so \(R^*f\) is the posterior mean given \(Z_x\). For any square-integrable real \(g\),
\[
 \boxed{
  \mathbb E|Rg(x)-Rg(y)|^2
     \le \frac{s}{b}\,\mathbb E\,{\rm Var}(g(Z_x)\mid x),
   \qquad
   S_s \ \le\ \big(1+(2b/s)(1-Q)\big)^{-1}.}                    \tag{152'}
\]
In particular the squared change with **independent fresh noises** on the two faces is at most \(2+s/b\) times that same noise variance. No factor of \(m\) enters. There is an anisotropic version replacing \(\theta\) and \(s\) by coordinatewise strengths and \(s/b\) by the largest such ratio in the first inequality. The choice of strengths is fixed in the conditional calculation.

### The commutator estimate

**PROVED.** Before conditioning on \(z\), the common-frame pair density is the product of \(\exp(\beta x\cdot y)\) with a nonnegative Gram kernel in \(x,y\). For the ordinary action the latter is proportional to \(W(x)G_1(x,y)W(y)\) with \(G_1=T^{n-1}\), by the other arc of the torus. For \(\rho\) it is a product of equal factors. Projection is used on the other arc, and the marked step has the common frames as in (148'). For fixed \(z\) the density acquires two identical one-face factors and the cross term \(\exp(-\theta\beta x\cdot y)\). Thus in all cases the normalized pair probability has the form
\[
      e^{b x\cdot y}\,\langle H(x),H(y)\rangle\,dx\,dy ,           \tag{153'}
\]
where \(dx,dy\) are products of probability Haar and \(H\) is a bounded function into a real Hilbert space. The boundedness here is only at the given finite system and observation. For a coordinatewise split use \(e^{\sum b_i x_i y_i}\) and absorb the additional one-face squares into \(H\) as well. These representations follow by the kernel factorization in (148'). In particular \(Q\) is positive semidefinite by expanding the exponential and is a self-adjoint contraction by symmetry and conditional expectation.

Here are details for a common \(b\). Use orthonormal scalar symbols \(e_\nu\) indexed by multiindices of nonnegative integers of length \(d\). With \({\bf i}\) the multiindex having a one at position \(i\) only, set
\[
   a_i e_\nu=\sqrt{\nu_i}\,e_{\nu-{\bf i}},\qquad
   a_i^\dagger e_\nu=\sqrt{\nu_i+1}\,e_{\nu+{\bf i}},
\]
with zero for the first formula at \(\nu_i=0\). They are transposes, satisfy \([a_i,a_j^\dagger]=\delta_{ij}\), and commute among the lowering or the raising operators respectively. Use the vector
\[
 v(x)=\sum_\nu\frac{(\sqrt b\,x)^\nu}{\sqrt{\nu!}}e_\nu,\qquad
 \Psi=\int v(x)\otimes H(x)\,dx .
\]
The scalar product of \(v(x)\) with \(v(y)\) is \(e^{b x\cdot y}\), and \(a_i v(x)=\sqrt b\,x_i v(x)\). Thus \(\|\Psi\|=1\). All fixed polynomial words in these operators act on \(\Psi\) by absolutely convergent expansions in Hilbert norm, since \(x\) ranges over a compact set, \(H\) is bounded and the factorials dominate the additional powers of total degree. This justifies transposing and commuting the operators here.

For a real polynomial \(U\) put \(A=U(a/\sqrt b)\). Commuting each lowering operator past each raising polynomial gives
\[
 AA^\dagger-A^\dagger A
   =\sum_{|\nu|\ge1}\frac{b^{-|\nu|}}{\nu!}
         \big((\partial^\nu U)(a/\sqrt b)\big)^\dagger
                          (\partial^\nu U)(a/\sqrt b).
\]
Indeed for powers in one coordinate, commuting the \(k\)-th power past the \(l\)-th raised power has coefficient \({k\choose j}l(l-1)\cdots(l-j+1)\) for \(j\) commutations giving a scalar, by induction on \(k\). Multiply the identities over coordinates. Now
\[
 \begin{split}
 \mathbb E|U(x)-U(y)|^2
 &=2\langle A^\dagger\Psi,A\Psi\rangle-2\|A\Psi\|^2\\
 &=\sum_{|\nu|\ge1}\frac{b^{-|\nu|}}{\nu!}
       \mathbb E[(\partial^\nu U)(x)(\partial^\nu U)(y)]
                    -\|(A^\dagger-A)\Psi\|^2.                     \tag{154'}
 \end{split}
\]
The first term in the first line uses \(\langle\Psi,A^2\Psi\rangle\), which is the one-face second moment, by (153'). In particular (154') is an equality before dropping a square.

For polynomial \(g\) use \(U=Rg\). Expansion of \(g(\sqrt s\,x+N)\) in the Gaussian orthogonal polynomials generated by \(\exp(t\cdot N-|t|^2/2)\) gives
\[
        {\rm Var}(g(Z_x)\mid x)
           =\sum_{|\nu|\ge1}\frac{s^{-|\nu|}}{\nu!}
                            |(\partial^\nu U)(x)|^2.
\]
In detail the coefficient against the polynomial of index \(\nu\) is \(s^{-|\nu|/2}\partial^\nu U\) by shifting \(N\) by \(t\), and the squared norm is \(\nu!\) by multiplying two generating functions and integrating. The polynomials span by their leading monomials. Apply Cauchy–Schwarz to each pair in (154') and \(s/b\le1\) to get (152')'s first bound. The coordinatewise case uses products of the respective powers, ignoring unobserved components, in which \(U\) is constant. Polynomials are dense in the required \(L^2\) of \(Z_x\). An orthogonal function times that probability has finite absolute exponential moments by Cauchy–Schwarz and compactness of \(x\), so its Fourier transform vanishes by power series, implying it vanishes (convolve with a Gaussian, then use approximate identities). Conditional expectation is contractive. This proves the assertion for general \(g\).

The first inequality states \(R^*(1+(2b/s)(1-Q))R\le1\). Equivalently the positive square root of the middle operator followed on its right by \(R\) has norm \(\le1\). Multiply by its adjoint in reverse order and conjugate by the inverse square root to get the second inequality. The independent-noise statement follows by conditioning on both faces and adding the two conditional variances.

**PROVED — a loss in a one-face experiment.** Let \(D_0\) be any other data generated jointly with the pair, using no fresh \(Z_x\) noise. For a real \(h(D_0)\) of modulus at most one put \(f(x)=\mathbb E[h(D_0)\mid x]\). Then
\[
 I(x;D_0)-I(Z_x;D_0)\ \ge\
 \frac12\left\langle f,\frac{(2b/s)(1-Q)}
                             {1+(2b/s)(1-Q)} f\right\rangle_\pi . \tag{155'}
\]
When using the common reading, all quantities are conditional on its given value. Use the information chain rule and test the divergence of the two conditional laws of \(D_0\) given \(x\) and given \(Z_x\) by the squared difference of their \(h\)-means divided by two. This latter bound follows from the entropy variational inequality with a multiple of \(h\), since the log moment generating function centered at its mean has second derivative at most one, a variance of a variable in \([-1,1]\). The averaged squared difference is \(\langle f,(1-S_s) f\rangle\). This proves (155').

**ARGUED — direction.** The estimate gives an upper bound on the time change of a **smoothed** function in terms of the smoothing variance. It would be incorrect to infer a small smoothing variance from a small time change. Also \(Z_x\) here reads one face given the common observation. The second independent linear combination in (65) after averaging reads a **difference** of the two faces. In particular (155') alone gives no lower bound on the loss from the full pair experiment at a given reduced power.


## Removing the center, up to a bounded information cost

**PROVED below, for the ordinary fundamental Wilson action.** Write \(\mathcal A(x)={\rm Ad}(x)\), a three by three real rotation in the imaginary quaternion basis. The following upper bounds do not use an earlier heat count. Neither changes the law to an adjoint plaquette action.

* Use the two strips of slices \([-h,1+h]\) about the respective marks. Let \(D_X,D_Y\) be the lists of \(\mathcal A(U_e)\) on **all** links in these strips, in the original frames. Some sufficiently large **fixed integer** \(h\) suffices for
\[
                B\le I(D_X;D_Y)+3\log 2+o(1).                    \tag{156'}
\]
* Alternatively use the two collars, the common temporal frames, and the powers in (14)–(15). Use only the spatial links, recording
\[
               Z_{e,t}=\sqrt{s_{e,t}}\,\mathcal A(U_e(t))+G_{e,t} \tag{157'}
\]
for the positive powers, with all entries of all \(G_{e,t}\) independent standard real Gaussians. Then (156') holds for these two lists too. In particular one may measure just **one slice per interval** at sublinear power \(sL=o(\beta)\), with no fundamental-representation data.

In either case
\[
        I(D_X;D_Y)\le 2\log M(n/2-d_*)-\log M(n),
\]
where \(d_*\) is the number of joins per strip or collar, by restriction as in (13). Under the earlier count in (147') one has the sharper \(I(D_X;D_Y)\le B+o(1)\). Indeed the information of the exact strips differs by \(o(1)\) from that of the exact central steps by the argument after (13), and the latter differs from \(B\) by \(o(1)\) by (148')–(151').

The center cost here comes from at most **three bits in total**, independent of the aspect and the mesh. At the level of curvature signs there are extensively many potential ambiguities. A discrete interchange on closed sets of plaquettes will remove their influence through the strip. In (157') this is combined with the continuous comparison (22)–(26).

### The sign quotient of a step

**PROVED.** A step here includes its temporal links. Use either the original variables or a choice of frames described below in which temporal links in a collar are signs. In both cases call a sign cochain an assignment in \(\{1,-1\}\) to each edge, using the same sign on reversal. Write \((\partial s)_f\) for the product of signs on the boundary of a plaquette \(f\). Say a sign field on the step is flat if all these products are one, including for the spatial plaquettes on the two ends. Let \(\overline A\) be the step modulo multiplication by any flat sign field. For example one can keep the projective links and the sign products on all plaquettes relative to any measurable choice of lifts of those links. Two fields with the same data then differ by exactly such a flat multiplication. The adjoint matrix determines the projective link since a unit quaternion commuting with every imaginary quaternion is central, and the two choices of lifts can be ordered by the first nonzero coordinate. All finite sign quotients can use Borel representatives by an ordering of the arrays.

The group of flat assignments modulo sign changes at sites has order eight. Indeed plaquette relations permit commuting path steps, after lifting to the rectangular cover, and canceling retraced edges. A flat field with trivial products around the three spatial periods therefore gives the path products of a site function, i.e. is a site sign change. The products around periods are independent of base by flatness. Each of the eight choices is realized by assigning a minus sign on links crossing one designated seam in each indicated spatial direction, on both slices. The same proof works on a thicker cylinder with no wrap in time.

For the two exact marked steps \(A_X,A_Y\),
\[
             I(A_X;A_Y)
              \le I(\overline A_X;\overline A_Y)+3\log 2.         \tag{158'}
\]
Here are the invariances needed. Site sign changes act independently at the vertices of the two steps by gauge invariance. Quotienting these changes costs zero information, since the conditional orientations in the finite orbits are independent uniform even given the two quotients. On the remaining pair of quotients simultaneous spatial seam changes preserve the joint law, by multiplying the corresponding links throughout time. Every plaquette is unchanged and the Haar measure is preserved. The residual three-bit action on either step is free by the period-products description. Conditional on the two flat quotients each step's residual orientation is uniform, by simultaneous invariance, so it contains no information about the other flat quotient given its own. The remaining conditional mutual information between the orientations is at most \(\log 8\). This proves (158'). The given observations of (65) can always be generated from these exact steps independently on the two sides, so \(B\le I(A_X;A_Y)\).

### Toggling an interior component

**PROVED.** Work on a strip with first and last spatial slices fixed, containing all its temporal joins. Suppose two link configurations have signs \(\sigma^+,\sigma^-\) in some choices of lifts. Put \(d=\sigma^+\sigma^-\) and
\[
                     {\cal D}=\{f:(\partial d)_f=-1\}.
\]
Connect two members when they belong to one elementary three-cube. Every cube sees an even number of members since every edge in its boundary occurs twice. Consequently this property holds for each connected component separately.

For a component \(C\) away from the two ends and with spatial diameter less than \(l/8\), there is a sign cochain \(\kappa_C\) equal to one on the two fixed slices with
\[
                 (\partial\kappa_C)_f=(-1)^{{\bf1}_{f\in C}} .
                                                                    \tag{159'}
\]
It extends by one outside the strip. Here diameter can use the maximum torus distance of plaquette bases. To prove this start with all temporal signs one and all first-slice signs one. Propagate each spatial sign to the next slice by the prescribed product on its intervening temporal plaquette. The spatial products then agree at every time by the even-cube relation inductively. The last spatial slice is flat. For each period choose a straight spatial cycle whose whole time cylinder avoids \(C\), possible by the diameter bound using a transverse spatial coordinate. Its last product is one. Thus this last assignment is a site sign change. Apply its inverse just at vertices of the last slice, including the induced changes on the incoming temporal links. The required two boundary assignments and all products now hold. In particular the support of a primitive need not be used as the support of an interaction.

Call the components just treated interior and fix a choice of \(\kappa_C\) for each. Multiply **both** sign configurations by any of these same \(\kappa_C\)'s. This preserves \(d\) and the entire component list. The operations commute and give independent binary choices on their orbits, since their plaquette products have disjoint nonempty negative sets. Each toggles the two plaquette signs precisely on its own component, where those signs are opposite.

### Proof with exact projective links

**PROVED.** In one strip, conditional on its projective data, sample two independent copies of the full field. Take the same specified lifts on the strip in both copies. Thus for \(f\in{\cal D}\) the two actual deficits sum to two. For any list of \(k\) distinct plaquettes, the probability they all belong to \({\cal D}\), averaged over the data, is at most
\[
                          C^k e^{-c\beta k}.                     \tag{160'}
\]
For each select a copy with deficit at least one, and use the more frequent copy on at least half the list. Sum over choices and apply (5) in that single marginal. This argument uses neither a ferromagnetic inequality on signs nor a lower bound on the absolute trace of every plaquette.

For all components meeting the center step to be interior it suffices that no connected set in \({\cal D}\) starting at the step have \(c_0 h\) or more plaquettes, for an absolute \(c_0>0\) and on the large meshes. A noninterior component meeting the step has to reach an end or cover large spatial diameter. The adjacency has bounded degree, and the number of connected sets of size \(k\) at one root is at most \(C^k\) by walking the edges of a spanning tree twice. The exception is thus of probability at most \(C l^3 e^{-c'\beta h}\) by (160'), adjusting for integer parts for large \(h\).

On the good event multiply both copies' signs by the product of the \(\kappa_C\)'s for the components meeting the step. The two exteriors, including their first and last slices, are unchanged. On each toggled plaquette the two Wilson weights are exchanged since the underlying lifts are common. The conditional reference signs have counting measure and the product of observation likelihoods is unchanged. Hence this involution preserves the pair law. On the central step the new first copy differs from the old second one by a flat assignment since all disagreeing plaquettes there have been toggled. Apply the identity instead on the exception. Pairing the central flat quotient of the first copy with its own exterior and comparing with the second central quotient paired with that same first exterior gives
\[
  \mathbb E\,d_{\rm TV}\big(\mathcal L(\overline A,E\mid D),
              \mathcal L(\overline A\mid D)\otimes
                             \mathcal L(E\mid D)\big)
                              \le C l^3 e^{-c'\beta h}            \tag{161'}
\]
for the exterior \(E\) of the strip and its own observation \(D\). Conditional on the projected data, the remaining signs have the uniform finite base and the outside links the original Haar base, with total log weight oscillation \(\le C\beta V\). In particular the log ratio of joint to product in (161') is bounded by \(C'\beta V\) in absolute value, first before taking the quotient, then by projection. For this bound no common continuous coordinate has to be put twice into the product, since we condition on the projective strip and use disjoint central and exterior variables. As for (4), multiply by this bound to control conditional mutual information. With \(\beta\ge c_1\log n\), choose \(h\) fixed sufficiently large to make this \(o(1)\). Any desired fixed inverse power can be obtained by increasing \(h\). Apply (161') on both sides, using the chain rule as for (4), to get \(I(\overline A_X;\overline A_Y)\le I(D_X;D_Y)+o(1)\). This and (158') prove (156') in the first case.


### Projective observations at sublinear power

**PROVED.** First change variables in each collar. Fix temporal gauge with the lower face of the mark as the reference, and then apply independent site signs at all the other times in the collar. Equivalently, take each temporal link in the collar independently uniform on the center as a reference variable in the density, with product Haar on the remaining links and the Wilson weight on the resulting field. To verify this equivalence, gauge those temporal signs back to one starting from the reference slice. This uses only translations in the other coordinates and the sign variables disappear from the weight. In the other direction this gives independent signs because the site-to-edge map is a bijection on each rooted temporal tree. Thus (158') applies, including the site-sign invariance, also with this choice of \(A_X,A_Y\). The projected readings are unchanged by the extra signs and the two exact fundamental marked-step lists are obtained by transporting across the respective temporal signs. Marginal estimates such as (19) may be used after undoing the extra signs.

Fix one collar and sample a pair conditional on its observations (157'), with the other readings omitted. In each spatial link use coordinates
\[
     U^\pm=\sigma^\pm\exp(\pm v)w,\qquad
            \sigma^\pm\in\{1,-1\},\qquad |v|<\pi/4.               \tag{162'}
\]
To define them, change one sign if needed to make the two links have positive inner product, take their midpoint as in (20), and choose the common sign by a fixed Borel section for the midpoint modulo center. Then \(v\) and the two signs are determined. Ties have probability zero. The base on each such pair is counting measure on the signs, the projected Haar measure in the midpoint section, and the \(v\) Jacobian from (20), up to a constant. Indeed one folds by the sign changes preserving Haar and uses (20) on the acute pairs. For temporal links use just the signs and no \(v\)'s. Thus the cochain and component construction works without a constraint that temporal signs be fixed to one.

For a spatial plaquette or a temporal plaquette within the collar, write \(S_f(v)\) for the half trace of the product using the unsigned links \(\exp(v)w\) and identity temporal links, with inverses as appropriate. Up to a constant the pair interaction in the log density is
\[
    \beta\big[(\partial\sigma^+)_f S_f(v)
                         +(\partial\sigma^-)_f S_f(-v)\big].       \tag{163'}
\]
On \(f\notin{\cal D}\) it is even in the involved \(v\)'s jointly. On \({\cal D}\) it changes sign under \(v\mapsto-v\). A simultaneous cochain toggle on a component changes exactly the sign of (163') there. The Gaussian observations, by projection to rotations, give an even field independent of the signs.

In addition to the data, retain all midpoints, the cube restriction bits of (20) with \(C_0R\) as there, and the **orbit of the ordered signs** under the toggles on interior components. We include the ordered exteriors and leave only the intervening variables free. One can again include the two end intervals in the exterior, applying (159') on the remaining cylinder with the end slices fixed. The set \({\cal D}\), its classification and the common signs of plaquettes off it are determined by these marks. The marks include the restriction bits, not the continuous values of the restricted variables. In this conditional law each interior component has one free binary coordinate on its sign orbit. It interacts only with the \(v\)'s on the plaquettes of its component, by (163'), even if the cochain representative extends far beyond it. In particular summing that bit replaces the component factor by
\[
              2\cosh\left(\sum_{f\in C}
                 \beta(\partial\sigma^+)_f[S_f(v)-S_f(-v)]\right)
\]
for any orbit representative. This is even. We may equivalently keep the bit and use its actual conditional distribution at the end. No cosh factor is used on the noninterior components.

We compare the two conditional laws belonging to the ordered marks and their exchanged marks, including the exchange of exteriors. Exchange sends \(v\) to \(-v\) and swaps the signs. This is exactly the pushforward of one conditional law to the other for almost every set of marks, by exchangeability. In choosing the representative for the second orbit, after exchange also toggle every interior component once. Thus in the two calculations the plaquette signs of the representatives agree on every interior component and off \({\cal D}\). They can differ only on noninterior components. This comparison does not presume equal partition functions after a partial toggle with \(v\) held fixed.

### Good regions and defects for the continuous comparison

**PROVED.** Here are the local tests in this calculation. Use the same time intervals and cell sizes as in (14)–(26).

1. Mark every plaquette of \({\cal D}\) and every unrestricted spatial link as a defect.
2. Off those defects check (19) on lifted midpoints, with a fixed enlargement of the constants, including the neighboring-interval drift test. To make the lift in an interval multiply \(w\) by the first sign \(\sigma^+\) and transport with the first temporal signs to put them to one, starting at the beginning of the test interval. Use this on the whole support of a test and its intervening temporal plaquettes. If they are not off the defects, include the affected locations among the defects. The tests are well defined on the retained marks and unchanged by exchange. Indeed changing by a sign field with trivial products on those plaquettes amounts on each transported column to a fixed sign over the test, with plaquette product one on tested spatial faces. Thus \(D_f\) in (18) changes only by a fixed sign on the time interval.
3. At a reading of power \(s_{e,t}\) require
\[
             \|Z_{e,t}/\sqrt{s_{e,t}}-\mathcal A(w_e(t))\|_{\rm HS}
                                   \le c_2
\]
for a sufficiently small fixed \(c_2>0\).

The simultaneous defect cost is as in (26): \(k\) specified separated cell neighborhoods have probability \(\le C e^{-c k\eta^2}\) to each contain a failure. We verify it without independence between the two copies. In either marginal first undo the temporal signs. Use (19) on both and for each column compare the average
\[
             (sL)^{-1}\sum_{t\in I}\sqrt{s_{e,t}}\, Z_{e,t}
\]
to the true rotation at each time of the interval. It differs by \(O(R)\) by (19), smoothness, and the Gaussian noise variance \(1/(sL)\) per entry. The projective distance between the two true links is consequently \(O(R)\), since for unit quaternions
\[
       \|\mathcal A(x)-\mathcal A(y)\|_{\rm HS}^2
                                    =8(1-(x\cdot y)^2).
\]
Indeed \(xy^{-1}\) has real part \(x\cdot y\) and acts by rotation through twice its class angle, giving the trace formula. This proves the cube restriction with large \(C_0\). The third test follows from individual noise tails since \(s\gg\eta^2\). On any plaquette with small chords in both copies and small \(v\)'s, \(S_f(v),S_f(-v)\) differ by \(O(R)\). Both signed half traces are close to one, so there can be no disagreement of their signs. For small chords use (5) at threshold \(C\eta/\sqrt\beta\). This establishes the first test.

On a good local list, after transporting each true sample to temporal gauge and aligning the second copy's constant column signs to the first, the lifted midpoint is exactly the midpoint of (20) for these aligned samples. The alignment is available across the whole list because the relative temporal plaquette products are one. The aligning signs have product one on the tested spatial plaquettes for the same reason there. Thus the true tests (19) still apply after alignment, and the midpoint bounds follow from the Taylor estimate after (21), with the same \(R^2\) and \(L R^2\) errors. This proves the second test. All these arguments can be used for simultaneous failures by choosing a witness at each cell neighborhood. At least a fixed fraction use the same marginal and type of estimate. The polynomial in \(\beta\) number of local choices is absorbed in the exponent as in (19) and (26). This gives the stated joint bound.

In a nondefective comparison region the \(v\)-law has the bounds (22) with the same orders of \(s,\beta\). In fact in a temporal interval the common plaquette signs in (163') are incorporated in the lifted midpoints of the second test. The pair plaquette costs there are exactly those used for (23)–(24). This assertion only needs lifts for a single column for a temporal join and a single plaquette column for the spatial sums. Central signs commute with the link exponentials, so the variation coordinates \(\xi\) are unchanged. The observation cost is now
\[
  -\sqrt{s_{e,t}}\,
    \langle Z_{e,t},\mathcal A(\exp(v)w)+
                                  \mathcal A(\exp(-v)w)\rangle_{\rm HS}.
\]
At \(Z_{e,t}=\sqrt{s_{e,t}}\,\mathcal A(w)\) it is
\(-2s_{e,t}(1+2\cos(2|v|))\). Its Hessian on the small cubes is \(\ge c s_{e,t}\), also under the third test by uniform smoothness and small \(c_2\). Its absolute Hessian and first derivatives there are \(O(s_{e,t})\). Thus the proof of (22) applies including the column estimate for (15), with the unchanged Jacobian near zero. This verifies the comparison for **all** common pins on a nondefective region.

### Separating the two ends after the toggles

**PROVED.** Enlarge defects by four cell layers, as in (26). Ignore the event of any component of spatial diameter at least \(l/8\), whose probability is smaller than every inverse power by the connected path bound in (26): such a component gives connected defective cells spanning at least \(c l/(L\lceil\eta^2\rceil)\) cells in one direction. A noninterior component now meets the end layers. Put all cells incident to these components among the possible-disagreement seeds, in addition to the end layers. Every added seed is linked to an end by defective cells at bounded index steps.

Sum the interior bits for the continuous comparison. The only interactions besides the bounded-range terms are supported on connected clusters of defective cells, from the displayed cosh factors. Run the exploration in (26). For clarity, if a cell on the exploration front is defective one may simply mark it as possible disagreement and couple arbitrarily. For a nondefective cell at distance two from the possible-disagreement set the free cell and its one-cell comparison layer involve no plaquette of \({\cal D}\). Thus none of the summed factors involves those free variables. The retained signs in (163') agree there, and the conditional comparison with arbitrary pins and the permission probability of (26) apply verbatim. At termination cells at distance two have been assigned and matched, and none of them is defective. No summed factor connects the unassigned far region to the near region: it would require a connected path of incident defective cells across the matched layer. Here cell adjacency is maximum index distance one, and incident cells of the linked plaquettes of a component form a connected set for that adjacency. The remaining far variables can therefore be coupled identically. Bits whose component variables are all in this common region can also be coupled identically, with the representatives chosen as above.

If the central step and any incident disagreement component are not safely in the common region, there is a path from near an end to near the center using defective or permission cells with bounded steps, up to a fixed number of initial and final layers. Indeed possible disagreements are linked back to seeds by such cells, the enlarged seed paths have the same property, and an incident component can be followed through defective cells. Removing loops gives the same path cost as after (26), since the required index distance is of order \(J/\lceil\eta^2\rceil\). The permission coins are independent of the retained marks. Thus the exception is smaller than every fixed inverse power of \(n\). On success the first central step in the two conditional laws agrees modulo a flat field. Its continuous representatives agree, and all its plaquette sign products agree either by the matched representatives off \({\cal D}\) or by the common interior bits. This proves (161') with an error smaller than every inverse power in place of its right member, for the data (157'). As before, the comparison is integrated over the actual marks, pairing both central outputs with the original first exterior. The exchanged conditional law supplies the distribution of the second output against that first exterior.

For the conditional entropy comparison the log oscillation is at most \(C\beta V+C\sum\sqrt{s_{e,t}}\,\|Z_{e,t}\|_{\rm HS}\) with polynomial second moment, using the product base including the temporal signs. The argument from (26), applied after the flat quotients with (158'), proves (156') for (157').

**PROVED — a scalar version.** In the equal-power case of (157') put \(m_c=3l^3 JL\) as in (27) and randomize the two powers uniformly on \([0,s]\). Use uniformly chosen locations and let \(C^{\rm ad}_{ij}\) be the conditional covariance of the two normalized adjoint traces \({\rm tr}(\mathcal A(U))/3\) under these observations. Then
\[
                 B\le \frac{27^2}{2}\,s^2 m_c^2
                       \mathbb E(C^{\rm ad}_{ij})^2
                              +3\log 2+o(1).                     \tag{164'}
\]
For one measured slice per interval use \(m_c=3l^3J\) and \(sL\) as the power endpoint. To check the factor, use the Gaussian identity cited for (27). A site rotation at each end of one chosen link is available acting in the entire temporal frame. It induces arbitrary left and right rotations on its adjoint matrix, with independent changes at the other collar. Therefore the \(9\)-by-\(9\) cross-covariance matrix of entries for the chosen pair has a law invariant by these two pairs of changes. Contraction with \({\rm tr}/3\) on one side is contraction with a vector \(I_3/3\) in the nine real coordinates, whose mean rotated outer product is \(1_9/27\). Indeed independent signed row and column rotations give zero off the diagonal and equal diagonal entries, with total trace \(1/3\). The paired contraction thus has expected square \(1/27^2\) times the expected squared matrix norm. This gives (164').

**ARGUED — scope.** Even an arbitrary number of microscopic curvature-sign errors has been allowed here. What remains in (156') is a joint information of projected fields under the original law. A limit on the number of global signs is not a bound on that information. Spatial gauge-invariant variations of the adjoint field are still present.


## Just the two marked faces, without any fundamental signs

**PROVED below, subject to the cited geometric theorem and a bounded earlier count.** The extra strip in the exact version of (156') can be eliminated. Here the numerical coefficient of the logarithmic running for fundamental \(SU(2)\) matters. Take \(P_X,P_Y\) to be just the two lists of \(m\) rotations
\[
       P_X=(\mathcal A(X_i))_i,\qquad P_Y=(\mathcal A(Y_j))_j
\]
in the very same two temporal gauges as (65). Then
\[
      -O((\log n)/n)\ \le\ B-I(P_X;P_Y)\
           \le\ 3\log 2+O(n^{-1/16}\log n).                      \tag{165'}
\]
The earlier bound here is as in (147'). The left side follows already by (148')–(151'). On the right, a center discrepancy that can transmit information **within one step** must hit spatial curvature on both ends of that step. There is a small but strict margin in ruling this out at all positions. I first prove the local probability estimate needed to see this margin.

### Large deviations in a fixed microscopic patch

**PROVED using one cited geometric input.** Take any ordinary even rectangle of the sizes in the question, allowing also an even time length comparable to \(n\) and keeping exactly the same \(\beta\). For a fixed finite list \(J\) of distinct plaquettes in a box of fixed lattice radius and \(a>0\),
\[
       \limsup\ \beta^{-1}\log
                \mathbb P\Big\{\sum_{f\in J}q_f\ge a\Big\}
                                      \le -a .                    \tag{166'}
\]
This is uniform in the location and the lists at a fixed radius. A zero probability has log \(-\infty\). The claim concerns the leading constant in the upper bound. It is stronger here than using (5) on that list.

**CITED.** Use the geometric truncation theorem D 12318–12334, proof through 12404 (Theorem 325, unrefereed). In the notation there, at sufficiently small \(\lambda>0\) use the local maximal test (753) for the face chords \(a_f=|1-U_f|\), out to \(L_\lambda=\lceil10^4\lambda^{-1/2}\rceil\), rescaling constants if the matrix norm is used. It gives a set \(W_\lambda\) of bad vertices. For \(W_0\subset W_\lambda\),
\[
       |W_0|\le C\lambda^{-1}
              \sum_{f:\ {\rm dist}(f,W_0)\le L_\lambda,\ a_f>c\lambda} a_f .
\]
There is a Borel change of links incident to \(W_\lambda\) leaving all other links fixed and making each chord \(\le C\lambda\). It may be made just on components joined by common plaquettes, with the chord conclusion then applied on the touched faces. The group is simply connected. Only finitely many **fixed** \(\lambda\)'s are needed. There are no blocking, selection or higher-level density inputs to this application.

**PROVED.** Fix a tolerance \(\epsilon>0\), and \(K_0>8(a+1)\). Use a finite list \(\lambda_i=2^{-i}\lambda_0,\ 1\le i\le J_0\), with \(\lambda_0\) fixed sufficiently small and \(J_0\) to be chosen. Work first when the sum of \(q_f\) in a sufficiently large fixed surrounding box is at most \(K_0\). On that event all the components of \(W_{\lambda_i}\) meeting vertices of the test list are confined well inside the box. Indeed for bad vertices in its middle half the displayed count gives \(\le C K_0/\lambda_i^2\) vertices using \(a_f^2=2q_f\). Choose the radius so large that the test and the \(L_{\lambda_i}\) neighborhoods fit there with margins exceeding this count times the adjacency range, simultaneously for the finite list. Any path of bad vertices from the test to outside the middle half would contradict that count.

At each threshold perform just the changes on the indicated components, and let \(S_i\) be the links incident to them. Their number obeys the local count times a fixed degree. The total **new** deficit on all faces hit by \(S_i\) is at most
\[
              C\lambda_i^2 |S_i|\le
                     C'\lambda_i\sum_{f:a_f>c\lambda_i}a_f
\]
with the sum now inside the fixed box. A test face not hit has old chord \(O(\lambda_i)\), either by the maximal test at its good vertices or by using the full truncation, which leaves it unchanged. Thus the energy saved in units of the unscaled sum of deficits is at least
\[
        a-C''\left(|J|\lambda_i^2+
                       \lambda_i\sum_{f:a_f>c\lambda_i}a_f\right).
\]
The sum of the errors over \(i\) is bounded by \(C(|J|+K_0)\) independently of \(J_0\) by summing a geometric series for each face. Choose \(J_0\) large enough, and then the box as specified above. For at least one index the saving is \(\ge a-\epsilon\).

This energy comparison gives a probability bound without a Jacobian for the surgery. Split by the finitely many possible indices and sets \(S_i\). For fixed unchanged variables, if the event in this part of the split is nonempty, the minimum of the affected energy on this fiber is at least \(a-\epsilon\) **below** the energy of each such input. A product of sufficiently small fixed Haar balls about a minimizer has energy within \(\epsilon\) of the minimum. Their volume is bounded below independently of \(n\) since the patch is fixed and all plaquette costs have uniformly bounded first derivatives. The conditional probability of the event is consequently at most \(C_\epsilon e^{-(a-2\epsilon)\beta}\). Sum over the finite possibilities. The exception that the large fixed box has total deficit \(>K_0\) has probability \(\le C_{\rm box} e^{-K_0\beta/8}\) by (5). The volume-dependent constants here are for fixed patches before refinement. Let \(\epsilon\downarrow0\). This proves (166').

### The action price of a crossing within one step

**CITED and PROVED.** Write \(g_*=\lim\beta/\log n\). With the normalization in this problem,
\[
                          g_*=\frac{11}{3\pi^2}.                 \tag{167'}
\]
Use N's sibling files in the November source, `lean/YangMills/LatticeFields.lean` 11–18, 49–54 and `lean/YangMills/FreeFields.lean` 29–35, 99, under M (R 59). The normalized trace makes the imaginary quaternion units orthonormal, and the bracket of imaginary quaternions is twice the vector product. Thus at each orthonormal basis vector the sum of the squared norms of its brackets with the basis is eight, by the squared length of the projection to its orthogonal plane times four. The Casimir in that formula is eight. Use twice the given one-loop coefficient and \(\log(1/\text{mesh})=\log n+O_u(1)\). This proves (167') as a consequence of the specified normalization.

Take any **four distinct spatial plaquettes on each face** of a step in a fixed microscopic patch. Let \(S\) be the sum of the eight deficits in a single configuration. Each of them bounds a three-cube going **outward in time**, using the time layer before the step for the first four and after it for the last four. For each such cube the chord of the marked face is at most the sum of the chords of the five others. Indeed the boundary loop contracts through those five faces, giving a product of conjugates of their holonomies or inverses. One may move the four edges across time using the four lateral faces and then contract the translated loop. Chord distance is bi-invariant. Squaring gives \(q_f\le5\sum_{\rm other}q_{f'}\). No outward face is among the eight and each is used at most four times: a translated spatial face is used just once, and a temporal one is indexed by a spatial edge, contained in at most four spatial plaquettes. The two outward layers are disjoint. Thus in the patch enlarged by these cubes the total deficit is at least
\[
                 (1+1/(5\cdot4))S .                             \tag{168'}
\]
At \(S\ge8\) this exceeds \(25/3\). Also \((25/3)g_*>3+1/16\), using \(\pi<22/7\). For the latter elementary bound integrate the strictly positive \(x^4(1-x)^4/(1+x^2)\) over \((0,1)\). Division gives \(x^6-4x^5+5x^4-4x^2+4-4/(1+x^2)\), whose integral is \(22/7-\pi\). By (166') and (167') the probability that **any** fixed-radius patch of a specified step has such an \(S\ge8\) is \(O(n^{-1/16})\), by summing over \(O_p(n^3)\) positions and the bounded number of lists there. The strict inequality leaves room for the \(o(1)\) in the logarithmic estimates. The extra outward cost in (168') is important. Just paying for eight units of deficit does not yield this exponent.

**CHECKED by this run, exact arithmetic.** The natural-number comparisons and factors just used are in `_out/scratch/Margins.lean`, plain `decide`. The assigned Lean directory was read-only in this session. I used it as the working directory and passed the source as the file `/dev/stdin` by input redirection, running `~/.elan/bin/lean -j1 -M 4000 /dev/stdin`. Immediately beforehand the free percentage from `memory_pressure` was 69 and the load averages were 2.26, 2.29, 2.38. Exit status zero. The complete `#print axioms` output after the respective theorems, in `_out/scratch/lean-margins.log`, was

```text
'colorCasimirFactor' does not depend on any axioms
'slopeFactor' does not depend on any axioms
'plateMargin' does not depend on any axioms
'concentrationMargin' does not depend on any axioms
```

Only these arithmetic comparisons were put through Lean. No part of the cited project was built, and the analytic arguments are written proofs.


### A reference step with the correct local tails

**PROVED.** We need (168') on a reference step as well as on the true torus. Use the following rounding in (148'). Let \(t\) be the largest even integer \(\le n/2\), \(k'=t-1\), \(G=T^{k'}\), \(w^2(x)=G(x,x)\), \(r(x)\) its unit Gram rows, and \(J=T^{n/2-t}\) on the spectral coordinates (identity when the exponent is zero). Thus the cross-gap kernel of the actual experiment divided by \(w(x)w(y)\) is \(\langle r(x),Jr(y)\rangle\). Use the reference \(\rho\) with endpoint weights \(w\) and one step \(T\), in the version with the temporal signs left free. Equivalently start with the common temporal frame in (148') and restore the temporal signs uniformly together with the induced changes of upper links. Write \(x_0,x_1\) for the two spatial fields. The invariance of \(w,r\) under site gauges means these frame changes do not affect the row calculation. With \(c=\langle w,Tw\rangle\),
\[
       M(t)\le c\le M(t-1),\qquad
       \mathbb E_\rho[1-\langle r(x_0),r(x_1)\rangle]=1-M(t)/c=O(1/n).
                                                                    \tag{169'}
\]
These are the same trace and earlier-count bounds as for (148'). The law of the step in this version of the ordinary torus of length \(t\) has relative density
\((c/M(t))\langle r(x_0),r(x_1)\rangle\)
against \(\rho\). Thus their variation distance is \(O(1/n)\), since that inner product lies between zero and one. In particular we may transfer an event already summed over **all** positions, paying this error only once. The even time \(t\) has allowed the use of (5) and (166') without a parity extension.

In two copies drawn independently from \(\rho\) conditional on the same projected step \(P\), consider \({\cal D}\) as in (159'), using common lifts and including the temporal signs. Call a component crossing if it contains a spatial plaquette of each of the two end faces. Then
\[
            \mathbb P_\rho(\text{a crossing})=O(n^{-1/16}).       \tag{170'}
\]
To see this first exclude all components of size at least a sufficiently large fixed \(k_0\). A connected witness of size \(k_0\) forces a single copy to have total deficit at least \(k_0\) on those faces, since the two sums add to \(2k_0\). The union of these events in each copy has probability \(O(n^{-1/16})\) by (5) with \(k_0\) sufficiently large and the bounded-degree traversal count on one step, then (169') after the union. Each smaller component stays in a fixed patch. On either end, the spatial plaquettes in one component have even parity around each spatial three-cube, since all those present in the cube are connected. Equivalently their dual edges in the three-dimensional spatial torus form an even graph. If nonempty it contains at least four edges: following unused edges gives a cycle and this cubical dual graph is simple and bipartite on the large even tori. Thus a crossing supplies the eight distinct plaquettes of (168'). The two copies' sums over them add to sixteen, so at least one sum is at least eight. Use the **single-copy** event following (168') with fixed radius depending on \(k_0\), then (169'). This proves (170'). In particular we did not assume independent rare defects in the two conditional copies, or use exterior time layers in the reference law itself.

### Swapping just the lower face

**PROVED.** Let \({\cal T}\) denote the group of eight fixed spatial seam assignments. It acts simultaneously on both faces, without changing temporal links. The reference weight is invariant under this action. Indeed the half spatial weights and temporal factor are invariant, and so is \(w\) since the transfer commutes with a seam change. More generally \(w\) is unchanged under any flat assignment on one spatial slice by the description before (158'). In Gram coordinates there is an orthogonal representation \(R_\tau\) with
\[
            r(\tau x)=R_\tau r(x),\qquad R_\tau J=J R_\tau .
\]
Use the unitary seam action on each spectral subspace, or the Gram formula from the commuting operators. For two vectors in the row set write \(\operatorname{dist}_{\cal T}\) for the minimum of their Hilbert distance over applying one such transformation to the second. This is a pseudometric by the triangle inequality and is unchanged by independent site gauges on the underlying slices.

In the joint conditional pair of (170'), off the crossing event take the union of all components meeting the lower spatial face. There is a sign cochain \(\kappa\) with plaquette product negative precisely on this union and **equal to one on upper spatial links**. Propagate from the upper face backwards as for (159') using temporal cochain values one. The upper products required are all positive, and the even-cube rule gives the lower ones. There is no restriction now on the lower spatial edge values. Apply \(\kappa\) to both copies. On the lower face the new first field is the old second field up to a flat assignment, and conversely. The upper fields are unchanged. Every toggled plaquette changes from one sign to the opposite sign in each copy, so their corresponding weights are exchanged. This works for the half spatial weights as well. The lower \(w\)'s are exchanged by flat invariance, the upper ones unchanged. With the identity on the crossing event this is therefore a probability-preserving involution under the shared projected reading. The union defining \(\kappa\) is unchanged under the move.

Use superscripts \(+,-\) for these copies. Compare the lower minus row to the upper plus row, using that after the move their distance modulo \({\cal T}\) is measured by a within-step distance before or after the involution, except on a crossing. Thus by (169')–(170'),
\[
 \mathbb E_\rho \operatorname{dist}_{\cal T}
              (r(x_0^-),r(x_1^+))^2=O(n^{-1/16}).
\]
The upper plus row is close to the lower plus row by (169'). The triangle inequality and another use of (169') show that this bound holds between either pair of rows from the two copies, including the two lower ones. In particular, given \(P\), a fresh independently sampled lower row predicts **both** true rows in mean square modulo the eight transformations, to this order.

### Passing the row estimate to the information

**PROVED.** Under \(\rho\otimes\rho\) the true joint density of the two steps is
\[
 D=\frac{c^2}{M(n)}
    \langle r(x_1),J r(y_0)\rangle
    \langle r(x_0),J r(y_1)\rangle .
\]
It is bounded above by \(K^2\), and the two inner products are nonnegative. Average independently over the eight seam changes on each step to obtain \(D^\flat\). This is the density seen on the two flat quotients relative to the projected reference, pulled back to full variables: the site-sign changes do not affect the density and the reference is invariant. Each projected step \(P_X,P_Y\) is a function of the corresponding quotient. In particular at the two ends the projective rotations in common temporal frames are those in the representation with temporal signs.

We claim
\[
    \mathbb E_{\rho\otimes\rho}
             {\rm Var}(\sqrt{D^\flat}\mid P_X,P_Y)=O(n^{-1/16}).   \tag{171'}
\]
Here is the verification including the possible zeros of the inner products. Think of \(\sqrt{D^\flat}\) as the normalized Euclidean norm of the array of square roots, indexed by the two independent transformations. Omit the common bounded scalar. In each entry replace the upper rows by lower ones. The resulting square root is the nonnegative lower-lower inner product with \(J\) between the transformed rows. The error is bounded by the sum of the two within-step distances, by the geometric-mean argument in (150') and \(\|J\|\le1\). The norm error therefore has mean square \(O(1/n)\). For the new norm replace each lower row by a fresh lower row drawn under \(\rho\) given its own projected data. One can align these rows by independent seam transformations since this only permutes the array. The change in the norm is at most the sum of the two distances modulo \({\cal T}\), hence costs \(O(n^{-1/16})\) in mean square. The new prediction uses just \(P_X,P_Y\) and independent seeds, so the conditional mean is at least as good. This proves (171').

Apply (151') to \(D^\flat\) and the projections and subtract the two nonnegative marginal losses. We get
\[
         I(\overline A_X;\overline A_Y)
                    \le I(P_X;P_Y)+O(n^{-1/16}\log n).
\]
Equation (158') now proves the upper bound in (165'). In fact the result compares the flat-quotient information and projected information to a vanishing error. The three bits enter only in passing back to the original variables.

**ARGUED — distinction from a change of theory.** This use of the center depends quantitatively on the trace-normalized fundamental running. The argument integrates over the original fundamental Wilson law. It does not assume that its projection has a Wilson density for \(SO(3)\), or that the other center degrees of freedom of the fundamental theory have trivial physics.


## A finite list of short adjoint traces on the two faces

**PROVED.** For each original step there is a translation-covariant list \(L\) of a fixed number of **scalar, individually gauge-invariant, center-blind** measurements per spatial vertex, with
\[
                    I(P_X;P_Y)=I(L_X;L_Y).                       \tag{172'}
\]
Every measurement is \({\rm tr}(\mathcal A(U_\gamma))/3\) on a closed walk of at most ten lattice edges. Equivalently one can take the squares of fundamental half traces on these walks by \({\rm tr}(\mathcal A(q))=4(\operatorname{Re}q)^2-1\). The measured law remains the ordinary Wilson law. In contrast with an algebraic generating set for arbitrary fields, here null sets in the probability law can be omitted.

Use the two spatial arrays \(x_e,y_e\) on the step in its temporal frame. For each vertex \(v\) take the three temporal plaquettes
\[
          A_{v,i}=\mathcal A(x_{v,i}y_{v,i}^{-1}),\qquad i=1,2,3 .
\]
Define \(c(A)\in\mathbb R^3\) by
\([c(A)]_\times=A-A^\top\), where \([c]_\times d=c\times d\). The matrix \(C_v\) with columns \(c(A_{v,i})\) is invertible almost surely. Indeed product Haar in the common frame gives three independent continuous Haar plaquettes here, and each skew axis is nonzero almost surely with rotation-invariant direction, so their span has dimension three almost surely. The Wilson density in these variables is absolutely continuous, and there are only finitely many sites at each cutoff.

The data needed are the entries of
\[
 H_v=C_v^\top C_v,\qquad
 N_{e,a}= C_v^\top \mathcal A(a_e) C_{v'},\quad a=x,y,\ e=(v,v').
                                                                    \tag{173'}
\]
For rotations \(R\) we have
\[
 c(A)\cdot R c(B)=-\tfrac12
             {\rm tr}\big[(A-A^\top) R(B-B^\top)R^\top\big]
\]
by the vector triple-product identity. Take as \(L\) all normalized traces in these expansions, allowing identity \(R\) at one site. In the frame calculation a loop uses two temporal plaquettes and the connecting spatial link twice. For the upper link one can base both plaquettes on the upper vertices instead: transporting a temporal square to its other time vertex along its own time edge cancels the backtrack, giving the same square with a cyclic change of base. Thus all these are actual loops of length at most ten, also on the original lattice.

Write \(R_v=C_v H_v^{-1/2}\) and \(B_{e,a}=H_v^{-1/2}N_{e,a}H_{v'}^{-1/2}\). The first is orthogonal and the second is \(R_v^\top\mathcal A(a_e)R_{v'}\). Hence
\[
                   M_{e,a}=\det(B_{e,a}) B_{e,a}                 \tag{174'}
\]
is the array in the **proper** frames \(\det(R_v)R_v\) at each vertex. This use of the determinant avoids measuring any further handedness labels. The array is determined by (173'), and it lies in the gauge orbit of the original projected array, since all proper rotations are induced by unit quaternions (rotation about an axis by twice the quaternion angle). Take arbitrary defaults on singular data.

The joint law of projected step arrays is invariant under independent spatial vertex rotations for the two steps. This follows by gauge transformation in the Wilson integral, using at each step its retained temporal frame. Starting with the two arrays (174') and applying independent Haar rotations at every vertex separately in each step reproduces the joint law of \(P_X,P_Y\). Indeed after averaging these rotations, a test is constant on each pair of orbits and has its original mean. Thus the local transformations in the two directions give (172') by data processing. In particular (165') applies with the right-hand information in (172'). Exact real values are used here. Inverting a Gram matrix with no uniform least singular value would be a problem if these same traces were observed with error.


## Noisy local scalars at order-\(\beta\) power

**PROVED below, with the hypotheses of (165').** The following version permits independent ordinary Gaussian noise, with a loss of at most the same three bits. The signals can all be individually gauge invariant on **fixed** local stencils. They are bounded Borel functions of the preceding short adjoint traces, with one further kind of input at a spatial edge: the sign of a single temporal fundamental plaquette trace. Negative such signs are quantitatively sparse. There is no independent selection of a gauge by solving an equation over the lattice.

Here are two precise data conventions. Both use a sufficiently large fixed constant \(A\), irrespective of aspect and refinement. On each step write \(x_e,y_e\) as in (173').

1. Observe the ordinary pair of quaternions \((x_e,y_e)\) at power \(A\beta\) as in (64), then **forget one common sign at every edge**. Thus one sees the noisy eight-vector only as an unordered pair of it and its negative. Denote the list by \(J_X\), and likewise \(J_Y\).
2. Form (174') and choose a Borel lift \(\bar x_e\) of \(M_{e,x}\). Take the lift \(d_e\) of \(M_{e,x}M_{e,y}^{-1}\) with nonnegative real part, using any fixed tie rule, and put
\[
    b_e={\rm sign}\,{\rm Re}(x_e y_e^{-1}),\qquad
    F_e=(\bar x_e,\ b_e\,d_e^{-1}\bar x_e)\in\mathbb R^8 .         \tag{175'}
\]
At zero trace take a fixed sign. Those ties have probability zero by Haar absolute continuity. Each \(F_e\) is a gauge-invariant scalar list. Observe its eight entries through independent standard Gaussian channels at power \(A\beta\), without an erasure. Call these lists \(J_X,J_Y\) in the second convention.

One has in both conventions
\[
    -O((\log n)/n)\ \le\ B-I(J_X;J_Y)
                   \ \le\ 3\log 2+O(n^{-1/16}\log n).             \tag{176'}
\]
In particular for the second convention, with \(m_s=8\cdot3l^3\), uniform independent indices in those scalar lists and powers uniform on \([0,A\beta]\), let \(C^F_{ij}\) denote the corresponding conditional covariance under the same sampling rule. Then
\[
       I(J_X;J_Y)=\tfrac12(A\beta)^2m_s^2\,
                                      \mathbb E(C^F_{ij})^2 .     \tag{177'}
\]
This is the Gaussian identity of (38) with individual real coordinates. The nonlinear changes in (175') can be discontinuous. The power bound concerns observing the resulting signals.

### The row estimate for losing a common noisy sign

**PROVED.** Use the reference \(\rho\) and rounding in (169') for a single step, now in the common **fundamental** temporal frame. Take the output in convention 1. Before forgetting the signs, divide the readings by \(\sqrt{A\beta}\), so they are the true signals plus independent noises of variance \(1/(A\beta)\). Use a fixed small \(\epsilon>0\). With probability at least \(1-O(n^{-2})\) every quaternion noise has length at most \(\epsilon\), for \(A\) sufficiently large. Indeed sum the individual Gaussian tails over the \(O_p(n^3)\) readings using (167').

Draw two independent replicas conditional on the common sign-erased outputs. Include in each draw the actual oriented noisy outputs. Almost surely there is a sign assignment \(d\) taking one noisy array to the other, the **same signs on lower and upper links**. On the event of noise accuracy in both copies the true lower fields then agree to \(2\epsilon\) per link after this multiplication, and likewise the true upper fields. If \(d\) is not flat spatially, take a plaquette with negative product. It belongs to a connected set of at least four such spatial plaquettes, by the even-graph proof at (170'), choosing connectivity by a common spatial three-cube. Take a connected subset of four. The same four products are negative on the upper face. On each of these eight plaquettes the two deficits add to at least \(2-8\epsilon\), by telescoping the quaternion product. Thus at least one copy has sum at least \(8-32\epsilon\) in the fixed patch. Choose \(\epsilon\) so small that
\[
          (1+1/(5\cdot4))(8-32\epsilon)>25/3 .
\]
Apply (168'), (166') and the transfer (169') of the already summed event. Including the two noise failures shows
\[
                  \mathbb P(d\text{ not flat})=O(n^{-1/16}).      \tag{178'}
\]
This argument can use plaquettes on both faces because the erasure was a common sign. It would not apply to two independently erased signs.

From the oriented readings one can predict \(r(x_0)\) with squared error \(O(1/n)\) under \(\rho\) by independent degradation to power \(2\beta\), averaging, and (148')–(149') at \(\delta=0\) with the rounding (169'). The conditional mean given both oriented readings does at least as well. This mean is equivariant for applying the same spatial flat assignment on both faces and on both oriented readings. The reference and noise laws are invariant, and the row transforms by the seam representation \(R_\tau\), trivially for the site-sign part. One can take an equivariant version by averaging over this finite group. On the complement of (178') the two predictions therefore agree modulo \({\cal T}\). The boundedness by one and the prediction error prove the same conditional two-copy row estimate as before (171') given \(J\) in place of \(P\). In (171') the averaged density \(D^\flat\) is still used. More explicitly include the channels in the product reference and use that the conditional law of \(J\) given the two exact fields is invariant under simultaneous spatial flat multiplication. Equivalently, start with the sign-even output obtained by projecting a step that includes the temporal signs, first transporting its upper links by those signs. Any flat change of the whole step induces a common spatial flat change in that frame. Thus \(J\) is a channel of \(\overline A\), and (171')–(151') apply exactly as written for the new prediction. This proves the upper bound of (176') for convention 1.

The two quaternions of (175') are the actual pair expressed in proper site frames and multiplied by one common edge sign. Indeed lift the proper frames from (174') to unit quaternions. In these frames the product of the lower link and inverse upper link is the lift of \(M_{e,x}M_{e,y}^{-1}\) with the true real part, hence is \(b_e d_e\). The chosen lower lift now fixes both links up to the common sign. Independent Haar changes of site frames on each step applied to the noisy observations, followed by forgetting common edge signs, reproduce the joint law of convention 1. This uses orthogonal invariance of the independent noises and independent gauge invariance of the two retained frames of the actual Wilson integral as in (172'). So the upper bound extends by data processing. The lower bound for both follows from (148')–(151') and generation from the exact steps.

**PROVED — sparsity and an alternative.** The probability of \(b_e=-1\) in the actual experiment is at most \(n^{-g_*+o(1)}\) uniformly by (166') with \(a=1\). Consequently the entire binary list at a step has entropy at most \(m\,n^{-g_*+o(1)}\), by subadditivity and the binary entropy formula. This bound still grows. One may supply the bit as a separate ninth signal at power \(A\beta\), using the first eight signals in (175') with \(b_e\) replaced by one. Indeed decoding each bit by the sign of its observation fails at any location with probability \(O(n^{-2})\) after increasing \(A\). Multiply the last four noisy entries by the decoded bit. The versions with true and decoded signs can be coupled equal except on that event in each reference, since multiplying by a true bit also preserves the noise law. The bounded row predictions and the proof of (171') therefore apply: from these outputs generate convention 1 by the independent rotations just used, and use a conditional reference row prediction from that output modulo \({\cal T}\). For clarity, a change of frames uses fresh vertex gauges, under which \(r\) is invariant, and a change of common signs merely disappears from the output. Thus this prediction has the prescribed mean-square cost also on the original representative. The ninth-signal experiment is a channel of the flat quotient because \(b_e\) is unchanged by a flat step sign. This proves (176') for the separate-bit version as well.


## Observing the traces themselves with noise

**PROVED below, with the hypotheses of (165').** It is possible to use genuine Wilson loop traces as the scalar inputs to the Gaussian channels. The following choices give an error as in (176') for each. All lists of walks are deterministic. They can include repeated walks with fresh noises. Lengths count repeated traversals. Only links of the **original marked step** are used.

* For every fixed \(\xi>0\) use \(O_\xi(m\beta^{1+\xi})\) half traces, power \(A_\xi\beta\), walk lengths \(O_\xi(\sqrt\beta)\), spatial radii \(O_\xi(\beta^{1/3})\).
* Alternatively use the same number and spatial radii, power \(A_\xi\beta^3\), lengths \(O_\xi(\beta^{1/3})\).
* For every fixed \(\zeta>0\) one can instead use \(O_\zeta(m)\) half traces on a **fixed** stencil, power \(n^\zeta\).

In each case one can take (177') with the actual list length and power endpoint in place of \(m_s,A\beta\), and use the resulting information for \(I(J_X;J_Y)\) in (176'). The scalar inputs are \({\rm ReTr}(U_\gamma)/2\). In this assertion they need only be invariant under local gauge changes and spatial flat multiplications on the step. We will use some fundamental walks to resolve the relative temporal sign. No sign of a nearly zero real part will have to be taken from a noisy number.

The proof uses local color frames again. They will be chosen with the help of **noisy** preliminary trace readings. To convert a well-conditioned analytic function of the true readings to a Gaussian measurement at lower resolution with very small total error, we use the following auxiliary result.

### A noisy analytic function of finitely many inputs

**PROVED.** Fix the input and output dimensions \(a,d\), a radius \(r>0\), and a bound \(M\). Suppose \(f\) is real on a real box and extends holomorphically with bound \(M\) on the complex polydisc of radius \(r\) about its center \(z_0\). For real \(x\) within sup distance \(r/8\) of \(z_0\), from
\[
               W=x+N/\sqrt{A b}
\]
one can generate a random output within \(C e^{-c b}\) in variation of \(f(x)+N'/\sqrt b\), for sufficiently large constant \(A\) and all large \(b\). Noises here are standard and the procedure uses just \(W,f,z_0\) and the parameters. The exponent \(c\) can be made as large as desired by increasing \(A\). This last assertion includes uniformity in a family with fixed \(a,d,r,M\).

Here is the proof, including positivity of the constructed probability rule. Use
\[
     k(z,y)=(b/(2\pi))^{d/2}
            \exp\!\left[-(b/2)\sum_j(y_j-f_j(z))^2\right]
\]
with the complex algebraic square. For \(\|w-z_0\|_\infty<r/4\) consider
\[
        q(w,y)=
           \int_{\|v\|_\infty\le r/4}
            (Ab/(2\pi))^{a/2}e^{-Ab|v|^2/2}k(w+i v,y)\,dv .      \tag{179'}
\]
It is real by conjugation. Initially use zero outside the indicated \(w\)-box. The overall signed output, integrated against the true density of \(W\), differs from \(k(x,y)\) in \(L^1(dy)\) by \(C e^{-c_0 A b}\) once \(A\) is sufficiently large. In fact in the joint integral write \(w=x+u\). On the product of disks \(u_j^2+v_j^2<(r/10)^2\), integrating first in each angle gives \(k(x,y)\) by holomorphy, times the Gaussian mass of those disks. Off that set use the Gaussian tails and
\[
                \int |k(w+i v,y)|\,dy
                              \le \exp(C b |v|^2)
\]
by the bound on first derivatives on the smaller polydisc. The same estimate controls the omitted disk probability. For fixed admissible \(w\), the signed mass in \(y\) is \(1-O(e^{-c_0 A b})\) by Gaussian integration with a complex shift. This last identity follows by shifting the integration line, or by analyticity in the bounded complex center and equality on real centers. The absolute integral on \(\|y\|>R\) is \(O(e^{-c_R b})\), where \(c_R\to\infty\) as \(R\to\infty\), by the real Gaussian tail about the bounded real part and the same \(v\)-bound.

Fix \(R\) large, then choose \(A\) sufficiently large depending on \(R\). We claim \(q(w,y)>0\) on \(|y|\le R\) for all sufficiently large \(b\), uniformly. Write
\[
           \phi(z)=\tfrac12\sum_j(y_j-f_j(z))^2 .
\]
Its first three derivatives are bounded by \(C_R\) on the polydisc of radius \(3r/4\), by Cauchy's formula. There is a real vector \(h\) with \(|h|\le 2C_R/A\) solving \(Ah=-\nabla\phi(w-h)\). Indeed the right side divided by \(A\) maps that ball to itself with Lipschitz constant \(<1/2\) for large \(A\). Shift the integration in (179') from \(v\) to \(v+i h\), using rectangular contours one coordinate at a time. The added side integrals, after suppressing the displayed polynomial prefactors, are \(O(e^{-c_1 A b})\): at least one real coordinate has absolute value \(r/4\), the imaginary part has norm at most \(2C_R/A\), and \(|\phi|\le C_R\). On the shifted box the exponent divided by \(-b\) is
\[
 \begin{split}
          \tfrac A2\sum_j(v_j+i h_j)^2+\phi(w-h+i v)
    &=\psi_0+\tfrac12 v^\top(A1-\nabla^2\phi(w-h))v
                                     +O_R(|v|^3),\\
            \psi_0&=-A|h|^2/2+\phi(w-h).
 \end{split}
\]
The linear term vanishes by the choice of \(h\). The real part is \(\ge\psi_0+A|v|^2/4\) throughout the shifted box by the second derivative bound. After scaling \(v\) by \(1/\sqrt b\) and removing \(b^{-a/2}e^{-b\psi_0}\), the integral differs from the integral on \(\mathbb R^a\) of the indicated real centered Gaussian exponential by \(o(1)\) uniformly. To see the uniformity first discard the tails by the real part bound, then use the Taylor error on the remaining fixed ball. The Gaussian integral has a positive lower bound for fixed \(A,R\), and \(\psi_0\le C_R\) so the side contributions are negligible. This proves positivity.

Use the restriction to \(|y|\le R\), normalized to mass one at each admissible \(w\). Elsewhere use any fixed probability. The preceding mass, tail and accuracy estimates prove the lemma, with \(R\) chosen first for any desired exponent. Adding independent noise allows a higher actual input power. The construction also works after translating and rescaling individual real input coordinates and when \(z_0,f\) have been chosen using data independent of the fresh input noise conditional on the signal. In the uses below there are finitely many algebraic operations and local analytic branches with Borel choices, so (179') and normalization give probability kernels.


### Obtaining a frame without small denominators at almost all samples

**PROVED.** At a vertex \(v\) take \(K\) candidate triples of based loops on the lower spatial slice. Each loop goes to a spatial plaquette along a path, traverses the plaquette, and returns along the reversed path. Use \(3K\) well-separated plaquettes within radius \(C K^{1/3}\). Paths of length \(O(K^{1/3})\) can avoid all the distinguished edges, one in each chosen plaquette. For example take spaced points in a box with a fixed large spacing, take the plaquettes parallel to the first two spatial axes, and choose first-axis distinguished links. Route a coordinate path to an endpoint of each plaquette, detouring around any distinguished edge along the other three sides of its plaquette. Use the construction separately at **each** tested vertex. Independence within the families at different vertices is not needed. At one vertex, conditional on all links other than the distinguished ones, the based plaquettes are independent. A plaquette in the action touches only one distinguished edge and the paths do not use these edges. Each conditional density with respect to probability Haar is bounded by \(C\beta^{3/2}\): the conditional log weight for that edge is a linear function on the sphere with coefficient of norm at most \(C\beta\), hence within a constant of its maximum on a geodesic ball of radius \(1/\sqrt\beta\) about a maximizer. Left and right translations and inversion preserve the density bound.

Use the \(k\)-th powers of these loops as anchors \(Q_1,Q_2,Q_3\) for a candidate. Let \(C\) now be the three-column matrix of their imaginary quaternion vectors \(c_1,c_2,c_3\), and \(H=C^\top C\). There are two options at \(K\) of order a sufficiently large constant times \(\beta\):
\[
 \begin{array}{c|c|c}
 &k& h\\ \hline
 {\rm I}&\text{even, of order }c_3\sqrt\beta&1\\
 {\rm II}&2&\beta^{-1/2}.
 \end{array}
\]
Fix any small required fraction \(\varepsilon_0>0\). With probability \(1-O(n^{-3})\), simultaneously at all the vertices, a fraction at least \(1-\varepsilon_0\) of the candidates have **all** singular values of \(C\) between \(c_4 h\) and \(C_4 h\), for fixed positive constants.

To prove this, let \(\phi\) be the original plaquette angle. A fraction \(\varepsilon_0/2\) of the triples failing the upper test \(\phi\le C_5/\sqrt\beta\) on their three faces costs at most \(\exp(-cK)\) by (5) with \(C_5\) sufficiently large. In detail there would be at least \(\varepsilon_0 K/2\) distinct faces each costing \(\beta q_f\ge c C_5^2\) by the chord bound, and the number of choices of faces is at most \(2^{3K}\). Within this small angular ball, the probability that the original imaginary vector has distance \(<c_5/\sqrt\beta\) from any given linear subspace of dimension at most two is at most \(C(C_5)c_5\), by the conditional density bound and bounded Haar chart density. Test each column against the span of those preceding it, including the zero span. Conditional independence gives a probability \(\le 3 C(C_5)c_5\) of such a small-distance failure in one triple on its upper-test event. Apply this to every specified sublist of triples, conditioning as above. Choose \(c_5\) small enough to sum over sublists of size \(\ge\varepsilon_0 K/2\) with cost \(\le e^{-cK}\). On the remaining triples, the original matrix times \(\sqrt\beta\) has bounded norm and determinant bounded away from zero by multiplying the three distances. For a power \(k\) with \(k C_5/\sqrt\beta\le1\), each column is multiplied by \(\sin(k\phi)/\sin\phi\), between two positive constant multiples of \(k\). This is available by the choice of \(c_3\) in option I. These facts prove the singular value claim by summing over all \(O_p(n^3)\) vertices and increasing the coefficient in \(K\), using (167').

For the fixed-stencil choice, take \(k=2\) and any sufficiently small fixed \(\gamma>0\). At each vertex, with a sufficiently large **constant** \(K=K(\gamma)\), at least one candidate has smallest singular value \(\ge c n^{-3\gamma}\) simultaneously at all vertices except with probability \(O(n^{-3})\). Indeed for a Haar quaternion with angle \(\phi\), the probability \(|\sin(2\phi)|<n^{-\gamma/2}\) is \(O(n^{-\gamma/2})\) by its bounded angle density. On the complementary event the probability the powered imaginary vector is within \(n^{-\gamma}\) of a fixed plane is \(O(n^{-\gamma/2})\) by the uniform axis on the two-sphere (one component is uniform on \([-1,1]\)). The same upper bound works for smaller subspaces. Multiply by \(C\beta^{3/2}\) for the conditional distribution, test the successive spans, and raise the resulting \(O(\beta^{3/2}n^{-\gamma/2})\) to \(K\) for all triples to fail. The lower determinant bound and bounded operator norm give the claimed singular value. All these probability estimates also hold up to an additional **single** \(O(1/n)\) error under the reference step by (169'), applying the estimates to the even shorter torus as well. They are fixed-radius estimates in the final option only.

### Encoding a link using half traces

**PROVED.** Suppose that a candidate has been chosen at each vertex. All the following formulas use the actual field values in those candidates. Write \(H_v,C_v\) for their matrices and \(R_v=C_v H_v^{-1/2}\). Put \(S_v=\det(R_v)R_v\), a proper frame. For a spatial edge \(e=(v,v')\) with lower and upper quaternions \(x,y\) in temporal gauge, put \(q=x y^{-1}\), and write \(l(a)={\rm Re}\,a\). The required inputs are as follows.

* Use \(l(Q_i), l(Q_i Q_j)\) at a vertex. These give \(H_{ij}=l(Q_i)l(Q_j)-l(Q_i Q_j)\).
* Use \(l(Q_i x Q'_j x^{-1})\) with the primed anchors based at \(v'\). Subtracting this value from \(l(Q_i)l(Q'_j)\) gives \(N_{ij}=c_i\cdot\mathcal A(x)c'_j\). Hence \(D=H_v^{-1/2}N H_{v'}^{-1/2}\) gives \(M=\det(D)D=S_v^\top\mathcal A(x)S_{v'}\) as before.
* Use \(l(q)\) and \(l(Q_i Q_j q)\) with both orders of the two anchors. The three entries of \({\rm adj}(C_v)\,{\rm Im}(q)\), for the matrix adjugate, are the cyclic values of
\[
              (c_i\times c_j)\cdot {\rm Im}(q)
                    =\frac{l(Q_j Q_i q)-l(Q_i Q_j q)}2 .
\]
These determine the actual quaternion \(q'\) in the frame at \(v\), because
\[
    {\rm Im}(q')=S_v^\top {\rm Im}(q)
        =\frac{H_v^{1/2}\,{\rm adj}(C_v)\,{\rm Im}(q)}
                          {\sqrt{\det H_v}},\qquad l(q')=l(q).     \tag{180'}
\]

Lift the matrix \(M\) to a quaternion \(x'\) using a coordinate of absolute size at least a fixed constant. This gives the pair \(x',(q')^{-1}x'\), the transformed true pair up to a common sign. To see the local analytic choice, for \(x'=(a,v)\) a scalar and vector, \(M=(2a^2-1)1+2vv^\top+2a[v]_\times\). Hence the ten entries of the four-dimensional rank-one outer product of \(x'\) are affine in the entries of \(M\), by the trace, symmetric part and skew part. At least one diagonal entry is \(\ge1/4\). Choose its positive square root and divide the corresponding column by it. A choice made using accurate preliminary readings, with the true diagonal still \(\ge1/8\), is just as good. Conjugation rather than division implements the inverse of the true \(q'\).

All listed words are closed walks, with lengths \(O(K^{1/3}+k)\). The power of an anchor uses only one outward path and return, since the intermediate paths cancel. The temporal \(q\) is one square in original coordinates. The lower and upper links need never be supplied as matrices. The displayed analytic map uses a fixed number of scalar half traces per choice of anchors. It is also unchanged in its required accuracy by arbitrary site rotations of the original configuration.

### Conditioning of the analytic conversion

**PROVED.** For I and II, in coordinates given by the raw trace inputs divided by \(h^2\) and centered at their preliminary readings, the conversion just described has a bounded holomorphic extension on a fixed polydisc whenever the frame bounds above hold, with fixed slack in the constants. Indeed \(H/h^2,N/h^2,{\rm adj}(C_v){\rm Im}(q)/h^2\) are bounded at the true inputs and vary by \(O(r)\) on a radius \(r\) scaled polydisc by the trace formulas. Use these scaled quantities in (180') and in \(D\); all powers of \(h\) cancel. The positive square root and inverse square root are holomorphic with bounded derivatives in a uniform neighborhood of the relevant positive definite matrices. For example after dividing by a sufficiently large fixed constant, expand using the binomial series around the identity, with norm of the difference from identity bounded strictly below one in that neighborhood. The determinant root uses the branch near the positive real value. The last lifting division stays bounded away from zero. This proves the uniform claim, also for a center sufficiently close to the true inputs in the scaled coordinates.

In the fixed-stencil case the required raw polydisc radius can be taken \(n^{-C_6\gamma}\) with \(C_6\) absolute, and the extension on it uniformly bounded. Here are details to avoid assuming bounded condition numbers. Write \(\delta=n^{-\gamma}\); the smallest eigenvalue of \(H\) is \(\ge c\delta^6\) and its largest bounded. On a neighborhood of radius \(c'\delta^6\) in raw inputs the norm of the inverse square root is at most \(C\delta^{-3}\), by the same binomial series with norm gap \(c''\delta^6\), and \(H^{1/2}=H H^{-1/2}\). On a smaller polynomial radius the determinant differs from the positive base value by less than half that value since the determinant is bounded below by \(c\delta^{18}\). These operations and (180') therefore have polynomial bounds in \(\delta^{-1}\). Cauchy's estimate on a smaller polydisc gives polynomial bounds on derivatives. Shrink by one further fixed power so the output matrices, the lift input and the entries of \(q'\) are within a small constant of their true values. The lift is then holomorphic and bounded too. This uses a fixed number of operations in a fixed dimension. The same proof with fixed factors in the radius allows centering near the true input.

In all cases use preliminary independent readings of the traces to test the Gram matrices with slack (for example halve the lower threshold and double the upper one on eigenvalues), and to choose a lift coordinate by the largest estimated diagonal. At power \(A_\xi\beta/h^4\) the raw errors are at most any given sufficiently small multiple of \(h^2\), simultaneously except with probability \(O(n^{-3})\), for a sufficiently large constant by a Gaussian tail and (167'). Thus a truly good candidate passes the Gram test and any passing one satisfies the bounds with fixed slack. In the fixed-stencil case first choose \(\gamma\) so small that \(2 C_6\gamma<\zeta\), increasing \(C_6\) if needed for the slack and preliminary choices. The same tail result holds at power \(n^\zeta\) for a sufficiently small multiple of the stated radius. All these uses of noisy readings can be made with Borel tie rules and defaults at inadmissible estimates.

After choosing the candidates and branches, use one fresh set of independent readings per edge, including fresh repetitions of its two Gram lists, for the conversion (179'). The dimensions per conversion are bounded absolutely. A constant change of the preliminary center or scale within the stated margins has no effect on the argument. Take \(b=A\beta\) with \(A\) as in (176'), choose the error exponent there sufficiently large to sum over all edges, and increase \(A_\xi\) if necessary. In the fixed-stencil case the scaled power \(n^{\zeta-2C_6\gamma}\) dominates every constant times \(\beta\). The resulting observations on the good events can be coupled to independent Gaussian observations of the **true** converted pairs at power \(A\beta\), with total failure probability \(O(n^{-3})\). This follows by applying (179') conditionally on the true field and the preliminary data, then summing variation bounds. In particular the preliminary data need not select the same branches as a noiseless computation would.


### Keeping the number of candidate pairs small

**PROVED.** The fixed-stencil version may include every candidate pair at the ends of an edge. For options I and II use the following local list construction, so the number per edge need not be quadratic in \(\beta\).

Take a fixed side length \(r\) with \(1/r\le\xi\). Index the candidates at each vertex by words on a spatial grid of shape \([0,r-1]^3\), with each letter from an alphabet of size \(k_0\). Use \(K=k_0^{r^3}\) with \(k_0\) the least integer giving \(K\ge C\beta\) for the constant needed in the frame proof. Then \(K=O_r(\beta)\) on the tail. Provide the cross-link traces for the two words at \(v,v'\) **only if** they agree on the overlap after placing their grids at \(v,v'\). There are \(k_0^{r^3+r^2}=K^{1+1/r}\) such pairs for each nearest-neighbor edge, for all large periods. Supply the preliminary data for all the indicated words and pairs. A bounded multiple of this count covers all fresh repetitions required above. Repetitions on different edges can be assigned disjoint noise variables in advance.

Suppose the preliminary tests allow a fraction \(1-\varepsilon_0\) or more at every vertex. A compatible assignment of acceptable words exists, for \(\varepsilon_0\) sufficiently small depending only on \(r\). Indeed take independent uniform letters throughout the spatial torus. Each bad-word event has probability at most \(\varepsilon_0\) and is independent of the joint list outside its overlap neighborhood of size at most a constant \(D_r\). For completeness set \(z=1/(2+D_r)\) and take \(\varepsilon_0<z(1-z)^{D_r}\). Inductively the probability of any one bad event conditional on avoiding any specified set of other events is at most \(z\). Separate off the at most \(D_r\) neighbors in that set. The numerator given avoidance of the nonneighbors is at most \(\varepsilon_0\) by independence, and the probability of also avoiding the neighbors is at least \((1-z)^{D_r}\) by chaining the induction with smaller conditioning sets. If there are no neighbors, independence suffices. This proves the assertion and positivity of all avoidance probabilities by the same chain rule. Choose a first valid assignment in a fixed order. This is an existence argument, with no computational efficiency required for the selection. The trace list itself was chosen before the noise or the field.

**PROVED — conclusion for the trace lists.** Each normalized trace is a function of \(\overline A\). Indeed all the paths used have fixed or sublinear diameter, lift to closed paths without spatial winding, and site changes telescope. From the resulting data generate the converted pairs as just proved, apply independent random Haar site rotations in common temporal frames and forget one common noisy sign per edge. Conditional on the preliminary choices, an ideal conversion would give, up to a harmless random change of frames, exactly the experiment of convention 1. In the ideal output the coherent change of frames is shared at each vertex even across its different incident edges. This is why we arranged the compatible assignment. The actual generated output has a coupling failure of probability \(O(n^{-3})\) under the true step and \(O(1/n)\) under the reference, including the exceptional frame and preliminary events. A randomized prediction of the row modulo \({\cal T}\) from convention 1 with the error of (178') is available by drawing a conditional copy. On ideal randomized frames it retains that error because \(r\) itself is site-gauge invariant, and the reference law does not change. On the actual output the additional mean square is \(O(1/n)\) by bounded distances. Hence two independent conditional copies given just the new traces with noise have mean squared row distance modulo \({\cal T}\) at most \(O(n^{-1/16})\), using their common randomized prediction and the triangle inequality. Use (171') and (151') again for (176'), then Gaussian differentiation for (177'). This proves all three noisy trace assertions.

**ARGUED — remaining size issue.** These are changes of the scalar signals and do not give a small estimate for the mutual information of the new lists. In particular bounded input scalars and a fixed stencil at power \(n^\zeta\) need not have a small joint response. The conditioning list grows with the mesh even at that fixed stencil.


## A uniform bound for each pair on the **whole** power square

**PROVED below.** The next estimates need ordinary heat bounds but no source expansion. They apply in particular with D 17284–17293 (unrefereed), at fixed \(u,p\). It is enough to assume
\[
         \sup_n M(\lfloor \eta n\rfloor)<\infty
                         \quad\text{for every fixed }\eta>0       \tag{181'}
\]
on the spatial section \(l^3\). As throughout, a fixed finite number of initial indices can be discarded for any bound. In fact just one sufficiently small fixed \(\eta\) suffices. Constants in this section can depend on the bound. The estimate is uniform over the two link indices separately. In particular it applies at **identical** spatial locations, for any orientations and faces.

There is one nonnegative function \(k_n\) on the power axis such that
\[
\begin{split}
 \int_0^\infty k_n(a)\,da &\le C,\qquad
 k_n(a)\le C\sqrt m(1+\sqrt a)/a\quad (a>0),\\
  m^2\,\mathbb E_{\rm data} C_{ij}(a,b)^2 &\le k_n(a)k_n(b)
                   \qquad(0\le a,b<\infty).                     \tag{182'}
\end{split}
\]
The observations can extend past the Wilson endpoint in this assertion. In particular
\[
   \boxed{\quad
       32\beta^2m^2\,\mathbb E_{a,b,{\rm data}} C_{ij}^2\le C
             \qquad\text{for every specified pair.}\quad}        \tag{183'}
\]
All half traces can also be replaced in the bound by any one quaternion component on each side. The constants in (183') have no mesh logarithms. This is stronger than boundedness after averaging over pairs by (66). A consequence is that every deterministic set of \(o(m^2)\) pairs contributes \(o(1)\) to (65). A power set of area \(o(1/m)\) at powers in a fixed compact part of \((0,\infty)^2\) also contributes \(o(1)\), allowing **all** pairs. Neither conclusion uses just a count of the number of parameters in a tilted covariance.

The main issue for (182') is a denominator. Even a nonnegative finite-rank likelihood with bounded features can come arbitrarily close to zero. For this I use the log integral of an exponential of a norm built from **absolute first moments** of linear forms. Its second variation controls the absolute response divided by the absolute first moment, with regularization. The integrated price is polynomial in rank and logarithmic in inverse regularization. Geometric summation and two successive applications of this estimate suffice. This avoids any positive floor assumption on a heat kernel or on its limit.

### A potential for a probability distribution

**PROVED.** Suppose \(\mu\) is a probability distribution, \(e\) a measurable vector in the real Euclidean unit ball of dimension \(r\ge1\). Write \(\mu f=\int f\,d\mu\). For \(0<d\le1\), \(\lambda=1/(4r)\), put
\[
 N(v)=\mu |v\cdot e|+d|v|,\quad
 W(\mu)=\log\int_{\mathbb R^r}
          \exp\{-N(v)-\lambda\,v\cdot\mu e\}\,dv .                \tag{184'}
\]
It is convex and its oscillation over all probabilities is at most \(r\log(3/d)\), by comparison with the two radial integrals (the exponent in absolute value is between \(d|v|\) and \(3|v|\)). For a bounded real centered test \(h\) let \(K(h)\) be the second derivative of \(W((1+t h)\mu)\) at zero. It is the variance in the normalized integral of
\(\mu(h |v\cdot e|)+\lambda\, v\cdot\mu(h e)\).
Differentiation uses exponential tails. These formulas also give convexity. Then
\[
       |v\cdot\mu(h e)|\le C r^2\,\sqrt{K(h)}\,N(v)
                                        \quad(v\in\mathbb R^r).    \tag{185'}
\]

Here are details. The normalizing integral in (184') is at most
\((1-\lambda)^{-r}\int e^{-N}\le C\int e^{-N}\)
by homogeneity. On \(N\le2r\) the measure thus dominates a fixed multiple of the symmetric probability proportional to \(e^{-N}\), restricted there. Minimize the mean squared difference from a constant. By parity the odd part alone gives a lower bound with that multiple. Under the symmetric probability a point has the law of \(S U\), where \(U\) is uniform on \(N\le1\) and \(S\) has density proportional to \(s^r e^{-s}\) on the positive ray, independently. This follows by integrating the indicator of \(N(v)\le s\) against \(e^{-s}ds\). The probability of \(1/4\le S\le2r\) is bounded below by a positive constant. For large \(r\) this follows from mean and variance both \(r+1\) by integration by parts, and each remaining probability is positive. For any linear functional \(L\) with maximum \(L_*\) on the unit ball, the mean square of \(L(U)\) is at least \(c L_*^2/r^2\). Translate the half of that ball with \(L\ge0\), contracted by \(1-1/(2r)\), by \(1/(2r)\) times a maximizer. Convexity keeps the result in the ball and its relative volume is bounded below. Taking \(L(v)=v\cdot\mu(h e)\) proves (185').

**PROVED — power accounting.** Let \(x\) denote a whole face pair of (64) with an arbitrary prior \(\rho\). In this calculation the data are **only** its own observations at common power \(a\). Use the posterior \(\mu\) for this prior and let \(h_i=x_i-\mu x_i\), now indexing individual real coordinates of the \(4m\)-vector. For fixed features \(e=e(x)\), write \(K_i=K(h_i)\) for (184'). Then
\[
 \int_0^\infty\mathbb E_{\rho,a}\sum_i K_i\,da\le 2r\log(3/d),
 \qquad
 \mathbb E_{\rho,a}\sum_i K_i
     \le C r\log(3/d)\frac{\sqrt m(1+\sqrt a)}a .                \tag{186'}
\]
The same claims hold with \(r\log(3/d)\) replaced by 1 and \(K_i\) replaced by \(\|\mu(h_i e)\|^2\), including for a separable Hilbert unit ball.

To see this, use the equivalent output \(z=a x+\sqrt a\,G\) with standard Gaussian noise. The posterior is \(\mu_z\propto e^{z\cdot x}\rho\), independent of \(a\) because \(|x|^2=m\). The marginal density \(p\) satisfies
\(\partial_a p=\Delta p/2-\operatorname{div}(p\mu_z x)\)
by the Gaussian equation at each \(x\). Coordinate differentiation of the posterior gives \(\partial_i\mu_z=h_i\mu_z\) and
\[
 \left(\tfrac12\Delta+(\mu_z x)\cdot\nabla\right)\mu_z=0 .
\]
Indeed its density relative to itself after application of the operator is
\(\tfrac12(|x-\mu_z x|^2-\mu_z |x-\mu_z x|^2)+(\mu_z x)\cdot(x-\mu_z x)=0\).
Thus
\[
           \partial_a\mathbb E_{\rho,a} W(\mu_z)
                  =\tfrac12\mathbb E_{\rho,a}\sum_i K_i .
\]
One may differentiate in the integral in (184') twice and integrate by parts in \(z\). For fixed \(d,r,m\) the derivative bounds are uniform in \(z\) by the two radial comparisons and bounded coordinates. For the Hilbert claim take \(W=\|\mu_z e\|^2/2\), using ordinary Hilbert differentiation or monotone summation in an orthonormal basis. The integrated bound follows by oscillation. For the pointwise bound, differentiate only the output law, subtracting a constant from \(W\). The conditional Gaussian density of \(z\) given \(x\) has log derivative
\[
             (|G|^2-4m)/(2a)+G\cdot x/\sqrt a .
\]
Its second moment is \(2m/a^2+m/a\) by the Gaussian moments. This proves (186'). We can use \(a=0\) for the algebraic inequalities by taking the prior as posterior.


### Simultaneous control at all ranks

**PROVED.** In a Hilbert unit ball let \(u(x)\) be the feature. Suppose the prior and the observations have a group of symmetries permuting the signal coordinates, with \(u\) transforming orthogonally. Let \(D\) be a nonnegative compact contraction commuting with that orthogonal action. For some sufficiently small fixed \(\zeta>0\) suppose
\[
                         {\rm Tr}\,D^\zeta\le C_0 .               \tag{187'}
\]
Use any spectral projections \(P_j={\bf1}_{[2^{-j},1]}(D)\) for integers \(j\ge0\), and let \(e_j=P_j u\) in its range of dimension \(r_j\le C_0 2^{\zeta j}\). Put \(d_j=2^{-j}\). Take \(K_{ji}\) as in (184') with \(e_j,d_j\), zero if the rank is zero. Fix \(0<\epsilon<1/4\) and \(\zeta<\epsilon/4\). Set
\[
    L_i=\|\mu(h_i u)\|^2+
            \sum_{j\ge0} 2^{-2\epsilon j} r_j^4 K_{ji}.
                                                                    \tag{188'}
\]
Then (186') gives
\[
 \int_0^\infty \mathbb E_{\rho,a}\sum_i L_i\,da\le C,\qquad
 \mathbb E_{\rho,a}\sum_i L_i\le C\sqrt m(1+\sqrt a)/a ,
                                                                    \tag{189'}
\]
since \(5\zeta<2\epsilon\). In our application at each mesh the feature can also be taken infinite dimensional. All the \(K_{ji}\) depend only on the indicated finite projection. For the following uses \(L_i\) is finite. In fact with \(|h_i|\le2\), the variance formula of (184') is bounded by \(C r_j^2\) using the comparison with \(e^{-(1-\lambda) N}\) and the radial moments, so the series converges pointwise too.

For **every** vector \(v\) the response obeys
\[
 \left|\mu(h_i\,\langle u,Dv\rangle)\right|
     \le C\sqrt{L_i}\ \|v\|^\epsilon
                         \big(\mu|\langle u,Dv\rangle|\big)^{1-\epsilon}.
                                                                    \tag{190'}
\]
To prove it take \(\|v\|=1\), \(T=\mu|\langle u,Dv\rangle|\). At \(T=0\) the claim is immediate. Otherwise choose \(j\ge0\) so \(T/2< 2^{-j}\le T\), allowing equality at the upper end. Apply (185') with test vector \(P_j Dv\). Its norm is at most one and the regularized first moment costs at most \(T+2d_j\). The contribution is therefore at most \(C 2^{\epsilon j}\sqrt{L_i}T\). The discarded part is at most \(2^{-j}\|\mu(h_i u)\|\) by the spectral cutoff. This proves (190') by homogeneity. It is important that the test may depend on the posterior and even on the data in a second experiment. Orthogonal invariance of each \(W\) and its derivatives means \(\mathbb E_{\rho,a} L_i\) is constant on each orbit of coordinate indices.

### Combining two readings

**PROVED.** Suppose the true two-list prior has nonnegative density
\[
                   C_1\,d(x,y),\qquad d(x,y)=\langle u(x),D v(y)\rangle
                                                                    \tag{191'}
\]
against independent priors, where both features satisfy the hypotheses above for the same \(D\). The symbol \(d(x,y)\) here denotes the kernel, separately from the regularizations in (184'). Given the data, take the two reference posteriors \(\mu,\nu\) independently and write
\[
 \begin{split}
 g&=(\mu\otimes\nu)d,\quad g_i=(\mu\otimes\nu)(h_i d),\quad
 g'_j=(\mu\otimes\nu)(h'_j d),\\
 g_{ij}&=(\mu\otimes\nu)(h_i h'_j d),\qquad h'_j=y_j-\nu y_j .
 \end{split}
\]
Then \(0\le g\le1\) and the data themselves have density \(C_1 g\). The true conditional covariance of coordinates \(i,j\) is
\[
                  g_{ij}/g-g_i g'_j/g^2
\]
where \(g>0\). Use (190') on the first leg with \(\nu v\) and on the second with \(\mu u\). Positivity gives
\[
        |g_i|\le C\sqrt{L_i}\,g^{1-\epsilon},\qquad
        |g'_j|\le C\sqrt{L'_j}\,g^{1-\epsilon}.
\]
With \(\nu(h'_j v)\) as the vector for the first leg, (188') bounds its norm by \(\sqrt{L'_j}\). For its absolute first moment use (190') on the second leg for each \(u(x)\), and then concavity:
\[
  \mu|\langle u,D\nu(h'_j v)\rangle|
       \le C\sqrt{L'_j}\,\mu\big(\nu d(x,\cdot)\big)^{1-\epsilon}
       \le C\sqrt{L'_j}\,g^{1-\epsilon}.
\]
Consequently \(|g_{ij}|\le C\sqrt{L_i L'_j}\, g^{(1-\epsilon)^2}\). We have proved, pointwise in all the observations,
\[
  \boxed{\qquad
   g\left|g_{ij}/g-g_i g'_j/g^2\right|^2
            \le C L_i L'_j\,g^{1-4\epsilon}.
          \qquad}                                                  \tag{192'}
\]
At \(g=0\) put the left side zero. The right side has a **positive** power of the possibly very small denominator. The quantities on the two legs are separate under the product reading. This feature also controls how much data of tiny likelihood can contribute, after the full multiplicity.

### The actual Wilson kernel in (191')

**PROVED.** Use the normalized transfer \(T\) and the argument of (13) on the exact step, with \(k=n/2-1\) complementary joins. This time choose \(s=\lfloor k/2\rfloor,\ w^2(x)=T^s(x,x)\). Use the same reference law \(\rho\) on either marked step as after (148'), with this \(w\). Its constant \(c\le M(s)\), so \(C_1=c^2/M(n)\le C\). If \(\lambda_i\) are the eigenvalues of \(T\), use
\(r(x)=(\lambda_i^{s/2}\phi_i(x)/w(x))_i\)
in a real eigenbasis, retaining positive eigenvalues only. It is a gauge-invariant unit vector on a face. As in (148') the identities with this diagonal are also justified by factoring the continuous kernel over positive time gaps. Put
\[
    u(x)=r(x_1)\otimes r(x_0),\qquad
    v(y)=r(y_0)\otimes r(y_1),\qquad
    D=T^{k-s}\otimes T^{k-s}.
\]
The list \(x=(x_0,x_1)\) uses the common gauge at that step, and likewise \(y\). The product of the two joining kernels divided by the four \(w\)'s gives (191') **exactly**. Each factor is nonnegative since it uses the full positive connecting kernel. By (181'),
\[
            {\rm Tr}\, D^\zeta=M\big(\zeta(k-s)\big)^2\le C_0
\]
for the required fixed \(\zeta\), rounding the time down for the bound. The two features are interchanged by the orthogonal swap commuting with \(D\). Simultaneous spatial translations of the two faces preserve \(\rho\), and act by orthogonal maps on the feature space commuting with \(D\), since the projected transfer commutes with them. This statement requires no estimates on momentum labels. Each coordinate index has at least \(l^3=m/6\) images.

Now take the expectation of (192') against the product readings with multiplier \(C_1\). Use \(g^{1-4\epsilon}\le1\), independence, and
\[
            \mathbb E_{\rho,a} L_i
                    \le (6/m)\,\mathbb E_{\rho,a}\sum_{i'} L_{i'} .
\]
This proves (182') with \(k_n(a)=C\mathbb E_{\rho,a}\sum_{i'} L_{i'}\) by (189'). Integrating and using the density \(1/(4\beta^2)\) on the power square proves (183'). For example, for any \(0<\epsilon<1/4\) the same bound holds with the integrand multiplied by \(g^{-1+4\epsilon}\), using (187') with the corresponding \(\zeta\). This stronger statement uses the data likelihood relative to the **specified** product reference. Nothing small is assumed about the ordered-limit value of \(B\).


## Regularity with respect to the separation of the two links

**PROVED below from the indicated thermal inputs.** There is a qualitative gain over (183') in the actual limiting profiles. Write \(\mathbb T=\mathbb R/\mathbb Z\). Fix one of the six link types (face and orientation) at each step. Use the origin for the first base and \(l h\) for the second, \(h\in(l^{-1}\mathbb Z/\mathbb Z)^3\). Let \(\varphi_n(a,b)\) be any real Borel test bounded in absolute value by one, the same at all separations. Define
\[
    P_n(h)=32\beta^2m^2
        \mathbb E_{a,b,{\rm data}}\big[\varphi_n(a,b)C_{ij}^2\big].
                                                                    \tag{193'}
\]
Use (181') and the matched choices and thermal limits of D 17700–17718, 17753–17763, 18022–18026 and 29553–29566. These citations to the unrefereed draft are for momentum tightness at fixed energy, the simultaneous heat and translation limits, their order and the **limiting** linear momentum bound. Require the physical spatial length \(pu\) in range of (1889) there. We do **not** require that linear bound along the approximating grids. For each further limit one can take a further subsequence giving uniform convergence on the grids to a smooth function on \(\mathbb T^3\), with bounds
\[
              \|\partial_{h_d}^j P\|_\infty
                    \le C \big[C j^2\log(j+2)\big]^j
                   \qquad(j\ge1,\quad 1\le d\le3).               \tag{194'}
\]
In particular the limiting squared-covariance profiles have Fourier coefficients bounded by
\[
             C\exp\{-c\sqrt{|k|/\log(2+|k|)}\} .
\]
The constants may depend on the fixed physical shape and thermal bounds. There is no bounded-energy projection in (193'). For example, with \(\varphi_n=1\) one can follow a lower limit of \(B\), take common subsequences for the finite list of types, and obtain that value as the average of the 36 profile integrals. Consequently a regular spatial grid of \(J^3\) readings per type pair, rounded to the nearest lattice points, gives the same average up to
\(C\exp\{-c\sqrt{J/\log(2+J)}\}\)
in the limit. This is an error as \(J\) increases **after** taking the thermal limits.

### Translating two nonnegative factors

**PROVED.** Here is a complex-variable bound used to treat possible zeros of a limiting density. Use a probability space of parameters \(\omega\) and suppose \(A_\omega(t),B_\omega(t)\) are nonnegative on \(\mathbb T\), holomorphic in \(|\operatorname{Im} t|<2d_0\), periodic and bounded there by a common \(K\ge1\). Use measurable families. Write
\[
 H(z)=\mathbb E_\omega\int_\mathbb T A_\omega(t) B_\omega(t+z)\,dt,
 \qquad H(0)=H_0.
\]
Allow two other such bounded holomorphic families \(a_\omega,b_\omega\), now possibly signed or complex, satisfying on the real circle
\[
         |a_\omega|\le K A_\omega^\gamma,\qquad
         |b_\omega|\le K B_\omega^\gamma,\qquad 0<\gamma\le1 .
\]
For all small \(d>0,\ |z|\le d\),
\[
 \left|\mathbb E_\omega\int a_\omega(t)b_\omega(t+z)\,dt\right|
       \le C\,(H_0/C_0)^{\gamma(1-C d\log(1/d))} .               \tag{195'}
\]
Here \(C_0\ge1\) is any fixed upper bound on \(H_0\), with constants allowed to depend on it, on \(K\) and on \(d_0\).

To prove this take the harmonic measures from \(0,z\) on the circle of radius \(2d\) centered at zero. The same construction will use successively doubled radii \(R\le d_0\), ending at a radius \(>d_0/2\). On each circle keep the common part of the two measures, taking the pointwise minimum of densities, and move the two unmatched parts out to the next circle by harmonic measure from each of their respective points. After the common part has been removed on a circle of radius \(R\), the unmatched mass on either side is at most \(C d/R\). Indeed the signed difference before or after removal is exactly the difference of harmonic measures on that circle from the two original points. This follows from composition, by applying the harmonic mean formula to the extension of a continuous boundary function on the larger disk. The Poisson kernel \((R^2-|z|^2)/|R e^{i\theta}-z|^2\) differs from one by at most \(C d/R\). In particular the final unmatched mass is \(O(d)\), and for the measure \(\pi\) of common parts on the union of circles,
\[
                \int |\operatorname{Im} w|\,d\pi(w)
                                      \le C d\log(1/d).
\]

For fixed \(\omega,t\) apply the subharmonic inequality for the logs of the moduli of \(a_\omega(t+\cdot)\) and \(b_\omega(t+\cdot)\) along this construction, starting at \(0,z\), respectively. At all matches the tests now occur at the **same** point. At final unmatched points use the upper bound \(K\). Exponentiate, integrate in \(\omega,t\), and use Hölder for the geometric mean. One obtains the bound
\[
 K^{2(1-\pi(1))}
   \exp\!\left(\int\log
      \left[\mathbb E_\omega\int_{\mathbb T}
            |a_\omega(t+w)b_\omega(t+w)|\,dt\right]d\pi(w)\right)
\]
where \(\pi(1)\) denotes total mass. For the continuum Hölder inequality, divide each factor by its integral and use the pointwise arithmetic mean bound on the geometric mean, padding to probability by ones. Zeros can be handled by using the subharmonic functions \(\log\max(|f|,\delta)\) before this step and decreasing \(\delta\) to zero. In the inner bracket, at height zero the bound is \(K^2 H_0^\gamma\) by concavity. At heights \(\pm d_0\) it is \(K^2\). The log of the bracket is convex between these heights on each side of zero. Indeed test the product against a measurable complex function of modulus at most one on \((\omega,t)\). Use the three-lines estimate on the resulting holomorphic function of the displacement, bounding on lines by the indicated integrals by translation in \(t\), then take the supremum. The three-lines estimate itself follows by dividing by an exponential with affine log modulus taking the prescribed two boundary values and applying the maximum principle, using an arbitrarily small Gaussian damping in the unbounded direction. These estimates prove (195'), including zero by a limit.

### Positive factors at an intermediate pair of slices

**PROVED using the indicated inputs.** In (191') use \(s=\lfloor k/4\rfloor\) instead, retaining that formula with \(D=T^{k-s}\otimes T^{k-s}\). Cut the two complementary joins of length \(k\) at \(k_1=\lfloor k/2\rfloor,\ k_2=k-k_1\), inserting a pair of intermediate slices \(\omega=(\omega_1,\omega_2)\). Use the probability with product density
\(w(\omega_1)^2 w(\omega_2)^2/M(s)^2\)
against Haar. Set \(w^2=T^s(\cdot,\cdot)\) on the diagonal as before. With \(e(\omega)=r(\omega_1)\otimes r(\omega_2)\) the two factors are
\[
 f(x,\omega)=\langle u(x),D_1 e(\omega)\rangle,\qquad
 f'(y,\omega)=\langle v(y),D_2 e(\omega)\rangle,\qquad
            D_d=T^{k_d-s}\otimes T^{k_d-s}.
\]
Each lies in \([0,1]\), by the two **actual positive** kernels of length \(k_d\) and the unit vector bound. The kernel \(d(x,y)\) of (191') is \(M(s)^2\mathbb E_\omega[f(x,\omega) f'(y,\omega)]\). Use \(D_1,D_2\), respectively, for the prices \(L_i,L'_j\) on the two legs. All estimates of (187')–(190') still hold. So does (192'), because \(D=D_1 (T^s\otimes T^s) D_2\) and (190') can take an extra contraction on its test vector.

Move the displacement in (193') out of the index by a spatial change of variables on the second list and its noises in the product reference. The only change is a relative translation by \(h\) on that list inside the kernel, hence a relative translation on the intermediate \(\omega\) in one of the two factors, with an immaterial convention of sign. The individual posteriors \(\mu,\nu\) at the product data and the prices used below now do not depend on \(h\). The four translated entries
\[
           g(h),\qquad g_i(h)/\sqrt{L_i},\qquad
           g'_j(h)/\sqrt{L'_j},\qquad
           g_{ij}(h)/\sqrt{L_i L'_j}                              \tag{196'}
\]
are products averaged as above. For example on the first leg use either \(\mu f\) or \(\mu(h_i f)/\sqrt{L_i}\), and similarly on the other. Take normalized derivatives zero at zero price, in which case the cost in (192') vanishes. Average also over common translations of the intermediate pair by any one coordinate circle, an exact symmetry of its measure. Thus on a coordinate line, including with the other two arguments fixed, (196') consists up to \(M(s)^2\) of the four integrals in (195') with \(t\) on the grid, where
\[
            A=\mu f,\quad a=\mu(h_i f)/\sqrt{L_i},\qquad
            B=\nu f',\quad b=\nu(h'_j f')/\sqrt{L'_j}
\]
are evaluated on the translated arguments. By (190') on both legs the real bounds in (195') hold with \(\gamma=1-\epsilon\), including for the pairs in which just one factor or neither is changed.

Here are compactness details for these claims in the limit. Even along sequences of **arbitrary** data and posterior values on a sequence realizing the thermal limits, the four entries in (196') have further uniform limits on the real grids. Indeed all four entries have the \(D\) representation on vectors of norm at most one by (188'). Each of the four intermediate factors just described has the analogous \(D_1\) or \(D_2\) representation. These statements hold uniformly in \(\omega\). On each tensor coordinate truncate to \(n(-\log\lambda)\le R\) for fixed \(R\) away from a limiting level. The norm error of the tensor operator with a translation is at most \(C e^{-c R}\) by the positive fractions of \(n\) in all these powers. The retained finite-dimensional translations have joint integer labels bounded at fixed \(R\), converging with their multiplicities by the cited results, using complex coordinates to diagonalize them. The sign of a label just depends on the convention of action. The tensor frequencies add. All scalar coefficients are bounded, and before damping the sum of their absolute values in a full such matrix element is at most one by Cauchy–Schwarz. This gives compactness and equicontinuity on the real grids in the limit, by diagonal extraction at increasing \(R\). In every such limit each factor has a bounded extension to a common strip in each coordinate. In fact the resulting frequencies are bounded by \(C(1+E+E')\) using D (1889) at the fixed section, and the limiting exponential damping is at least \(c(E+E')\) in the exponent in physical units. This proves the extension with a common bound also on a sufficiently small product strip. Modes outside each fixed cutoff were discarded only on the real grids **before** using this bound.

For the integral formula take a further limit of the joint laws of the four intermediate factors as functions of \(t\), for chosen fixed transverse arguments approached on the grid. For instance, interpolate linearly between grid values. The preceding uniform compactness puts them in one relatively compact set of continuous functions, and all limiting elements have the stated bounds. Probability measures there have a weakly convergent subsequence, by compactness or diagonal extraction on a countable dense family of continuous tests. Integration in \(t\) and translation of \(t\) then pass by equicontinuity. Complex evaluations on these limiting functions are measurable by their converging Fourier expansions. This proves the representations with the bounds needed for (195') on each line. One may absorb any given real center shift of the second factor into its definition. No uniform control of the mesh momentum as a function of a **growing** energy is being used.


### Derivatives after division by the data likelihood

**PROVED.** Denote a limiting quadruple (196') by \(g,\alpha,\beta',\xi\), and put
\[
             J(h)=\frac{(g\xi-\alpha\beta')^2}{g^3}
\]
at positive \(g\), zero at a zero. By (192') this function is bounded by \(C g^{1-4\epsilon}\). In particular the corresponding functions on the grids converge uniformly to \(J\) upon convergence of the quadruples. Fix a coordinate line and a real center. Write \(g_0\) for the value there, \(0\le g_0\le1\).

If \(g_0=0\), (195') makes \(g\) identically zero on this line by holomorphic uniqueness, so \(J\) is zero there. Otherwise let \(L=1+\log(1/g_0)\) and
\[
                         d=\frac{c}{L\log(2L)}
\]
for a sufficiently small fixed \(c>0\). On the complex disk of radius \(d\), (195') gives
\[
   |g|\le C g_0,\qquad |\alpha|+|\beta'|+|\xi|\le C g_0^{1-\epsilon}.
\]
Indeed use \(\gamma=1\) on the unchanged pair and note \(d\log(1/d)L\le C\). The factor \(M(s)^2\) and its reciprocal are bounded. On a disk of radius \(c' d\) one has \(|g|\ge g_0/2\) by the power series estimate with small \(c'\). On that disk the formula for \(J\) thus extends holomorphically, bounded by \(C g_0^{1-4\epsilon}\). The Cauchy bound for derivative \(j\ge1\) is at most
\[
                 C j!\,[C L\log(2L)]^j e^{-(1-4\epsilon)L} .
\]
This is bounded by (194') uniformly in \(L\ge1\). For example put \(L=j x\), use \(\log(2j x)\le \log(2j)+x\) and boundedness of \(x(1+x)e^{-(1-4\epsilon)x}\).

The resulting common Fourier bound follows by integrating by parts in the largest frequency coordinate and using \(j\) proportional to \(\sqrt{|k|/\log(2+|k|)}\) with a small proportionality constant. This argument applies to all limiting \(J\)'s. In particular the functions are jointly smooth by absolute convergence of the Fourier series with any polynomial weight. For uniqueness one may convolve with products of the usual nonnegative kernels \(N^{-1}|\sum_{j=0}^{N-1} e^{2\pi i j t}|^2\), which approximate the identity on continuous functions by the geometric sum formula.

Finally (193') is an integral of the corresponding grid functions \(J\) against a signed measure of bounded total variation. Indeed its weight against the product data law and \(da\,db\) is
\[
                 8 C_1 m^2\,\varphi_n(a,b)\,L_i L'_j ,
\]
restricted to the power square. Use independence, (189') and the translation orbits as in (192'). The family of possible grid integrands is asymptotically equicontinuous and bounded. Otherwise a violating sequence would have the converging quadruples just used, a contradiction. Interpolate on cubes and take further weak limits of the signed measures on the compact closure of this family, using the positive and negative parts. Each limit is supported on limiting \(J\)'s since the supports eventually lie in any neighborhood of the compact set of subsequential limits. Thus the ordinary integral profiles converge further, uniformly on the grid, and inherit (194') and the Fourier bound, by the same Fourier argument or by integration on that compact family. On averaging on the regular \(J_0^3\) grid, the only nonconstant Fourier terms that survive have all three indices divisible by \(J_0\). Summing the stated bound on them gives the error following (194'), decreasing its exponential constant. Rounding on the mesh before passage to the limit has vanishing effect by the uniform convergence and continuity. This proves the profile assertions.


## A one-link test with a nonnegative covariance and one common power

**PROVED below.** There is another way to attack the missing estimate. It changes the distribution of the data in (64) but uses **exactly the same posterior evaluations** as that formula. It will use a covariance to the first power with factor \(m\), in place of a square with factor \(m^2\). It can be taken at **one prescribed link**. The relevant law on the data involves a square root.

Reverse the face order on \(Y\), denoting the resulting list by \(Y^r\), so the face nearest \(X_0\) along the outer gap is the first. The common gauge may still be chosen on either face. Let \(p_a(z,z')\) be the ordinary joint Lebesgue density of the two observations of \(X,Y^r\) at the same power \(a\). Set
\[
  V(a)=\int\sqrt{p_a(z,z)}\,dz,\qquad
  d\omega_a(z)=V(a)^{-1}\sqrt{p_a(z,z)}\,dz .
\]
The conditional law given \((z,z)\) is defined by the everywhere positive likelihood. In (64) this means reversing the face order of the second data vector when undoing the convention. For **any one** fixed index \(i\) let
\[
  A_i(a,z)=\operatorname{Cov}\!\left(
         \operatorname{ReTr}X_i/2,\operatorname{ReTr}Y^r_i/2
                         \mid z,z\right).
\]
There are the following identities and bounds, with \(k=n/2-1\):
\[
\begin{split}
 A_i(a,z)&\ge0,\\
 J(b):=2\log V(b)&=4m\int_0^b\mathbb E_{\omega_a} A_i(a,z)\,da,    \tag{197'}\\
 B&\le J(2\beta)\le J(\infty)
      =2\log c-\log M(n)
      \le 2\log M(k)-\log M(n),                                  \tag{198'}\\
 c&=\langle w,Tw\rangle,\qquad w^2(x)=T^k(x,x).
\end{split}
\]
In particular there is **no** average over many displacements in the new test. The choice of the repeated index, including whether to use the lower or the upper face, is immaterial. With the earlier count in (148') we have
\[
  J(\infty)-J(2\beta)=O(1/n),\qquad
  J(2\beta)=2\log M(n/2)-\log M(n)+O(1/n).                         \tag{199'}
\]
The use of (199') does not identify \(B\) with the right side. Structurally the bound for \(B\) in (198') is an upper bound by an integral of ordinary tilted, time-reflected, one-link responses.

**CITED and PROVED from those inputs.** With the matched thermal assumptions, the test in the question is equivalent to
\[
           \sup_{u,p}\left\{\log p-\liminf_{\rm ord}
              4m\int_0^{2\beta}\mathbb E_{\omega_a} A_i(a,z)\,da
                     \right\}=\infty .                           \tag{200'}
\]
Sufficiency follows immediately from (198'). For necessity one can use the implication given in R 1630–1648, 1705–1737 and the fixed-aspect conclusion R 172–184, 190–195, 1763 on the resulting representative. Along it the upper bound in (198') tends at large physical \(u\) for each fixed aspect to \(\log r\) for the same finite \(r\). Thus the ordered lower limit can be made at most \(\log r+1\) at any chosen integer aspect, by taking \(u\) sufficiently large at that aspect. This use of the frozen reductions takes them as stated. It does not require that \(J(2\beta)-B\) tend to zero in the refining limit.

### A derivative of the diagonal integral

**PROVED.** Use \(s=k\) in the representation from (191'), so the middle contraction is the identity. This use needs no spectral truncation. With \(Y^r\) the two features are identical functions of their respective lists. Call the function \(U(x)=r(x_1)\otimes r(x_0)\). The single-step reference \(\rho\) is symmetric under interchanging the two faces by the density in (148'). Thus the two-list density relative to \(\rho\otimes\rho\) is
\[
                  C_1\langle U(x),U(y)\rangle,\qquad
                  C_1=c^2/M(n),\qquad \|U(x)\|=1 .               \tag{201'}
\]
The overlap is strictly positive, even with different lists. Here and below \(y\) incorporates the reversal. At each fixed mesh with \(k\) sufficiently large this overlap is bounded below by a positive mesh-dependent number by continuity and positivity of \(T^k\) on compact faces. There will be no estimate using the value of this lower bound.

Let \(q_a\) be the one-side data density for \(\rho\), \(\mu_z\) its posterior, and \(U_z=\mu_z U\). Directly
\[
   p_a(z,z')=C_1 q_a(z) q_a(z')\langle U_z,U_{z'}\rangle,
   \qquad V(a)=\sqrt{C_1}\,\mathbb E_{q_a}\|U_z\| .               \tag{202'}
\]
In particular \(V(0)=1\). Given the two equal data, for a real test \(f\) used on both lists, the covariance is
\[
  \frac{\|\mu_z(f U)\|^2}{\|U_z\|^2}
      -\frac{\langle \mu_z(fU),U_z\rangle^2}{\|U_z\|^4}
   =\frac{\|(1-\Pi_z)\mu_z(fU)\|^2}{\|U_z\|^2},                   \tag{203'}
\]
where \(\Pi_z\) is orthogonal projection onto \(U_z\). This proves nonnegativity and in fact gives a positive semidefinite matrix for a list of tests. It holds at each individual \(z\).

Use (186')'s differentiation proof with the convex function \(\|\mu_z U\|\). The lower bound just mentioned makes this legitimate at fixed mesh. The switch to natural observation coordinate \(a x+\sqrt a G\) leaves the diagonal integral and the corresponding expectations unchanged by the ordinary Jacobian. In a direction \(h_i\mu_z\) the second variation of the norm is
\[
  \frac{\|(1-\Pi_z)\mu_z(h_i U)\|^2}{\|U_z\|}
            =\|U_z\|\cdot\operatorname{Cov}(x_i,y_i\mid z,z)
\]
for that real coordinate. Multiply by \(\sqrt{C_1}\) and divide by \(V(a)\) to obtain
\[
            2\,\partial_a\log V(a)
                 =\sum_{i=1}^{4m}\mathbb E_{\omega_a}
                           \operatorname{Cov}(x_i,y_i\mid z,z).
\]
All terms are equal. Indeed simultaneous spatial translations, permutations of axes and reversal of both step orders preserve the calculation. Reversing both orders interchanges the two joining factors, and the temporal-gauge representative can be changed by a common site action at each step. At a given link simultaneous site gauges on both lists transform its quaternion by arbitrary left and right multiplications and act orthogonally on the other data. This preserves the equality of the readings, the diagonal weight and conditional formulas with transformed tests. In particular each real coordinate has the same expectation as the scalar one. This proves (197'), by integration from zero using continuity at zero. The normalization by \(4m\) counts real coordinates.

For the upper comparison of information, the Gram formula bounds \(p_a(z,z')\) by the product of the two square roots of the diagonal. Therefore the divergence to \(\omega_a\otimes\omega_a\) is at most \(2\log V(a)\), and dominates information. Apply the supplied \(B\) identity at the endpoint. By (202'), \(V(a)\le\sqrt{C_1}\) and the limit is equality. Indeed the unit vector \(U(x)\) at a fixed mesh has predictions from the observed list converging in mean square as \(a\to\infty\), by continuity on the compact signal space and vanishing noise in the divided readings. One can project back to individual unit spheres, with any convention at zero. Thus \(\mathbb E\|U_z\|^2\to1\), and \(\|U_z\|\le1\). This proves (198').

Finally \(1-\mathbb E\|U_z\|\le\mathbb E[1-\|U_z\|^2]\) is at most the mean squared error of any prediction of \(U\). Use the tensor square of the unit-ball prediction from (148')–(149') at full power on the two faces. The norm of a tensor difference is at most the sum of the two vector errors here. This gives \(O(1/n)\), and (199') follows using \(M(n/2)\le c\le M(k)=M(n/2)+O(1/n)\) after (13). More generally, at the reduced endpoint in (147') we get
\[
       4m\int_{2\beta(1-\delta_n)}^\infty
               \mathbb E_{\omega_a}A_i(a,z)\,da
                 \le n^{-(1-\sqrt\lambda)^2+o(1)} .               \tag{204'}
\]
This is the diagonal test's own high-power comparison.


### A bound by the ordinary small-power corner

**PROVED.** Let \(I_a\) denote information for two ordinary lists at equal power \(a\). With (181'), for every \(\epsilon>0\) sufficiently small,
\[
                  I_a\le J(a)\le C_\epsilon I_a^{1/2-\epsilon}.
                                                                    \tag{205'}
\]
The constant in the upper bound is at fixed physical shape, uniform in \(a\). In particular (144') gives
\[
                 4m\int_0^{a_*}\mathbb E_{\omega_a} A_i(a,z)\,da
                                  \le n^{-5+o(1)}                \tag{206'}
\]
with all the hypotheses there. This is a bound on the power **integral** under the common-data laws. Drawing two equal data lists is a singular operation on the original output distribution, so a pointwise application of (144') to the new readings would not suffice.

For the proof take \(s=\lfloor k/2\rfloor\) as in (191'). After reversing faces, with \(q\) the output law of this reference,
\[
          \frac{p_a(z,z')}{q(z)q(z')}=\langle v(z),v(z')\rangle ,
          \qquad v(z)=\sqrt{C_1}\,D^{1/2}\mu_z u .
\]
Put \(e=\mathbb E_q v,\ h(z)=\langle e,v(z)\rangle,\ w(z)=v(z)-h(z)e\). Then \(e\) is unit, \(h\) is the marginal density relative to \(q\), and \(V(a)=\mathbb E_q\|v\|\). Write
\[
                S=\mathbb E_q\frac{w\otimes w}{\|v\|}
\]
as a nonnegative operator, with zero at a zero vector. By the Hellinger bound for divergence in the proof of (37),
\[
                     I_a\ge \tfrac14\,{\rm Tr}\,S^2,\qquad
        V(a)-1=\mathbb E_q\frac{\|w\|^2}{\|v\|+h}
                                      \le {\rm Tr}\,S .
\]
Indeed the joint density minus the product of the marginals is \(\langle w,w'\rangle\), and the square of the sum of the two density square roots is at most \(4\|v\|\|v'\|\). To truncate at \(0<t\le1\), use the span of \(e\) and eigenvectors of \(D^{1/2}\) of eigenvalue \(\ge t\). Its dimension is at most \(C_\alpha t^{-\alpha}\) for every fixed \(\alpha>0\) by (181'). The norm of the discarded part of \(w\) is at most \(C t\), and also at most \(\|v\|\). Thus
\[
             {\rm Tr}\,S\le C_\alpha t^{-\alpha/2}\sqrt{I_a}+Ct .
\]
Take \(t=\sqrt{I_a}\) for \(0<I_a\le1\) and small \(\alpha\), or send \(t\downarrow0\) if \(I_a=0\). For \(I_a>1\) use the earlier count. This proves (205').

### Permitting an arbitrary path of powers

**PROVED.** Assign the same observation scheme on the two sides with reversal, but allow a distinct power for each coordinate, possibly zero. For the corresponding \(V\) one has
\[
         2\,d\log V
            =\sum_i \mathbb E_\omega
                         \operatorname{Cov}(x_i,y_i\mid z,z)\,da_i .
                                                                    \tag{207'}
\]
One may instead use one power per quaternion, summing its four terms. To prove this without constancy of the squared signal in a single coordinate, first take other observations fixed and augment them with an independent infinitesimal reading of that coordinate. Equivalently its natural parameter is a scalar \(z_i\) with likelihood
\(\exp[z_i x_i-a_i x_i^2/2]\) relative to the law of a Gaussian of variance \(a_i\). The posterior derivative in \(z_i\) is unchanged and the extra derivative in \(a_i\) is \(-\frac12(x_i^2-\mu x_i^2)\mu\). It cancels the corresponding term left by the one-coordinate version of (186'). This proves (207') for positive powers. The endpoint derivatives from the right at zero follow by continuity and bounded tests, using (202') at fixed mesh with its strictly positive bound. The same statement holds for any bounded real signal functions used in the same order on both sides, by the identical argument. Thus one may reveal a subset first, spend arbitrary power on that subset, and continue with the others. All increasing paths have nonnegative charges, and between fixed endpoints the total is path independent. In particular if a scheme already attains \(J(\infty)-o(1)\), the entire response still to come along any ordered completion is \(o(1)\).


## An infrared lower bound with an energy threshold

**PROVED below from the cited field and thermal inputs.** There is a restriction on where (65) could succeed, even without assuming the thermal test succeeds or that there is a mass gap. Use \(L\) for physical spatial side and \(t\) for physical time here. We first work on one matched thermal representative with the local list construction in D. Let the spatial sections tend to infinity and take a ground-table limit \(S\) as specified below. Write
\[
       \Delta_S=\inf\operatorname{spec}
           \big(H_S|_{(\ker H_S)^\perp}\big)
\]
in the **cyclic reconstruction of that table**. This is finite and may be zero. For each \(\Delta'>\Delta_S\) there is a \(c>0\) such that on all sufficiently large sections of that sequence
\[
       \boxed{\qquad
       \log M(t;{\bf L})\ \ge\ c\,\operatorname{vol}({\bf L})\,
                             e^{-\Delta' t}\qquad(t>0).
             \qquad}                                              \tag{208'}
\]
Here \(c\) can depend on the table, sequence and \(\Delta'\). The time may even depend on the section, on the limiting lists. In particular, in the notation of R 96–101, 1484–1493,
\[
    f(t)=t p_1(t)>0,\qquad
        \limsup_{t\to\infty} -t^{-1}\log f(t)\le \Delta_S          \tag{209'}
\]
for **every** such table on this representative. In case \(\Delta_S=0\) the limit on the left exists and is zero by \(f(t)\le C/t\). The conclusion (209') does not assume R's success hypothesis in (53).

For cubes of one representative, without a preselected ground limit, we obtain for some finite \(C\) and \(c>0\), independent of \(u,p\),
\[
       \boxed{\qquad
              \liminf B(u,p)\ \ge\ c(pu)^3 e^{-C u}
                       \qquad (pu\ge L_0).
                \qquad}                                          \tag{210'}
\]
Here the lower limit uses the same representative. The bound also holds with common constants for an ordered family admitting the common compactness and field extraction stated below. Consequently one cannot keep time in a compact interval of \((0,\infty)\) and use larger and larger \(p\) for the required improvement. At the large-time end, a sequence beating \(\log p\) must satisfy
\(C u\ge3\log(pu)-\log\log p+O(1)\)
there. Along a converging ground sequence one can use **every** \(C>\Delta_S\) eventually, with constants depending on \(C\). In particular with a gapless ground limit this forces \(u/\log p\to\infty\) on a successful sequence with \(pu\to\infty\).

The mechanism is an entropy bound for dilute local rotations, with a logarithmic gain in the dilution. It uses the common ground law and commutation at spacelike separation. The conditional variances entering the entropy are bounded below by a local commutator even for an entangled ground vector. The ratio of the second and first spectral moments sets the exponential cost. There is no assertion that disjoint sites have an independent ground distribution.

### The entropy lemma

**PROVED.** Let \(H\ge0\) have finite heat traces and nonempty ground space of finite rank, and write \(\omega\) for the normalized ground trace. Take \(N\) Hermitian contractions \(G_j\) with bounded commutators \(B_j=i[H,G_j]\), \(\|B_j\|\le b\). Require that the \(G_j\)'s preserve the domain of \(H\), and \([G_j,G_k]=[B_j,G_k]=0\) for \(j\ne k\). Suppose for all \(j\)
\[
          w=\omega(G_j H G_j)>0,\qquad
          z=\omega(B_j^2)=\omega(G_j H^2 G_j)
\]
are common, where the last expression uses the quadratic form. Put \(v=w^2/z,\ R=z/w\). Then \(0<v\le1,\ b\ge w\) by Schwarz. With a numerical \(c>0\),
\[
             \log{\rm Tr}\, e^{-tH}
                    \ge c\,N\, v\, (w/b)\,e^{-tR}
                           \qquad (t>0).                          \tag{211'}
\]

Here is the entropy argument including the inequality used for a mixture. For a unit ground vector \(\psi\) let \(X_j\) have the joint classical law of the commuting \(G_j\)'s in \(\psi\). Apply independently at all the sites the rotations \(e^{i\theta G_j},e^{-i\theta G_j}\) with equal probabilities, \(0<\theta<1/2\). The resulting mixture \(\rho_\psi\) of pure states has the same nonzero eigenvalues as
\[
 \tau_\psi=\mathbb E_\psi\bigotimes_{j=1}^N
                      |q(X_j)\rangle\langle q(X_j)|,\qquad
             q(x)=2^{-1/2}(e^{i\theta x},e^{-i\theta x}) .
\]
Indeed the matrix of overlaps of the rotated vectors divided by \(2^N\) is this matrix up to transposition, by commutativity. Use the two orders of multiplying the matrix with those normalized columns by its adjoint. In particular this calculation of the entropy is finite dimensional.

Write \(S(\rho)=-{\rm Tr}\rho\log\rho\) with zeros counted by continuity. Then
\[
 S(\tau_\psi)\ \ge\ \sum_{j=1}^N\mathbb E_\psi S
       \left(\mathbb E_\psi[\,|q(X_j)\rangle\langle q(X_j)|
                    \mid X_1,\ldots,X_{j-1}]\right).              \tag{212'}
\]
For completeness, the finite-matrix conditional entropy \(S(\rho_{AB})-S(\rho_A)\) is concave. To see this for positive definite matrices first, on Hilbert–Schmidt matrices write \(L_Y,R_X\) for left and right multiplication. Then
\[
 {\rm Tr}\,X(\log X-\log Y)=
  \int_0^\infty\!\!
    \left(\langle X,(L_Y+s R_X)^{-1}X\rangle_{\rm HS}
                   -\frac{{\rm Tr}X}{1+s}\right)\,ds .
\]
Expand in matrix units with left basis an eigenbasis of \(Y\), right basis one of \(X\), and integrate the scalar reciprocal difference. The first term is jointly convex by maximizing
\(2\operatorname{Re}\langle X,Q\rangle-\langle Q,(L_Y+s R_X)Q\rangle\)
over \(Q\). Take \(X=\rho_{AB},Y=\rho_A\otimes1\), change sign and use continuity of the entropy up to the boundary. Concavity for integrals follows by finite approximation in finite dimension. For the increment of entropy on adding qubit \(j\), condition the displayed mixture on the preceding \(X\)'s. The earlier factors are then a fixed pure product and the last is the indicated conditional average. Concavity proves (212') by summation.

For any law of \(X\) in \([-1,1]\) the determinant of its averaged qubit is
\(\frac12\mathbb E\sin^2(\theta(X-X'))\)
with independent copy \(X'\). This follows from \(1-|\langle q(x),q(y)\rangle|^2=\sin^2(\theta(x-y))\). The smaller eigenvalue is at least this determinant and at most \(\theta^2\) by testing against \(2^{-1/2}(1,-1)\). The entropy is therefore at least
\[
           (1-C\eta)\eta\log(1/\eta)\operatorname{Var}(X),
                                \qquad \eta=\theta^2 ,
\]
by the sine expansion with a uniform remainder. The same bound holds for each conditional average. With \(A_j\) the conditional mean of \(G_j\) as a bounded Borel function of the preceding operators in the vector state, \([A_j,B_j]=0\). Thus
\[
     w_{j,\psi}:=\langle G_j\psi,H G_j\psi\rangle
        =\tfrac12|\langle\psi,i[G_j-A_j,B_j]\psi\rangle|
        \le \|(G_j-A_j)\psi\|\ \|B_j\psi\|.
\]
The first norm squared is precisely the mean conditional variance. Average over an orthonormal ground basis and apply Schwarz to the product. The averaged mean conditional variance is at least \(v\) for every \(j\). This is the step that prevents loss of the entropy gain when previous sites have supplied information.

For the energy, the increment of the conjugated \(H\) under a rotation at \(j\) is bounded and commutes with all the rotations on other sites. Indeed integrate the conjugations of \(B_j\) in the rotation angle, with the corresponding sign. All formulas on the domain follow by the exponential series in the graph norm using the bounded commutator. Thus increments add exactly. Averaging the two signs gives for each \(j\) in state \(\psi\)
\[
               \eta w_{j,\psi}+O(b\eta^2).
\]
The quadratic term is the expectation of
\(G_j H G_j-(G_j^2 H+H G_j^2)/2\).
In the expansion from the first commutator, each further commutation costs at most two in operator norm, proving the uniform remainder.

For any finite-rank state of finite energy,
\(\log {\rm Tr}\,e^{-tH}\ge S(\rho)-t{\rm Tr}H\rho\).
Indeed in an eigenbasis of the state use Jensen on the spectral exponentials for each occupied vector and then the scalar log-sum inequality. Apply this separately to each \(\rho_\psi\) and average over the chosen ground basis. The result is
\[
    \log {\rm Tr}\,e^{-tH}
        \ge N\eta\big[(1-C\eta)v\log(1/\eta)-tw-Ctb\eta\big].
\]
Choose \(\eta=c_0(w/b)e^{-tR}\) with \(c_0\) a sufficiently small numerical constant. Dividing the bracket by \(v\), the main difference is \(\log(b/(c_0 w))\). The two errors are bounded by \(C\eta\log(1/\eta)+ C c_0 tR e^{-tR}\). These are uniformly small, so (211') follows. This argument also works for a ground eigenspace of rank one. No classical distinguishability assumption about the rotated vectors was made.


### Preparing a local rotation at a prescribed positive energy

**CITED — inputs, all from the unrefereed D.** Use the choices of D 18022–18026 and §§526, 533, 535 and 538. For fixed spatial sections with sufficiently large sides, use the list of D 31741–31749 (Theorem 961), including its ground state \(\omega_{\bf L}\), the polynomial bounds uniform in those sections, and the common finite speed for commutation on the power domain. The ground tables and expanding limits are as in D 31612–31619. On an expanding sequence one can pass further to a common table \(S\) with the cyclic reconstruction, the phase decomposition and nonempty positive spectrum, as in D 31542–31563 and 34432–34458. In particular the squared vacuum matrix elements of any fixed compact smooth real-time field polynomial tested by a continuous energy function vanishing at infinity converge from the mixed ground lists, as in the common-polynomial argument of D 34439–34448. We use that argument also for polynomials with adjoints and sums. Nonempty positive spectrum in the mixture follows as well from the phase conclusion of D 31549–31562, since if all positive-energy polynomial readings vanished then they would vanish almost everywhere in the phases, using countable dense tests and cyclicity. For the local algebras use D 34198–34235 (Theorem 1034 and Corollary 1035) on the lists. For \(\operatorname{vol}({\bf L})^{-1}\log M(t;{\bf L})\to t p_1(t)\) use R 83–103 or D 32650–32683. No matching between different physical temperatures is done by changing the couplings.

**PROVED from these inputs.** Suppose \(\Delta'>\Delta_S\). In a compact interval in \((0,\Delta')\) some vector made by a compactly smeared polynomial on the cyclic vector has a nonzero spectral projection. Indeed take such an interval with nonzero projection, using the definition of the positive threshold, and use cyclicity, cutting Schwartz tests off by approximation. At least one Hermitian part of a polynomial works by linearity. Fix a Hermitian polynomial \(F\) so obtained. We may use smooth separately smeared factors and finite sums since their span is dense. Choose a real even smooth function \(b(E)\) supported strictly inside \(\{0<|E|<\Delta'\}\), nonzero on a part of that positive signal. A time smearing with multiplier \(b\) would produce on the limiting ground
\[
  w_*=\langle F\Omega_S,H_S b(H_S)^2 F\Omega_S\rangle>0,\qquad
  z_*=\|H_S b(H_S) F\Omega_S\|^2<\Delta' w_* .
\]
Here the first expression is understood as a spectral integral.

We need bounded operations of fixed spatial and temporal extent on the lists. First approximate the inverse Fourier transform of \(b\) by a smooth **real** time test \(f\) of compact support, cutting off at large radius. The error in \((1+|E|)\widehat f(E)\) relative to \((1+|E|)b(E)\) tends uniformly to zero by Fourier integration and one derivative. The sign convention is \(\widehat f(E)=\int f(s)e^{isE}\,ds\). Both strict inequalities above persist with \(|\widehat f|^2\), also on the mixed list readings for all sufficiently large sections on the sequence, with a fixed positive margin by the cited polynomial convergence.

Next let \(X\) be the closure of \(F\) on the power domain of such a list. It is symmetric and affiliated with the bounded algebra of a fixed slightly larger region. Here one can include the fixed polynomial and its time translates among the letters of D 34200–34221. They and their adjoints are continuous on the power domain with polynomial losses, and commute there at the required separations by the product rule. Use
\[
                 C_\lambda=X(1+\lambda X^* X)^{-1},\qquad
                 A_\lambda=(C_\lambda+C_\lambda^*)/2 .
\]
These operators belong to that algebra by affiliation and polar decomposition, with norm at most \(1/(2\sqrt\lambda)\). On **every** unit ground vector \(\psi\), \(A_\lambda\psi-F\psi\) has norm at most \(C_F\lambda\) uniformly in the list. In fact on the power domain \(X,X^*\) both act by the given polynomial and preserve that domain. For the adjoint use \(C_\lambda^*\psi=(1+\lambda X^*X)^{-1}X^*\psi\). For \(C_\lambda\) itself use \(\|X\eta\|=\|(X^*X)^{1/2}\eta\|\) in the spectral theorem. Both errors are bounded by \(\lambda\|F^3\psi\|\), uniformly bounded after division by \(\lambda\) by the polynomial estimates. This argument does not presume self-adjointness of the original symmetric field.

Consequently the Hermitian operator
\[
                     G=c_\lambda\int f(s)
                           e^{isH}A_\lambda e^{-isH}\,ds
\]
has the required \(w\ge c_1>0,\ z/w<\Delta'\) by choosing \(\lambda>0\) sufficiently small once. Indeed on the ground before the common rescaling the vector is \(\widehat f(H)A_\lambda\psi\) and the two moment tests have bounded multipliers. Choose the constant \(c_\lambda>0\) small enough for contraction. Time translation of the smooth kernel shows \([H,G]\) bounded by a fixed \(b\), with the domain preservation by differentiating on domain vectors and using self-adjointness of \(H\). Its commutator is localized in the same enlarged region by differentiation of the kernel. Translation of the entire prescription in space gives the same moment values by invariance of the normalized ground trace.

On any sufficiently large rectangular section we can place \(N\ge c_2\operatorname{vol}({\bf L})\) translates with the commutations in (211'), by spacing them a fixed distance apart in the periodic maximum metric, using the fixed support and the common propagation speed. The bound \(v=w^2/z\ge c_1/\Delta'\) and (211') now prove (208'). Opening space at each fixed \(t\) and then taking \(t\to\infty\) gives (209'), since \(\Delta'\) is arbitrary. The upper bound \(t p_1(t)\le C/t\) for large \(t\) follows from R 116–121 by opening the spectators.

**PROVED — uniformity in (210').** If no such constants worked on the representative, take sections with \(L\ge j\) and times \(u>0,\ L=pu\) violating the lower bound for \(\log M\) with \(c=1/j,\ C=j\). Pass further in the common compactness above. The resulting \(S\) has some **finite** \(\Delta_S\), and (208') at a fixed larger \(\Delta'\) contradicts every sufficiently late violation. Now use the supplied lower bound of (66). This is a bound for all the indicated fixed shapes after taking the refining limits, **not** an estimate at arbitrary joint growing volume and mesh. The identical contradiction allows a family of different representatives if every such sequence admits this common list and ground extraction with the cited bounds. More explicitly, one can choose each offending limiting section first, take its whole list and its field operators there, and take the ground limit of those sections. This requires uniformity of the fixed-support bounds and the ground extraction across those choices. Without this clause the assertion is on a single representative.

If a numerical exponent is important, the statement for each converging ground sequence is stronger than the contradiction argument. For example if the upper exponential rate on the left in (209') is \(d>0\), **every such ground reconstruction** has positive spectrum starting at or above \(d\). This inference uses polynomial vectors in the entire cyclic space. The result does not assert that the thermal list has no additional low states invisible to those vectors.

**ARGUED — limitation of the lower bound.** At \(u\) much larger than \(\log p\), the right side of (210') can be smaller than one. Even the gapless version of (208') allows positive \(c_{\Delta'}\) tending arbitrarily fast to zero with \(\Delta'\). This argument gives neither a contradiction to (200') nor its upper bound.


## What a prescribed pair sees, including a lower bound

**PROVED below.** There is a positive matrix behind (65) on **ordinary independent powers and ordinary random data**. One must weight the covariance to see this positivity. It ties the full-power estimates above together. In particular it gives a lower bound at a prescribed displacement zero, with no spatial average, and a continuation property at every displacement. Its trace is exactly a Stieltjes integral for (197').

Use the same ordering \(X,Y^r\) as for (197'). For a measurable \(0\le f(a)\le1\) on \([0,2\beta]\), possibly depending on the mesh, put
\[
 \begin{split}
 P_{ij}&=8m^2\int\!\!\int f(a)f(b)
               \mathbb E_{\rm true} C_{ij}(a,b)^2\,da\,db,\\
 S&=\int f(a)\,dV(a).
 \end{split}                                                       \tag{213'}
\]
The integrals are on this interval. Use \(i,j\) for link indices and the specified scalar coordinate in each. In particular for \(f=1\) the average of \(P_{ij}\) over all pairs is exactly (65). Both channel data sets in \(P_{ij}\) are drawn in the original experiment. In \(S\), \(V\) is the diagonal integral, with \(S=V(2\beta)-1\) when \(f=1\).

For every \(\epsilon>0\) sufficiently small take a sufficiently small fixed \(\eta>0\), and write
\[
                          H=1+\log M(\lfloor\eta n\rfloor).
\]
Constants in this section may depend on \(\epsilon\), with \(\eta\) chosen accordingly. The statements with \(H\) before passage to limits are finite-mesh ones for sufficiently large \(n\). Use \(H\) only where the count is finite. Constants such as \(e^{CH}\) below allow fixed numerical factors by increasing \(C\).

There is a real positive semidefinite matrix \(W_{ij}\) with nonnegative entries and equal diagonal, such that
\[
 \begin{split}
    W_{ij}\le P_{ij}&\le e^{CH} W_{ij}^{\,1/4-\epsilon},\\
    \boxed{\qquad P_{ii}\ge W_{ii}&\ge e^{-CH}\min(1,S)^{2+\epsilon}.\qquad}
 \end{split}                                                       \tag{214'}
\]
In the last inequality the power 2 in the limit of these estimates comes from a **square of an integral**, not a fourth power. In particular the last bound holds with \(S\) replaced by \(e^{B/2}-1\) for \(f=1\). The entries \(W_{ij}\) use both powers over the full interval just as in (213').

### The matrix and its trace

**PROVED.** Use (191') with \(s=\lfloor k/2\rfloor,\ k=n/2-1\), reversing the second step. With all notation on one side, set
\[
 v=\sqrt{C_1}D^{1/2}\mu u,\qquad b_i=\sqrt{C_1}D^{1/2}\mu(h_i u),
 \qquad dR_i=m f(a)\,
        \frac{(v\wedge b_i)\otimes(v\wedge b_i)}{\|v\|^3}\,
                                      q_a(z)\,dz\,da .           \tag{215'}
\]
Here \(q_a\) is the data law from the reference, \(\otimes\) on the numerator denotes a rank-one operator, and the exterior product has inner product given by the two-by-two determinant. For example it can be realized by the antisymmetrized tensor divided by \(\sqrt 2\). Use \(R_i=\int dR_i\). Define
\[
            W_{ij}=8{\rm Tr}(R_i R_j),\qquad
                 {\rm Tr}\,R_i=S/2 .                             \tag{216'}
\]
For the trace equality, the data density in (197') is \(q_a\|v\|/V(a)\), and (203') with this Gram representation gives \(A_i=\|v\wedge b_i\|^2/\|v\|^4\). This expression follows also directly by dividing the Gram entries of the posterior, since subtracting \(\mu x_i\) has no effect on a covariance. Hence the asserted equality is precisely (197'). It proves trace integrability, including for the other three coordinates by the same site action. All \(R_i\) are conjugate by orthogonal maps, using also the tensor swap for the two faces. Thus the Hilbert–Schmidt Gram matrix in (216') has the stated positivity and symmetry properties.

With independent reference observations and primes on the second feature, write \(g=\langle v,v'\rangle/C_1\in[0,1]\). Then
\[
 \mathbb E_{\rm true} C_{ij}^2
    =\mathbb E_{q_a\otimes q_b}
      \frac{\langle v\wedge b_i,v'\wedge b'_j\rangle^2}
                     {\langle v,v'\rangle^3}.                   \tag{217'}
\]
Indeed the likelihood ratio contributing one numerator factor is \(\langle v,v'\rangle\), and the covariance numerator is the determinant with these four vectors. All displayed quotients are well defined by positive kernels at the given mesh. Replacing \(\langle v,v'\rangle\) in the denominator by \(\|v\|\|v'\|\) gives exactly \(W_{ij}\) after integration, proving the lower comparison. It would be incorrect to do the replacement in the other direction.

For the upper bound fix \(0<e<1/10\), to be decreased in terms of \(\epsilon\). Use (188')–(192') with exponent \(e\). Their constants in the integrated estimates are bounded by \(\exp(CH)\). Indeed \(C_1\le M(s)^2\), and \({\rm Tr}\,D^\zeta\le\exp(2H)\) with \(\zeta<e/5\) fixed and \(\eta\) small enough. In (189') the cost is bounded by a numerical constant plus a constant times
\(\sum_j (1+j)2^{-2ej}(\exp(2H)2^{\zeta j})^5\).
In (190') the constants are absolute for fixed \(e\), since the rank factors are already included. Thus
\[
             m\int\mathbb E_{q_a} L_i\,da\le\exp(CH).
\]
On \(g\ge d\) the loss comparing (217') with (216') is at most \(d^{-3}\), since \(\|v\|,\|v'\|\le\sqrt{C_1}\). On \(g<d\) apply (192') with independence, obtaining
\[
                     P_{ij}\le d^{-3} W_{ij}+\exp(CH)d^{1-4e}.
\]
For \(0<W_{ij}<1\) take \(d=W_{ij}^{1/(4-4e)}\). For \(W_{ij}=0\) send \(d\) to zero. For larger values use the full (192') estimate. Since \((1-4e)/(4-4e)\to1/4\), this proves the upper comparison in (214').

### Retaining the trace with a controlled rank

**PROVED.** Put \(a_0=\|v\|/\sqrt{C_1}\). The two equal-data estimates \(\|b_i\|\le\sqrt{C_1 L_i}\) and
\[
              \|b_i\|^2\le C C_1 L_i\,a_0^{\,2(1-e)^2}             \tag{218'}
\]
follow from (188') and the mixed-numerator estimate preceding (192'), respectively, setting the two posteriors equal and using the same index. In particular the trace density in (215'), after removal of \(m f q_a\), is at most \(C\sqrt{C_1}\,L_i a_0^{1-4e}\). This applies pointwise at equal data, independently of their probability of occurring together. The total trace with \(a_0<d\) is at most \(\exp(CH)d^{1-4e}\).

Let \(P\) project on the eigenvalues of \(D^{1/2}\) at least \(d^3\) for \(0<d\le1\), and \(\mathcal P\) be its exterior square. The omitted parts of \(v,b_i\) have norms at most \(\sqrt{C_1}d^3\), \(\sqrt{C_1}d^3\sqrt{L_i}\), respectively. The omitted part of their wedge is bounded by \(2 C_1 d^3\sqrt{L_i}\) by bilinearity. Hence the omitted trace on \(a_0\ge d\) costs at most \(\exp(CH)d^3\). In particular for any fixed \(\nu>0\), reducing \(\eta\) if necessary so \({\rm Tr}\,D^{\nu/12}\le\exp(2H)\), we have
\[
 \operatorname{rank}{\cal P}\le\exp(4H)d^{-\nu},\qquad
           {\rm Tr}((1-\mathcal P)R_i)\le\exp(CH)d^{1-4e}.         \tag{219'}
\]
Choose \(d=(\exp(-C' H)\min(1,S))^{1/(1-4e)}\) with \(C'\) large if \(S>0\). The retained trace is at least \(S/4\). By Schwarz,
\({\rm Tr}\,R_i^2\ge({\rm Tr}\,\mathcal P R_i)^2/\operatorname{rank}\mathcal P\).
Take \(\nu\le\epsilon(1-4e)\). This proves the last part of (214'), trivially also for \(S=0\). Finally \(V(2\beta)\ge e^{B/2}\) by (198').

**PROVED — common vanishing test.** At fixed shape with (181'), for any choices of the sets of powers in the form \(f(a)f(b)\) as in (213'), the following three quantities tend to zero together on any subsequence:
\[
                   P_{ii},\qquad \max_{ij}P_{ij},\qquad
                              \int f\,dV .
\]
Indeed \(W_{ij}\le W_{ii}\) and \(W_{ii}\le 8({\rm Tr}\,R_i)^2\). Use (214') and (216'). In particular one **actual** covariance pair at the origin on opposite steps suffices for this question of vanishing. The lower bound does not use the probability of finding the two independently chosen spatial locations equal, which by itself would lose a volume factor.


### An analytic lower profile and its zero set

**PROVED with the thermal momentum inputs of (193').** Use heat bounds with \(H\) now taken on the limiting lists at \(\eta u\), or use a uniform upper bound on the refining \(H\)'s above. Take \(\eta\) small and fixed throughout. Use
\[
               L=pu,\qquad L\kappa(\delta_0 L;L,L)\le C H .
                                                                    \tag{220'}
\]
Here \(\delta_0\) is from D (1889). The bound follows from R 83–89 at \(t_0=\eta u<\delta_0 L\), by \((L-t_0)\kappa(t_0;L,L)\le\log M(t_0;L^3)\), if these times are in range. Otherwise one may just add \(L\kappa(\delta_0 L;L,L)\) to \(H\). In applications below \(u\) will be sufficiently large for the stated range.

On any extraction giving profiles \(P(h)\) of (213') for given ordered link types there is a further one giving profiles \(W(h)\) of (216') with the pointwise bounds (214'). They are real analytic on \(\mathbb T^3\), with
\[
              |\widehat W(k)|\le\exp(CH-c|k|/p).
                                                                    \tag{221'}
\]
For equal types under the face reversal these Fourier coefficients are **nonnegative**. In particular a profile \(P(h)\) for the same type is either identically zero or is strictly positive at \(h=0\) and almost everywhere. The first alternative for one such type implies the same for all 36 profiles. For differing types zero on a positive-measure set still implies that entire profile is zero.

For the proof, translations act on (215') by simultaneous orthogonal conjugation through the exterior square, since the signal indices and data are translated together. Cut \(R_i\) down to \({\cal P}R_i{\cal P}\) as in (219'). The Hilbert–Schmidt error is at most \(2({\rm Tr} R_i\,{\rm Tr}((1-\mathcal P)R_i))^{1/2}\) by factoring through \(R_i^{1/2}\). Thus the functions of relative translation have uniform approximation error \(\le\exp(CH)d^c\). The retained modes have \(u E\le C\log(1/d)\) in each copy of \(T\) and therefore limiting frequency at most \(C(H+p\log(1/d))\), also on the exterior square and in the conjugation action. For an endpoint eigenvalue one can use a slightly larger fixed cutoff away from the limiting energies, keeping this upper bound with an added \(C p\). This follows from the cited tightness and (1889), as in (196'). For each fixed cutoff these translations thus give trigonometric polynomials on the grids with bounded coefficients and bounded frequencies on the tail. Take further limits by diagonal extraction as \(d\downarrow0\). The uniform approximations prove compactness and the Fourier tail by taking \(\log(1/d)\) a sufficiently small constant times \(|k|/p\) for \(|k|\ge C(H+p)\). For the other frequencies use \(|W|\le 8({\rm Tr}\,R_i)^2\le\exp(CH)\), increasing \(C\) in (221'). For equal types the Fourier coefficients are nonnegative even on the grids since the function is the autocorrelation of one vector in the Hilbert–Schmidt representation. More explicitly the discrete Fourier average of the unitary conjugations with the selected character is an orthogonal projection by the group law.

This proves real analyticity by absolute convergence on a complex neighborhood. A real analytic function zero on a set of positive measure on this torus vanishes identically by one-variable uniqueness and repeated Fubini. Since (214') passes to the uniform limits it gives equality of the two zero sets for each type pair. The assertions for equal types follow from (214')–(216'). In particular, for full powers on a fixed shape admitting (210') and (220'), \(L\ge L_0\), **each** same-type profile is positive at zero and almost everywhere. No lower bound on the proportion of useful data values for an individual power is implied.


## Uniform cost of a spatial peak

**PROVED below under (220') and the profile inputs.** Here is a complementary bound in which a large early heat count enters **logarithmically**. It applies to every limiting profile in (193') with \(0\le\varphi_n\le1\), including nonproduct regions of the power square. In the following formulas \(H\) always includes the one as above. For \(0<\delta\le1\) put
\[
     L_* = H+\log(1/\delta),\qquad
                N_* = p L_* \log^2(2 L_*) .
\]
For every such profile and each coordinate line, with the other two coordinates fixed arbitrarily,
\[
        \int_{\mathbb T}|\partial_d P|\,dh_d
                      \le C N_*\left(\int_{\mathbb T}P\,dh_d+\delta\right).
                                                                    \tag{222'}
\]
In particular with \(\bar P\) the full spatial average,
\[
       \boxed{\qquad \sup_h P(h)
                     \le C N_*^3(\bar P+\delta).\qquad}          \tag{223'}
\]
There is a relative quadrature estimate. On the product of three grids of \(J_0\) equal intervals, choose any one point in each interval in each of the three coordinates. Average over the product of the three lists of points. Then
\[
 \left|{\rm Av}_{\rm grid}P-\bar P\right|
             \le \big[(1+C N_*/J_0)^3-1\big](\bar P+\delta).
                                                                    \tag{224'}
\]
For instance one may take the spatial origin in each grid. When \(\varphi_n=1\), \(\bar P\le36\lim B\) on a common extraction. Averaging (224') over the types replaces \(\bar P\) by \(\lim B\) throughout. The cost depends on \(H\) and on \(\log(1/\delta)\). Neither (223') nor (224') requires an exponential in either one. These two estimates exploit positivity on the **real** grids. Simply bounding an analytic continuation by an earlier trace can cost a power of the trace.

### Real-variable weight and analytic numerator

**PROVED.** Use the proof of (193')–(196') with \(s=\lfloor k/4\rfloor\) and a fixed small exponent \(e>0\), say \(e<1/16\). Choose \(\eta\) sufficiently small once for all of (187')–(190') at this exponent including both \(D_i\)'s. The profile has the representation as an integral of functions
\[
        J(h)=|F(h)|^2/g(h)^3,\qquad F=g\xi-\alpha\beta'
\]
on real arguments, zero when \(g=0\), against a **positive** measure of total mass at most \(\exp(C H)\). This mass bound follows from (189') with the same accounting as for (217'), now on \(D_1,D_2\). For each integrand, \(g\) on real arguments lies in \([0,1]\). On each coordinate line either \(g\) is identically zero, or \(g>0\) on that line. In the latter case
\[
       J\le C g^{1-4e},\qquad |F|\le\exp(C H)
                       \quad\text{in }|\operatorname{Im}h_d|\le c_0/p
                         \text{ for the latter bound}.            \tag{225'}
\]
Indeed the first estimate is (192') with the normalization (196'). For the strip, frequencies are \(\le C(H+p u(E+E'))\) and damping is \(\exp(-c u(E+E'))\). Use the coefficient sum estimate in the proof of (196'), taking \(c_0\) small enough.

We need the following more precise form of (195') for \(g\). At a real center \(x\) set \(T=H+\log(1/g(x))\). For complex \(z\), \(0<r=p|z|\le c_0\), after decreasing \(c_0\),
\[
      |g(x+z)|\le g(x)\exp\{C T r\log(2/r)\}.                     \tag{226'}
\]
To see this, in (195') use circles at scales \(2|z|\) through a fixed small multiple of \(1/p\). The final unmatched fraction is \(O(r)\) and the matched mean absolute height is \(O(|z|\log(2/r))\). For the unchanged two factors the real bracket there is **exactly** \(g(x)\), absorbing \(M(s)^2\) by multiplying the two factors by \(M(s)\). Their strip bounds cost at most \(\exp(CH)\) on a strip of width twice the last radius by the same spectral estimate. Three lines at height \(v\) costs at most \(C T p |v|\) in the log relative to \(g(x)\), and the unmatched parts cost \(C T\) per unit mass. This proves (226'). It is valid with the same constant even if the real center approaches a very small positive value of \(g\).

In particular on a disk of radius \(c/(p T\log(2T))\) the denominator has modulus between \(g(x)/2\) and \(2 g(x)\), using the power series bound on a slightly larger disk. The other three normalized entries of (196') have modulus at most \(\exp(CH)g(x)^{1-e}\) there, by (195') at the same radii applied with \(\gamma=1-e\), allowing a constant factor in the real bracket and using concavity. Thus on a line where \(g\) is positive,
\[
          |J'(x)|\le \exp(CH)\,p T\log(2T)\,g(x)^{1-4e}.          \tag{227'}
\]
Here and in using complex disks \(J\) is extended as \(F^2/g^3\), since \(F\) is real on the line.

### A weighted estimate on a short circle

**PROVED.** Fix \(L\ge C_1 H\), with \(C_1\) a large fixed constant, and set \(s_0=c/(p L\log^2(2L))\) with small fixed \(c\). We show that
\[
             \int_{\mathbb T}|J'(x)|\,dx
                 \le C s_0^{-1}\left(\int_{\mathbb T}J(x)\,dx
                                                  +e^{-c_1 L}\right)
                                                                    \tag{228'}
\]
for a fixed \(c_1>0\). The estimate is trivial on zero lines. On \(g(x)<e^{-L}\) the desired bound on that part of the integral follows from (227') with \(C_1\) large. Consider the remaining centers, so \(T\le 2L\).

For a point \(x+v+i y\) on the circle of radius \(s_0\) use the strip \(0\le y\le d_0=c_0/p\), reflecting to cover negative \(y\). Let \(K_y\) be the harmonic measure density on the lower boundary of the strip from \(i y\), \(0<y<d_0\). Its mass is \(1-y/d_0\), and it is bounded above by \(y/(\pi(y^2+t^2))\). For example the map \(z\mapsto\exp(\pi z/d_0)\) sends the open strip to the upper half-plane, with the two boundary lines mapping to the positive and negative half-axes. The half-plane Poisson formula gives the mass by their angles. The domination also follows by comparing the nonnegative half-plane harmonic extension from the bottom boundary with the strip extension vanishing at the top, by the maximum principle. The half-plane kernel itself follows by mapping to a disk centered at the evaluation point and using the mean-value formula. One may ignore the two real points of the circle in circle integration.

Apply the subharmonic inequality to \(\log |F|^2\) with the upper boundary bound \(C H\). On the real boundary use \(3\log g+\log(J+e^{-L})\). These are valid majorants even at zeros of \(F\), by truncating the log from below sufficiently far on the given periodic line. The strip inequality follows from the disk Poisson inequality, ignoring the two endpoints at infinity since the log is bounded above and is first truncated. We have
\[
 \int_{\mathbb R} K_y(t)\,
          [\log g(x+v+t)-\log g(x)]\,dt
       \le C L\,p s_0\,\log^2(2/(p s_0))\le C .
\]
Indeed for \(|v+t|\le c_0/p\) use (226') on the real line. Up to \(2s_0\) in \(|t|\), use its bound at \(3s_0\). From \(2s_0\) through \(c_0/(2p)\) integrate \(C L p |t|\log(2/(p|t|))\) against \(C s_0/t^2\). Outside, use \(\log g\le0\), \(-\log g(x)\le L\) and the tail mass \(O(p s_0)\). The missing boundary mass \(y/d_0\) times \(H+L\) is bounded as well.

For the term with \(\log(J+e^{-L})\), insert the value \(-L\) on the missing mass, charging \(O(L y/d_0)\), and apply Jensen. Exponentiating the resulting inequality and using \(|g(x+v+i y)|\ge g(x)/2\) gives
\[
     |J(x+v+i y)| \le C\left[
           \int_{\mathbb R} K_y(t) J(x+v+t)\,dt+e^{-L}\right].
\]
This is where the local ratio, instead of a uniform inverse lower bound on \(g\), is needed. Use the circle derivative formula and integrate over the indicated centers \(x\). The last kernel is independent of \(x\), so periodicity and mass \(\le1\) suffice after extending the \(x\)-integral of the nonnegative right side to all centers. Together with the other centers this proves (228').

Take \(L=C_2 L_*\) with \(C_2\) sufficiently large, and integrate (228') over the representation of the profile. The derivatives can be integrated by (227'), bounded on real lines for fixed \(H,p\). The choice of \(C_2\) absorbs the measure mass in the last error, giving (222'). The supremum of a nonnegative function on a circle is bounded by its average plus its integral of absolute derivative. The absolute error of its equal-interval quadrature is bounded by that integral divided by the number of intervals, by integrating the derivative within each interval. Apply these statements to \(P+\delta\). Binding one coordinate by its average gives the same derivative inequality on the remaining lines by integration and the triangle inequality. The same holds on fixing a coordinate or averaging it over a finite list. Three applications give (223') and (224'), the latter by telescoping the errors with the previous factors \(1+C N_*/J_0\). This proves the estimates.


### Consequences if the test succeeds

**CITED and PROVED from the stated inputs.** On a successful matched representative with the thermal inputs of (193'), fix **any** integer \(p\ge2\), first removing the mesh as prescribed for each \(u\). Use full powers here. For equal types in the face-reversed convention write \(P_{\rm ret}\) for the limiting value of \(P_{ii}\) at **coinciding spatial links**. Uniformly in all further profile choices the following hold, using \(r,\Delta\) from R 981–995.
\[
 \begin{array}{ll}
  r=1:&\displaystyle
        \log P_{\rm ret}=-\Delta u+O_p(\log u),\\
       &\displaystyle
       \max_{\text{types}}\ \sup_h P(h)
                     \le (1+u)^{C_p}\exp(-\Delta u),\\[2mm]
  r>1:&\displaystyle c_p\le P_{\rm ret}\le C_p .
 \end{array}                                                       \tag{229'}
\]
In both cases and for **every** type pair,
\[
       \sup_h |P(h)-P(0)|\le C_p e^{-c_p u},\qquad
             \frac1{36}\sum_{\text{types}} P(0)
                                 =\log r+O_p(e^{-c_p u}).
                                                                    \tag{230'}
\]
The first line of (229') is a rate for the **same squared covariance** as in (65) at one prescribed pair, with independent data and powers. The error in (230') is absolute, so it does not assert the same sharp exponential rate away from zero.

Use R 172–184, 190–195, 981–995 for the successful band estimates, in particular \(M(C\log L;L^3)=O(1)\), the edge at \(\Delta+O(\log L/L)\), the leading energies \(O(e^{-cL})\) and the pressure bound \(A(L)=O(e^{-cL})\) with constants decreased in exponents if necessary. Thus \(H\) is bounded at every fixed early fraction and the term in (220') is exponentially small. For the latter, by the definition in R 96–103 and monotonicity of the three-period density it is at most \(C A(\delta_0 L)\). For \(r=1\), the upper entropy bound R 1915–1929 gives
\[
       \lim B\le C_p(1+u)^{C_p}e^{-\Delta u}.
\]
Indeed for the excited sum and its first energy moment use R (31) at \(u\) and \(u-1\), noting \(E e^{-E}\le1\). There is no spread cost of the first band for rank one, so this includes \(p=2\). Apply (223') with \(\delta=e^{-\Delta u}\) to prove the upper part of (229').

For the lower part, by (199'), when \(r=1\),
\[
       S\longrightarrow
               M(u/2;L^3)/\sqrt{M(u;L^3)}-1
                       \ \ge\ (1+u)^{-C_p}e^{-\Delta u/2}
\]
at large \(u\). Use just the first excited term at \(u/2\) and the excited upper bound at \(u\). To avoid the fixed \(\epsilon\) loss in (214'), use (219') directly. For fixed small \(e\), the omitted trace there with \(d=\exp(-C_3 u)\) is less than \(S/4\) in the limit for sufficiently large \(C_3\), since its error uses only the bounded early count for this \(e\). The **retained rank is polynomial in \(u\)**. In fact each retained factor of \(T\) has physical energy at most \(C C_3\), by the definition of \(D\). Each such factor's count is bounded by \(\exp(C C_3 C'\log L) M(C'\log L;L^3)\), by putting the energy cutoff into the heat trace. One can use a strictly increased energy bound and the converging lists at each fixed \(u\) to bound the ranks just before passage to the limit. Taking tensor and exterior squares preserves polynomial growth. Schwarz as in (219') proves \(P_{\rm ret}\ge (1+u)^{-C_p}e^{-\Delta u}\). For \(r>1\), \(S\to\sqrt r-1\) in the consecutive limits and (214') gives the lower bound at once. The upper follows from (182') with bounded early count.

To prove (230'), use (196') at large \(u\). All leading \(r\) states are stationary in the limiting lists by D 29553–29566, (220') with the exponential pressure bound, the band estimates, and integrality. On the orthogonal complement of the tensor of the leading spaces the norm of \(D\) in (196') is \(O_p(e^{-c_p u})\). The four entries there consequently vary by at most \(O_p(e^{-c_p u})\) over the full torus since the vectors in those entries have norm at most one. This passes also to the quadruples on the compact closure used to represent \(P\). If \(\delta'\) is an upper bound on this variation tending to zero, the rational integrand \(J\) varies by at most \(C(\delta')^{c}\). Indeed where \(g\ge(\delta')^{1/8}\) use the quotient formula and bounded entries to pay at most a constant times \(\delta'(\delta')^{-4/8}\) between two such points. If \(g\) is smaller at one point then at the other it is at most \(2(\delta')^{1/8}\). Use (192') at both. The integrated price in (193') is bounded by the earlier count. This proves the first estimate. The second follows by averaging and using the supplied successful bound \(B=\log r+O_p(e^{-c_p u})\) in R 1763. It does not require a separate claim that the limiting labels of a finite band transform trivially under permutations of the spatial axes.


## What happens in the matched small-volume windows

**CITED and PROVED below, conditional on D's special choice.** This part uses D 36452–36521, 36725–36738, 36811–36844, 36846–36904, 37007–37053 and 37101. In particular these are unrefereed inputs about the **original** coupling on a particular matched selection. Take
\[
       U=\log(1/u)\in[U_v,v U_v],\qquad
       a_L=\log U,\qquad d=3,\qquad C_{\rm th}=d\pi^2/45 .
\]
Here \(v\to\infty\) and the \(U_v\)'s may be taken sufficiently large as in D. The quantity \(a_L\) in this part is unrelated to a Gaussian power or the mesh. First take the ordered limits at each fixed geometry as in the question. Conclusions stated for \(\mathcal B\) hold for **every** limiting value of (65), including the ordered lower limit. We have, uniformly for all integer \(p\ge2\), with \(H_* = a_L+p^3\),
\[
 \begin{split}
  \log M(tu;(pu)^3)&=\tfrac32 a_L+C_{\rm th}p^3/t^3+o(H_*),        \tag{231'}\\
  \lim J(2\beta)&=\tfrac32 a_L+(2\cdot 2^3-1)C_{\rm th}p^3+o(H_*),\\
  \tfrac32 a_L+C_{\rm th}p^3-o(H_*)&\le\mathcal B
                   \le\tfrac32 a_L+4 C_{\rm th}p^3+o(H_*).
                                                                    \tag{232'}
 \end{split}
\]
The time multiplier \(t\) in (231') ranges over any fixed compact subinterval of \(0<t<\infty\). The notation \(\lim\) can use a common further selection throughout. In particular the difference in the question tends uniformly to **minus** infinity on these windows. The restriction to the windows matters.

**Proof.** By D (2345), (2371), (2379)–(2380) we have the infinite-spatial-volume coefficient \(C_{\rm th}\), and, for \(p\le a_L^A\) with \(A\) any fixed positive number,
\[
 \begin{split}
      \log M(tu;(pu)^3)
      &=\log A(U)+d\mathcal T(t;p,p,p)+o(1),\\
      t p^3 u^4 p_3(pu,pu,pu)&=d t\mathcal V(p,p,p)+o(1).          \tag{233'}
 \end{split}
\]
Here \(A(U)\) on the right is D (2379), with \(\log A(U)=\tfrac32 a_L+O(\log a_L)\). The second line uses the excess log density with time opened. To specify the uniformity in (233'), take the larger grid factors of D 37101, for example \(K\sim\mathcal L^{4v+8}\), where \(\mathcal L=2+\log b_h\sim a_L\). Include this finite growth request at each stage before fixing \(U_v\). Bracket all four dimensions and also the three after opening by the adjacent grid multiples. Use D (2371) and subtract the two log formulas for its opened assertion. Monotonicity holds for the two excess densities, D 37047–37049. Here \(\mathcal V(p,p,p)=O(1/p)\) by the convergent sum. Its change for relative side errors \(\epsilon\le1/2\) is \(O(\epsilon/p)\) by termwise comparison. The change for \(\mathcal T\) is \(O(\epsilon(1+p^3))\) by \(x|L'(x)|\le C e^{-x/2}\) in D (2368). Its size is \(O(1+p^3)\) by summing shells, using \(L(x)\le C(1+|\log x|)\) below one and \(L(x)\le C e^{-x}\) above one. Thus the rounding and volume errors are \(O((a_L+p^3)/K)=o(1)\). All multiples lie within the powers allowed in D 37101 for sufficiently large \(v\), and \(\beta_{\rm initial}\sim b_h\sim g U\) by D 37040–37045. This proves (233') with an absolute error in the logarithms, uniform in tuning and subsequent limits.

As \(p\) grows, the sum in \(d\mathcal T\) divided by \(p^3\) tends to
\[
       2d\int_{\mathbb R^3} L(2\pi t|x|)\,dx=C_{\rm th}/t^3.
\]
Indeed compact annuli use ordinary Riemann sums, the tails use the same shell bounds including the integrable log at zero, and the evaluation is D 36438–36444. This proves (231') on that range, including bounded \(p\) by the \(a_L\) in \(H_*\).

For \(p>a_L^2\), use \(p_0=\lfloor a_L^2\rfloor\) and write \(p_4\) for the four-period bulk-subtracted log density. By monotonicity,
\[
 p_1(tu)-p_3((p_0u)^3)
 \le \frac{\log M(tu;(pu)^3)}{t p^3 u^4}
 \le p_4(tu,(p_0u)^3).
\]
Multiplying by \(t u^4\), the \(p_3\) term is \(o(1)\) and the right side is \(C_{\rm th}/t^3+o(1)\) by (233'). The first term on the left has the same value by D (2345). To include a bounded multiplier at the window edges, use the slightly wider intervals available in D (2343), choosing all thresholds for \([U_v-O_v(1),vU_v+O_v(1)]\) at stage \(v\), for instance with margin \(v\). The proof D 36506–36517 is unchanged, since it uses the interior of (2343). This proves the full uniformity. In particular there is no need for a limit interchanging macroscopic shape growth and removal of the cutoff.

Use (199') for \(J\), and R 1915–1929 for the last part of (232'). Indeed convexity of the log heat trace bounds the time derivative at \(t=1\) by difference quotients. On dividing by \(H_*\) the error for a fixed spacing goes to zero uniformly, and the second derivative of the explicit leading term divided by \(H_*\) is bounded there. Send the spacing to zero. This gives the upper coefficient \(1+3\) in (232'). The lower coefficient is the given log count lower bound. This proves the claims. In particular the one-link upper test \(J\) can have a substantially different leading extensive term from the actual (65).


## A sharp value of the covariance integral on a mesh of short physical lengths

**PROVED below under the indicated D inputs.** One can be much more precise than (232'). For every \(u\) in those windows there are nearby \(u'\) with
\[
       |u'/u-1|=o(a_L^{-A})\qquad\text{for every fixed }A.
\]
On these \(u'\), for **all** \(2\le p\le a_L^A\) with any fixed \(A\), take the exact even counts \(n=u'd_N\) for sufficiently late refinements, and \(l=pn\). Here \(d_N\) is the base mesh denominator. Then
\[
\boxed{
 \begin{split}
 \mathcal B(u',p)={}&
       \log A(U)+\tfrac{9}{2}\log p+
                 6\log 2-\tfrac32\\
   &\quad +2d\sum_{k\in\mathbb Z^3\setminus\{0\}}
                    \log\coth(\pi|k|/p)+o(1+p^3).
 \end{split} }                                                      \tag{234'}
\]
In particular for **fixed** \(p\) the remainder tends to zero absolutely. Equivalently, relative to the log heat count,
\[
  \mathcal B(u',p)-\log M(u';(pu')^3)
       =6\log 2-\tfrac32
           + 2d\sum_{k\ne0}\log(1+e^{-2\pi|k|/p})+o(1+p^3).       \tag{235'}
\]
For \(p\to\infty\) in the indicated range this gives
\[
          \mathcal B(u',p)
          =\log A(U)+(2-2^{-3})C_{\rm th}p^3+o(p^3).              \tag{236'}
\]
Use \(\log\coth(x/2)=2L(x)-L(2x)\) and the integral after (233'). This is a statement about (65), with its actual Gaussian tilt and the full square of powers. I use its information interpretation as given. The result uses additional information about the **law**, beyond (2371) of D.

**Mechanism.** Use local maps between opposite slices and an initial weak field in both directions. Total variation alone need not control a growing information. Here it suffices to compare log likelihoods **centered by the log heat count**, even at additive precision for a fixed aspect ratio. For the weak field two effects need separate calculations. The orbit volume of a triple of constant spatial colors cancels a Gaussian determinant on integrating the unobserved fourth color. The other modes retain exactly the two transverse polarizations in the leading information. Keeping the whole gauge-fixed Gaussian would overcount them.

### Stability of the centered information

**PROVED.** For any joint law \(P\) use \(P^\times=P_1\otimes P_2\), and write \(\ell_P=\log(dP/dP^\times)\) on \(P\), assuming absolute continuity. Here \(P\) will be the two **opposite spatial slices** of a Wilson torus, with no step added. Its strictly positive square root kernel relative to the product marginals is
\[
           \exp(\ell_P/2)=\sum_i \sqrt{w_i}\,e_i\otimes e_i,
          \qquad w_i=\lambda_i^n/M(n),\qquad \lambda_1=1 ,
\]
with \(e_i\) orthonormal in a marginal, as in R 1168–1174 and 1922–1929. We use \(T\) normalized to have top eigenvalue one. For \(D_0=\log M(n)\),
\[
 \begin{split}
  \mathbb E_P e^{-(\ell_P-D_0)/2}&\le1,\\
  \mathbb E_P e^{\alpha(\ell_P-D_0)}
                     &\le M((1-\alpha)n)/M(n),\qquad 0<\alpha<1 .   \tag{237'}
 \end{split}
\]
The first inequality tests the kernel between the two constant unit vectors. For the second use \(f_z=\sum_i w_i^{(1+z)/2}e_i\otimes e_i\), with positive weights. On \(\Re z=1\) the modulus is at most one by \(\sum w_i e_i(x)^2=1\), and on \(\Re z=-\alpha\) its squared \(L^2\) norm is \(\sum w_i^{1-\alpha}\). Hence \(\int |f_0|^{2(1+\alpha)}\,dP^\times\le\sum w_i^{1-\alpha}\). Explicitly, take \(q=2(1+\alpha)\), \(q'=q/(q-1)\), and test against \(h^{q'(1-(1-z)/(2(1+\alpha)))}\) for positive bounded simple \(h\) of \(L^{q'}\) norm one, bounded away from zero. On the two lines its norms in \(L^1,L^2\) respectively are one, and at zero the exponent is one. The scalar strip bound follows by division by the interpolated boundary norms to their affine powers and the maximum principle with an arbitrarily small Gaussian damping in the imaginary direction. The series converges uniformly in \(L^2\) on this closed strip, by the earlier heat trace. Approximation and duality prove the claim, and give (237').

For (234'), put \(D_*=1+p^3\). By (233'), taking \(\alpha=1/2\) in (237'), the true \((\ell_P-D_0)/D_*\) has bounded second moments, uniformly at sufficiently late cutoffs for each geometry. Indeed its upper tail before division is bounded by \(\min(1,e^{C D_*-x/2})\) at height \(x>0\), and the negative tail by \(e^{-x/2}\). The bound on the ratio of heat traces here uses the cancellation of \(\log A(U)\).

Here is the transfer rule I use. Say that a pair law \(Q\) can produce \(P\) with error \(\epsilon\) if applying **separate** probability kernels with independent randomization to \(Q\) gives a law within \(\epsilon\) of \(P\) in total variation. It is enough that under \(Q\)
\[
       \ell_Q-D_0=Z_Q+o_{\mathbb P}(D_*),\qquad
                              \mathbb E Z_Q^2\le C D_*^2,           \tag{238'}
\]
where \(Z_Q\) can be defined with the help of extra latent draws. No moment bound on the error in (238') is needed. If \(Q\) can produce \(P\) with error \(o(1)\), then
\[
                I(P)\le D_0+\mathbb E Z_Q+o(D_*).
\]
If \(P\) can produce \(Q\) with that error, the inequality reverses, with the same error convention.

To prove this, for any subprobability \(\nu\le P\) of mass \(a\) write \(D(\nu\Vert\mu)=\int\log(d\nu/d\mu)d\nu\) when the reference is a probability. We have
\[
  \int \ell_P\,d\nu+a\log a \le D(\nu\Vert P^\times)
                                    \le\int\ell_P\,d\nu .
\]
These are Jensen and \(d\nu/dP\le1\). For a subprobability dominated by a *target* law \(P\), replacing its reference \(P^\times\) by any product measure can decrease the left-hand divergence by at most \(-2a\log a\). In fact the change splits over the two submarginals, whose divergences to their actual marginals are at most zero and to any probabilities at least \(a\log a\). Apply the simulation to the source and restrict the output to the common part with the target (the minimum of the two laws), lifting the thinning back through the simulation. On the \(Q\) side also restrict to a good event of probability \(1-o(1)\) where (238') has error \(o(D_*)\). For extra latent variables use their conditional probabilities, or couple the two thinnings by conditioning on the pair values. This leaves mass \(a=1-o(1)\).

For clarity, if thinning depended on the simulated output, take the **whole** source-and-output path with the product reference on the source followed by the same simulation. Its divergence after thinning is at most the integral of the source log ratio on that sublaw. This follows by the upper inequality above on paths, since the Markov kernel cancels. The divergence cannot increase in projecting onto the output by conditional Jensen, and the projected reference is a product. Thus the target log integral is at most the source log integral plus \(O(-a\log a)\). Subtract \(aD_0\) from both. The losses in the centered terms are \(o(D_*)\) by Schwarz and the two second-moment bounds. This proves the rule in both directions. In particular a total variation error much larger than \(1/\log M\) is allowed.

### Replacing thin slabs by slices in total variation

**PROVED.** There is a useful dimension-free estimate in the periodic Markov law. Use even time \(n\), opposite spatial slices \(x,y\) and a slab of width \(j<n/2\) going from \(x\) toward \(y\) in the positive direction. Include all links of that slab. Put
\[
         w(x)^2=T^n(x,x),\qquad v(z)^2=T^{n-2j}(z,z),
\quad r_x=T^{n/2}(x,\cdot)/w(x),\quad s_z=T^{n/2-j}(z,\cdot)/v(z).
\]
The endpoint \(z\) is \(j\) steps beyond \(x\). The conditional densities of \(y\) given \(x\), or given \(x,z\), are \(r_x^2\), or \(r_x s_z/\langle r_x,s_z\rangle\). These are densities relative to spatial Haar. Their total variation distance is at most \(C\sqrt{1-\langle r_x,s_z\rangle}\), by Schwarz on the difference and the elementary normalization error. Under the actual \(x,z\) law
\[
   \mathbb E\left(\frac1{\langle r_x,s_z\rangle}-1\right)
      =\frac{\langle w,T^j v\rangle}{M(n)}-1
      \le\sqrt{M(n-2j)/M(n)}-1 .                                  \tag{239'}
\]
Indeed the density of \(x,z\) uses \(T^j(x,z)T^{n-j}(z,x)/M(n)\), and \(T^j\) is a contraction. Given the endpoints the intervening links can be sampled by the ordinary bridge, so the estimate applies to the slab. The expected change in sampling the slab conditional just on \(x\) instead of on \(x,y\) is the same TV change, by disintegration.

For two equal slabs **starting** at \(x,y\) and going in the same positive direction there is exact conditional independence given \(x,y\), since they occupy separate arcs. Apply the bound twice. Thus these slabs can be produced from two slices with \(o(1)\) error if
\[
                     (j/n)\log M(n/2)=o(1),                        \tag{240'}
\]
by convexity and monotonicity. Both starting positions can be translated together as needed. This handles slabs centered on specified times by starting earlier.

### The two local simulations from the matched construction

**CITED and PROVED from the inputs.** Use the choices for (233'), taking \(K\sim\mathcal L^{4v+8}\) and the reference side \(s\) in initial units as in D 37040 and 37101. Round \(u d_h/s\) to a nearest **even** \(k_0\), let \(b=s k_0\) and \(u'=b/d_h\). Then the four initial side lengths are \(b,pb,pb,pb\). For every late \(N\) the ordinary torus has exact sizes obtained by multiplying by \(d_N/d_h\). This supplies the announced vicinity and exact rounding. It makes no assertion here about sensitivity of (65) to an extra spatial lattice layer. This proof uses the indicated \(u'\) and rounding, not every length bracketed in (233'). The substitution of \(u'\) for \(u\) in \(\log A(U)\) costs \(o(1)\).

In this part write \(m_0=bp\), \(v_0=b m_0^3\), \(\beta_0\) for the initial reference coefficient, \(B_0=b_h\). They obey
\[
    \beta_0\sim B_0\sim g U,\qquad \mathcal L=2+\log B_0,\qquad
            \log m_0=o(\log B_0).
\]
The last condition and all fixed-stage uses of \(m_0^C/\sqrt{\beta_0}=o(1)\) follow by increasing \(U_v\). We use the following inputs of D.

* D 36187–36208, 36215–36227, 36242–36244, 35478, 36811–36844 give a forward history with independent local randomization and a reverse history with independent local randomization, with \(o(1)\) TV difference on the whole history. In the reverse history the initial law is \(J_D^{\rm mix}\) of D 36725–36738. In either direction each target slice uses only a slab of input radius at most \(\mathcal L^{K_1}\) in initial units and seeds there. For the forward direction this is the forward stencil cone, as for the cycles of D 35478. For the reverse direction it is part 1 of D Lemma 1094. Use one fixed reference ordering, with no averaging of shifted samplers.
* All size exponents and thresholds can be fixed for each stage before \(U_v\), by D 36469–36477, 37039–37047, 37101. In particular choose the lower exponent \(P_v\) in (2326) large compared with \(K_1+10v+20\) and include the fixed multiples needed for neighborhoods and the earlier time. The powers \(k_0,pk_0\) use only the enlarged range of D 37101. In the estimates below it suffices at each fixed stage to treat \(p\le\mathcal L^{v}\). All limits at that stage are uniform in the subsequent horizons and the allowed histories. Take \(U_v\) large enough to obtain errors tending to zero also along the stages, for example at most \(1/v\) where a fixed-stage estimate tends to zero. This convention allows stage-dependent constants in ellipticity or range estimates.

Consequently the true pair \(P\) can produce the two opposite initial spatial slices of \(J_D^{\rm mix}\) within \(o(1)\) TV. Use (239')–(240') with \(j/n=O(\mathcal L^{K_1}/b)\), (233') and the forward cones. Conversely the two opposite **slabs** of \(J_D^{\rm mix}\), of time radius \(h_0=O(1+\mathcal L^{K_1})\) enlarged by one to contain both endpoints of used links, can produce \(P\) within \(o(1)\) TV. These two comparisons use different maps. In particular the reverse map does not condition on a typical value of a possibly rare observed pair.

By the assumed information interpretation, (147')–(151') at full power, and the slice comparison in R 1922, the limiting value of \(I(P)\) is \(\mathcal B\) at this geometry. The earlier counts needed for this step are finite by the same heat estimates. That comparison is made for each fixed geometry **before** letting \(v\) tend to infinity.


### An ideal pair of records

Use D (2333), (2360), (2271), D 35342–35348, 35438–35440, 36271–36280, 36725–36738 and 36890. The full symbol has \(W(0)=I\). Write
\[
   R=(\beta_0 v_0)^{1/4},\qquad
   \delta=b/R,\qquad \sigma=\delta/2.
\]
Here \(R\) in the calculation of the initial law is a scalar scale. Scale the spatial components of \(X\) in D (2360) by \(R\), obtaining a three-color by three-direction matrix \(A\). Write \(a\) for the scaled temporal color. In orthonormal coordinates the bracket is \(c\) times cross product up to orientation. Put
\[
 \begin{split}
       \Phi_s(A)&=\tfrac12\sum_{1\le i<j\le3}|[A_i,A_j]|^2,\\
       I_A&=\sum_i (|A_i|^2\,1_3-A_iA_i^{\mathsf T}),\\
       \Phi(a,A)&=\Phi_s(A)+\tfrac{c^2}2\,a^{\mathsf T}I_A a .
 \end{split}                                                       \tag{241'}
\]
The norm in the cutoff on the tuple and in matrix estimates here is Euclidean. For \(K_0\) sufficiently large fixed use the probability
\[
        J_*^{-1} e^{-\Phi(a,A)}
                          {\bf1}_{\{|A|\le R m_0^{-K_0}\}}\ da\,dA .\tag{242'}
\]
The normalization \(J_*\) is asymptotic to \(J_{B_0}\) of D (2355). We may increase \(K_0\) by any fixed amount. This law is within \(o(1)\) TV of the scaled constant parameter of D.

**PROVED.** By D 35273, 36529–36551 and 36649–36653, on a ball of radius \(r\) in the four-column space the integral is \(J_3\log r+O(1)\) for \(r\ge2\), with the cutoff on \(F\) costing a vanishing fraction. Above \(r=R m_0^{-K_0}\), split into shells \(2^j r\le |(a,A)|\le 2^{j+1}r\). The integral on a whole shell is bounded by a constant. The integrand and shells are invariant under right \(O(4)\) by the sum-of-minors formula for the bracket norm. If \(|A|\le r\) the projection of a top unit right singular vector onto the three spatial coordinates has norm at most \(C2^{-j}\), since the top singular value is at least \(|(a,A)|/\sqrt3\). Under a uniform right rotation this event has probability at most \(C2^{-3j}\), by the area of caps about either temporal pole. This proves that the cost of changing to the cylindrical cutoff is \(O(1)\). Now \(\log R\sim(\log B_0)/4\). It follows also that with probability \(1-o(1)\)
\[
     |(a,A)|\le R m_0^{-K_0}/2,\qquad
     \Phi(a,A)\le\mathcal L^2,\qquad
     s_2(A)\ge m_0^{K_0/2}/R,                                     \tag{243'}
\]
where \(s_2\) is the second singular value. For the last assertion integrate the Gaussian \(a\) at fixed \(A\). Its largest standard deviation is at least \(c'/s_2(A)\), by the two smaller eigenvalues of \(AA^{\mathsf T}\) in the smallest eigenvalue of \(I_A\). On the complement of the last assertion the conditional probability of the first is \(O(m_0^{-K_0/2})\). All lower-rank exceptional matrices are Lebesgue null. Also \(\sup\mathbb E\exp(\Phi/2)<\infty\), by dilation of (242'). More generally \(\mathbb E\exp(\lambda\Phi)\to (1-\lambda)^{-3}\) for \(\lambda<1\) by dilation and the same log asymptotics. Thus
\[
         \mathbb E\Phi=3+o(1),\qquad
         \mathbb E\Phi_s=\tfrac32+o(1).                            \tag{244'}
\]
For example use the two difference quotients for the first moment at zero, and then the conditional Gaussian mean of the temporal quadratic. The second moments are bounded as well.

Define a pair \(Q_-\) of ideal records with the following mutually independent parts (independence refers to whole pairs).
1. Both read the same three independent uniform spatial central signs.
2. The two read the spatial triples modulo simultaneous proper color rotations within each triple,
\[
                         [A],\qquad [A+\sigma N],                  \tag{245'}
\]
where \(A\) is from (242') and \(N\) is a three-by-three standard real Gaussian independent of it.
3. For a fresh full Gaussian \(Y\) of D (2333) at the full symbol, take on each of two opposite slices only the nonzero spatial Fourier modes of the *spatially transverse* links. Transversality means orthogonality to spatial gradients, in the ordinary Euclidean metric. These records use real coordinates equivalently to conjugate-paired Fourier coordinates.

For \(Q_+\) keep parts 1 and 2, and replace part 3 by the following observation of that Gaussian on the two initial slabs. In each nonzero spatial frequency let \(D_s\) be the spatial gradient, \(\lambda^2=D_s^*D_s\), and set \(\phi=\lambda^{-2}D_s^*Y_s\), with \(Y_s\) the three spatial components. Observe
\[
         Y_s-D_s\phi,\qquad Y_0-\nabla_t\phi                         \tag{246'}
\]
at the slab vertices and internal temporal joins respectively. Use the same forward difference convention on all components, changing the common gauge sign if needed. There is no record of a spatially constant temporal component.

**Claim, PROVED next.** The two initial spatial slices can produce \(Q_-\) to \(o(1)\) TV. The law \(Q_+\) can produce the two initial slabs to \(o(1)\) TV. In particular these are local simulations in opposite directions for the transfer rule. A record with all four components in part 3 would be insufficient for the sharp upper bound.

### Removing the pure gauge directions in total variation

**PROVED.** The input law prior to random site gauges is the exponential of \(X+Y/\sqrt{\beta_0}\) on the corresponding directed links, with central signs on the wraps. The temporal central sign can be removed on disjoint open slabs by a site gauge, or its cut placed in a gap. Keep the spatial signs. We use the invariance of subsequent independent Haar gauges under right multiplication by **any** gauges chosen using the latent fields.

Here are details for passing through the exponential rather than treating the group law as additive. All array dimensions are \(O(m_0^4)\). The largest and smallest eigenvalues of the Gaussian covariance are bounded above and below by fixed powers of \(m_0\) by D (2271), (2333). On \(\|Y\|\le m_0^{10}\), of probability \(1-o(1)\), a change \(Y\mapsto Y+e(Y)\) with the norm and first derivative of \(e\) bounded there and on the doubled ball by \(m_0^{-K}\) costs \(o(1)\) TV for \(K\) sufficiently large. Indeed use a smooth cutoff between the balls. The resulting map is a diffeomorphism since the displacement has Lipschitz constant below one, with inverse given by contraction. The log Jacobian and change of quadratic exponent on that support tend uniformly to zero by the polynomial bounds. We use the observation conditionally on the constant parameters, with any required polynomial loss fixed before \(K_0\). Throughout the argument one can restrict those parameters to (243').

First perform the site rotation by \(\exp(t X_0)\) at relative times \(t\) from the center of each slab, using \(g_x U_{xy} g_y^{-1}\). The background \(X_0\) disappears from temporal links. The spatial background becomes \({\rm Ad}(\exp(t X_0))X_i\). In these formulas the transformed fluctuation in units of \(Y\) can be taken to be exactly the original \(Y\) at cost \(o(1)\) TV. Indeed the smooth map taking the old log fluctuation to the transformed one fixes zero and its derivative is the identity at all-zero backgrounds and gauges. On the doubled ball its derivative differs from the identity by at most
\[
            C m_0^C(m_0^{-K_0}+\beta_0^{-1/2})
\]
by the mean value theorem for the exponential, log and product in a fixed neighborhood. The same holds with increased polynomial for the displacement. Apply the preceding observation, extending the change by zero on unused links.

The remaining deterministic spatial drift, multiplied by \(\sqrt{\beta_0}\), has first differences bounded by \(C\mathcal L/\sqrt{v_0}\), since \(\sqrt{\beta_0}|[X_0,X_i]|\le C\mathcal L/\sqrt{v_0}\). It vanishes at the slab centers. Extend it in each temporal gap to have **zero full time average** and the same difference bound up to a constant, with squared differences summed over time bounded by \(C(1+h_0)\mathcal L^2/v_0\). For example interpolate to zero over another \(1+h_0\) at each end, then subtract a triangular bump on a gap of length comparable to \(b\) with prescribed sum. The bump height needed is at most \(C(1+h_0)^2\mathcal L/(b\sqrt{v_0})\). The extension is spatially constant. The Gaussian precision cost is at most \(C(1+h_0)\mathcal L^2/b=o(1)\), by (2333) of D and the choice of the exponents. The average condition avoids the exceptional precision at zero. The TV distance of a translated Gaussian is bounded by a constant times the square root of this cost, by integrating the derivative of its density along the translation. Thus the spatial background can be restored to \(X_i\) everywhere on both slabs.

Next subtract a gradient \(D\psi\) from \(Y\) on these slabs. At the nonzero spatial modes take \(\psi=\phi\) of (246'). At the spatial zero mode solve \(\nabla_t\psi=Y_0\) along each open interval. Take the arbitrary additive constant zero at the left end. These are linear functions of norm at most a fixed power of \(m_0\). To justify the subtraction, start with the desired links
\[
             \exp\big(X_s+(Y-D\psi)/\sqrt{\beta_0}\big)
\]
with \(X_s=0\) on temporal links in this formula. Undo the gauge subtraction by the corresponding site exponentials with logs of size \(\psi/\sqrt{\beta_0}\). With signs chosen for addition of \(D\psi\), the first derivative at zero background in the fields scaled by \(1/\sqrt{\beta_0}\) is **exactly** \(Y\). The output equals the background at zero fields. Taylor's formula, also for the derivative with respect to \(Y\), gives in fluctuation units the same error bound \(C m_0^C(m_0^{-K_0}+\beta_0^{-1/2})\). This follows by the chain rule with the bounded first and second derivatives in the log chart and the polynomial norm of \(\psi\). Use again the full-dimensional change of variables just proved, with the error set to zero outside the slab links. Reapplying independent Haar gauges hides the undoing. This proves the asserted replacement in TV without using a Lebesgue density for a projected Gaussian.

After the replacement, on each spatial slice the logs with central cuts stripped have zero spatial divergence. On the indicated small-field sets these logs, including their spatial means and nonzero transverse components, can actually be read from the gauge-randomized slice up to **one** common color rotation. First read the three central signs by the nearest central points to the three axis holonomies. Indeed after stripping these signs all link logs are smaller than \(m_0^{-K'}\) for any sufficiently large required fixed \(K'\) by increasing \(K_0\) and the stage threshold. Each loop uses only \(m_0\) links. Now suppose two such representatives differ by a site gauge. After a common rotation take the gauge at a root to be the identity. By following a tree of paths of length \(O(m_0)\), its site logs \(\theta\) are \(O(m_0^{1-K'})\). The difference of the two arrays is \(\pm D_s\theta+e\) with \(\|e\|\le C m_0^{1-K'}\|\theta\|\), by Taylor expansion in the site logs at fixed small input logs. Both arrays are orthogonal to gradients, so \(\|D_s\theta\|\le\|e\|\). Since the root is pinned, the path inequality \(\|\theta\|\le C m_0^3\|D_s\theta\|\) forces equality of the representatives. A measurable reading exists, for example by the continuous map of compact gauge and closed bounded divergence-free arrays to fields, with unique resulting orbit on that image. The orbit map on the image is continuous by compactness. Give other inputs arbitrary defaults.

This proves the claim about reading the linearized spatial data up to a common color rotation. The remaining issues are the law of the spatial mean and the choice of that rotation on each side.


### The constant colors across the opposite slabs

**PROVED.** In the scaled units of \(A\) the spatial means are
\[
            A+\delta B(t),\qquad
            B(t)=b^{-1/2}\widehat Y_s(0,t),
\]
where the spatial transform is orthonormal. They are independent of the nonzero spatial modes before any common color rotations. Write \(W_t^0=\sqrt b\,\nabla_t B(t)\) for the time differences in fluctuation units, with color and direction indices understood. In temporal Fourier coordinates their covariance is a bounded uniformly positive matrix \(D(\omega)\) at nonzero frequencies, zero at zero. Indeed at spatial frequency zero the temporal component decouples and the spatial precision is \(|e^{i\omega}-1|^2\) times the time-space face submatrix of \(W(\omega,0)\). Its matrix factor has inverse \(D(\omega)\) of class \(C^5\) with \(D(0)=I\), using the continuous extension for this last formula. In particular \(\mathbb E|B(0)|^2=O(1)\) by the sum of inverse squared temporal frequencies and the bounded constant term.

In joint law the first mean can be replaced by \(A\), leaving intact the noise increments from the first to the second slice and throughout the two slabs. This costs \(o(1)\) TV. To see it translate the first spatial triple under (242') by \(\delta B(0)\) conditional on the Gaussian. For \(|B(0)|\le m_0\), the change of each bracket in (241') on (243') is \(O(m_0^{2-K_0}+m_0^2\delta^2)\), and the cutoff is not met. This gives \(o(1)\) log density change there, choosing \(K_0\) sufficiently large. The common mass proof of the TV estimate integrates the smaller density on this set of probability \(1-o(1)\). This argument also works for an independent shift \(\sigma N\).

The vector \(2(B(b/2)-B(0))\) and the two lists of increments \(W^0\) internal to the slabs can be replaced, up to \(o(1)\) TV, by a standard real Gaussian \(N\) and two independent lists with their own marginals, all three independent. Here are details.
* For the covariance of the first vector use \(2/\sqrt b\) times the sum over the first half-period of the \(W^0_t\). With \(D=I\) off zero the variance matrix is \(I\), since projection off the constants leaves squared norm \(b/4\) from the half interval. The Fourier weights of the normalized half interval at centered integer \(j\ne0\) are bounded by \(C/|j|\) by summing the geometric series. The covariance therefore tends to \(I\) by the continuity and boundedness of \(D\).
* The increment kernel has size at most \(C(1+\operatorname{dist}(t,0))^{-5}+C/b\) by summation by parts on the frequency circle (or periodizing the absolutely summable Fourier coefficients). The two lists have cross covariance of Hilbert–Schmidt norm \(O((1+h_0)/b)\), and the cross covariance with the first vector has norm \(O(\sqrt{(1+h_0)/b})\). Each list has covariance bounded below by \(cI\), since projecting vectors supported on one interval off time constants decreases squared norm by at most the length fraction.
* Whitening the proposed law thus gives covariance \(I+E\) with \(\|E\|_{\rm HS}=o(1)\). The Gaussian divergence to \(I\) is \(\tfrac12\sum_j(\epsilon_j-\log(1+\epsilon_j))=o(1)\) for the eigenvalues of \(E\). This implies the TV bound, for example by Jensen for the affinity and Schwarz on the difference of squared roots.

We now have the two means in (245') before quotient, and **private** increments to generate the remainder of each mean path. For the color rotations use the same canonical frame rule at each mean, by orthonormalizing the first two columns and using their cross product. With probability \(1-o(1)\) the first column has length at least \(|A|/m_0\) and the second column has perpendicular projection of length at least \(s_2(A)/m_0\). Indeed use right \(O(3)\) invariance, first testing the uniformly chosen first column direction against a largest singular direction. For fixed first direction the perpendicular projection map on its orthogonal complement has norm at least \(s_2(A)\), since removal of an output line loses at most one singular direction and the first input direction now maps to zero. Test the second direction on that circle. The probabilities of absolute projection below \(1/m_0\) tend to zero in both tests. On (243') and \(|N|\le m_0\) the two frames differ by at most \(C m_0^{C-K_0/2}\), by dividing the perturbations in the successive normalizations by those lengths. More explicitly the first unit vector changes by \(O(m_0\sigma|N|/|A|)\), the second unnormalized projection by \(O(m_0\sigma|N|)\), and the last cross product costs at most the sum of the two errors in unit vectors.

When moving to these two frames we may retain the **same** joint Gaussian for (246') with error \(o(1)\) TV. A common rotation has no effect, and rotating one side through the relative frame error costs \(o(1)\) by the Gaussian divergence bound just used. Indeed the dimension and covariance norm are polynomial in \(m_0\), and the covariance on its image is bounded below by an inverse polynomial. For this last fact the recorded linear map has a bounded right inverse, obtained by inserting the transverse spatial and recorded temporal entries, zero elsewhere, so \(\phi=0\). For the slices use only the transverse entries. The bounds are independent of \(K_0\). The private increments are invariant even under separate frame changes. Thus the readouts on the two spatial slices give \(Q_-\) up to \(o(1)\) TV. Conversely start in the separate canonical frames of (245') with (246'), draw the two private sets of increments, exponentiate, place the cuts and apply private site gauges. By the same estimates this gives the initial slabs to \(o(1)\). This proves both simulation claims.

### Information of the triple modulo color

**PROVED.** Give the group of rotations coordinates \(\theta\in\mathbb R^3\) in radians near the identity, acting by \(\exp(\theta\times)\), and let \(V_{\rm rot}\) be its volume for the metric Euclidean in those coordinates at zero. Its normalized Haar density there is \(1/V_{\rm rot}\). Since the adjoint from \(SU(2)\) covers the rotation group twice and has length multiplier \(c\) at the identity, \(V_{\rm rot}=c^3/(2c_G)\) for the Haar convention of D 35442. This also follows directly by the action of the unit quaternions on the imaginary quaternions, rotating through twice the quaternion angle. Use the measure \(\Lambda\) on regular triples modulo color obtained by pushing forward
\[
                  \frac{dA}{V_{\rm rot}\sqrt{\det I_A}} .
\]
All following integrations concern the full-rank set, of probability one. This measure is sigma-finite by restricting the norm and the inverse determinant. Integration in \(a\) shows that \([A]\) has density
\[
       Z_s^{-1}e^{-\Phi_s(A)}{\bf1}_{\{|A|\le R m_0^{-K_0}\}},
                   \qquad Z_s=\frac{2c_G J_*}{(2\pi)^{3/2}}          \tag{247'}
\]
relative to \(\Lambda\). Indeed the integral in \(a\) is \((2\pi)^{3/2}c^{-3}/\sqrt{\det I_A}\).

For \(A'=A+\sigma N\) the conditional density of its orbit relative to \(\Lambda\) is
\[
   K_\sigma([A],[A'])=
    (2\pi\sigma^2)^{-9/2} V_{\rm rot}\sqrt{\det I_{A'}}
       \int_{SO(3)}
          \exp\!\left(-\frac{|O A'-A|^2}{2\sigma^2}\right)dO,      \tag{248'}
\]
where \(dO\) is probability Haar. This formula follows by rotation averaging a test on the new orbit. Put \(\mathcal H_A=(\{\theta\times A\})^\perp\) in the nine-dimensional real matrix space and let \(P_{\mathcal H_A}\) be orthogonal projection. Then along this experiment
\[
       \log K_\sigma
             =-3\log(2\pi\sigma^2)
                    -\tfrac12 |P_{\mathcal H_A}N|^2+o_{\mathbb P}(1).
                                                                    \tag{249'}
\]
To verify the asymptotics even on very anisotropic triples, first bound \(|N|\) by an arbitrarily large fixed constant. Use \(|\theta|\le\pi\) and put \(z=I_{A'}^{1/2}\theta/\sigma\). The Haar density in \(\theta\) is bounded, continuous at zero with the value above, by the smooth exponential on that ball, injective in its interior. We have
\[
        |(O-I)A'| =
           \frac{2\sin(|\theta|/2)}{|\theta|}
                                   |I_{A'}^{1/2}\theta| .
\]
Thus the transformed integrand has uniformly integrable tails in \(z\). On bounded \(z\), \(|\theta|\to0\) by (243') and the perturbation bound on \(s_2(A')\). The error after subtracting the linear rotation is at most \(C|\theta|\,|\theta\times A'|\), by the rotation formula. Dividing by \(\sigma\), the linear term is an isometry of \(z\) onto the rotation tangent space at \(A'\). This space has projections at distance \(o(1)\) from those at \(A\), by \(\sigma |N|/s_2(A)=o(1)\) and comparison on unit tangent vectors in both directions. The integral in \(z\) therefore gives the three-dimensional Gaussian volume times \(\exp(-|P_{\mathcal H_A}N|^2/2)\), up to a relative \(o(1)\) for bounded \(N\). The Jacobian cancels the determinant and rotation volume in (248'). Let the bound on \(|N|\) grow after this comparison. This proves (249').

The marginal law of \([A']\) is within \(o(1)\) TV of (247') by the translation estimate after (243'). Its log density at the sampled point equals \(-\log Z_s-\Phi_s(A)+o_{\mathbb P}(1)\). Indeed TV convergence makes the log density **ratio** tend to zero in probability under the new law, by integrating the absolute density difference on the ratio tails, and \(\Phi_s(A')-\Phi_s(A)=o_{\mathbb P}(1)\) by the bracket estimate. Thus the log joint-to-product ratio for parts 1 and 2 of either ideal pair equals
\[
     3\log 2+\log Z_s-3\log(2\pi\sigma^2)
           +\Phi_s(A)-\tfrac12|P_{\mathcal H_A}N|^2+o_{\mathbb P}(1).
                                                                    \tag{250'}
\]
The non-error random terms have bounded second moments. The projection has rank six and \(N\) is independent of \(A\). By (244') their mean is \(-3/2+o(1)\). Using (247'), \(\sigma=b/(2R)\), \(R^4=\beta_0 v_0\), \(v_0=b^4 p^3\), and D 36649–36653, 36890, 37040–37045, the deterministic part is
\[
           \log A(U)+\tfrac92\log p+6\log 2+o(1).
\]
In particular both signs in the constant correction are material. Counting spatial colors without the rotation quotient would not give (250').


### Gaussian information away from spatial frequency zero

**PROVED.** For part 3 in either \(Q_-\) or \(Q_+\), let \(I_G\) denote the mutual information. Then
\[
        I_G =
          2d\sum_{k\in\mathbb Z^3\setminus\{0\}}
                   \log\coth(\pi |k|/p)+o(1+p^3).                 \tag{251'}
\]
Moreover its log likelihood relative to the product marginals has variance at most \(2 I_G\). To see the variance statement, whiten the two observations in their own covariance spaces and diagonalize the cross correlation by singular vectors. A correlated real standard normal pair with correlation \(\rho\) contributes \(-\tfrac12\log(1-\rho^2)\) to the information. In independent standard Gaussian coordinates along its sum and difference the centered log ratio is \(\rho(Z_1^2-Z_2^2)/2\), of variance \(\rho^2\). Sum the independent contributions. As in D 35743–35772 we may complexify in doing the spatial Fourier sums. The real dimensions are counted by including all residues with both signs, with no extra doubling.

Write \(k\) for a centered spatial residue, \(q=2\pi k/m_0\), \(\lambda^2=4\sum_i\sin^2(q_i/2)>0\), and \(\theta=b\lambda\asymp |k|/p\). In this block use the scalar temporal precision
\[
         P_\lambda=\lambda^2+\nabla_t^*\nabla_t .
\]
The actual covariance \(G=Q^{-1}\) of D (2333) satisfies \(c P_\lambda^{-1}\le G\le C P_\lambda^{-1}\), with scalar operators extended to all components. Denote by \(U_J\) the linear readout on an interval \(J\) and \(T_J=(U_J G U_J^*)^{-1/2}U_J\) on its image. It can be the full restriction or either of our observations. We have
\[
     \|T_J P_\lambda^{-1/2}\|\le C,\qquad
          R_{12}=T_1 G T_2^*
\]
for the whitened cross correlation. The cutoffs used below equal one wherever the readouts use field values, including the needed endpoints.

Here are uniform tail bounds, with constants for a fixed stage. On each of our disjoint intervals the maximum singular value satisfies
\[
           1-\|R_{12}\|\ge c\min(1,\theta^2).                     \tag{252'}
\]
Indeed multiplication by a cutoff \(\chi\) equal to one on one interval and zero on the other, with first differences \(O(1/b)\), has operator norm at most \(C(1+\theta^{-1})\) in \(P_\lambda\) energy norm by the product rule. By duality the same bound holds for the inverse energy norm and hence up to constants for the \(G\)-norm. For vectors on the separate intervals apply the two cutoffs to their sum to control the sum of their squared \(G\)-norms by \(C(1+\theta^{-1})^2\) times the squared norm of the sum. Test on the adjoints of the whitened maps to obtain (252').

Also
\[
                \|R_{12}\|_{\rm HS}\le C\min(1,\theta^{-4}).      \tag{253'}
\]
Here are details of the extension of D (2296)–(2297). For \(\lambda\ge1/b\) put \(\tau=\lambda\). For smaller \(\lambda\) put \(\tau=1/b\) and remove the time-constant summand of \(G\), retaining a matrix \(G_*\). In the first case set \(G_*=G\). For distances at least \(c_0 b\), the time kernel satisfies
\[
          |\nabla^j G_*(t)|\le C\tau^{j-1}(b\tau)^{-5},
                      \qquad j=0,1,2 .
\]
In the second case insert a frequency cutoff vanishing within \(1/b\) of zero and equal to one beyond \(2/b\). The degree \(j\) differenced covariance symbol has its \(i\)-th frequency derivative bounded by \(C(\tau+|\omega|)^{j-2-i}\) for \(0\le i\le5\). This follows by differentiating the inverse of \(Q\), using the two first-order differences in each term of \(Q\) and (2271). The inserted cutoff has the required bounds on its transition annulus. Summation by parts five times on the grid gives the estimate since the average of \((\tau+|\omega|)^{j-7}\) is \(O(\tau^{j-6})\) and \(b\tau\ge1\). Insert cutoffs around the intervals with differences \(O(1/b)\) and separated supports. The bound on \(T_J P_\tau^{-1/2}\) still holds. Thus the whitened Hilbert–Schmidt norm from \(G_*\) is bounded by
\[
    C\|P_\tau^{1/2}\chi_1 G_* \chi_2 P_\tau^{1/2}\|_{\rm HS}
                                               \le C(b\tau)^{-4}.
\]
Indeed replace the square roots by the column \((\tau,\nabla_t)\) and its adjoint. Entries then cost \(C\tau(b\tau)^{-5}\) and their number is \(O(b^2)\). The removed summand has bounded rank and bounded whitened norm by the estimate on the remainder and \(\|R_{12}\|\le1\). This proves (253').

It follows from (252')–(253') and the normal-pair formula that the information in one block is bounded by
\[
          C(1+\log(1/\theta))\quad(\theta\le1),\qquad
          C\theta^{-8}\quad(\theta\ge1).                           \tag{254'}
\]
For the first bound use the increasing ratio \(-\log(1-z)/z\). Thus frequencies below \(\theta=\epsilon\) and above \(\theta=D\) cost a fraction tending to zero of \(1+p^3\) as \(\epsilon\downarrow0\), \(D\uparrow\infty\). For example split the small ball into dyadic shells of radii \(2^{-j}\epsilon\). Each nonempty shell has at most \(C p^3 (2^{-j}\epsilon)^3\) points by counting lattice points and excluding zero. The large shells sum with power \(3-8\). The same estimates apply to the tails of the proposed series, including terms beyond the residue range.

It remains to evaluate a compact annulus \(0<\epsilon\le\theta\le D<\infty\). All estimates in the next calculation are uniform there. In the **cross covariance**, keeping the actual normalizations on the two sides, we may replace \(G\) by \(P_\lambda^{-1}\) at \(o(1)\) Hilbert–Schmidt cost. Indeed
\[
        Q-P_\lambda I=C_{\rm curl}^*(W-I)C_{\rm curl}
\]
in symbols, since ordinary curl and divergence squares sum to the scalar Laplacian on links. As \(W(0)=I\), the difference of the two inverse symbols with \(j\) time differences now has derivative bounds \(C(\lambda+|\omega|)^{j-1-i}\), \(i\le5\), by the resolvent identity. The preceding sum by parts and cutoff estimate gain one factor \(1/b\) on the annulus.

In the scalar Maxwell covariance \(P_\lambda^{-1} I\), the temporal observation \(Y_0-\nabla_t\phi\) has covariance \(\lambda^{-2} I\) on time and is independent of the spatial transverse entries. This is the Fourier identity
\[
          \frac{1+|e^{i\omega}-1|^2/\lambda^2}
                    {\lambda^2+|e^{i\omega}-1|^2}=\lambda^{-2}.
\]
In particular its cross block is **zero**. The two transverse polarizations per color each have scalar covariance kernel
\[
      g(t)=
       \frac{e^{-\nu t}+e^{-\nu(b-t)}}{2\sinh\nu\,(1-e^{-\nu b})},
             \quad \nu=2\operatorname{arsinh}(\lambda/2),
                    \quad 0\le t\le b.                             \tag{255'}
\]
This follows by solving the difference equation away from zero with a unit source at zero. Here \(g(0)\asymp b\), \(g(b/2)/g(0)=\operatorname{sech}(\nu b/2)\).

For the slice observation each transverse marginal covariance is \(g(0)I+o(b)\) on that block. The inverse symbol error on averaging over temporal frequencies is \(O(1+\log b)\) by the derivative bound at \(i=j=0\). This proves the lower value \(2d\log\coth(\nu b/2)+o(1)\) also for the slabs, by restriction.

For an upper bound on the slabs, replace the scalar cross kernel by the constant \(g(b/2)\) on each transverse component. This costs \(o(1)\) in whitened Hilbert–Schmidt norm. Indeed choose cutoff widths \(w\ge 2h_0+2\), \(w=o(b)\), tending to infinity, about the two centers. On their supports the differences of orders \(0,1,2\) of the remainder are bounded by \(Cw^2/b,Cw/b,C/b\) from (255'), using zero first derivative at the half-period. After cutoff with differences \(O(1/w)\), the two energy factors as in (253') give entries \(O(1/b)\) and only \(O(w^2)\) entries. This calculation is applied to the spatial transverse input subspace, where (246') restricts to the spatial observations.

Finally a unit constant transverse vector on the interval, with zero temporal record, has squared norm in the inverse **actual** marginal covariance at most
\[
                           g(0)^{-1}+o(1/b).                       \tag{256'}
\]
For any vector of data that norm is the minimum full precision cost of a lift, by least squares after using the full covariance square root. Lift initially by \(g(t)/g(0)\) times the vector, centered on the interval. The scalar cost is \(g(0)^{-1}\). The change in cost to \(Q\) is \(O((1+\log b)/b^2)\), by \(Q-P_\lambda I=O((\lambda+|\omega|)^3)\) and the Fourier coefficients \(1/(\sqrt b\, g(0)(\lambda^2+|e^{i\omega}-1|^2))\). Modify the profile to one on the interval with a cutoff supported within \(O(w)\). Since the original differs from one by \(O(w/b)\) there with first differences \(O(1/b)\), the added vector has energy \(O(w/b^2)=o(1/b)\), including for \(Q\) by ellipticity. Schwarz proves (256').

The whitened constant cross block therefore has rank at most \(2d\) and norm at most \(\operatorname{sech}(\nu b/2)+o(1)\), by factoring through the constant-vector maps on the two intervals. The \(o(1)\) Hilbert–Schmidt error changes the log determinant by \(o(1)\). For instance expand \(-\log(1-z)\) in powers, use the annular norm bound strictly below one, and telescope with the trace norm estimate on differences of \(R_{12}^*R_{12}\) from Schwarz. This proves the matching upper. On this annulus \(\nu b=2\pi |k|/p+o(1)\) uniformly, by the sine and inverse hyperbolic sine formulas. The annulus contains \(O_{\epsilon,D}(1+p^3)\) entries. Combine with (254') and the fixed-stage threshold choice. This proves (251').

### Conclusion of the small-volume calculation

**PROVED from the indicated inputs.** Add (250') and the independent Gaussian log ratio. In (238') use the displayed non-error terms of (250') plus that Gaussian log ratio minus \(D_0\). Its second moment has the stated bound by (233'), (244'), (251') and the normal-pair variance bound, using the convergent shell estimates. Its expectation gives the same answer up to \(o(1+p^3)\) for \(Q_-\) and \(Q_+\). Apply the two simulations and the transfer rule. At a fixed stage the cutoff in \(D_0\) and the earlier counts can be taken arbitrarily late in the required order, with the log estimates uniform in the tuning and the remaining horizon as in D. Thus the conclusions persist for every indicated ordered limiting value. This proves (234')–(236').

**ARGUED — limitation.** This asymptotic does not estimate the law of the blocked color triples in the infrared. The matching used for (2360) of D starts with a diverging **initial** coefficient on a small physical torus. In the link-covariance problem the bare coefficient diverges even at a fixed large physical length. The two uses of weak coupling cannot be interchanged here.


## An infrared restriction without an upper bound on the pressure

**PROVED below under the cited D and R inputs.** Let \(\Pi(t)=t^4p_1(t)\) on one ordinary thermal representative as in D §575, with its common field limits. All lengths below are in the available range, in particular take \(t\) sufficiently large. Then

\[
 \boxed{\qquad \log M(u;(pu)^3)
          \ \ge\ p^3(1-p^{-2})^3 \Pi(u). \qquad}                 \tag{257'}
\]
Thus this lower bound applies directly to \(\mathcal B\) on that representative. More importantly, with the field inputs used for D Theorem 1022 there are constants \(c,c',t_*>0\) such that at **one** \(t\ge t_*\),
\[
          \Pi(t)(1+\log t)^3<c
       \quad\Longrightarrow\quad
       \text{the full spectral gap conclusion of D Theorem 953,
                    with gap at least } c'/t .                    \tag{258'}
\]
No bound on \(\Pi\) at other times or on **any** higher compact pressure is required. Compare D 33743–33781, where (2165) for isolated times includes \(\Pi=O(1)\), and D 34502–34535, where no rate is needed on sets of positive upper log density. In particular, if the indicated gap conclusion fails, then at **all** large \(u\) on that representative,
\[
       \boxed{\qquad
           \mathcal B(u,p)\ \ge\
                    c_1 \left(\frac{p}{1+\log u}\right)^3
                                      \qquad(p\ge2).
              \qquad}                                             \tag{259'}
\]
If a positive measure of the corresponding characters is gapless, (257') and D (2216) also give \(\mathcal B(u,p)\ge c_\eta p^3\) simultaneously in \(p\) on a set of lower logarithmic density at least \(1-\eta\) in \(u\), for each \(\eta>0\). These statements about **gap failure** do not assume that failure of the cube test implies failure of a physical gap.

**Proof of (257').** For a list \(X\) of up to three spectator lengths write
\[
  D_X(s)=p_{|X|+1}(s,X)-p_{|X|}(X),\qquad p_0=0.
\]
By the crossing estimate R 116–122, or (1689) of D as used at D 32440–32450, \(L^2 D_X(L)\le u^2 D_X(u)\) when \(|X|\le2,\ L\ge u\), including opened spectators. Also the densities decrease on opening a period. Hence
\[
       D_{X,L}(u)
          =D_X(u)+D_{X,u}(L)-D_X(L)
                     \ge (1-u^2/L^2)D_X(u).
\]
Use this successively three times with \(L=pu\) and start with \(D_\emptyset(u)=p_1(u)\). Now \(u L^3 D_{L,L,L}(u)\) is precisely the normalized log heat count. This proves (257'), including the subtraction of the open-time pressure.

### The improvement in the many-site bound

**CITED — input and notation.** The proof of (258') modifies the argument of D §§571–578. I specify the change in detail since a single-layer estimate with its full cost would lose the result. Use the fixed-section lists of D 31741–31749, the energy block estimates D 30825–30842 and the continuation and comparison of arrays D 32251–32330, 32475–32527, 33370–33394. In particular the fields below have common polynomial bounds on energy blocks, commute at the prescribed spacelike separations and include their reflected labels. We use D (2069) for the reflections. Take \(h\) large in physical units, and \(N\) sites in the spatial grid of D 33370, 32649, with the real-time supports of each cell inside \(|t_{\rm real}|<\zeta h\). Use \(\zeta\) sufficiently small with slack, as in D 32520. The points can all be at the cell centers. In the cited comparison \(W(h)=h^4p_3(h,h,h)\), as defined in D 32424–32425. We only use \(0\le W(h)\le C h^2\) by R 122. Constants may depend on the fixed representative, the prescribed fields, and specified upper bounds on the number of occurrences **per cell**, never on the number of cells.

**PROVED.** Consider a time-ordered product of \(k\) individual point fields with complex positions \(z=s-it_{\rm real}\), including the nonnegative heat lengths between the real parts and the cutoffs at both ends. Require at least one unit of exterior free length at each end and at least one unit between successive real parts **at the same spatial cell**. At ties across cells use the ordered holomorphic continuation of D 32284–32298. Then
\[
            \|\text{product between the two cuts}\|
                       \le \exp\{C k(1+\log h)\}.                  \tag{260'}
\]
The same applies with any fixed positive clearance in place of one, adjusting the starting threshold and constants. This is an estimate for the **unsmeared** product with the stated margins. There is no dependence on the total length of the layer. In fact for \(0<d_1\le1/2\), the cost per occurrence in the exponent can be replaced by
\[
                   C\big(1+(d_1/h)W(h)+\log(1/d_1)\big).           \tag{261'}
\]

Here is a proof. First take a single time bin of width \(d_1\) with each occupied cell having just one field somewhere strictly inside. Write \(\delta_i\) for its distance in Euclidean position to the nearer cut. The spatial comparison on this bin costs
\[
         \prod_{i\ {\rm occupied}}
                    e^{C(d_1/h)W(h)} C\delta_i^{-C}.               \tag{262'}
\]
The following details explain the use of **individual** clearances and **occupied** cells in this formula.

* At real Euclidean positions use the layer with alternating adjoints, repeating it \(2q\) times and taking the spatial slot comparisons of D 30247–30267, 30281–30283. This gives one repeated reference experiment per occupied mark. An empty slot costs exactly one in the normalized expectation, D 30253. Thus after separating the three directions the number of factors is precisely the number of marks in the bin. Each change of a spatial length has the divisor of D (1940) multiplied by the time repetition count \(2q\). As in D 32487–32497, take \(q\to\infty\) first at fixed mesh. The old transverse volume uses \(2q d_1\) rather than \(2q h\), giving the first factor of (262') by exactly the calculation in D 32507–32509. This use only changes the time repetition length. It does not replace the **spatial** comparison side \(2h\) by \(2d_1\). The reference for each mark is the eighth root of the norm of a bin on that spatial cube, with its eight spatial images. The mark position can be anywhere in the open bin, since the spatial comparisons keep it fixed and only the free time cuts have to lie outside. This last fact is also used in D 33372–33380.
* Pass at strictly interior positions to the list and then to the complex positions by D 32495–32497, 32296–32300. For any fixed geometry and finite array the positive margins suffice there, by taking the approximating boxes inside the bin. In particular the real-time arguments may have size comparable to \(h\) even though \(d_1\) is small. The spatial clearances for the continuation are the original ones in both destination and reference. In a reference there are only eight images. On product disks of radii \(c\delta_i\) about their complex positions use the log submean proof in D 32515–32527. At distinct real parts the estimate from the block bounds is a fixed polynomial in \(1/\delta_i\) and in inverse gaps smaller than one. Indeed allocate at most half each gap on each adjacent side and sum the energy blocks with those flanks. The normalized average of each positive log of an inverse gap is at most \(C+\log(1/\delta_i)\), by scaling the disks, conditioning on one position and integrating \(\log^+(1/|s|)\) against a bounded density on a fixed interval. Ties have zero area measure. The logarithmic mean estimate for each matrix element, uniform in finite-energy unit endpoints, gives the second factor in (262'). It uses only that mark's distance to the cuts. The norm version follows by density.

Partition the time axis into bins of width \(d_1\) with a common origin uniformly shifted over one bin. With probability one all marks are interior, the occupied bins fit inside the cuts, and no occupied cell of a bin has two marks. Use (262') in each occupied bin, submultiplicativity on composition, and contraction in all free intervals. This composition gives the required product, first for strict orders and then by continuation at ties inside bins. Equivalently keep the positive bin clearances, use an energy truncation at each of the finitely many bin boundaries and send it to infinity by the free margins. For each mark \(\mathbb E\log(1/\delta_i)=\log(1/d_1)+O(1)\). There is therefore a common shift for which the **sum** of these logs is no larger than that bound times \(k\). This proves (261'). Taking \(d_1=1/h\) proves (260').

For the uses in D 33444–33569 each cell has a bounded number of occurrences, so the last bound is \(\exp(C_J(1+\log h)N)\). Integrating real times with bounded \(L^1\) norms costs at most another constant per occurrence. Notice that taking a worst inverse gap over all cells would not give this conclusion. The ability to allow continuously varying complex positions, even different ones at every cell, will be used next.


### Moving the lowering filters one cell at a time

**PROVED.** Fix \(J\ge1\). Set \(D_1=\sqrt{J+1}\), let \(0<a\le1,\ ah\ge1\) and use exactly the lowering test of D 33400–33406,
\[
      f(t)=\chi(t/h)(2\pi\sigma^2)^{-1/2}e^{-t^2/(2\sigma^2)+iat},
                           \qquad \sigma^2=h/(aD_1).
\]
Allow the real centers in that statement. With \(m_i\le J+1\) occurrences of this test in cell \(i\), at least eight units between successive positions in each cell and at both free ends, write \(U_1\) for the ordered operator including the free ends, of length at most \(h/2\). Then the replacement for D (2139) is
\[
 \|U_1{\bf1}_{[0,E]}(H)\|\le
   \exp\left\{ C_J(1+\log h)N+hE/2-
                           (c a h/D_1)\sum_i m_i\right\} .         \tag{263'}
\]
Here \(c>0\) does not depend on \(J\). In particular one can take \(J\) large before choosing the required lower bound on \(ah/(1+\log h)\).

Add \(h/2\) to the input heat at cost \(e^{hE/2}\). In a tested matrix element use a separate simultaneous contour displacement for the \(m_i\) variables at each **one** cell, with height \(0\le y_i\le \delta h/D_1\) and a small fixed \(\delta>0\). The convention \(s-it\) makes a displacement \(+iy_i\) in real-time variables use up that much of the additional input heat. The outer margins remain at least one, and all same-cell gaps remain unchanged. Relative ordering between different cells can change arbitrarily. The joint holomorphy for these moves follows from D Lemma 980, since the real times remain inside the allowed spacelike clearance. Bound the integrand with all filter factors removed by (260') **everywhere** in the motions, on unit endpoints. This is the step allowing different displacements in different cells without dividing by a new partition mass at each change.

For clarity, the integrated coefficient bounds at each nonempty cell are as follows. On the box \(|t_j|\le b_1 h\), \(b_1=\zeta/8\), in the variables relative to their centers, the cutoff is one. The remaining part of the original integration has absolute weight at most \(C_J e^{-c_1 D_1 a h}\) by a Gaussian tail. In the box translate all \(m_i\) variables together. The modulus of the Gaussian with modulation at height \(y\) is the unmodulated Gaussian at its real argument times
\[
                e^{-a y+y^2/(2\sigma^2)}\le e^{-a y/2}.
\]
The final translated box has weight at most \(e^{-m_i\delta a h/(2D_1)}\). Differentiate the translated integral with respect to height. Holomorphy expresses this derivative by the sum of the integrals on the two faces in each variable, times unit imaginary factors. Integrating the faces in height gives total weight at most \(C_J(1+\sqrt{a h D_1})e^{-b_1^2 D_1 a h/2}\). The Gaussian on the one fixed coordinate pays the exponential, and the other absolute integrals are bounded by one. These estimates bound the coefficient measures for the field product at the indicated arguments, including the common intermediate height for each face. Their total variation at this cell is at most \(C'_J e^{-c m_i a h/D_1}\), since \(m_i\le D_1^2\). Apply these identities in succession at the different cells, using the still valid product domain. This gives a product of the coefficient costs and just one bound (260') on the resulting field products. This proves (263'). In particular the many-dimensional contour shift does **not** discard an error with only one Gaussian tail for the entire array.

### From (263') to the pressure

**PROVED with the indicated results of D.** I give the dependence on the costs in this step. For each fixed \(K\ge1\) there are \(\eta,\beta_*,c_*,C_*>0\) with the following implication for all sufficiently large \(h\) and sufficiently large sections of the indicated lists. At a single prescribed cell take the lowering \(L\) with \(J\) fixed below. Then
\[
 \begin{split}
    a h\ge C_*(1+\log h),\qquad
    \|P_{K a} L P_{K a}\|\ge e^{-\eta a h}
     \quad\Longrightarrow\quad
              \log M(\beta_*/a)\ge c_* N ,
 \end{split}                                                       \tag{264'}
\]
where \(P_E={\bf1}_{[0,E]}(H)\) and \(N\ge c V/h^3\) for spatial volume \(V\). Use D 33382–33394 for the exact spatial reflection inequality (2137) for \(L\). It does not charge a pressure. In particular every reflected test is still a lowering. This is a use of spatial reflection for the original polynomial insertions. I do not require its extension to a bounded function of an unbounded operator.

For the counting argument use D 33434–33569. Its analytic history estimates (2142)–(2147) now hold with
\[
                    B_J=C_J(1+\log h)
\]
in place of \(C_J(1+W(h))\). Indeed take \(s=\alpha h,\ u_j=4^{-j}s\) with \(\alpha\) small fixed as there. On each contour for constructing \(V_S\) in (2143) and moving the two sets in (2147), positions in the same cell stay separated by a fixed fraction of \(u_j\). At a crossing of the two moving sets their spatial cells are disjoint. The exterior margins used for the bounds in (2144) and for the complementary part after cutting off the new history are likewise at least a fixed fraction of \(u_j\). In particular these statements concern the products **including** their outer heat, not the unpadded \(Y\) alone. Thus (260') and integration give \(e^{B_J N}\) on the neighborhoods for (2141), including after the cuts with their reserved heat. The real translates in the tests and their changes remain within the allowed support margins by taking \(\alpha\) sufficiently small. This proves the replacement in (2144)–(2145) by the same two-segment analytic inequality of D 33436–33442. For the initial input truncation and final output tail bounds of D 33533 and 33566–33569 the remaining half of the reserved heat likewise suffices.

More explicitly, by (2137) and undoing heat on \(P_{Ka}\), the damped full array has norm at least \(e^{-(2K\alpha+\eta)ah N}\). Put \(K'=8K+8\). On input energy above \(K'a N\) the norm is at most \(\exp((B_J-K'\alpha ah/2)N)\). Take \(\eta\le\alpha/4,\ B_J\le\alpha ah/4\), with \(\alpha ah\) sufficiently large. This gives a unit input through \(K'aN\) and an initial history with log norm after the final heat at least \(-(2K+1)\alpha ah N\). As in D 33542–33563, test the vectors \(V_S\) on a family of at least \(e^{bN}\) subsets for a numerical \(b>0\), of pairwise symmetric distance at least \(N/4\). Such a family is supplied by the elementary deletion proof D 32624. At each failure of the normalized pair bound \(e^{-2N}\), (2144)–(2147) add at least \(N/8\) lowerings with the same input. The cost per site stays below
\[
             C_J'\big((2K+1)\alpha ah+B_J\big)
\]
for through \(J\) additions, by the fixed recurrence (2145) with the overlap cost \(2+2M(D_0+B_J)\) of D 33544–33553. Here \(M\) in that recurrence is just the absolute continuation constant. None of these constants requires a lower bound on \(\alpha\), since the geometry of the two-segment estimate is in units of the current \(u_j\).

After \(J\) additions (263') would give an upper log norm per site of
\[
            B_J+
            \left(K'/2-c(1+J/8)/\sqrt{J+1}\right)ah .
\]
Choose \(J\) so the parentheses are below \(-4\), then \(\alpha\) small enough that \(C'_J(2K+1)\alpha<1/4\), then \(C_*\) sufficiently large to absorb all the \(B_J\)'s and the lower bounds on \(\alpha ah\). Require \(h\) large enough that \(u_J\) has the stated margins. This is a contradiction. Hence at an earlier stage all normalized overlaps are at most \(e^{-2N}\). The Gram matrix has norm at most two by the row sums, and at least half of each squared norm lies through energy \(C a N\) by (2144), since \(r=u_j/8\) there is bounded below by a fixed multiple of \(h\). Taking the trace on this low band gives at least \(e^{bN}/4\) levels as in D 33565–33569, and taking \(\beta_* C<b/2\) proves (264').

Finally apply the proof of D 33575–33628 with (264'). Its actual inputs are the list heat density limit, the lowering multiplier and the norm bound on the lists. In detail, for fixed \(K\) use \(K+2\) in (264'); reduce \(\beta_*\) to work simultaneously on the fixed stress labels by monotonicity. If
\[
             ah\ge C_*(1+\log h),\qquad
                     h^3 (\beta_*/a)p_1(\beta_*/a)<c_2             \tag{265'}
\]
for small enough \(c_2\), the premise about the norm is impossible on sufficiently large lists. Between two spectral intervals of radius \(c_3\sqrt{a/h}\) at centers \(x,y\in[0,Ka]\), \(y-x=a\), the uncut multiplier on a matrix is \(\exp(-\sigma^2\mathcal D^2/2)\) with \(\mathcal D(T)=(H-x)T-T(H-y)\). Its inverse has bounded norm by the power series since \(\|\mathcal D\|\le 2c_3\sqrt{a/h}\). The real-time cutoff error is exponentially small in \(ah\) times the matrix norm by the same Gaussian tail. Thus the point form between these bands is bounded by \(C e^{-\eta' ah}\). Reverse the order by adjoints. Use the continuous band cutoffs with energy-damped flanks in D 33603 to pass to the ground limit \(S^0\); the radii can be halved before that passage.

Take the constants \(\delta,K_*,m\) of D 33710–33737. Choose \(K>K_*/\delta\) and \(\chi>0\) so small that \(\chi K_*<\beta_*\). For the single time \(t\) set
\[
                 A=\chi/t,\qquad h=L_0 t(1+\log t)
\]
with \(L_0\) sufficiently large fixed. Then for \(\delta A\le a\le K_* A\) the first condition of (265') holds for large \(t\) and the second follows from (258')'s hypothesis for sufficiently small \(c\), by \((\beta_*/a)p_1(\beta_*/a)\le t p_1(t)\). Partition each of two Borel bands in \([0,K_*A]\) at distance \(\ge\delta A\) into \(O(1+\sqrt{Ah})\) pieces of the above allowable size using the smallest \(a\), choosing centers in the sets. The matrix norm on the two bands is at most \(C(1+Ah)e^{-\eta'\delta Ah}\le A^m\) after increasing \(L_0\) and then decreasing \(c\). This is precisely D (2154) for the chosen stress labels. D Theorems 1021 and 1019, lines 33710–33737 and 33672–33691, give the asserted full spectral gap at least \(A/4\). This proves (258'). Combining with (257') and the given lower inequality of (66) proves (259').

**ARGUED — first limitation on this route.** Even \(p^3\Pi(u)\) a uniformly tiny fraction of \(\log p\) is a statement about one *opened* density. An upper bound for (65) requires control of the closed-section states as well. Conversely (259') loses three logs, and the assumption triggering that estimate concerns the physical gap. It is not a uniform lower bound of the kind in the question.



## Removing the logs using one more measurement

**PROVED below under the same field and list inputs.** This result is for a single thermal representative. Use its expanding cubic ground limit \(S^0\), and the single-vacuum characters \(\chi\) and probability \(\lambda\) of D 31549–31564, 34361–34368, 34428–34440. Write \(m_\chi\) for the physical positive spectral threshold on the character. With \(d\rho_{2,\chi}\) the timelike spin-two measure of stress in the normalization of D 4664–4684, put
\[
    T_\chi(s)=s^6\int_{(0,s^{-2}]} \sigma^2 \,d\rho_{2,\chi}(\sigma),
      \qquad T_0(s)=\int T_\chi(s)\,d\lambda(\chi).
\]
For any fixed \(D_0>0\) let
\[
             L_\chi(t)=\int_1^t(s/t)^{D_0} T_\chi(s)\,\frac{ds}{s},
       \qquad L_0(t)=\int L_\chi(t)\,d\lambda(\chi).                \tag{266'}
\]
These are dimensionless readings in fixed physical units. One can use any fixed positive lower cutoff here. In this section \(T_0\) is a spectral reading, unrelated to a lattice transfer. \(T_0\) uses just the mixture's **two-point** function by D 4715–4717, 34674–34682. It can also be majorized by \(e\,s^5 Z_X(s)\) for the ordinary diagonal shear \(X=T_{11}-T_{22}\), by the integral in D 4688–4695. Indeed \(\sigma^{3/2}e^{-s\sqrt{\sigma}}\ge e^{-1}s\sigma^2\) on the indicated interval.

For any \(C_0<\infty,\ \varepsilon>0\), for all sufficiently large \(t\), one has the following implication with a positive \(c\) independent of \(t,p\):
\[
 \begin{split}
    \lambda\{\chi:m_\chi<1/(4t),\ L_\chi(t)\le C_0\}
               \ \ge\ \varepsilon
 \quad\Longrightarrow\quad
          T_0(t/B_*)\ge c,\quad \Pi(t)\ge c,\quad
            \boxed{\ \mathcal B(t,p)\ge c\,p^3\quad(p\ge2).\ }    \tag{267'}
 \end{split}
\]
Here \(B_*\ge1\) is fixed. On **each** character in the braces (outside the reconstruction null set) \(T_\chi(t/B_*)\ge c\). For \(m_\chi<c_0/t\), with \(c_0>0\) sufficiently small, one has \(T_\chi(t)\ge c\) itself. In particular if a positive fraction are gapless and \(L_0(t)\) is bounded on any specified unbounded set, the lower bound for (65) holds throughout the large end of that set. Use Markov's inequality with \(C_0\) large relative to the fraction. The bound applies on a whole tail if \(T_0\) is bounded on a tail. If \(\mathcal B(t,p)/p^3\to0\) on some sequence \(t\to\infty\) and there is a positive fraction of gapless characters, then \(L_0(t)\to\infty\) there for **every** fixed \(D_0>0\). This conclusion is about the simultaneous choice of limits, as in (257').

The new step in proving (267') is a uniform low-energy lower bound for a point form when the high-energy estimates in the chosen units are controlled. It includes a proof of the estimate proposed as D Lemma 1372. The argument printed there stops at D 45138, at an orbit which might run into the edge of an energy cutoff. I do not take that lemma as an input. I use a bounded local operator obtained by cutting off the **size of the field**. The error on the low-energy space can be made smaller than every power of the inverse time width, with the width measured in units of the unused energy margin. This avoids evolution for long times with a sharply compressed generator.

### Clipping a slow local field

**CITED — point and domain inputs.** Work on a character as above. Use \(F=D_a\) of D 4728–4737, namely
\[
 \begin{split}
   D_2&=\Delta T_{00}-\tfrac32\sum_{ij}\partial_i\partial_j T_{ij}
                                    +\tfrac12\Delta\sum_i T_{ii},\\
   F(t,z)&=a^{-6}D_2(t/a,z/a).
 \end{split}
\]
Use the energy and momenta in these units, thus \(H=H_{\rm phys}/a\), and write \(P_y={\bf1}_{[0,y]}(H)\). Until returning to physical units suppose
\[
      X(y)=\|P_y F(0,0)P_y\|\le C_2(1+y)^d\qquad (y\ge0).         \tag{268'}
\]
This is (2934) of D. Constants in the following estimates are common for fixed \(C_2,d\), in particular do not depend on \(a\). We use the locality and power-domain hypotheses there, including D 34138–34163, 34203–34236 on affiliation for time smears, the argument of D 34262–34302 for a single vacuum and D 45074–45102 on translations. The point form is Hermitian and has mean zero. The exact time charge with moment \(|z|^2/6\) follows by two spatial integrations by parts, D 4662. The time charge and vanishing of a low positive-energy band of this field on the vacuum imply \(m_\chi\) at least half the width in physical units, D 4654–4662, 4680–4684. All these uses are conditional on the unrefereed inputs.

**PROVED.** Let
\[
  1/2\le A\le1,\quad 0<h\le1/2,\quad r\ge1/h,\quad
   x=X(A+h)\le1,\qquad \delta=(hr)^{-1}.
\]
Let \(f\) be a fixed real smooth test supported in \([-1,1]\) and \(V=\int r^{-1} f(t/r) F(t,0)\,dt\). For every positive integer \(N\) there is a bounded Hermitian operator \(C\), localized in a double cone of radius \(2r\), satisfying
\[
        \|C\|\le C_N x,\qquad
                   \|P_A(C-V)P_A\|\le C_N\delta^N .               \tag{269'}
\]
There is no spatial cutoff in the measurement of \(F\) here. The operator \(C\) is obtained from the closed smear, without choosing a selfadjoint extension of \(V\).

If \(x<\delta^N\) or \(x=0\) take \(C=0\) and use the definition of \(x\). Otherwise for \(j\ge0\) write \(V_j=\operatorname{ad}_H^j V\) on the common power domain, where the commutator uses \(H\) first. It is a smear with the \(j\)th derivative test times a phase and \(r^{-j}\). We use two consequences:
\[
 \begin{split}
 \|(1+H)^k V_j P_{A+\theta h}\|&\le C_{N,j,k,\theta} r^{-j} x
                    &&(0\le\theta<1),\\
 \|(1+H)^k (1-P_{A+\theta' h})V_j P_{A+\theta h}\|
          &\le C_{M,j,k,\theta,\theta'} r^{-j}\delta^M
                    &&(0\le\theta<\theta'\le1)
 \end{split}                                                       \tag{270'}
\]
for any fixed integers \(M,k\ge0\). For the second estimate use \(m\) more commutations and invert the energy commutator between separated bands. Its inverse costs at most the reciprocal distance by the integral of left and right semigroups after subtracting the same intermediate energy on both sides. Up through output energy four use distance \((\theta'-\theta)h\), above that use unit bands and distance at least a fixed fraction of the band index. The size of \(m\) can exceed \(M+d+k+3\), so the sum converges by (268') applied before integration of the differentiated test. For the first estimate keep the part through \(A+h\) by (268') with the actual value \(x\), and use the second estimate with \(M\ge N\) on the rest. The same unit-band argument gives \(\|V_j(1+H)^{-k_0}\|\le C_j r^{-j}\) for a fixed large \(k_0\). For example on an input band starting at \(b\) the bound before the input weight, with output band starting at \(b'\), is \(C_m r^{-j}(1+b+b')^d(1+|b-b'|)^{-m}\) by the same inversions for \(|b-b'|\ge2\). Sum with large \(m,k_0\).

Put \(S=\overline V^*\overline V/x^2\), a positive selfadjoint operator. On the power domain \(S=V^2/x^2\), as \(V\) and its formal adjoint preserve that domain. With \(Q=P_{A+h/2}\), for every fixed \(k\ge0\) we have
\[
             \|(\operatorname{ad}_H^k S) Q\|\le C_{N,k} r^{-k}.
                                                                    \tag{271'}
\]
Indeed each product \(V_j V_{k-j}Q\) with intermediate \(P_{A+3h/4}\) costs \(C r^{-k}x^2\) by (270'). On its complement use the power bound for the left operator and the second line of (270') with \(M\ge2N,\ k_0\) powers, on the right. This proves (271'). In particular \(D'=QSQ\) extended by zero is bounded positive with norm at most \(C_N'\).

Choose a fixed real smooth compactly supported \(\phi\) which is one on \([0,C_N']\). Then
\[
                    \|(1-\phi(S))P_A\|\le C_{N,j}\delta^j
                                   \quad(j\ge1).                   \tag{272'}
\]
Here are details near the sharp cutoff. All \(H\)-commutators through order \(j\) of \(e^{iuD'}\), of order \(k\), have norm \(\le C_{N,j}(1+|u|)^k r^{-k}\). For \(k=0\) this is unitarity. For higher orders differentiate the evolution equation with respect to conjugation by \(H\). Use variation of constants with the uncommuted unitary and (271') on differentiated \(D'\), inductively. The differentiation is in norm since \(H\) is bounded on \(Q\). Apply the same Leibniz bound to \(S e^{iuD'}P_A\), using (271') since the input to \(S\) is in \(Q\). Its part with output off \(Q\) thus has norm at most \(C_{N,j}(1+|u|)^j\delta^j\) by \(j\) inversions at distance \(h/2\). One can first cut the output at any finite energy and then exhaust. This part is exactly
\[
                     (S-D') e^{iuD'}P_A .
\]
Duhamel's formula therefore compares \(e^{iuS}\) and \(e^{iuD'}\) on \(P_A\) at cost \(C_{N,j}|u|(1+|u|)^j\delta^j\). The formula follows by differentiating the product of the two unitaries on these inputs, since \(Q\) is inside the domain of \(S\) and \(SQ\) bounded. Integration against the rapidly decreasing Fourier transform of \(\phi\) proves (272') because \(\phi(D')=1\). In particular there was no norm bound for an off-diagonal error acting on **all** of \(Q\) without an energy margin.

Use \(C\) equal to the Hermitian part of \(\overline V\phi(S)\). By D Theorem 1034 and polar decomposition this is localized and has norm at most \(x\sup_{s\ge0}\sqrt s\,|\phi(s)|\). For unit \(\xi\in P_A\),
\[
 \|\overline V(1-\phi(S))\xi\|^2
     =x^2\langle(1-\phi(S))\xi,(1-\phi(S)) S\xi\rangle
                         \le C_{N,j}x^2\delta^j
\]
by (271')–(272'). Use \(j=2N\) and take Hermitian parts on the compression, proving (269').


### The average and the resulting gap at one scale

**PROVED.** For a fixed smooth probability kernel \(l\) in the unit spatial ball write \(l_R(z)=R^{-3}l(z/R)\), \(B_R=\int l_R(z)\alpha_z(V)\,d^3z\). Then for \(R\ge r\),
\[
             \|P_A B_R P_A\|
                   \le C_N\left[\frac{x r^{3/2}}{\sqrt R}
                                    +(hr)^{-N}\right] .           \tag{273'}
\]
In particular this proves D (2938) at its initial radius \(R_0\), with \(r=r_0\); no choice of the later time radii is needed.

Take real signed \(C^\infty\) unit-integral kernels \(q_1,q_3\) supported in the unit time interval and unit spatial ball, respectively, with moments of positive order through \(N\) equal to zero. For example take a linear combination of \(N+1\) fixed distinct dilations of a probability bump using polynomial interpolation at zero in the dilation factor. Average \(C\) of (269') over space-time translations with product test \(q_1 q_3\), obtaining \(C'\). It is Hermitian, localized at radius at most \(4r\), and has norm and first translation derivative norms at most \(C_N x\), by translating the external kernels. Its vacuum expectation has modulus \(\le C_N\delta^N\), since the vacuum belongs to \(P_A\) and \(V\) has mean zero. The spatial \(l_R\) average of \(C'\), compressed to \(P_A\), differs from the same average of \(V\) by \(O_N(\delta^N)\). Indeed first replace \(C\) by \(V\) at that cost even after translations. Removing the \(q_1\) convolution on \(f_r\) and \(q_3\) on \(l_R\) costs \(O_N(r^{-N}+R^{-N})\) in the \(L^1\) norms of the kernels by Taylor expansion with integral remainder and the moment conditions, and the unintegrated compression costs at most \(x\).

For clarity, average \(C'\) over all radii \(u\ge R\) using \(l_u\) and put
\[
        C_{i,u}=\int (z_i/u)l_u(z)\alpha_z(C')\,d^3 z.
\]
The derivative of the average is a sum of spatial commutators \(i[P^{\rm sp}_i,C_{i,u}]\), up to translation signs, by integration by parts. For \(K=H\pm P_i^{\rm sp}\) one has
\[
          \|[C_{i,u},[K,C_{i,u}]]\|\le C_N x^2 (r/u)^3.
\]
Indeed the double integral vanishes off distances \(O(r)\) by locality also for the first derivatives, the two factors cost \(C_N x\) each, and the kernel has bounded \(L^1\) norm and \(O(u^{-3})\) sup norm. Apply D (2197), or the nonnegative expectation of \(K\) under the unitary generated by the Hermitian \(C_{i,u}\) and its upper second-order Taylor bound. Since \(0\le K\le2A\) on \(P_A\), the norm of the compressed derivative is at most \(C_N x(r/u)^{3/2}\) by subtraction. At infinity the averages converge weakly to the mean by D 34282–34286. In brief they do so strongly on the vacuum by the spectral theorem and uniqueness of the spatially invariant vector, and asymptotically commute with every fixed bounded local operator by the volume ratio, so cyclicity gives the assertion. Integrate the derivative bound and include the mean and approximation errors to prove (273').

**PROVED with D Lemma 1371.** There is a \(c_*>0\), depending only on the uniform bounds in (268'), such that
\[
        X(1)<c_*\quad\Longrightarrow\quad X(1/2)=0
                       \quad\Longrightarrow\quad m_\chi\ge a/4 .
                                                                    \tag{274'}
\]
Choose \(f\) a probability. By D (2935), replacing the point matrix by \(P_A B_R P_A\) costs at most \(C_N R h^{-1} r^5(x^2+(hr)^{-N})\). Indeed use the integral of the first commutators along each translation path between the projections. This step uses the **small** boost in D 45084–45102 to control all spatial derivatives through the same \(x\). Put \(z_0=x^{-\nu}\) for \(0<x\le1\), with a sufficiently small fixed \(\nu>0\), and take
\[
                   r=z_0/h,\qquad R=z_0^5/h^3 .
\]
Then \(r^{3/2}/\sqrt R=z_0^{-1}\) and \(R h^{-1}r^5=z_0^{10}h^{-9}\). Taking \(11\nu<1\) and then \(N>11+1/\nu\), the replacement bound and (273') give
\[
                      X(A)\le C h^{-9}X(A+h)^{1+\nu}.            \tag{275'}
\]
The case \(x=0\) follows by compression. Take \(A_j=1/2+2^{-j-1}\) and apply this with \(A=A_{j+1}\), \(h=A_j-A_{j+1}\). If \(X(1)\) is sufficiently small all terms are at most one and \(X(A_j)\to0\). Indeed choose \(-\log X(1)\) larger than one plus \(\sum_{j\ge0}(1+\nu)^{-1-j}(\log^+ C+9(j+2)\log 2)\), and iterate in negative logs, stopping immediately at a zero. This proves the first implication. For the second, the vacuum spectral vector of \(D_2\) on the positive band through \(a/2\) vanishes also for every compact smear, since translation on that band just conjugates the point matrix. Use D (290)–(291) as cited above.

### Getting the uniform hypothesis from the measured spectrum

**PROVED with D Lemma 1046.** In physical units put \(Z(E)=\|P_E D_2 P_E\|_\chi\) at the origin. There are constants \(C_3,d_1<\infty\), common for this character family, such that \(Z(E)\le C_3(1+E)^{d_1}\). This is the power input of D 34591 from the stress bounds and two momentum commutators. For \(a=1/t\le1\) put
\[
                 M_*=\sup_{b\ge a}\frac{Z(b)}{a^6(b/a)^d},
 \qquad d>\max(d_1,6+D_0/2).
\]
I claim
\[
                  M_*^2\le C(1+L_\chi(t)).                        \tag{276'}
\]
This step allows one weighted integral on the earlier scales. Pointwise control throughout them is unnecessary.

The supremum is finite. If positive choose \(b\ge a\) achieving at least half. In units of \(b\), \(D_2/Z(b)\), with the coordinates changed and the field value taken in physical units, satisfies
\[
    Z(y b)/Z(b)\le 2(1+y)^d,\qquad Z(b)/Z(b)=1.
\]
The small-\(y\) part uses monotonicity. Apply D 34541–34573 to this form. For a fixed \(B>1\), the squared norm of the vacuum signal through energy \(B b\) is at least \(c Z(b)^2\). The lemma does not require charge normalization. By D (291) this norm squared is at most \(C_B b^6\int_{(0,(Bb)^2]}\sigma^2\,d\rho_{2,\chi}(\sigma)\), by integrating \(|k|^4/(2\sqrt{\sigma+|k|^2})\) on the spatial ball of radius \(B b\). Hence
\[
                        Z(b)^2\le C b^{12} T_\chi(1/(Bb)).
\]
When \(s=1/(Bb)\ge2\), it is at most \(t\) and for \(s/2\le u\le s\) one has \(T_\chi(u)\ge (u/s)^6 T_\chi(s)\). Thus \(T_\chi(s)\le C (t/s)^{D_0} L_\chi(t)\) by (266'). Using \(2d>12+D_0\) proves the claim in this case. If \(s<2\), use \(b>1/(2B)\) and the original power bound, which gives \(M_*\le C\) independently of \(t\). This proves (276').

On \(L_\chi(t)\le C_0\), (276') and monotonicity give (268') with common constants. If also \(m_\chi<a/4\), (274') implies the common positive lower bound \(X(1)\ge c_*\). To obtain **\(T_\chi(t)\)**, we need the signal through \(a\), not just through a fixed multiple of \(a\). We give that refinement for \(m_\chi<c_0/t\) below. First we establish the pressure assertion for \(m_\chi<1/(4t)\).



**PROVED.** On each character in the braces, apply D Lemma 1046 to \(F/X(1)\), using (268') and (274'). For some common \(0<l<1<B_*\) one has
\[
             \|{\bf1}_{[l,B_*]}(H) F(0,0)\Omega_\chi\|\ge c_*'
                                                                    \tag{277'}
\]
in scaled units. The bound on the shell integral used at (276') now gives \(T_\chi(t/B_*)\ge c'>0\). This proves the first conclusion by integration. Here and below common positive constants can decrease from line to line.

To make a localized bounded response, use a single common real smooth nonnegative space-time mollification \(V\) of \(F\) centered at the origin with total weight one and sufficiently small support in these units. Use compact smooth smearing also in space so all spatial derivatives can be put onto the test. On the vacuum the new Fourier multiplier has modulus at least \(1/2\) throughout the band in (277') by the cone. Take \(L'=\int f(v)V(v)\,dv\) with \(f\) another such time average, \(S=\int g(v)V(v)^\dagger V(v)\,dv\) with the fixed weight of D 34121–34125 positive on the support of \(f\), and \(R_\lambda=(1+\lambda S)^{-1}\), now with \(\lambda>0\) a scalar inverse parameter in place of the character law. Use
\[
       G=c_\lambda\int l_0(v)\,\tau_v
                          \big(\operatorname{Re}(L'R_\lambda)\big)\,dv ,
\]
with a last small real smooth probability \(l_0\). Use these same prescriptions also on the lists and the unselected reconstruction. In all spaces D 34152–34163, 34211–34224 give a localized contraction for a common \(c_\lambda>0\), with generator commutator bounded by \(b_1=\|l'_0\|_1\) in scaled units by differentiating the last kernel. Supports remain inside one fixed space-time box. On the indicated characters
\[
   \|L'(1-R_\lambda)\Omega_\chi\|
            \le C\sqrt\lambda\|S\Omega_\chi\|,\qquad
   \|(1-R_\lambda)L'^\dagger\Omega_\chi\|
            \le \lambda\|S L'^\dagger\Omega_\chi\|.
\]
These follow from (2195) of D and the inverse identity. The last two vector norms involving \(S\) are uniformly bounded by the power estimates from (268'), as in the unit-band proof of (270') with fixed smooth tests. Taking \(f,l_0\) with multipliers at least \(1/2\) in modulus through \(B_*\), and then \(\lambda\) sufficiently small **once**, thus gives
\[
       \langle G\Omega_\chi,w(H)G\Omega_\chi\rangle\ge c'>0 ,
\]
where \(0\le w\le1\) is continuous, supported in \([l/2,2B_*]\) and one on \([l,B_*]\).

The same expectation on the expanding lists with their normalized ground trace, using \(H_L/a\), tends to the integral over the characters. Here the application of D 34431–34459 with \(V\) as chosen above is at **fixed** \(a\). To detail the extension, the field \(V\) at that \(a\) is a fixed linear combination of compactly smeared stress components, by spatial integrations by parts. Thus all the polynomial vector inner products, including the ground expectations of the approximating squared residuals in D (2213), pass with exactly the tests allowed at D 34443–34448. Use those two residuals with \(Q=1+\lambda S\) and our \(L'\). The approximation is made on the unselected reconstruction, where \(Q^{-1}\) preserves the power domain by D 34152–34163. The error bounds for the two vectors before final averaging are the two residual norms times \(\|L'R_\lambda\|\) and one, respectively. These are uniform at the fixed parameters, and the averaged squares of the errors pass by the polynomial identities. The final time averaging acts as a bounded spectral multiplier on those vectors. This proves the claimed passage, using nonnegativity also in the characters outside the braces. No common high-energy normalization is required on those other characters.

For all sufficiently large sections on this sequence,
\[
    w_1=\omega_L(G H_L G)\ge c a,\qquad
      z_1=\omega_L(G H_L^2 G)\le b_1^2 a^2 .
\]
The first inequality uses the positive lower edge of the support of \(w\) and the fraction \(\varepsilon\). Translate to \(N\ge c(a L)^3\) spatial sites with the commutations of (211'), by the fixed support in scaled units and D 31741–31749, 34203–34236. Use (211') at time \(t=1/a\), with \(b=b_1a\), to get \(\log M(t;L,L,L)\ge c N\). Divide by \(L^3\), open as at (209'), and apply (257'). This proves the pressure and link-covariance conclusions of (267').

**PROVED — the tighter spectral interval.** We first note that (275') under (268') holds for **every** \(0<A\le1\), still for \(0<h\le1/2\). In (269')–(273') only the upper bound on \(A\) was used. In the proof of D (2935) the support of the measured time smear is so small that on every \(P_A\) under \(P_1\) its averaging of matrices has norm distance below \(1/2\) from the identity. The boost speed \(c h\) still gives boosted energies on \(P_{A+h/2}\) at most \(A+h\) and separation from \(P_A\) to its complement outside \(P_{A+h/2}\) at least \(h/4\) in the boosted variable. These follow from \((1-Cch)H\le K_v\le(1+Cch)H,\ A\le1\), choosing \(c\) sufficiently small. All other constants in the charge, unit-band and moment estimates at D 45082–45102 use just \(P_A\le P_1\) and these margins. This proves the extension.

It follows that for \(0<q\le1\),
\[
          m_\chi<qa/4\quad\Longrightarrow\quad
                              X(q)\ge c q^{9/\nu}.               \tag{278'}
\]
Indeed use \(q A_j\) in (274')'s iteration. The required negative-log threshold increases by \(9\log(1/q)\sum_{j\ge0}(1+\nu)^{-1-j}=(9/\nu)\log(1/q)\). If the iteration yields zero on \(q/2\), the physical threshold is at least \(q a/4\) as before. Now take \(d'>\max(d,9/\nu)\) and choose \(y\ge q\) within a factor two of the supremum of \(X(y)/y^{d'}\) in the sense used at (276'). For small \(q\), (268') and (278') force \(y<1\), and indeed
\[
                  y\le C q^{1-9/(\nu d')}.
\]
D Lemma 1046 at this new energy scale has common constants depending only on \(d'\) and the localization constants, since \(X(y s)/X(y)\le 2(1+s)^{d'}\). Take \(q>0\) fixed so small that even its fixed upper band edge times \(y\) is at most one. Then \(c_0=q/4\) works. There is a vacuum response of \(F\) through scaled energy one at least \(c' X(y)\ge c' X(q)>0\) with a common constant, and the same shell estimate gives \(T_\chi(t)\ge c\). This proves the remaining assertion of (267').

**ARGUED — what is unproved here.** The auxiliary upper bound in (266') is a genuine restriction. Local finiteness of the stress mass measure gives at most \(T_0(t)=o(t^2)\), by bounding the mass weight by \(t^{-4}\) on the indicated interval. This does not give bounded \(L_0(t)\) at isolated temperatures with small \(\Pi(t)\). Moreover small open pressure is a necessary condition along any sequence beating the stated test with \(p\to\infty\); the converse would still require an upper bound controlling the compact spatial sections.



## A lower bound from even one phase

**PROVED below under the same construction inputs.** In (267') the conclusion about \(\Pi\) and \(\mathcal B\) holds under
\[
          \boxed{\quad
          \text{there is a single supported character with }
               m_\chi<1/(4t),\quad L_\chi(t)\le C_0 .
                  \quad}                                        \tag{279'}
\]
Require the single-vacuum hypotheses used in (267') on this character, as hold off the exceptional null set there. It can be different at every \(t\). There is **no factor for the fraction of such phases**, either in the lower bound or in how large \(t\) must be. The conclusion on \(T_0\) still uses the fraction. In particular, for a sequence with \(\mathcal B(t,p)/p^3\to0\) and \(t\to\infty\), each fixed \(D_0>0\) satisfies
\[
       \inf_{\chi:\ m_\chi<1/(4t)} L_\chi(t)\longrightarrow\infty
                                                                  \tag{280'}
\]
over these supported characters, with empty infimum \(+\infty\). I give a more general local result leading to (279').

The mechanism is to use spatial reflection on **polynomials** at an arbitrarily small real coefficient, at fixed exterior heat length. The polynomials can approximate a prescribed bounded reading from below in the sense of quadratic forms, to arbitrary vacuum accuracy on the one chosen phase. They can be very negative on the full list. There is a quadratic cost in the coefficient to handle those tails even on an arbitrarily large grid of reflected copies. A bound on an energy commutator then allows one to recover the chosen reading simultaneously on average over the grid in states of vanishing energy per site. The order of limits is essential.

### Classes of tests and the statement

**CITED — conventions.** Use D 31053–31083, 31185–31208, 31549–31564, 31616, 31741–31747, 32306–32328, 32507–32513, 32649, 33370–33394, 34138–34163, 34199–34236 and 34443–34447. As in (264'), work at fixed \(h\) sufficiently large in physical units. The supports of a site's fields will lie in the open central box
\[
       O_h=\{|x|_\infty<h/8,\quad |t_{\rm real}|<\zeta h\}
\]
using the small \(\zeta\) of D §552. Leave strict margins, also for the short translations below. Take the reflected grid of D 32649, 33382–33394, with \(N\ge c V_{\rm sp}/h^3\) for section volume \(V_{\rm sp}\). Write \(H\) for its list generator, not rescaled here. The sections expand along the sequence giving \(S^0\). A supported character is a point in the support in D 31192–31194. The angular brackets \(\langle\cdot\rangle_\chi\) denote its vacuum reading.

A polynomial is made of compact smoothly smeared fields in this box as in D 32306, with constants allowed. Time smears at individual spatial points can be used. As in D 32328, 32497 and 34445 allow also finite integrations with finite absolute weight of products of these already smoothed letters over compact parameter sets, continuous in the tests on each of finitely many pieces, and with fixed polynomial bounds on their degrees. This includes a common translation of a product. All applications below use uniform bounds on every fixed number of derivatives of the underlying tests. These integrations are approximated by finite sums for each fixed array using the uniform power estimates, first on the power domain and then with exterior heat on both sides.

For bounded local operators initially use the generators \(V_f R_\lambda\) of D 34211–34224 made from such polynomials \(V\) and all their adjoints, and finite sums and products including the unit. Call these *bounded prescriptions*. Use the same expressions wherever they are evaluated, including on the lists. They have finite norm bounds independent of the section, by (2195) of D, and both they and their adjoints preserve the power domain continuously. Use also smooth compact averages of time translations, their derivatives obtained on the kernels, and products and sums thereof. Reflection of the prescription is by (2069) of D on the original fields with conjugation of coefficients on odd spatial parity. It preserves products and commutes with the adjoint. In a generator it changes also the translations used in \(V_f,S\), and uses the inverse built from the reflected data. In particular it preserves the bound (2195), using an even weight \(g\). This convention needs no implementer of the reflection on a fixed list.

**PROVED.** Let \(W^{(1)},\ldots,W^{(b)}\) be any finite number of such Hermitian bounded prescriptions with bounded first time derivatives on the lists, uniformly in the section. Write \(W^{(k)}_i\) for their copies on the grid. Then for any supported character as in (279') (the two numerical restrictions there are not required) there are finite mixtures of vector states \(\rho\) on the lists with
\[
 \boxed{\begin{split}
        N^{-1}{\rm Tr}\,\rho H &\longrightarrow 0,\\
        N^{-1}\sum_{i=1}^N {\rm Tr}\,\rho W^{(k)}_i
                    &\longrightarrow \langle W^{(k)}\rangle_\chi
                                         \qquad(1\le k\le b).
 \end{split}}                                                     \tag{281'}
\]
This concerns spatial averages of a finite list of local tests. The constructed states need not themselves be ground states. The bounded derivatives needed here are those of the final \(W^{(k)}\), for instance from outer convolutions and products. Norm smoothness will suffice throughout.

### From a bounded prescription to a polynomial lower bound

**PROVED.** For any fixed Hermitian real linear combination \(W\) of the tests and any \(\delta>0\) there is a Hermitian polynomial \(P\) in the same box such that
\[
      P\le W,\qquad
               \langle P\rangle_\chi\ge\langle W\rangle_\chi-\delta.
                                                                  \tag{282'}
\]
The first assertion holds on the common power domain of every list also at every reflected copy. In fact the difference there is a sum or integral of squares \(A^\dagger A\) of local expressions preserving the domain with their adjoints, and bounded positive local terms. This last detail allows multiplication across cells. There is no uniform bound required for \(P\) over the different choices of \(h,\chi,\delta\).

First the polynomial vectors supported in an arbitrarily small open box in \(O_h\) are dense in every power norm on the chosen character's power domain. Here is a proof of the needed local density. If a vector is orthogonal to these vacuum vectors, start with any word in a strictly smaller box. Translate the entire word and then its successive suffixes independently in space-time by sufficiently small real vectors, retaining zero pairing. As a function of any one displacement along a future timelike direction, with the others fixed, the pairing has an analytic continuation to the upper half-plane in the convention \(U(t,0)=e^{itH_\chi}\). Indeed the suffix acts on the invariant vacuum, and a single unitary translation of its vector appears after the preceding factors. Its generator is nonnegative by the cone. The suffix vector is in all energy powers, the preceding polynomial is continuous between suitable power spaces, and the translations commute with those powers. Thus there is continuity through the real boundary from above. The identity on an interval extends to the whole real line by reflection and uniqueness. Use four independent future timelike directions for each suffix and apply this reasoning successively. It gives zero pairing for arbitrary separate real translations of the original smeared factors. Partitions of unity now give zero pairing for all words of compact smooth tests, hence norm density by cyclicity. For power density smooth a norm approximation from a still smaller box by a common time translation with a compact approximate identity inside the margin. The smoothing takes norm convergence to convergence in any prescribed power, the smoothed target converges in that power, and finite sums of the translated words approximate the smoothing there. This proves the assertion. Only **one vector**, not both adjoint actions on it, will be approximated.

Consider a bounded product acting on an arbitrary vector \(\xi\) of the power domain. Approximate the product from right to left. If the current approximant on the right is \(D\xi\) with \(D\) polynomial, and the next factor is \(U=LQ^{-1}\) where \(Q=1+\lambda S\) of D (2190), replace \(U D\) by \(L D'\) with a new polynomial \(D'\). The exact error on this step is
\[
                    U(D-QD') .
\]
Choose \(D'\Omega_\chi\) close in power norms to \(Q^{-1}D\Omega_\chi\) by local density and D (2192). The polynomial residual \(D-QD'\) is as small on that vacuum as desired. For the adjoint factor \(Q^{-1}L^\dagger\) replace \(Q^{-1}L^\dagger D\) by \(D'\) with error
\[
                    Q^{-1}(L^\dagger D-QD') .
\]
Use \(Q^{-1}L^\dagger D\Omega_\chi\) as the new target. Start with \(D=1\). Keeping the unapproximated factors to the left shows that the sum of the errors has the form
\[
                 W-D_*=\sum_j T_j E_j                           \tag{283'}
\]
with \(D_*,E_j\) polynomials, \(T_j\) uniformly bounded localized operators on the lists and the character, and \(\sum_j\|E_j\Omega_\chi\|^2\) arbitrarily small. This identity is on the power domain. In particular the norms needed for \(T_j\) depend on the original expression and coefficients, never on the approximation.

For integrations over parameters use (283') with a finite measure integral included in the sum, putting phases of coefficients into the \(T_j\). At a chosen parameter make all successive approximations strictly within the requested tolerance. With the same chosen polynomials \(D'\), the residuals remain within tolerance in a neighborhood, by continuity of the original polynomial factors in power norms. Use a finite cover and a disjoint Borel subdivision. In particular \(D_*\) and the integrated squared residuals are still polynomials in our convention. The number of steps per term and the bounds for \(T_j\) before integration are unchanged. Translation continuity on the domain follows from the translation action and the domain bounds, with compact parameter sets. The inverses used in the applications with parameters are translates of fixed generators.

Take \(K_j\ge\|T_j\|\) valid also for all reflected copies. Then
\[
      P=\operatorname{Re}D_*-
           \tfrac12\sum_j\left(\gamma K_j^2\,1+
                                       \gamma^{-1} E_j^\dagger E_j\right)
\]
works. Indeed \(W-P\) is the sum of the squares of
\((\sqrt\gamma\, T_j^\dagger+\gamma^{-1/2}E_j)/\sqrt2\)
and the terms \(\gamma(K_j^2\,1-T_jT_j^\dagger)/2\). All factors and bounds have the indicated properties also after reflection. Choose \(\gamma>0\) small and then the residual tolerances sufficiently small, using (283') also for the means. This proves (282'). In particular the inverses are **not** assumed to be polynomial limits in operator norm.


### Replication at small coefficient

**PROVED.** Fix \(P\) as in (282') and \(s>1,\ 2s<h\), for example \(s=2\) for sufficiently large \(h\). On the lists, for real \(\epsilon>0\) small, put
\[
    A_i=1+\epsilon P_i,\quad M_i=1+\epsilon W_i,\quad
    W_\Sigma=\sum_i W_i,\qquad F_N(\epsilon)=
                 \log\|e^{\epsilon W_\Sigma} e^{-sH}\|.
\]
Then
\[
      \liminf_{V_{\rm sp}\to\infty} \frac{F_N(\epsilon)}{N}
                  \ge \log(1+\epsilon\langle P\rangle_\chi)
                                             -C_{P,s,h}\epsilon^2 .
                                                                  \tag{284'}
\]
Throughout, \(V_{\rm sp}\to\infty\) follows the ground extraction under consideration. Constants in the quadratic error can be arbitrarily large at fixed parameters. They are independent of volume and of sufficiently small \(\epsilon\).

First, by D (2137),
\[
  \|e^{-sH}\prod_i A_i\,e^{-sH}\|
                  \ge \|e^{-sH}(1+\epsilon P)e^{-sH}\|^N .       \tag{285'}
\]
Here the one-field proof D 33390–33394 applies verbatim with the **polynomial** as a mark. For precision, give each of its words strict internal Euclidean spacings, keeping the time flanks. Perform spatial reflections of the alternating trace at fixed repetition number. Continue with separate variables for the individual letters inside each word using D 32292–32300 as in 32324–32328. Only exchanges across the spatial boxes are needed. The strict spacelike margin holds also for the images. Remove the internal spacings after smearing by the power bounds as at D 33378. With fixed number of factors, the free flanks also justify this convergence in the traces by expansion with half the flanks reserved. Constants, linear combinations and the specified integrations are allowed by doing the approximations before reflection. The time adjoint reverses a word, and commutes with the spatial reflection rule. Take trace roots as in D 33394. The placements of all copies can be taken the same for all polynomials in the indicated box.

The lower limit of the single norm on the right is at least \(1+\epsilon\langle P\rangle_\chi\). Indeed the character reading of \(P\) is a limit of readings in unit **zero-energy** vectors of the unselected reconstruction, by D 31067–31083, 31192–31194. The character identity for the real-time polynomials follows by applying the character to the compressed tube and taking the smoothed boundary in D 31083. The same argument applies to the extra compact integrations. The zero-energy vectors are norm approximable by polynomial vectors with no support constraint by cyclicity. In each such approximant the norm and the matrix element with \(e^{-sH}(1+\epsilon P)e^{-sH}\) converge from the lists with the direct-sum ground vector of D 34443. This is the common polynomial convergence there, with two exterior heat multipliers. For example approximate each multiplier by smooth compact functions of energy, using that the vectors involved have uniformly bounded powers, then use Fourier inversion and real-time translations. The inserted polynomial is continuous between fixed powers uniformly in the list. The damped operator has bounded norm on the reconstruction by those same power estimates. Thus one can approximate the desired vacuum value arbitrarily well in the order indicated. Direct sums of identical operators have the original norm. This proves the claimed single-site lower bound, with no factor given by the mass of a neighborhood of \(\chi\).

For the upper bound on the left of (285') take \(\epsilon\) so small that all \(M_i\ge1/2\). Then on the power domain,
\[
        \pm\prod_i A_i\ \le\
                     \prod_i(M_i+\epsilon^2 P_i^2) .              \tag{286'}
\]
Indeed each factor on the right minus \(A_i\) is nonnegative with the square representation from (282'). For plus \(A_i\) use
\[
          M_i+\epsilon^2 P_i^2+A_i
                         = M_i+3/4+(\epsilon P_i+1/2)^2 .
\]
Products of these sums at distinct sites are positive by commuting the square factors across cells to both sides of the bounded positive terms, which commute across cells. This is legitimate on the power domain by D 34199, 34203–34236 and the spacelike margins. The bounded positive terms can just be left in the middle. Integrations follow by the same domain bounds. Average the products with all choices of signs having prescribed total sign. This proves (286'), including for a single cell.

For each subset \(S\) of sites we need the bound
\[
       \left\|e^{-sH}\prod_{i\in S} P_i^4 e^{-sH}\right\|
                        \le C_{P,s,h}^{\,|S|}.                    \tag{287'}
\]
Use the comparison of D 32487–32497, 32507–32513 on a layer of width \(2s\), with \(P_i^4\) as the one polynomial at each occupied site. As in (262'), empty sites cost one, and all pressure costs are per occupied site. Here even the time positions can be tied within the site, since its factors are time-smoothed and have a fixed order. The reference with eight copies has bounded norm at these fixed parameters by the power estimates from D 32513. No input about a pressure at growing \(h\) is used.

Test (286') on \(\xi=e^{-sH}\psi\) with \(\psi\) unit. On expanding the product, the term with \(P_i^2\) at \(i\in S\), apart from \(\epsilon^{2|S|}\), is bounded by
\[
      \left\|\prod_{i\notin S} M_i\,\xi\right\|
               \left\|\prod_{i\in S} P_i^2\,\xi\right\|
            \le 2^{|S|}e^{F_N(\epsilon)} C_{P,s,h}^{|S|/2}.
\]
For the second norm use (287'). For the first, insert the missing \(M_i\)'s with inverse cost at most two each, then use \(1+\epsilon W_i\le e^{\epsilon W_i}\) and joint functional calculus of the commuting bounded operators. The damped operator on the left of (285') is bounded Hermitian. Taking the supremum of the absolute diagonal bounds gives an upper bound \(e^{F_N(\epsilon)}(1+C'_{P,s,h}\epsilon^2)^N\). This proves (284'). Paying the arbitrary polynomial cost only in the **quadratic** term is what permits the following limit.

### Energy of the state produced by the bound

**PROVED.** Take a unit maximizing vector \(\psi\) for \(T=e^{\epsilon W_\Sigma}e^{-sH}\), possible by compactness, and put \(d=\|T\|,\ \phi=T\psi/d\). Then
\[
  \frac{\langle\phi,W_\Sigma\phi\rangle}{N}
                     \ge\frac{F_N(\epsilon)}{N\epsilon},\qquad
  \frac{\langle\phi,H\phi\rangle}{N}
                     \le 2\epsilon K/s+C\epsilon^2                \tag{288'}
\]
where \(K\) bounds all the single-site norms of \(W_i\), and \(C\) uses the common derivative bounds. For the first inequality, the function \(x\mapsto\log\|e^{x W_\Sigma}e^{-sH}\psi\|\) is convex by the scalar spectral theorem. Its value at zero is nonpositive and its derivative at \(\epsilon\) is the desired expectation. For the input energy, \(d\ge e^{-\epsilon K N}\) by testing on a ground vector, and \(d\psi=T^*\phi\) gives \(\|e^{sH}\psi\|\le e^{2\epsilon K N}\). Use Jensen to get \(\langle\psi,H\psi\rangle\le 2\epsilon K N/s\).

Now \(e^{\epsilon W_\Sigma}H e^{-\epsilon W_\Sigma}-H\) has real part bounded in norm by \(C\epsilon^2 N\) on the domain. In fact its expansion from the first commutator is a sum of single-site series, since each \([H,W_i]\) commutes with the other sites by locality of the derivatives. The first terms are skew-adjoint and further commutations cost at most \(2K\) apiece on their site. This argument on the domain is justified by bounded first commutators, or the exponential series in graph norm for each finite array. But
\[
 \langle\phi,e^{\epsilon W_\Sigma}H e^{-\epsilon W_\Sigma}\phi\rangle
        =d^{-1}\langle\phi,T H\psi\rangle=\langle\psi,H\psi\rangle .
\]
This proves (288') with an error independent of the total volume after division.

It follows that for each real linear functional on the readings, there are vector states of arbitrarily small energy per site with value at least that functional on the desired point less an arbitrarily small tolerance, on all sufficiently large sections in the sequence. Indeed fix the polynomial for (282') first, then \(\epsilon\) small, and use (284') and (288'). To get simultaneous approximation, fix positive tolerances for the energy per site and the readings. All reading vectors lie in a common bounded set. Use a sufficiently fine finite net of real unit linear functionals and the preceding result for each of them with smaller tolerances. The convex hull of the resulting finite set of reading vectors on each sufficiently large section must come within the reading tolerance of the target. Otherwise separation by the direction of the closest point in the hull contradicts the net estimates, by the common bound. Mixing the corresponding states preserves the energy tolerance. Send both tolerances to zero by a diagonal choice. This proves (281').


### A pressure inequality for a single bounded operator

**PROVED.** In the character let \(A=A^*\) be any contraction in the von Neumann algebra generated by the indicated bounded prescriptions in a smaller open box. Take real \(f\) smooth compactly supported with \(\|f\|_1\le1\) and with the translations of the smaller box by its support inside \(O_h\) with slack. Set
\[
       G=\int f(r)\tau_r(A)\,dr,\qquad B'=i[H_\chi,G],
       \qquad b'=\|f'\|_1 ,
\]
in physical units. For \(w=\langle G H_\chi G\rangle_\chi>0\), \(z=\langle (B')^2\rangle_\chi\) we have
\[
   \boxed{\qquad
      t p_1(t)\ \ge\
          c h^{-3}\frac{w^2}{z}\frac{w}{b'}\,e^{-t z/w}.
                       \qquad}                                   \tag{289'}
\]
Here \(c>0\) is independent of the character, box, field norms and approximation costs. One can use any time in the stated thermal range.

First suppose \(A\) is a bounded prescription with contraction bound on all lists and copies. In (281') use
\[
            W^{(1)}=[G,B']/(2i),\qquad W^{(2)}=(B')^2 ,
\]
with the corresponding expressions at each site on the lists. Both are norm smooth by translation of \(f\). At odd parity reflection the coefficient \(1/(2i)\) changes sign, and so does the time derivative relative to taking that derivative of the reflected \(G\), by (2069). Thus the reflected tests really are \([G_j,B'_j]/(2i),(B'_j)^2\), where \(B'_j=i[H,G_j]\) and \(\|B'_j\|\le b'\). On the character their means are \(w,z\).

Use the entropy argument of (211') on the approximating mixtures from (281'). For detail, write \(w_N,z_N\) for the averages of the two indicated means, including the mixture. For each input unit vector, the commutator identity with the conditional mean subtracted still bounds the absolute mean of the first test by the conditional standard deviation in (212') times \(\|B'_j\psi\|\). It is the **commutator**, not a formula assuming the input has zero energy, that is used here. Average over vectors and sites and use Schwarz. The mean conditional variance is at least \(w_N^2/z_N\). For the mean energy the same opposite rotations give a change of \(\eta N w_N+O(b'\eta^2 N)\), since \(G_j H G_j-(G_j^2 H+H G_j^2)/2=[G_j,B'_j]/(2i)\) on the domain. The variational inequality applied separately to each rotated mixture, then averaged over input vectors, now has just the additional cost \(t\,{\rm Tr}\,\rho H=o(N)\) at fixed \(t\). Hence
\[
 \liminf \frac{\log M(t;{\bf L})}{N}\ge
        \eta\big[(1-C\eta)(w^2/z)\log(1/\eta)-tw-Ctb'\eta\big].
\]
Use \(\eta=c_0(w/b')e^{-t z/w}\) as in (211'), \(w\le\sqrt z\le b'\), \(N\ge c V_{\rm sp}/h^3\), and the opening of the thermal density. This proves (289') in this case.

Here are details for passing to an arbitrary \(A\), including why approximations only on the character suffice even for the contraction constraint. The unital star algebra of the bounded prescriptions in the smaller box is strongly dense in its double commutant. Indeed for any finite tuple of vectors take the closure of the diagonal algebra acting on that tuple. The projection onto this subspace has entries in the commutant by reduction, so the diagonal action of the double commutant preserves the subspace, which contains the tuple itself. This gives simultaneous approximation on the tuple. Hermitian members approximate Hermitian targets first weakly by taking Hermitian parts and then strongly by convexity on each finite tuple, using real Hilbert space separation.

For \(0<\alpha<1\) put \(D=\alpha A/(1+\sqrt{1-\alpha^2 A^2})\). Then \(2D/(1+D^2)=\alpha A\). Approximate \(D\) by Hermitian bounded prescriptions \(D_j\) as above on the two vectors \((D\pm i)^{-1}\Omega_\chi\). The resolvent identity and the norm bound one on \((D_j\pm i)^{-1}\) show that \(2D_j/(1+D_j^2)\) approximates \(\alpha A\) on the vacuum. For each fixed \(j\), use the finite bound for the norm of \(D_j\) valid also on the lists and copies. On that entire spectral interval approximate \(2x/(1+x^2)\) uniformly by real polynomials, dividing by one plus the approximation error to retain contraction. This yields bounded prescriptions with the required universal contraction constraint and with arbitrarily accurate action on the character vacuum, sending \(\alpha\) to one. The means \(w,z\) after time smoothing converge since the first two energy moments of the smoothed vector involve bounded multipliers of the original vector. This proves (289'). The argument also works with smaller choices of the algebra generated by the fields used in D 34211–34224. The spectral cutoffs in it need not themselves be reflected on any finite section.

**PROVED — application.** Under (279') take the contraction used just after (277') before the last time convolution, and that convolution in (289'). Its support fits \(h=Ct\), \(b'\le C/t\), while \(w\ge c/t,\ z\le C/t^2\) by that single-character calculation. All constants are common under the hypothesis on \(L_\chi\). Thus \(\Pi(t)\ge c\). Apply (257') and the given (66). This proves (279')–(280').



### Supported phases and the gap

**PROVED with the field inputs.** Every point of the support in D 31192 is single-vacuum for the selection considered here. Moreover for converging supported characters,
\[
         \chi_j\to\chi,\quad m_{\chi_j}\to0
                       \quad\Longrightarrow\quad m_\chi=0.        \tag{290'}
\]
In particular the following three statements are equivalent.

* The infimum of \(m_\chi\) over the support is zero.
* There exists a gapless character in that support.
* The essential infimum of \(m_\chi\) is zero.

An analogous statement with strictly positive thresholds bounded **below** in the third condition is that an almost surely common positive lower bound is a common bound on the whole support. These are assertions about the limiting physical field theories, not the thermal lists.

For simplicity, D 31192–31198, 31549–31564 supply the reconstruction, symmetries, spectrum condition, power bounds and cyclicity on each supported character before the almost sure simplicity argument. Each point is a limit of simple ones by full measure and metrizability. For any fixed compact polynomial \(Y\) with its support in a fixed bounded box,
\[
   \lim_{u\downarrow0}\ \sup_{\chi\ {\rm simple}}
      \left\|P_{[0,u]}(H_\chi)(Y-\langle Y\rangle_\chi)
                                     \Omega_\chi\right\|=0 .      \tag{291'}
\]
Indeed approximate \(Y\) by the bounded \(C_\lambda=X(1+\lambda X^*X)^{-1}\) with \(X\) its closure as at (208'). Its error on the vacuum is at most \(\lambda\|Y Y^\dagger Y\Omega_\chi\|\), uniformly \(O_Y(\lambda)\) by the common power estimates. Its norm is at most \(1/(2\sqrt\lambda)\). Use D (2198) for the localized \(C_\lambda\) minus its mean. The bound in (291') is at most \(C_Y(\lambda+u/\sqrt\lambda)\), proving the limit.

The vacuum polynomial readings and the spectral readings with continuous compact multipliers converge along any converging sequence of supported characters, by D 31083 and the same argument as D 34445. Use in (291') a continuous multiplier bounded by one, supported through \(u\) on nonnegative energies, and one at zero. By passage to the limit and then \(u\downarrow0\), the projection of every polynomial vector on zero energy in the limiting character is its vacuum mean times the vacuum. Thus the vacuum is simple by cyclicity. Likewise, vanishing of all those spectral readings on an open interval of positive energies passes to the limit. This proves the assertion about a common positive bound on a full-measure set.

For (290'), we record the following form of the record argument. Use the point forms \(j_i=T_{0i}\) of D 33664–33691, 34361–34379 and put
\[
           Z_\chi(A)=\max_i\|P_A j_i P_A\|_\chi .
\]
For \(0<A\le1\) we have
\[
       m_\chi<A/4\quad\Longrightarrow\quad
                   Z_\chi(A)\ge c A^4/(1+|\log A|)^4,            \tag{292'}
\]
by D (2160) on this character, as at D 34379. The fixed probability time smear there has compressed norm at most the point norm. The upper bound \(Z_\chi(y)\le C(1+y)^{d_1}\) is common. Fix \(d>\max(4,d_1)\). For \(x\ge0\) with \(m_\chi<e^{-x}/4\) call \(x\) a record when
\[
   Z_\chi(b)\le 2(b/e^{-x})^d Z_\chi(e^{-x})
                                \quad(e^{-x}\le b\le1).          \tag{293'}
\]
If \(m_\chi< e^{-X}/4\), the measure of records in \([0,X]\) is at least
\[
              (1-4/d)X-O_d(1+\log(1+X)).                          \tag{294'}
\]
Indeed apply D 34101–34110 to \(f(x)=d x+\log Z_\chi(e^{-x})\) on this interval. Its previous supremum \(g\) is nondecreasing, Lipschitz with constant \(d\), and has zero derivative almost everywhere off records, since \(f(x+u)-f(x)\le d u\) for \(u\ge0\). Use \((g(X)-g(0))/d\) and (292'). No hypothesis on the spectrum below \(e^{-X}/4\) other than the inequality on \(m_\chi\) is needed.

At each sufficiently large record \(x\), the normalized forms \(j_i/Z_\chi(A)\) in units \(A=e^{-x}\) have a common polynomial upper bound, and one has compressed norm one through scaled energy one. For \(b\le A\) use monotonicity, for \(A\le b\le1\) use (293'), and for \(b\ge1\) use the original upper bound and (292'). They have mean zero by spatial rotation. Thus D 34541–34573 gives for one \(i\)
\[
          \|{\bf1}_{[l A,B_* A]}(H_\chi) j_i\Omega_\chi\|
                                    \ge c_d Z_\chi(A),            \tag{295'}
\]
with \(0<l<1<B_*\) fixed. Only the bounded band is used to define this vector.

Suppose now \(\chi_j\to\chi\), \(m_{\chi_j}\to0\), but \(m_\chi>0\). Take a fixed \(x_0\) large enough that \(2B_*e^{-x_0}<m_\chi\), and then a fixed \(X>x_0\) so large that (294') guarantees a record in \([x_0,X]\). This works on all sufficiently late \(\chi_j\). By (292') and (295') there is a fixed positive response, possibly very small, in the compact interval \([l e^{-X},B_* e^{-x_0}]\) on at least one of the three original fields on each such character. Smear each at the origin by the same sufficiently narrow compact time probability so the vacuum multiplier has modulus at least one half throughout that interval. Use a continuous nonnegative spectral cutoff equal to one there and supported inside \((0,m_\chi)\). The sum of the three readings converges and vanishes in the limit. This is a contradiction, proving (290'). Compactness and the full-measure assertion above now give the equivalences. This proof also eliminates the exceptional set qualification in (279').

**PROVED — a uniform gap alternative, even if all but a null set are gapped.** On the representative, if the supported characters have no common positive gap, then for every \(\eta>0\) there is \(c_\eta>0\) with
\[
 \boxed{\quad
   \underline\delta\{t:\ \mathcal B(t,p)\ge c_\eta p^3\
                           \text{ for every integer }p\ge2\}
       \ \ge\
   \underline\delta\{t:\ \Pi(t)\ge C c_\eta\}
       \ \ge\ 1-\eta ,
       \quad}                                                     \tag{296'}
\]
where \(\underline\delta\) is lower logarithmic density, \(C=(1-2^{-2})^{-3}\). One may take the first assertion as an inclusion of the measurable set on the right if working without a joint measurability convention on the ordered lower limits. Thus small \(t^4p_1(t)\) tending to zero even just along a set of positive upper log density suffices for a **common** positive lower bound on the gaps over the whole support. The same is true if \(\inf_{p\ge2}\mathcal B(t,p)/p^3\) tends to zero there. This strengthens the alternative using a positive fraction in D 34502–34535.

Indeed use the gapless character from (290'), choose \(d\) in (294') with \(4/d<\eta\) and apply (295') on the records. At \(t=1/A\), use the construction following (277') with the normalized \(j_i\) instead of \(F\). Its hypotheses are precisely the common polynomial bounds and the response (295') after normalization. One may use a small spatial mollification as well, since the momentum is bounded in the frequency band. The bounded generator followed by time smoothing then has \(w\ge c_d A,\ z\le C_d A^2,\ b'\le C_d A\), and fits \(h=C_d/A\). Equation (289') gives \(\Pi(t)\ge c'_d\). Use (257') and the given lower bound in (66) for (296'). For the density implication intersect with the high-pressure set using \(\eta\) strictly smaller than the positive upper density.


## Transferring an entire local operator norm from any ordinary expanding limit

**PROVED below.** There is a stronger way of initiating (264') or (285'). Use **any** ordinary \(S_{\rm r}\) of D 31272–31283 on the representative, including ones where the physical time period goes to infinity simultaneously with the three spatial lengths. The limits here are still taken after mesh removal at fixed periods. Denote by \(H_{\rm r}\) its Hamiltonian, and use the corresponding \(H_\chi\) for any of its supported characters. On the thermal lists use \(H\), time period \(T\), spatial volume \(V_{\rm sp}\), and the same reflected grid as in (285'). Take a single polynomial \(L\) in the box of (281'), with all the conditions there, and \(1<s<h/2\). Then
\[
 \boxed{\quad
 \liminf_{T,{\bf L}\to\infty}
   \left\|e^{-sH}\prod_{i=1}^N L_i\,e^{-sH}\right\|^{1/N}
       \ \ge\ \|e^{-sH_{\rm r}}L e^{-sH_{\rm r}}\|
       \ \ge\ \sup_\chi\|e^{-sH_\chi}L e^{-sH_\chi}\| .
 \quad}                                                          \tag{297'}
\]
The lower limit on the left uses the defining sequence of the selected limit, or its defining filter. The product uses rule (2069) of D. No bound independent of volume on the **total** energy in the expanding thermal states is needed.

The mechanism is to repeat a positive operator **in only part of the time period**, leaving the rest free, and use two additional local polynomials for the vectors at the ends. Reflect this entire experiment. The cost of preparing the vectors can be arbitrarily large per site, but occurs just once at each end regardless of the number of repetitions.

### Proof of (297')

**CITED.** Besides the inputs of (285') and (287'), use D 31283–31298, 31538–31564, 35045 and 35158–35169 for the common calibration, reconstruction and thermal convergence. Use the pressure and list hypotheses as in (257'), in particular \(\log M(t_0;{\bf L})\le C V_{\rm sp}\) at some fixed sufficiently large \(t_0\), by the pressure representation R 92–96 and monotonicity of \(p_4\) as lengths increase. Hence for any fixed \(d>0\)
\[
       0\le\log\frac{M(T-d;{\bf L})}{M(T;{\bf L})}
               \le\frac{C d\,V_{\rm sp}}{T-d-t_0}=o(N) .         \tag{298'}
\]
This follows by comparing slopes of the convex decreasing log heat sum at \(t_0,T-d,T\), with \(h\) fixed. The ratio may be unbounded.

**PROVED.** Abbreviate \(B=e^{-sH}L e^{-sH}\) on the lists and put \(D=e^{-sH}A e^{-sH}\), with \(A\) an arbitrary additional local polynomial in the same box. A subscript \({\rm r}\) will indicate the same definitions in the expanding limit. For fixed \(q\ge1\) take
\[
     d=4(q+1)s,\qquad
     b_T=\frac{{\rm Tr}\big(e^{-(T-d)H}D^*(B^*B)^qD\big)}
                         {M(T;{\bf L})} .
\]
Then
\[
     b_T\ge0,\qquad
     b_T\ \longrightarrow\
      \langle D_{\rm r}\Omega_{\rm r},
               (B_{\rm r}^* B_{\rm r})^qD_{\rm r}\Omega_{\rm r}\rangle .
                                                                  \tag{299'}
\]
For strictly positive Euclidean positions of the letters relative to each other in their order, with all real-time displacements initially zero, this is just common Euclidean reading convergence, using also the free closing gap. For the indicated smears one can use precisely the comparison and approximation of D 35160–35169. In detail, treat the entire string as one mark centered in an enlarged fixed reference cell large enough for its spatial supports, full Euclidean span and all prescribed real-time displacements, including the displacements with either sign. Use (2261) of D at strict positions and on differences as in D 35167. The common fixed reference can be made arbitrarily large at this stage. On it all copies have the required disjoint spatial clearances or disjoint Euclidean intervals at different time bits. First let the spacings internal to each individual polynomial decrease to zero after smearing, using the fixed order. All the spacings **between** successive polynomials stay positive. The differences with these internal spacings left small are arbitrarily small uniformly on the tail by the reference with sixteen copies, exactly as at D 35169. At fixed strict spacings approximate in the ordered holomorphic domains from real Euclidean configurations by D Lemma 981 simultaneously on this reference and on the reconstruction. Every resulting ordinary Euclidean reading converges. The corresponding boundary convergence on the reconstruction uses its power bounds. This proves (299'), including compact integrations by uniform bounds or approximation in the common reference. In particular no trace convergence is inferred from a total-energy cutoff that is fixed while the section grows.


Let \(B_I,D_I\) be obtained by using the products at the \(N\) sites in place of \(L,A\), keeping exactly the same heat on both sides. Spatial reflection as at D 33390–33394 gives
\[
       b_T^N
         \ \le\
         \frac{{\rm Tr}\big(e^{-(T-d)H}D_I^*(B_I^* B_I)^qD_I\big)}
                             {M(T;{\bf L})}
         \ \le\
         \frac{M(T-d;{\bf L})}{M(T;{\bf L})}
                     C_A^{2N}\,\|B_I\|^{2q} .                    \tag{300'}
\]
For the first inequality use the single mark consisting of all the entries of the experiment along one spatial column. Each spatial doubling uses the empty side, keeps the free interval and reflects both the end polynomials and the repeated operator. This applies at the initial finite time period, with \(T>d\). It passes through the word approximation and continuation described for (285'), using (2069) including its commutation with the adjoint. All spacings external to the polynomials stay positive. For the second inequality use \(\|D_I\|\le C_A^N\) by the same comparison as (287'), with \(A\) itself. Here \(C_A\) does **not** depend on \(q\).

Take \(N\)-th roots and use (298')–(299'). With \(A\) fixed one can now let \(q\to\infty\). For any \(c<\|B_{\rm r}\|\), \(c>0\), one can choose \(A\) such that \(D_{\rm r}\Omega_{\rm r}\) has nonzero projection on \((c^2,\infty)\) for \(B_{\rm r}^* B_{\rm r}\). Indeed the local polynomial vectors are norm dense by the suffix-translation proof preceding (283'), valid on the cyclic reconstruction also before selecting a character. Simplicity of the vacuum was not used there. Applying \(e^{-sH_{\rm r}}\), which has dense range, preserves density of the span. By the spectral theorem the right side of (299') is at least \(c^{2q}\) times this fixed positive squared projection norm. Taking \(1/(2q)\)-th powers proves the first inequality of (297'). It includes the zero-norm case.

For the last inequality test the bounded polynomial with its two heat flanks between polynomial vectors made on a character vacuum. The norms and these matrix elements are limits of the ones made on unit zero-energy vectors of the unselected reconstruction, by D 31192–31198, 31549–31564 and the compressed polynomial argument of (285'). In more detail, first use strict orders and the character identity on the compressed words. Continue and approach the smoothed boundary, using the common power bounds with zero-energy endpoints as in D 34445, with the two indicated heat gaps retained. The operator norms of the resulting compressions on zero energy are bounded by those same estimates. This gives the approximation of each scalar value, including the norms squared with the inserted operator omitted. Test on a dense set of vectors on the character by cyclicity. This proves (297').

### Consequences for a common thermal representative

**PROVED.** The following assertions use a common ordinary representative with the stated pressure and field inputs. Let \(\mathscr V\) be the union, over its ordinary expanding limits of the above kind, of all the supported characters. The convention on which periods tend to infinity includes D 31283. Then
\[
 \begin{split}
   \limsup_{t\to\infty} -t^{-1}\log(t p_1(t))
                 &\le \inf_{\chi\in\mathscr V}m_\chi ,\\
   \Pi(t)(1+\log t)^3<c
                 &\ \Longrightarrow\
                      \inf_{\chi\in\mathscr V}m_\chi\ge c'/t
                       \qquad(t\ge t_*).                         
 \end{split}                                                       \tag{301'}
\]
In the absence of such a common positive gap, (296') holds as stated, without a requirement that there be a single expanding limit on which the infimum of the gaps vanishes. Also (280') holds with the infimum taken over this whole collection. Here and below common constants use common bounds in the construction inputs.

In fact (281') holds on the expanding sections for each choice giving \(S_{\rm r}\). Replace (285') and its single-norm argument by (297') on \(1+\epsilon P\) and test on the chosen character vacuum. Everything after (285') used only the uniform estimates on the lists, not the type of expanding limit. This gives (289') as well as (279')–(280') for each such choice. Every supported character is simple by (291') on its own support. To see the first inequality of (301'), on a chosen character take any \(\Delta'>m_\chi\) and use the frequency preparation of (208') in (289'). More explicitly take a bounded Hermitian local contraction having nonzero vacuum weight in a compact positive-frequency interval below \(\Delta'\), by polynomial cyclicity and D Theorem 1034. Take a real time filter with Fourier support in \((-\Delta',\Delta')\) away from zero, nonzero on that interval and its negative. Truncating its Schwartz inverse transform smoothly at large fixed times retains \(w>0\) and \(z/w<\Delta'\) by convergence with the first derivative in \(L^1\). Scale to \(\|f\|_1\le1\) and take \(h\) sufficiently large, all fixed as \(t\to\infty\). This gives \(t p_1(t)\ge c e^{-t\Delta'}\). Take the infimum.


For the second inequality, repeat (264') **starting at the array lower bound**. If on the specified \(S_{\rm r}\), or any one of its supported characters, the premise about \(P_{Ka} L P_{Ka}\) holds, then (297') with \(s=\alpha h\) gives the same lower bound on the \(N\)-th root of the array norm in lower limit, by undoing the two heat flanks on those bands. Halve \(\eta\) in the premise to absorb any limiting loss. The counting proof after (264') thus gives exactly the same pressure conclusion. Hence the inversion after (265') applies directly on that reconstruction, and gives (2154) there with the same constants as before. The only properties for D 33672–33691, 33710–33737 at this point are the stated field, power, locality, covariance, cone and charge hypotheses, available with common bounds by D 31283, 31538–31564 and 31192–31198. This proves the second conclusion of (301'), including the analogous bound above the entire zero space before the character selection.

Finally, if \(\inf_{\mathscr V}m_\chi=0\), for each large \(X\) choose one character in this union with \(m_\chi<e^{-X}/4\), and apply (292')–(295') on the **finite interval** \([0,X]\). The constants used there are the same for all these characters, since D 34379 uses just the common field bounds and covariance and D 34541–34573 is uniform. Equation (289') on that choice now gives the same lower density estimate as (296') by taking \(X\to\infty\). This uses a single pressure function. No common positive lower bound on the measures of supporting neighborhoods across the choices is needed.

**ARGUED — distinction about limits.** This transfer does not say that matrix elements of a large expanding section on arbitrary low states come from vacuum matrices of an expanding limit. It goes in the other direction and never disposes of additional states contributing to the upper bound for (65).


## Replacing the opposite step in the entire covariance measure

**PROVED below.** Return to (65) itself. Here and in the next section assume (181') at fixed \(u,p\). One can disintegrate the exact one-step marginal over just its lower face. Use the following other experiment \(\widetilde P\).

* Sample the two **lower** faces at the two indicated times jointly in the ordinary Wilson torus.
* Given these, sample the other face at each step according to its ordinary law given its own lower face, **independently** on the two sides. Use the same temporal gauge convention as in (64).
* Use exactly the observation channels of (65) with exactly the same powers.

Let \(P\) denote the original experiment, and \(\widetilde C_{ij}\) the posterior covariance in the other experiment. The following estimate holds for every \(\epsilon>0\), **uniformly over prescribed pairs**, also using any individual real quaternion coordinates:
\[
 \boxed{\quad
 m^2\int_0^\infty\!\!\int_0^\infty
     \left\|\ C_{ij}^2\,dP_{a,b}^{\rm data}
        -\widetilde C_{ij}^{\,2}\,d\widetilde P_{a,b}^{\rm data}
     \right\|_1\,da\,db
                \ \le\ C_\epsilon n^{-1/2+\epsilon}.
 \quad}                                                           \tag{302'}
\]
The norm is absolute mass without division by two. Either face at each step may be chosen instead as the retained one, with its joint distribution with the other retained face. For the later one-sided application only the lower-lower and upper-upper versions are needed. The domain of integration can be changed to **any** measurable subset, even with tests bounded by one on both data sets. This estimate controls the observation distribution *and* the integrand, with absolute values before averaging. The comparison of the two unobserved laws in total variation alone, or the comparison just of endpoint information, would not give it.

### Two close pairs of features

**PROVED.** Use \(s=\lfloor \theta n\rfloor\) with \(\theta>0\) fixed as small as needed below, \(k=n/2-1,\ w^2=T^s(x,x),\ c=\langle w,Tw\rangle\), the reference \(\rho\) and the unit row \(r\) of (191'). Put \(d_0=\|w\|^2=M(s)\), \(b_0(x)=Tw(x)/w(x)\). On the one-step space form another reference \(\rho_0\) by giving the retained face marginal \(w^2/d_0\) with the same conditional other face as \(\rho\) given that face. Use index 0 for the lower and 1 for the upper in the original orientation, and first retain 0. Then
\[
 \begin{split}
      d\rho/d\rho_0&=(d_0/c)b_0(x_0),\\
       0\le d_0-c&\le M(s)-M(s+1)\le C/n,\\
       \mathbb E_{\rho_0}|(d\rho/d\rho_0)-1|^2&\le C/n,\qquad
       \mathbb E_{\rho}\|r(x_0)-r(x_1)\|^2\le C/n .               
 \end{split}                                                       \tag{303'}
\]
The second line uses (13) with the new exponent \(s\). The squared deviation of \(b_0\) from one integrates to \(\|(1-T)w\|^2/d_0\le (d_0-c)/d_0\), and the last estimate is (148') with that exponent. The same claims hold with 1 retained by time symmetry.

Give that same retained face marginal \(w^2/d_0\) the **true** other-face conditional and call this law \(\gamma\). Use the common reference on one step
\[
                  \tau=(\rho+\gamma)/2 .
\]
Denote the two densities of \(\rho,\gamma\) relative to it by \(l,l_0\), both bounded by two. Ordinarily, the remaining gap joining \(x_1\) to \(y_0\), and that joining \(x_0\) to \(y_1\), both have length \(k\). In the comparison experiment keeping the two lower faces, both lengths between the retained faces are \(k+1\). Their true joint density against two normalized Haar measures is \(T^{k+1}(x_0,y_0)^2/M(n)\).

Consequently against \(\tau\otimes\tau\) the two densities on unobserved face pairs have **Gram representations** \(\langle v(x),v'(y)\rangle\) and \(\langle\widetilde v(x),\widetilde v'(y)\rangle\), with
\[
 \begin{split}
    v(x)&=\frac{c}{\sqrt{M(n)}}\,l(x)\,
                       (T^{(k-s)/2}\otimes T^{(k-s)/2})
                                     (r(x_1)\otimes r(x_0)),\\
    \widetilde v(x)&=\frac{d_0}{\sqrt{M(n)}}\,l_0(x)\,
                  (T^{(k+1-s)/2}\otimes T^{(k+1-s)/2})
                                     (r(x_0)\otimes r(x_0)).
 \end{split}                                                       \tag{304'}
\]
Use the reversed order on \(y\) for \(v'\), and the retained lower face for both factors in \(\widetilde v'\). Here \(T\) denotes the diagonal operator in the same thermal basis as for \(r\). Transport of the upper links to the lower frame makes no change in the intervening kernels, by the independent gauge invariances of each kernel on its two faces. The second formula gives exactly the asserted conditional law for the other face, since its density multiplier depends on the lower face alone with respect to \(\gamma\).


We claim that for every fixed \(e>0\) small enough, choosing \(\theta\) sufficiently small,
\[
        \mathbb E_\tau\|v-\widetilde v\|^2\le C_e n^{-1+e} ,         \tag{305'}
\]
and likewise on the other side. This is a **weighted** comparison of the conditionals. Put
\[
   q=\langle r(x_0),T^{n-s}r(x_0)\rangle,\qquad
   f=\langle r(x_1),T^{n-1-s}r(x_0)\rangle .
\]
Both are strictly positive. Indeed \(w(x_0)^2 q=T^n(x_0,x_0)\), \(w(x_1)w(x_0) f=T^{n-1}(x_1,x_0)\). The true one-step marginal has density the gauge-fixed step kernel times this last kernel divided by \(M(n)\). Its retained face has density \(w^2 q/M(n)\). Thus
\[
            \frac{l_0}{l}=\frac{c f}{d_0 q},\qquad
            |f-q|\le\sqrt q\,(\|r(x_1)-r(x_0)\|+C/n) .
\]
For the second bound use \(2(n-1-s)\ge n-s\) and
\(\|(1-T)T^{(n-s)/2-1}\|\le C/n\) by the scalar supremum on \([0,1]\). Hence \(\mathbb E_\tau q(l_0-l)^2\le C/n\) by (303'), using \(l^2\le 2l\). In the second line of (304') the squared norm apart from the scalar multiplier is
\[
        \langle r(x_0),T^{k+1-s}r(x_0)\rangle^2
                  \le q^{\,2(k+1-s)/(n-s)}\le q^{1-e}
\]
by concavity, choosing \(\theta\) small. Therefore replacing \(l_0\) by \(l\) there costs \(O_e(n^{-1+e})\) in mean square, by Hölder. The changes of \(d_0\) to \(c\) and of the exponents by \(1/2\) each have cost \(O(n^{-2})\) by (303') and the same scalar supremum estimate. The remaining change of the one row costs \(O(1/n)\). This proves (305'). For different retained faces the two powers \(k+1\) in the joining kernels become \(k,k+2\) in the appropriate order. The same power estimates apply since the exponents differ by at most a constant, with strict slack in the choice of \(\theta\). This proves the claim in all cases.

### Controlling a coefficient error throughout the observations

**PROVED.** I give the details allowing absolute values in (302'). Use \(\mu\) for the posterior under \(\tau\) and its own data. For any of \(v,\widetilde v\), write \(v=C_* D^{1/2} u\), with the same \(D=T^{k-s}\otimes T^{k-s}\), and similarly on the other side, using one finite \(C_*\) sufficiently large and \(\|u\|\le1\) in each case. Indeed all extra spectral powers are nonnegative. Then (187') holds at every desired fixed exponent by (181'). Make \(L_i\) of (188') for each of the two unscaled features \(u\), with parameter \(e\) in place of \(\epsilon\), and write \(F_i\) for their sum. Put
\[
      b_i=\mu[(x_i-\mu x_i)v],\qquad \widetilde b_i=\mu[(x_i-\mu x_i)\widetilde v],
                \qquad D_v=\mu(v-\widetilde v).
\]
At a fixed real coordinate \(i\), write \(\int_*\) for integration over all powers on that side and expectation over the reference data at the indicated power. We have
\[
 \begin{split}
   \|b_i\|+\|\widetilde b_i\|&\le C\sqrt{F_i},
          \qquad m\int_* F_i\le C_e,\\
   m\int_*\left(\|b_i-\widetilde b_i\|^2+
                                      F_i\|D_v\|^2\right)
                              &\le C_e n^{-1+e}.                  \tag{306'}
 \end{split}
\]
The first line follows from (188')–(189'). For the difference of the \(b_i\)'s use (186') for the Hilbert space and (305'), bounding the terminal squared norm by Jensen. The integrals are constant on orbits of size at least \(m/6\) by translation covariance.

For the last term, each \(F_i\) is the second variation in the indicated posterior direction of a common bounded potential \(U\) which we take nonnegative, and its first variation satisfies
\[
                |U_i|^2\le C_e F_i .                             \tag{307'}
\]
It suffices to use finite partial sums with uniform bounds. The square norm term has this property by Schwarz. For a log integral (184'), subtract its infimum and use (184')'s oscillation bound. Its first variation is the negative mean of the random variable whose variance is \(K_i\). Under that integral the radial variable using the **full** positively homogeneous exponent as radius has density proportional to \(r_0^{r-1}e^{-r_0}\), independent of direction, by polar coordinates. The variation is also homogeneous of degree one in the integration variable. Since that radius has mean \(r\) and variance \(r\), its variance contribution gives \(|W_i|^2\le r K_i\) by conditioning on direction and applying Schwarz. Thus the weighted sum satisfies (307') and is bounded uniformly by summing the series in (188')–(189'), with \(5\zeta<2e\).

Apply the differentiation in (186') to \(U\|D_v\|^2\). Twice the derivative of its expectation is the expectation of the sum of
\[
   F_i\|D_v\|^2+2U\|b_i-\widetilde b_i\|^2+
             4U_i\langle D_v,b_i-\widetilde b_i\rangle
    \ \ge\ \tfrac12 F_i\|D_v\|^2-C_e\|b_i-\widetilde b_i\|^2 .
\]
The final expectation of the potential times the squared norm is bounded by \(C_e\mathbb E_\tau\|v-\widetilde v\|^2\) for every upper endpoint. Integrate, pass to the limit on the nonnegative sum and use the same translation symmetry. This proves (306'). In this argument the noise on neither side has been coupled to the noise on the other.


### The division by the likelihood

**PROVED.** In the data law of the two independent references, use the four numbers
\[
   (g,x,y,z)=\left(
    \langle\mu v,\nu v'\rangle,\ 
    \frac{\langle b_i,\nu v'\rangle}{\sqrt{F_i}},\
    \frac{\langle\mu v,b'_j\rangle}{\sqrt{F'_j}},\
    \frac{\langle b_i,b'_j\rangle}{\sqrt{F_iF'_j}}\right) .
\]
Here \(\nu\) is the other reference posterior. Use the same definitions with tildes on the features and responses, with the same \(F_i,F'_j\). Zero factors can be omitted since both covariances then vanish. The two contributions to compare in (302') are \(F_i F'_j\) times
\[
                  \mathcal J(g,x,y,z)=(gz-xy)^2/g^3
\]
at the respective quadruples. By the argument of (190')–(192') on each representation,
\[
    0<g\le C,\qquad |x|+|y|\le C_e g^{1-e},\qquad
                          |z|\le C_e g^{1-2e}.                   \tag{308'}
\]
Only positivity of each kernel was needed there. On the indicated region \(\mathcal J\) is Hölder of exponent \(1-4e\) with uniform constant. Indeed it is bounded by \(C_e g^{1-4e}\), and each first derivative by \(C_e g^{-4e}\). If the smaller denominator is at most twice the distance between the quadruples, use the first bound at both. Otherwise integrate the derivative along the segment, where both denominators stay comparable and (308') still holds with a fixed larger constant.

The distance between the two quadruples is at most a fixed multiple of the sum of
\[
            \|D_v\|+\|b_i-\widetilde b_i\|/\sqrt{F_i}
\]
and the other side's counterpart, by the uniform bounds on the features and the first line of (306'). The measure with density \(m^2 F_i F'_j\) relative to the two references with Lebesgue powers is a product of finite measures of uniformly bounded mass. By (306') the integral of the squared distance is at most \(C_e n^{-1+e}\). Apply Hölder to the preceding estimate on \(\mathcal J\), obtaining \(C_e n^{-(1-e)(1-4e)/2}\), and choose \(e\) small. This proves (302').


### A randomized face and a better rate

**PROVED.** Make the following more symmetric choice \(\bar P\) of the other experiment. Sample two opposite single faces with their true joint law. Independently on the two sides, use that side's face as **either** endpoint of its marked step, with probability \(1/2\) each. Generate the other endpoint given that one by the true one-step conditional, and use the prescribed observation channels. The two choices are **not reported**. In particular the sampled faces are always at separation \(n/2\) in their source law. This convention is different from averaging the four comparisons made in (302'). Then
\[
 \boxed{\quad
 m^2\int_0^\infty\!\!\int_0^\infty
     \left\|\ C_{ij}^2\,dP_{a,b}^{\rm data}
        -\bar C_{ij}^{\,2}\,d\bar P_{a,b}^{\rm data}
     \right\|_1\,da\,db
                \ \le\ C_\epsilon n^{-1+\epsilon}.
 \quad}                                                           \tag{309'}
\]
For example, the two choices of face at **either one** of a prescribed pair give the same integrated readings up to this error after relabeling the corresponding data. This is at fixed shape and does not assume success of the test. The improvement uses cancellation of the first-order change of a symmetric tensor, splitting the heat unevenly in an error estimate, and an \(L^1\) version of (306').

Use \(\tau=(\rho+\gamma_0+\gamma_1)/3\) now, with the two versions of \(\gamma\) made on the same one-step space. Put \(l=d\rho/d\tau,\ l_i=d\gamma_i/d\tau\) for face indices \(i=0,1\). Write \(r_i=r(x_i)\), \(q_i=\langle r_i,T^{n-s}r_i\rangle\), and use \(f\) as before. Thus \(d_0 l_i=c l f/q_i\). For \(0\le d\le k-s\) use the following three tensor features, with common scalar \(c/\sqrt{M(n)}\) suppressed:
\[
 \begin{split}
    U_d^+&=l\,\operatorname{Sym}\big(T^d r_1\otimes T^d r_0\big),\\
    U_d^-&=l\,\operatorname{Alt}\big(T^d r_1\otimes T^d r_0\big),\\
    U_d^0&=\frac{l}{2}\sum_{i=0,1}
                         \frac{f}{q_i}(T^{d+1/2} r_i)^{\otimes2}.
 \end{split}                                                       \tag{310'}
\]
Here \(\operatorname{Sym},\operatorname{Alt}\) are the orthogonal projections for tensor swap. These features are uniformly bounded since \(l,l_i\le3\). The original two-sided density uses a contraction of the \(+\) tensors less one of the \(-\) tensors, with exponents \(d\) and \(k-s-d\), restoring the two scalars. Indeed opposite order on the second step negates the antisymmetric component. The density in the new experiment uses a single contraction of the \(0\) tensors, by (304') with independently averaged choices and fixed source lengths \(k+1\). In particular each of the two nonnegative densities has the structure needed for (308') by taking equal splits, using the **original unsymmetrized** tensor for the first one and the averaged one for the second. Take the sum of their budgets \(F_i\) of (306') with those splits. We may increase it by adding \(\|\mu(h_i W)\|^2\) for any fixed finite list of uniformly bounded additional features \(W\) on this side, with the same spatial symmetries. This simply increases the bounded potential in (307') by the corresponding squared means divided by two.

For \(e>0\) arbitrarily small and \(s/n\) sufficiently small the crucial estimates are
\[
 \begin{split}
   \mathbb E_\tau\|U_{k-s}^+-U_{k-s}^0\|&\le C_e n^{-1+e},\\
   \mathbb E_\tau\|U_{(k-s)/2}^-\|&\le C n^{-1/2}. 
 \end{split}                                                       \tag{311'}
\]
The second follows from (303') by subtracting the tensor with both rows equal. For the first set
\[
   h_1=\|r_1-r_0\|+n^{-1/2},\quad q_*=\max(q_0,q_1),\qquad
   u_i=T^{k-s+1/2} r_i,\quad D_i=u_i^{\otimes2}.
\]
Use \(0<e<1/8\) in what follows. We have
\[
  \|u_i\|^2\le q_i^{1-e},\quad
  |f|\le(q_0 q_1)^{(1-e)/2},\quad
  |\sqrt{q_1}-\sqrt{q_0}|\le h_1 .
\]
The first inequality follows by concavity, since \((2k-2s+1)/(n-s)\ge1-e\). For the second split the power of \(T\) in \(f\) in half and use the same argument. If \(q_*\le 4 h_1^2\), these estimates give
\[
        (|f|/q_i)\|D_i\|
          \le q_i^{(1-3e)/2} q_{1-i}^{(1-e)/2}
          \le C h_1^{2-4e}.
\]
The symmetric tensor satisfies the same bound without its \(l\) factor, using \(u_i\) in both slots at cost \(O(1/n)\) by the scalar supremum. If \(q_*>4 h_1^2\), both \(q_i\ge q_*/4\). In this case
\[
 \begin{split}
  |q_0+q_1-2f|&\le C h_1^2,\qquad |q_i-f|\le C h_1\sqrt{q_*},\\
  \|D_0/q_0-D_1/q_1\|&\le C h_1 q_*^{-1/2-e}.
 \end{split}
\]
For the first use the squared difference with \(T^{n-s}\), plus the \(O(1/n)\) change of the power. For the second use the bound following (304'). For the third, \(\|u_0-u_1\|\le h_1\) and \(|q_0-q_1|\le2h_1\sqrt{q_*}\). Consequently
\[
         \left\|\sum_i(q_i-f)D_i/q_i\right\|
                \le C h_1^2 q_*^{-e}\le C h_1^{2-2e}
\]
by subtracting the common \(D_0/q_0\) in one term. Finally the average of \(D_0,D_1\) differs from the symmetrized cross tensor by \((u_0-u_1)^{\otimes2}/2\). This proves the required pointwise cost \(C l h_1^{2-4e}\) in (310') in both ranges, using boundedness of \(h_1\). Integrate using (303') and decrease the initial \(e\) by a factor two to obtain (311').


Here is the \(L^1\) estimate. For a bounded feature \(W\) with \(\mathbb E_\tau\|W\|\le\delta\le1/2\) and the same translation symmetry, write \(A=\mu\|W\|\), \(V=\mu W\), \(A_i=\mu(h_i\|W\|),\ V_i=\mu(h_i W)\) for real signal coordinates \(i\). Then
\[
   m\int_*\left(F_i\|V\|+\sqrt{F_i}\|V_i\|\right)
                         \le C\,\delta\log(2/\delta).              \tag{312'}
\]
Constants can depend on the uniform bound for \(W\) and that for (307'). First apply (186') to the convex function of posterior means
\[
        (A+\delta)\log(A+\delta)+\|V\|^2/(A+\delta).
\]
Its expected change is bounded by \(C\delta\log(2/\delta)\), since \(\mathbb E A\le\delta,\ \|V\|\le A\) and \(A\) is bounded. Its Hessian controls
\[
          c\,\frac{A_i^2+\|V_i\|^2}{A+\delta},
\]
by taking the squared term \(2\|V_i-V A_i/(A+\delta)\|^2/(A+\delta)\) together with \(A_i^2/(A+\delta)\). For the integral of \(F_i(A+\delta)\) apply (186') to \(U(A+\delta)\) with (307'). The additional term \(2U_i A_i\) is bounded in modulus by \(F_i(A+\delta)/2+C A_i^2/(A+\delta)\), so the summed integral costs at most \(C\delta\log(2/\delta)\). Use translation symmetry to take one coordinate and Schwarz between the two weighted integrals for \(\sqrt{F_i}\|V_i\|\). Finite sums followed by positive limits justify (312').

For the difference of the two densities first subtract the \(0\) tensor from the \(+\) tensor on the first side, then on the second. On the changing side take exponent \(k-s\) and on the other exponent zero. Each individual contraction is independent of this choice, also after taking posterior means and responses. For the antisymmetric contraction take equal exponents. Enlarge \(F_i,F'_j\) by the squared responses to the bounded tensors at exponent zero, as allowed above. Thus any unchanged factors at exponent zero, in the normalized entries of (308'), have uniformly bounded norms. By (311')–(312') the **first** absolute moment of the distance of the two normalized quadruples in the measure of (306') with weight \(m^2F_i F'_j\) is at most \(C_e n^{-1+e}\log^2(2n)\). In detail a difference contributes either the norm of its posterior mean or that of its response divided by \(\sqrt{F_i}\) on the changing side. These are exactly (312'). The antisymmetric term is a product, so one pays the \(O(n^{-1/2}\log(2n))\) estimate on each side. Use (308') and the same Hölder bound for \(\mathcal J\), now with this first moment. This proves (309') by choosing \(e\) small. In particular this proof does not treat the upper and lower components of **one** step as if they could have been conditioned separately in (65).


## One noisy link response on the ordinary one-step marginal

**PROVED below.** Keep (181'). There is a one-sided test whose data have their **ordinary** Wilson distribution, involving one prescribed real link component on one observed step. It is a variational second moment, and has the thermal spectral entropy as an upper budget, attained to a vanishing error by the largest of the three responses below. A version without the variational choice gives a formula for the actual power marginal of (65) with absolute error tending to zero. The estimates here concern **all power subsets**, not just initial segments or neighborhoods of the two endpoints.

Use \(d\pi(t)=T^n(t,t)\,dt/M(n)\) for one spatial face, \(dt\) the normalized Haar measure there. In this section \(t\) is a face variable when it appears in a kernel argument. Write
\[
 \Gamma=T^n/M(n),\qquad
   \psi_t(y)=T^{n/2}(y,t)/\sqrt{T^n(t,t)},\qquad
   S(\Gamma)=-{\rm Tr}\,\Gamma\log\Gamma .
\]
Use the positive spectral subspace, realized in face \(L^2\), for \(\Gamma\). The \(\psi_t\)'s are unit vectors with mean outer product \(\Gamma\) under \(\pi\). Given \(t\), \(\psi_t(y)^2\,dy\) is the opposite-face law.

On just one Wilson step \(x=(x_0,x_1)\) use its **true** marginal and the data \(Z_a\) of power \(a\) on the step, exactly as in (64). Put
\[
     R(x)=\tfrac12\big(|\psi_{x_0}\rangle\langle\psi_{x_0}|
                       +|\psi_{x_1}\rangle\langle\psi_{x_1}|\big),
   \quad \sigma=\mathbb E[R(x)\mid Z_a],\quad
     D_i=\mathbb E[(x_i-\mathbb E[x_i\mid Z_a])R(x)\mid Z_a] .     \tag{313'}
\]
Here \(x_i\) is a single **real coordinate** in the step, for instance the half trace of a prescribed lower spatial link. The use of \(x_0,x_1\) on \(\psi\) always denotes the whole face. Norms of vectors are Hilbert norms, and the subscript \(2\) on an operator denotes Hilbert–Schmidt norm. Define three nonnegative numbers for a fixed observed value,
\[
 \begin{split}
 L_i &=\int \frac{D_i(y,y)^2}{\sigma(y,y)}\,dy,\\
 Q_i &=\sup_{A=A^*}
                \frac{|{\rm Tr}\,D_i A|^2}{{\rm Tr}\,\sigma A^2},\\
 N_i &=\int_0^\infty {\rm Tr}\big[D_i(\sigma+v)^{-1}
                                   D_i(\sigma+v)^{-1}\big]\,dv .
 \end{split}                                                       \tag{314'}
\]
The diagonal in \(L_i\) is given by the ordinary conditional averages in (313'), and the supremum in \(Q_i\) uses bounded Hermitian operators with positive denominator, or finite matrices in an increasing spectral basis of \(\Gamma\). Thus \(Q_i\) only requires squared covariances between a **single link and a scalar function of the step** \({\rm Tr}\,(R(x) A)\), with the indicated second-moment cost and the freedom to choose the function after seeing the data. No pair of tilted laws or powers is used. Below we prove \(L_i\le Q_i\le N_i\) and identify the integrated \(N_i\). The middle quantity uses the symmetric logarithmic derivative metric and the last uses the Hessian of negative entropy. These names are not needed as inputs.

Let \(\mathcal L,\mathcal Q,\mathcal N\) on \([0,\infty)\) have densities \(2m\) times the means of \(L_i,Q_i,N_i\), respectively, using **any one** \(i\). Write \(\nu\) for the first power marginal of (65), including its full normalization, extended by zero,
\[
      d\nu(a)= {\bf1}_{[0,2\beta]}(a)\,
          8m^2\int_0^{2\beta}\mathbb E_{i,j,{\rm data}}
                                  C_{ij}(a,b)^2\,db\,da .       \tag{315'}
\]
Here the average over \(i,j\) in \(\nu\) is over the actual links with the half trace in (65). For any \(\epsilon>0\),
\[
 \boxed{\begin{split}
     \|\nu-\mathcal L\|_1 &\le C_\epsilon n^{-1+\epsilon},\\
     0\le\mathcal L &\le\mathcal Q\le\mathcal N,\qquad
                  \mathcal N([0,\infty))= S(\Gamma)-\mathbb E S(R(x)),\\
     \mathcal N(E)&\le C_\epsilon\mathcal L(E)^{1/4-\epsilon}
                \qquad (0<\epsilon<1/4).
 \end{split}}                                                      \tag{316'}
\]
Here \(0\le\mathbb E S(R(x))\le C(\log n)/n\). The last line holds for all measurable \(E\subset[0,\infty)\), with the uniform constants at fixed shape in (181'). It means that even a concentration of the signal on power sets moving with the mesh cannot disappear from the classical experiment while remaining of fixed size in the matrix entropy calculation. Conversely the comparison of measures without a power loss in line two holds with constant one. Only these latter one-sided inequalities and the first line will be needed for an equivalent test. R 1915–1929 supplies the Shannon bound on **total** information in the limit. Here the entropy is allocated on the original power axis, and \(Q_i\) gives an intermediate bound below the entropy. We prove these facts independently of that sharpening using the matrix responses.

### Identifying the one-sided classical measure

**PROVED.** Use first the randomized experiment in (309'). If \(t\) is the latent face on one side, the actual step \(x\) has its true marginal, and given \(x\) the latent face is \(x_0\) or \(x_1\) with probability \(1/2\) each. This follows because the marginal of \(x\) is the same for both choices. Thus for the opposite **latent** face \(y\) the conditional density given \(Z_a\) is \(\sigma(y,y)\). The conditional mean difference of \(x_i\), on learning \(y\), is \(D_i(y,y)/\sigma(y,y)\). Hence \(L_i\) is its conditional mean square. All three expectations in (314') are independent of \(i\). For \(L_i\) one uses the simultaneous spatial symmetries and the common frames at the observed step. For the other two use also that the induced operations on the thermal face basis are orthogonal and that the row at a face is invariant under its site gauges. The common site gauge acts by arbitrary left and right multiplication on one observed quaternion, allowing any one of its real coordinates in place of the half trace. Face exchange preserves (313') and the single step law.

For a real coordinate the derivative in its observation power of the information with \(y\) is half this mean square, by the Gaussian differentiation used at (35). Equivalently apply (186') to the conditional density in \(y\) with the convex function \(v\log v\), then integrate over \(y\). At each fixed mesh the relevant kernels on compact faces are bounded above and bounded away from zero. Summing over the \(4m\) real coordinates gives \(\mathcal L\). The corresponding first power marginal of the squared-covariance experiment under \(\bar P\), using \(0\le a,b\le2\beta\), has the same formula with \(y\) replaced by the opposite **reported** data of power \(2\beta\). This is the conditional mean-square identity in the proof of (38) summed over real coordinates, with the same site gauge symmetries on the two sides. In particular it is dominated as a measure by \(\mathcal L\), since the reported data are generated independently from \(y\).

For a check of the absolute error, let \(I_0\) be the mutual information between the two exact latent faces, and \(I_{\rm step}\) the information of the two true exact steps. We have
\[
     \mathcal L([0,\infty))\le I_0\le I_{\rm step},
          \qquad I_{\rm step}-B=O(\log n/n).
\]
Indeed at every finite power one can use the information chain rule from \(t\) to \(x\) to the reading, with opposite end \(y\). Use (148')–(151') for the last estimate. By (309') the first marginal in the reported randomized experiment differs from \(\nu\) in absolute mass norm by at most \(C_\epsilon n^{-1+\epsilon}\), so its total mass is at least \(I_0-C'_\epsilon n^{-1+\epsilon}\). The difference from \(\mathcal L\) is nonnegative. This proves line one of (316'), including the part above \(2\beta\).


### Proof of the entropy budget

**PROVED.** For any bounded Hermitian \(A\) use the quotient in (314'). For \(L_i\) take multiplication on the full face Hilbert space by \(D_i(y,y)/\sigma(y,y)\), which is bounded by two in absolute value. Compression to the indicated subspace keeps the numerator and can only decrease the second moment. This proves \(L_i\le Q_i\). Any bounded test in \(Q_i\) can be compressed to increasing finite-dimensional spaces with the numerator and denominator converging by the trace-class property and strong convergence. In an eigenbasis of \(\sigma\) with positive eigenvalues \(p_j\), Schwarz, followed by optimization on finite blocks, gives
\[
 \begin{split}
      Q_i&=\sum_{j,k}\frac{2}{p_j+p_k}|(D_i)_{jk}|^2,\\
      N_i&=\sum_{j,k}\frac{\log p_j-\log p_k}{p_j-p_k}
                                                |(D_i)_{jk}|^2 ,
 \end{split}                                                       \tag{317'}
\]
with the derivative at equality. This entropy Hessian comparison also appears in D 11777–11784. Indeed \({\rm Tr}\,\sigma A^2=\sum(p_j+p_k)|A_{jk}|^2/2\). Integrating the two resolvent factors gives the second coefficient, the average of the reciprocal on the interval between \(p_j,p_k\). Thus \(Q_i\le N_i\). For finite observations \(\sigma\) is injective on the indicated subspace, since the likelihood is strictly positive and the mean \(\Gamma\) is injective there. Null directions if present in a compression can be omitted, since \(-2\sigma\le D_i\le2\sigma\).

For a finite compression to the first \(k\) eigenvectors of \(\Gamma\), denote the projection by \(P_k\), and write \(\sigma_k=P_k\sigma P_k,\ D_{i,k}=P_k D_i P_k\). Use the non-normalized entropy \(S(B)=-{\rm Tr}\, B\log B\), with value zero at a zero eigenvalue. The second variation of \(-S\) at \(\sigma_k\) in direction \(D_{i,k}\) is exactly \(N_{i,k}\) defined by (314') on the compression. For example differentiate the integral of \((1+v)^{-1}1-(\sigma_k+v)^{-1}\) for \(\log\sigma_k\), using cyclicity to get first differential \({\rm Tr}\,D_{i,k}(\log\sigma_k+1)\), then differentiate once more. By (186') the result integrates as
\[
       \frac12\sum_i\int_0^a\mathbb E N_{i,k}\,da'
            = S(P_k\Gamma P_k)-\mathbb E S(\sigma_k(Z_a)).        \tag{318'}
\]
In this formula the sum is over all real coordinates. One may first replace the compressed matrices in the entropy by those matrices plus \(\delta 1\) with \(\delta>0\), when the differentiations use bounded derivatives, then let \(\delta\downarrow0\), using (317') for monotonicity.

For passage in \(k\), the inverse of the compression of \(\sigma+v\) embedded back by zero increases in operator order to \((\sigma+v)^{-1}\) for \(v>0\). This follows by maximizing \(2\operatorname{Re}\langle h,w\rangle-\langle w,(\sigma+v)w\rangle\) over the increasing subspaces and using density. The quadratic form in the resolvent integrand increases too. Indeed for positive \(A\le B\), \({\rm Tr}\, D_i A D_i A\le{\rm Tr}\, D_i B D_i B\) by increasing one factor at a time. The bounded strong limit gives convergence against the Hilbert–Schmidt \(D_i\). Thus the left side of (318') has the required monotone limit.

For clarity about entropy tails, on every such finite compression with ordered eigenvalues \(\lambda_j\) of \(\sigma_k\) and \(0<r<1\),
\[
        \mathbb E\sum_{j>J}\lambda_j^r
                     \le \sum_{j>J}\Gamma_j^r ,                  \tag{319'}
\]
where \(\Gamma_j\) are the decreasing eigenvalues of \(\Gamma\). In fact by the variational characterization the tail eigenvalues are bounded in order by the eigenvalues of the compression onto the coordinates beyond \(J\). The sum of the concave powers of the latter is bounded by the sum of the powers of its diagonal entries in the chosen basis by scalar Jensen in the spectral resolution. Take expectations and apply Jensen once more. The same argument applies to \(\sigma\) and to \(R(x)\) with the respective data laws. The right side tends to zero by (181'), and even uniformly in the mesh at any fixed \(r>0\), by using a smaller exponent first. This proves expected entropy convergence by norm convergence of the compressions, since \(-u\log u\le C_r u^r\) on \([0,1]\). As \(a\to\infty\) the posterior mean in (313') approaches \(R(x)\) in mean square in Hilbert–Schmidt norm by the same compact signal approximation as in (198'). Again (319') gives convergence of mean entropies. This proves the second line of (316') by (318').

Finally the two nonzero candidates for eigenvalues of \(R(x)\) are \((1\pm\langle\psi_{x_0},\psi_{x_1}\rangle)/2\), with nonnegative overlap. We have \(\mathbb E\|\psi_{x_0}-\psi_{x_1}\|^2\le C/n\). To see it, use (303') with \(s=n\) for the row estimate there, which only needs \(M(n)-M(n+1)=O(1/n)\). This uses the reference weight \(w(x_0)w(x_1)\) times the step, with \(w^2=T^n(\cdot,\cdot)\) on the diagonal. For the true law replace that weight by \(T^{n-1}(x_1,x_0)\), which is at most
\[
     w(x_0)w(x_1)+b(x_0)b(x_1),\qquad
     b(x)^2=(T^{n-1}-T^n)(x,x)
\]
by positivity in operator order of the difference. The second product times the step has integral at most \(\|b\|^2=M(n-1)-M(n)=O(1/n)\), and the first costs just the bounded previous normalization. This proves the estimate by boundedness of the squared norm. Use concavity of binary entropy on the small eigenvalue to obtain \(\mathbb E S(R)\le C(\log n)/n\).


### An upper bound on the entropy used in any set of powers

**PROVED.** Let \(\bar V(a)\) be the diagonal integral (197') for the randomized experiment, the same end ordering usable on both sides because of the extra symmetry. There is a useful expression in the variables of (313'):
\[
      \bar V(a)=\mathbb E r(\sigma),\qquad
      r(B)=\|\Gamma^{-1/4} B\Gamma^{-1/4}\|_2 .
                                                                  \tag{320'}
\]
Indeed the kernel of the two exact latent faces relative to \(\pi\otimes\pi\) is the Hilbert–Schmidt inner product of their two projectors between the inverse quarter powers. Its value is
\[
           \frac{M(n)\,T^{n/2}(t,y)^2}{T^n(t,t)T^n(y,y)} .
\]
Take the conditional averages using the independent channels. At any fixed mesh these weighted projectors exist and are bounded in Hilbert–Schmidt norm, by the diagonal of \(T^{n/2}\) and the positive minimum of the denominator. Also \(\mathbb E r(\sigma)\le M(n/2)/\sqrt{M(n)}\), by taking the expectation of the norm before conditioning and using the same diagonal. In particular \(\bar V\) is nondecreasing and uniformly bounded under (181').

For a measurable power set \(E\), put \(U_E=\int_E d\bar V\). We first have
\[
                   U_E\le C_\epsilon\mathcal L(E)^{1/2-\epsilon}
                         \qquad(0<\epsilon<1/2).                  \tag{321'}
\]
To prove this use (213')–(219') for the randomized experiment, with \(f={\bf1}_E\) on the entire nonnegative axis. Its Gram representation for those estimates is (310') with superscript 0 and the equal split. The extra factors \(l_i\) are bounded, with the outside scalar absorbed into \(C_1\); equivalently one may use the reference \((\gamma_0+\gamma_1)/2\) with its own corresponding densities. In both cases the unscaled vector has bounded norm and all positive heat moments (187') are available. The placement of the factor \(m\) and the trace identity in (216') hold unchanged by (320'), or directly from the diagonal calculation, since face exchange, common site gauges and translations all still act and the outputs are generated independently. The trace and response bounds in (218')–(219') used integration over all powers already. One may truncate \(E\) first.

The squared-covariance mass on \(E\times E\) is bounded above by \(\mathcal L(E)\) by the same comparison as for (315'), first taking arbitrary finite upper power and then passing to the limit. On the other hand, summing the lower bound (216')–(217') over the pair of sites and dividing by \(m^2\) gives \(8{\rm Tr}\,\bar R^2\), where \(\bar R\) is the **average** of the \(R_i\) in (215') for the half traces. This operator has trace \(U_E/2\) and the very same rank and discarded-trace bounds (219'), since the projection is common. The proof following (219') gives the lower bound \(c_\epsilon\min(1,U_E)^{2+\epsilon}\). Boundedness of \(U_E\) and decreasing \(\epsilon\) give (321').

We next prove
\[
       \mathcal N(E)\le C_\epsilon U_E^{1/2-\epsilon}
                        \qquad(0<\epsilon<1/2).                    \tag{322'}
\]
The following details on the two Hessians avoid a uniform finite-rank approximation **after** dividing by a possibly very small eigenvalue of a posterior. On trace-one positive matrices \(\sigma\) put \(R_*=r(\sigma)\). Then \(R_*\ge1\) by Schwarz against \(\Gamma^{1/2}\). For a centered direction \(D\) of (313'), denote derivatives by dots and put \(\widetilde D=D-(\dot R_*/R_*)\sigma\). The norm rule gives
\[
           \ddot R_*=\frac{r(\widetilde D)^2}{R_*}.
\]
Here \(r\) is evaluated on differences by the same norm. At each fixed mesh all these derivatives are legitimate on the posterior using bounded weighted features as in (320'). In particular \(d\bar V/da\) is the mean of \(\sum_i\ddot R_{*,i}/2\) by the differentiation proof of (186').

Fix a finite compression to the \(P_k\) above, and let \(X=\sigma_k/R_*\). It obeys \(0<X\le P_k\Gamma^{1/2}P_k\) on that subspace, since the positive weighted matrix divided by \(R_*\) has operator norm at most one. For a twice differentiable scalar function \(F\) use
\[
             \mathcal P_F=R_*{\rm Tr}\,F(X).
\]
In direction \(D\) its second derivative is
\[
 \ddot{\mathcal P}_F=
   \frac{1}{R_*}\,{\rm Hess}\,{\rm Tr}\,F(X)
       [P_k\widetilde D P_k,P_k\widetilde D P_k]
   +{\rm Tr}\big(F(X)-X F'(X)\big)\ddot R_* .                     \tag{323'}
\]
This follows by differentiating \(X\) twice with \(\sigma_k\) affine. We use \(F(x)=x\log x,\ F_\delta(x)=(x+\delta)\log(x+\delta)-\delta\log\delta\) and \(G_\delta=F-F_\delta\), for \(0<\delta\le1/2\). For \(F_\delta\) the second term of (323') is nonpositive by convexity and vanishing at zero. The first is bounded by \(\ddot R_*/\delta\) by (317'), since \(\|P_k\widetilde D P_k\|_2\le r(\widetilde D)\). The Hessian in the first term for \(G_\delta\) is positive semidefinite by comparing the reciprocal averages in (317').

For any fixed \(0<\alpha<1\), both \(|G_\delta(x)|\) and \(|G_\delta(x)-xG_\delta'(x)|\) are at most \(C_\alpha\delta^{1-\alpha}x^\alpha\). This follows on writing \(y=x/\delta\) from \(\log(1+y)+y\log(1+1/y)\le C_\alpha y^\alpha\). Thus with
\[
              b_\delta=C_\alpha\delta^{1-\alpha}{\rm Tr}\,
                                                    \Gamma^{\alpha/2}
\]
the functional \(\mathcal U=\mathcal P_{G_\delta}+b_\delta R_*\) has nonnegative second variation, and \(0\le\mathcal U\le 2 b_\delta R_*\). Use the eigenvalue comparison for \(X\) stated above. In particular the integral over **any** set of powers of the mean sum of its second variations divided by two is at most \(C b_\delta\), by (186') and (320'). For use of the formula at a finite \(k\), the smallest eigenvalue of \(\sigma_k\) is at least the smallest one of \(P_k\Gamma P_k\) times \(e^{-2\sqrt m |z|}\) in the natural Gaussian coordinate \(z=\sqrt a\, Z_a\), by bounded signals of fixed squared length \(m\). The fixed-mesh upper bounds on the weighted features and the Gaussian tails therefore justify all differentiations on compact power intervals, including the boundary at zero by limits.

Finally the Hessian of \(-S(\sigma_k)\) equals that of \(\mathcal P_F\) plus the second derivative of \(({\rm Tr}\,\sigma_k)\log R_*\). In passage to the full operator this extra term gives at most \(\ddot R_*\) pointwise in the limit. Indeed \({\rm Tr}\,\sigma_k\to1\), \({\rm Tr}\,D_{i,k}\to0\), and
\(\frac{d^2}{dv^2}\log r(\sigma+vD)\big|_{v=0}\le \ddot R_*/R_*\).
For a direct integral justification first use a bounded power interval and fixed mesh. The cross derivative involving \({\rm Tr}\,D_{i,k}\) tends to zero in the integral by the uniform fixed-mesh bound on \(\dot R_*\), and \(|{\rm Tr}\,D_{i,k}|\le2\). Then apply (318')'s monotone convergence to the entropy Hessians on \(E\) in that interval, followed by increasing the interval. We obtain
\[
        \mathcal N(E)\le (1+\delta^{-1}) U_E + C b_\delta .
\]
Choose \(\delta=\min(1/2,\sqrt{U_E})\) when \(U_E>0\), using (181') and (320'), and let \(\delta\downarrow0\) otherwise. This proves (322'), and with (321') proves line three of (316').



### What this says about the actual test

**CITED and PROVED from the stated implications of R.** Under the matched selection and heat inputs, for the existential test of the question one can use
\[
          \mathcal K_n =
         2m\int_0^{2\beta}\mathbb E_{Z_a}
             \sup_{A=A^*}
               \frac{|\operatorname{Cov}(x_i,{\rm Tr}(R(x) A)
                                               \mid Z_a)|^2}
                    {\mathbb E[{\rm Tr}(R(x) A^2)\mid Z_a]}\,da    \tag{324'}
\]
in place of \(B\), at **one fixed link**. The expectation here has neither opposite data nor a modified weighting on the observed data. The supremum uses the convention of (314'). In fact \(\mathcal K_n=\mathcal Q([0,2\beta])\) and
\[
           B\le\mathcal K_n+C_\epsilon n^{-1+\epsilon},
                 \qquad \mathcal K_n\le S(\Gamma).                \tag{325'}
\]
These follow from (316') with the appropriate power set. The same statement holds with \(\mathcal N([0,2\beta])\) or with \(S(\Gamma)\) in place of \(\mathcal K_n\). Thus success with (324') suffices. Conversely on a successful representative as supplied by the frozen reductions, at every fixed integer \(p\ge2\) the limiting \(S(\Gamma)\) tends to \(\log r\) at large physical time, by earlier-time domination and the finite-band estimates of R 172–184, 190–195, 1915–1931. In detail the first \(r\) limiting weights tend to \(1/r\), and the entropy of the tail tends to zero by the vanishing tail heat at an earlier fixed fraction. The same domination gives convergence of \(S(\Gamma)\) at each fixed sufficiently large shape. Choose \(p\) arbitrarily large and then \(u\) large at that \(p\). This proves the equivalence with the specified ordering. These results, including (316'), do not replace an upper estimate on (324') by any assertion that the number of significant eigenvalues in its denominator is bounded in the infrared.

**PROVED — the slack in the new comparison.** Write \(\mathcal Q_{\rm all}=\mathcal Q([0,\infty))\). For instance
\[
 \begin{split}
   S(\Gamma)-B\ \ge\
    2m\int_0^\infty\mathbb E\!\sum_{j,k}
        \left(\frac{\log p_j-\log p_k}{p_j-p_k}
                           -\frac2{p_j+p_k}\right)|(D_i)_{jk}|^2
         \,da-C_\epsilon n^{-1+\epsilon}.                         \tag{326'}
 \end{split}
\]
This is just \(\mathcal N([0,\infty))-\mathcal Q_{\rm all}\) before subtracting the error. The integrand is nonnegative even at each separate observation, with the continuous convention on the diagonal. In particular near saturation of the spectral entropy by (65) imposes a condition on the off-diagonal responses between different posterior eigenvalues. By (316'), at fixed shape the **vanishing** of the mass on arbitrary sequences of power sets is common to the four measures there. These claims concern mass with respect to powers. They do not compare all four pointwise densities before integration with uniform constants.


## The limiting face and two strict inequalities for (65)

**PROVED below, using (181').** Work with any joint extraction at a fixed positive shape, refining as necessary. Besides the spectral list there is a probability space on which the whole retained Hilbert space is \(L^2\), with **no remaining orthogonal complement**. Every limit of bounded tests of slabs shrinking to the same Euclidean time acts there by multiplication. In particular the spectrum together with the law of a single unit vector gives *exactly* the limiting \(B\). We obtain quantitative lower bounds on both slacks in
\[
               \log M(u)\le\mathcal B\le S(\Gamma).
\]
The first uses the variation of the heat sum at earlier times. The second controls how nearly the transfer can be represented by one shared classical label and independent samples conditional on that label.

**CITED — related constructions.** D 11734–11743, 13783–13796 give the spectral extraction and the bounded slab operators. D 18731–18742, 18768–18780 introduce the limiting coordinate law and the isometric **embedding**, allowing a proper subspace. The thermal row coordinates and products are also used in D 24920–24975. R 527–544 has the disjoint-class construction with a different small parameter. I use the entropy interpolation of R 1922–1929 and the identification of step and slice informations to vanishing error, as at (316'). All these are unrefereed inputs or points of comparison. The arguments for completeness and the quantitative inequalities follow here.

### Coordinates that span the limiting space

At the cutoff, write \(E_{jn}=-(n/u)\log\lambda_j\) for positive eigenvalues of \(T\) (top one), and use real orthonormal eigenfunctions \(\phi_{jn}\) in Haar space. For zero or missing eigenvalues use infinite energy and zero thermal coordinate. Use the notation
\[
 w_n(x)=\sqrt{T^n(x,x)/M(n)},\quad d\mu_n=w_n^2 dx,\quad
 p_{jn}=e^{-u E_{jn}}/M(n),\quad
 b_{jn}=\phi_{jn}/w_n,\quad
 r_n=(\sqrt{p_{jn}}\, b_{jn})_j .
\]
Thus \(r_n\) is the unit vector \(\psi_x\) from (313') in spectral coordinates. These coordinates are indexed in increasing energy order, with multiplicity. The \(r_n\)'s in this section use length \(n\), not the shorter references of (304').

**PROVED.** Along a further extraction, \(E_{jn}\to E_j\) in the extended half-line and \(r_n\) under \(\mu_n\) converges in law on the unit sphere of \(\ell^2\) in norm, to a random vector \(r\) of law \(\mu\). Write \(J=\{j:E_j<\infty\}\),
\[
 M(t)=\sum_{j\in J}e^{-t E_j},\qquad
 p_j=e^{-u E_j}/M(u),\qquad b_j(r)=r_j/\sqrt{p_j}\quad(j\in J).
\]
Here \(t,u\) are physical times in the limiting expressions and \(n\) denotes lattice time in \(M(n)\) as before. Then
\[
          \boxed{\quad (b_j)_{j\in J}\ \text{is an orthonormal
                          basis of }L^2(\mu).\quad}               \tag{327'}
\]
The limiting heat \(K_t\), acting by \(e^{-t E_j}\) in this basis, has a nonnegative integral kernel for every \(t>0\).

For the extraction, bounded heat at earlier times bounds level counts on bounded energy intervals and gives uniformly vanishing heat tails at every \(t>0\), by using half of \(t\) and cutting by energy. It gives convergence of all the heat sums at times tending to positive values. It also gives tight tails in index in every positive power of the thermal weights. Indeed in decreasing order \(p_{jn}^{a/2}\le C_a/j\) for every \(a>0\). Now \(\mathbb E_{\mu_n}\sum_{j>k}|r_{nj}|^2=\sum_{j>k}p_{jn}\). This proves tightness on the norm sphere by putting successively small tail bounds at a sequence of indices, with summable exceptional probabilities. Coordinates outside \(J\) vanish in the limit. Each retained \(b_{jn}\) is eventually uniformly bounded for its fixed index. Hence the \(b_j\)'s are orthonormal.

Here is a direct energy estimate that also gives (327'). For bounded Lipschitz \(F\) on the sphere write \(v=w_n F(r_n)\). At any positive integer number \(d\) of lattice steps,
\[
 \begin{split}
 a_d&=1-M(n+d)/M(n)\ \le C d/n,\\
 \langle v,(1-T^d)v\rangle
              &\le a_d\big(\|F\|_\infty^2+{\rm Lip}(F)^2\big).
 \end{split}                                                       \tag{328'}
\]
The first inequality uses \(1-e^{-z}\le z\) and bounded thermal mean energy by (181'). To see the second, \(T^d\) applied componentwise to \(w_n r_n\) is \(w_n\) times the vector with components \(\lambda_j^d r_{nj}\). Therefore by the positive kernel,
\[
   (T^d w_n)(x)\ \ge\
             w_n(x)\sum_j\lambda_j^d r_{nj}(x)^2 .
\]
It follows that \(\int w_n(w_n-T^d w_n)_+\le a_d\). In the measure
\(w_n(x)T^d(x,y)w_n(y)\,dx\,dy\) the integral of
\(\|r_n(x)-r_n(y)\|^2/2\) is
\(\langle w_n,T^d w_n\rangle-M(n+d)/M(n)\le a_d\).
Expanding the form on \(v\) into the corresponding half squared difference of \(F\) and \(\int |F|^2 w_n(w_n-T^d w_n)\) proves (328').

Take \(d=1\). The squared norm of \(v\) above energy \(D>0\), including all null directions, is at most the right side divided by \(1-e^{-uD/n}\), of upper limit \(O_F(1/D)\). At a cutoff \(D\) off the limiting list, the lower coefficients converge to the integrals of \(F\) against the \(b_j\)'s and the full squared norm tends to \(\int|F|^2d\mu\). Thus Parseval equality holds for these \(F\). They are dense, for instance by continuous distance cutoffs approximating indicators of closed sets and regularity. This proves (327'). Positivity of \(K_t\) follows on testing between nonnegative bounded Lipschitz functions using \(T^{d}\) with \(ud/n\to t\). The converging coefficients give the assertion by a spectral cutoff as above. Density gives positivity on arbitrary nonnegative \(L^2\) functions. The kernel exists in \(L^2(\mu\otimes\mu)\) by the heat sum, and is nonnegative there by testing on sets in successive finite generating partitions in each variable. Such partitions exist by separability. Their conditional averages converge in \(L^2\) by density of the generated simple functions.

### The algebra seen by shrinking observations

**PROVED.** Take any countable family of uniformly bounded Borel tests of slabs of \(d=o(n)\) steps, also allowing independent extra randomization. On a subsequence each test acts, in the sense of convergence of the retained matrix entries, as multiplication by a bounded measurable function of \(r\). The function is the conditional mean of the limiting test given \(r\), in the joint limiting law of the test and the thermal row at one end of its own slab. The law used for this assertion is the ordinary torus law. The choice of end has no effect.

Indeed the slab reference is the unmarked transfer path between the two faces with endpoint factors \(w_n(x),w_n(y)\). Its total mass lies between \(1-a_d\) and 1. Its absolute mass difference from the true slab marginal is \(O(d/n)\). For \(d>0\) replace \(w_n(x)w_n(y)\) first by \(T^n(x,y)/M(n)\). The ratio is the row inner product, so the change costs at most \(a_d\) by (328')'s proof. The next change to \(T^{n-d}(x,y)/M(n)\) costs at most
\[
        {\rm Tr}(T^{n-d}-T^n)/M(n)=O(d/n)
\]
by bounding the absolute value of this positive semidefinite difference kernel by the product of its diagonal square roots and using contraction of \(T^d\). We use only \(d\le n/2\) on the tail. A single face needs no change. These estimates pass to all conditional variables inside by integration. In particular the two end rows have squared mean distance \(O(d/n)\) also in the true law.

Extract joint weak limits with the rows for bounded test values in closed disks. A matrix entry at two retained indices inserts just the extra factors \(b_{in}(x),b_{jn}(y)\) in the reference calculation. They are bounded for those indices, and one can use the same row for both with \(o(1)\) error. The limiting entry is therefore exactly that of the stated multiplication. Conversely every bounded measurable function of \(r\) can be obtained even **strongly** from bounded slice multiplications. For bounded Lipschitz multipliers, their products with any fixed finite sum of retained \(b_j\)'s are of the same kind, using coordinate truncations if needed. Apply (328') and the coefficient convergence to their products with the corresponding mesh vectors. This gives convergence in norm in the spectral coordinates, including vanishing norm in discarded directions. For a general bounded multiplier, approximate in \(L^2(\mu)\) by bounded Lipschitz functions with the same supremum bound by clipping, and take successively late meshes for finitely many basis tests. Boundedness gives the strong assertion on their dense span and then the whole space. All such multiplications form a maximal abelian operator algebra. Indeed a commuting operator applied to \(1\) determines its action on bounded functions, by commutation, as multiplication by that vector. Testing on indicators shows the multiplier essentially bounded by the operator norm. This statement concerns the whole spatial section. It makes no identification of which functions arise from one *local* part of the section.

The limiting square root of the likelihood and the exact value of the link integral are
\[
 \begin{split}
    k(r,s)&=\frac{K_{u/2}(r,s)}{\sqrt{M(u)}}
                 =\sum_{j\in J}\sqrt{p_j}\,b_j(r)b_j(s),\\
     dP(r,s)&=k(r,s)^2\,d\mu(r)d\mu(s),\\
     \mathcal B&=\int k^2\log k^2\,d\mu d\mu .                     \tag{329'}
 \end{split}
\]
In fact the cutoff square roots have the same formula with subscript \(n\). Under two independent single-face draws, finite truncations converge in law by the coordinate extraction and the \(L^2\) tails are bounded by the square roots of the omitted thermal probabilities. This also proves convergence of the joint laws weighted by the square, by Cauchy–Schwarz for the difference of squares. Uniform integrability for the entropy follows by (237') and (181'). Both marginals of \(P\) are \(\mu\) by Parseval and the unit norm. The last equality uses the \(o(1)\) comparison at (316'), equivalently (309') and (148')–(151'). It applies to any extraction realizing an ordered lower limit subject to the heat bounds, after further selection. The probability space in (329') is characterized using thermal rows, without any need for pointwise convergence of a microscopic list of loops.


### The excess over the log count

**PROVED.** For \(0<h<u/2\),
\[
 \boxed{\quad
 \mathcal B-\log M(u)\ \ge\
     c\,\frac{\big[M(u-h)-M(u)\big]^2}
                     {M(u)\big[M(u-2h)-M(u)\big]} .\quad}          \tag{330'}
\]
Use zero for the quotient if the denominator vanishes. The constant is absolute. At the cutoff the same estimate holds for exact opposite-face information, with \(n\) and an integral shift \(d<n/2\). In particular the lower bound on (65) costs only the additive error of (316') at the cutoff under its hypotheses.

Here is the argument in (329'). Put \(M=M(u)\), \(G=K_{u/2}\), \(z=G/M\) in kernel notation and \(\delta=(\mathcal B-\log M)/2\). Then \(\int G\le1\) by contraction between the two constant unit vectors, \(\int Gz=1\), and
\[
      \delta=1-\int G+\int G(z\log z-z+1).
\]
Kernel integrals here use \(\mu\otimes\mu\). Take \(q=\min(1,2z)\). On \(z\le 1/2\) the convex integrand in parentheses is bounded below by a positive absolute constant. On \(z\ge 1/2\), \((1-z)^2\le C z(z\log z-z+1)\) by the quadratic zero at one and growth at infinity. Thus
\[
       1-\int qG\le C\delta,\qquad M\|q-z\|_2^2\le C\delta.
\]
Put \(G_-=K_{u/2-h}\). Since \(\int qG_-\le1\) by positivity and contraction, we have
\[
 \begin{split}
      A&=\frac{M(u-h)}M-1
         =\langle z,G_--G\rangle_{\rm HS}
                \le C\delta+C\sqrt{\delta D},\\
      D&=\frac1M\|G_--G\|_2^2
         =\frac{M(u-2h)}M-1-2A .
 \end{split}
\]
Both \(A,D\) are nonnegative by the spectral expansion. Either \(C\delta\ge A/2\) or \(C\sqrt{\delta D}\ge A/2\), which proves (330'). At the cutoff use the kernels conjugated to the single-face probability as before, using only integral powers. In particular it is positivity at an **earlier** time and an \(L^2\) approximation by a bounded test that give the extra term.

For example on a successful representative with \(r=1\), at fixed \(p\ge2\) and all large \(u\),
\[
       \mathcal B-\log M(u)\ \ge\ c\,\log M(u) .                   \tag{331'}
\]
Here the section stays fixed at \(L=pu\) during a shift in (330'). To verify this use \(h=1\) in the chosen units. By the estimates cited at (229'), the positive energies are at least \(\Delta/2\), their heat sum \(U=M(u)-1\) is between \(u^{-C_p} e^{-\Delta u}\) and \(u^{C_p} e^{-\Delta u}\), and \(M(C'\log L)\) is bounded. Thus \(M(u-1)-M(u)\ge c_\Delta U\). In \(M(u-2)-M(u)\) the part through \(2\Delta\) is at most \(C_\Delta U\) and above \(2\Delta\) the earlier heat bound gives at most \(C e^{-2\Delta(u-2-C'\log L)}=o(U)\). This proves (331') with a constant allowed to depend on the representative. This statement is **conditional** on success.

### The loss from the spectral entropy

**PROVED.** Define
\[
 R(r,s)=\langle r,s\rangle=\int k(r,z)k(s,z)\,d\mu(z),\qquad
      \eta=\int\|r-s\|^2\,dP(r,s)=2\int(1-R)\,dP .
\]
In particular \(0\le R\le1\) almost everywhere for two independent draws, and \(\eta\) is the mean squared Hellinger distance of the conditional rows at the endpoints of a pair. With \(A=\sum_j\sqrt{p_j}=M(u/2)/\sqrt{M(u)}\),
\[
 \boxed{\qquad
   c\eta\ \le\ S(\Gamma)-\mathcal B\
                     \le C\eta\log(2e A/\eta).
        \qquad}                                                    \tag{332'}
\]
Here \(\Gamma\) is the limiting thermal state with eigenvalues \(p_j\), and the upper bound at zero is zero. Both bounds also hold at a fixed cutoff for exact opposite-face information with the corresponding \(R,\eta,A\). The proof of the upper bound will in particular give a finite label with a controlled error when \(\eta\) is small.

For the lower bound use the scalar interpolation from R 1922–1929, writing
\[
     f_z=\sum_j p_j^{(1+z)/2} b_j\otimes b_j,\qquad
          H(z)=\int f_z\, k^{\,1+z}\,d\mu d\mu .
\]
One may first work at cutoff and pass to the limit. Then the kernel \(k\) is strictly positive and bounded above and below, and the heat sums give absolute convergence in \(L^2\) of the needed expansions and first derivatives at the boundary. On the strip \(0\le\Re z\le1\), \(|H|\le1\), using the \(L^2\) bound on the left, the pointwise bound \(|f_{1+it}|\le1\) on the right and the strip maximum principle as in R. Also \(H(0)=1\) and \(H'(0)=(\mathcal B-S(\Gamma))/2\), with \(\mathcal B\) interpreted here as the exact information.

Apply the strip Poisson inequality to \(1-\Re H\ge0\) at a real \(x\) decreasing to zero. The kernel for the right side is
\(\sin(\pi x)/(2(\cosh(\pi t)+\cos(\pi x)))\), by the half-plane map \(z\mapsto e^{i\pi z}\) and the ordinary Poisson kernel. Divide by \(x\), keep just \(|t|\le1\), and use the derivative at zero. This gives
\[
       S(\Gamma)-\mathcal B\ \ge\
          c\int_{-1}^1(1-|t|)\int(1-|f_{1+it}|)\,dP\,dt .
\]
For fixed \(r,s\), set \(a_j=r_j s_j\), \(\xi_j=\log(p_j)/2\). The right-line function inside the modulus is \(\sum_j a_j e^{it\xi_j}\). The triangle weight of integral one has Fourier transform in \([0,1]\), since it is the convolution of two centered unit-interval densities. Thus the integral of the modulus **squared** against that weight is at most the sum of products \(a_i a_j\) with the same sign, at most \((1+R^2)/2\) by \(\sum |a_j|\le1\). Since \(1-|v|\ge(1-|v|^2)/2\) for \(|v|\le1\), this proves the lower bound in (332'). Passing from cutoff uses the convergence in (329'), including the row inner product against the square-weighted law, and convergence of the entropy by heat domination.

For the upper bound we give details. A bound on entropy used below is the following. In a probability mixture of density matrices \(\sigma_i\) of mean \(\Gamma\), let \(p_{ij}\) be their decreasing eigenvalues, \(e_i=1-p_{i1}\), and \(e_*=\mathbb E e_i\). Then
\[
         \mathbb E S(\sigma_i)
                   \le e_*+2e_*\log(A/e_*) .                       \tag{333'}
\]
Indeed \(\mathbb E\sum_j\sqrt{p_{ij}}\le A\) by diagonalizing the mean and using scalar Jensen twice as in (319'). The first eigenvalue costs at most \(e_i\). For the others use Jensen on \(\log(1/\sqrt{p_{ij}})\) with weights given by the mixture probabilities times \(p_{ij}/e_*\). This works for zero \(e_*\) by omitting the tail. Also \(S(\Gamma)\le2\log A\) by the same Jensen bound on all entries.

We may now suppose \(0<\eta<c_0\) with a sufficiently small absolute \(c_0\). Larger values use \(2\log A\). Use good points \(r\) where \(\int\|r-s\|^2\,P_r(ds)\le c_1\), with \(P_r\) the conditional row and \(c_1>0\) a small fixed constant. The bad mass is at most \(\eta/c_1\). As in R 540–542, distance at most \(1/2\) gives an equivalence relation on the good points. Indeed the rows for two such points at distance \(d\) have common mass at least \(1-d\), since total variation is at most the Hellinger distance. Integrating the squared triangle bound over the common part shows
\[
              (1-d)d^2\le2(\eta_r+\eta_s),\qquad
         \eta_r=\int\|r-y\|^2\,P_r(dy).
\]
Thus \(d<1/4\) for this pair on choosing \(c_1\) small, proving transitivity. The classes are measurable and countable by separability and separation. The total probability of an endpoint outside its good partner's class is \(O(\eta)\), by the bad mass and the squared distance test. Moreover the sum, weighted by class probabilities, of the within-class means of the squared distance of two independent draws is \(O(\eta)\), by the same common-part inequality. These assertions use the row version \(k(r,\cdot)\) in \(L^2(\mu)\), defined on a common full-measure set by the orthonormal expansion. All pair comparisons there hold pointwise in the two row labels.

One can retain at most \(C A^2/\eta\) of these classes, discarding only \(O(\eta)\) probability. Indeed project \(k(r,\cdot)\) to its first \(K=\lceil A^2/\eta\rceil\) basis coordinates. Its mean squared projection error is \(\sum_{j>K}p_j\le A^2/K\). Except for \(O(\eta)\) mass, a good \(r\) has both squared projection error and probability outside its own class at most \(1/16\). Retain the classes having at least one such point. The corresponding projected unit-row approximation has norm at least \(1/2\) inside its own class by the triangle inequality. Therefore the trace of the rank \(K\) projection localized to that class is at least \(1/4\), by testing on the original unit row. Sum over disjoint classes. If fewer basis vectors exist use all of them. Merge everything discarded into one additional label. Let \(L\) denote the resulting finite label of \(r\).

The error in predicting \(L(r)\) by \(L(s)\) under \(P\) is \(O(\eta)\). It follows that
\[
          \mathcal B\ge H(L)-C\eta\log(2e A/\eta).
\]
In fact use data processing and condition separately on the binary error event and on the prediction. Its binary entropy plus the error probability times the log number of labels bounds the conditional entropy. For the reverse entropy comparison take \(\sigma_i\) to be the mean of \(|r\rangle\langle r|\) given label \(i\). The mixture is \(\Gamma\). The mean of \(1-\operatorname{Tr}\sigma_i^2\) is \(O(\eta)\) by the within-class estimate, using \(1-|\langle r,s\rangle|^2\le\|r-s\|^2\) and the discarded mass. Thus \(e_*\le C\eta\) in (333'). Finally \(S(\Gamma)\le H(L)+\mathbb E S(\sigma_i)\). To see this, use as columns the eigenvectors of each \(\sigma_i\) times square roots of its eigenvalues and of the class probability. The Gram operator on column indices has the same nonzero spectrum as \(\Gamma\), and diagonal entropy \(H(L)+\mathbb E S(\sigma_i)\), at least its spectral entropy by Jensen. This proves the upper bound in (332'). If \(\eta=0\), in the limiting model \(r=s\) almost surely under \(P\), forcing the purely atomic law described next. The cutoff also has identical rows on the full positive support in that case, hence rank one. Alternatively the upper proof works with any positive upper bound on \(\eta\) tending to zero.

### Consequences of equality

**PROVED.** Equality \(\mathcal B=S(\Gamma)\) holds exactly when the law in (329') is a diagonal pair on a countable set of atoms, with their masses precisely the thermal weights, including multiplicity. Indeed \(\eta=0\) forces \(r=s\) under \(P\), and \(P\ll\mu\otimes\mu\) then forces purely atomic \(\mu\). On an atom of mass \(w\), \(k\) is \(1/\sqrt w\) on that diagonal entry and zero off it. Thus the integral operator with kernel \(k\) has eigenvalues \(\sqrt w\) with the asserted multiplicities by (327'). The converse follows by direct integration. Equality \(\mathcal B=\log M(u)\) holds exactly when the entire retained space is finite dimensional with every energy zero. Indeed (330') rules out any positive energy. In the stated case upper and lower agree and the diagonal distribution is uniform.

**CITED and PROVED for the indicated simply connected choices.** When (999) from D 16506–16514, 16541–16545 applies to this shape, the first equality forces just **one** atom. Otherwise take a set in row space of intermediate probability with boundary of probability zero, for instance a ball about one atom with appropriate radius. Its two indicators at opposite faces at cutoff would disagree with probability tending to zero by (329'). Apply (999) with empty common list as at D 18589–18595. Any independent replacement has disagreement bounded below by the smaller of the probabilities of the event and its complement. This contradicts (999). In particular at each fixed sufficiently large \(u\) and fixed \(p\) on those choices, with the field inputs of (210') ensuring \(M(u)>1\), both inequalities are strict. There is no quantitative **uniform** version of (999) as \(u\) and \(p\) increase in this argument.


## A density bound on the power square after using the one-sided response as measure

**PROVED below.** There is an estimate on **both** powers with no concentration on sets of negligible area measured using (314'). It works even on the product of two spaces that keep the data as well. As before assume (181') at fixed shape. For \(i\) any one real coordinate put
\[
 \begin{split}
 d\mathfrak q_i &= 2m Q_i\,dP_a^{\rm one}\,da,\qquad
 d\mathfrak n_i = 2m N_i\,dP_a^{\rm one}\,da,\\
 d\mathfrak b_{ij} &=8m^2 C_{ij}^2\,dP_{a,b}^{\rm data}\,da\,db ,\\
 d\bar{\mathfrak b}_{ij} &=8m^2\bar C_{ij}^2\,
                                      d\bar P_{a,b}^{\rm data}\,da\,db .
 \end{split}
\]
Use all positive powers or restrict to any subsets. The one-sided law here is the **ordinary** single-step marginal with its channel. The bars indicate (309'). For any fixed \(1<q<2\), and any \(1<r<\infty\),
\[
 \boxed{
 \begin{split}
 \left\|\frac{d\bar{\mathfrak b}_{ij}}
                  {d(\mathfrak q_i\otimes\mathfrak q_j)}\right\|_{L^q}
   &\le C_q ,\\
 \left\|\frac{d\mathfrak n_i}{d\mathfrak q_i}\right\|_{L^r}
   &\le C_r,\qquad
 \left\|\frac{d(\bar{\mathfrak b}_{ij})_1}
                   {d\mathfrak q_i}\right\|_{L^r}\le C_r .
 \end{split}}                                                      \tag{334'}
\]
Each norm uses its denominator as reference. The first and last estimates hold also using \(\mathfrak n\) as reference since \(\mathfrak q\le\mathfrak n\). The subscript 1 means the marginal on the first side. All constants are uniform in the pair of indices. The unbarred measure \(\mathfrak b_{ij}\) is within \(O_\epsilon(n^{-1+\epsilon})\) in absolute mass norm of a measure satisfying these bounds, by (309'). For example for **any** data and power event \(E\),
\[
 \mathfrak b_{ij}(E)\le C_\epsilon
     (\mathfrak q_i\otimes\mathfrak q_j)(E)^{1/2-\epsilon}
                      +C_\epsilon n^{-1+\epsilon}
                  \qquad(0<\epsilon<1/2).                         \tag{335'}
\]
This follows by Hölder and also holds with \(\mathfrak n\). Projecting (334') to the powers alone preserves the bounds by conditional Jensen. In particular the same assertions apply to the pair average on the **original** power axes with denominator \(\mathcal Q\otimes\mathcal Q\) or \(\mathcal N\otimes\mathcal N\). The proof does not require the spatial regularity of (193').

### The reference and its weighted matrices

**PROVED.** Use \(\gamma_0,\gamma_1\) from (309'), with \(s=\lfloor\theta n\rfloor\), where \(\theta>0\) will be sufficiently small. We may take \(\tau=(\gamma_0+\gamma_1)/2\) here. Denote the one-step law relative to this reference by \(\ell(x)\), and its reference posterior given its Gaussian data by \(\mu\). The symbol \(\mu\) in this proof denotes this posterior, separately from (329'). Write
\[
 \begin{split}
 V(x)&=\ell(x) R(x),\qquad \gamma=\mu\ell,\qquad P=\mu V=\gamma\sigma,\\
 h_i&=x_i-\mu x_i,\qquad
 \bar A_i=\mu(h_i V),\qquad c_i=\mu(h_i\ell)/\gamma,\qquad
 A_i=\bar A_i-c_i P=\gamma D_i .
 \end{split}                                                       \tag{336'}
\]
Here \(\gamma\) is also the one-sided data density ratio, and \(R,\sigma,D_i\) are precisely (313'). For this section use capitals \(P,P'\) without arguments for the two posterior matrices and primes for the other side.

Choose a small parameter \(e>0\) and put \(h_0=1/2-e/2,\ h=1/2-e\). For \(\theta\) small enough,
\[
 \ell\le C_e,\qquad
       W(x)=\Gamma^{-h_0}V(x)\Gamma^{-h_0}\ge0,\qquad
                              {\rm Tr}\,W(x)\le C_e .             \tag{337'}
\]
Indeed in the notation of (310') one has for either end \(d=0,1\),
\[
 \ell=(M(s)/M(n))(d\gamma_d/d\tau)\,q_d,\qquad
    \psi_{x_d}=T^{(n-s)/2}r_d/\sqrt{q_d}.
\]
The \(q_d\)'s cancel for each projector in \(R\), the derivatives of the two probabilities are bounded by two, and \(n(1/2-h_0)-s/2\ge0\). This proves (337'). In particular \(P\le C_e\Gamma^{2h_0}\). All powers of \(P\) of fixed positive order have trace bounded uniformly by (181') and eigenvalue comparison.

On real symmetric matrices use the pairing
\[
       [B,C]={\rm Tr}\, B\Gamma^{-1/2}C\Gamma^{-1/2}.
\]
It will always be the Hilbert–Schmidt inner product with inverse **quarter** powers on both sides of each matrix. By the projector formula for (320'), \([V(x),V(y)]\) is exactly the prior density in the randomized experiment against \(\tau\otimes\tau\). Thus \(g=[P,P']\) is its data density against the two reference data laws. The covariance in that experiment can be written
\[
     \bar C_{ij}
          =\frac{[A_i,\bar A'_j]}g
                 -\frac{[A_i,P'][P,\bar A'_j]}{g^2}.              \tag{338'}
\]
Indeed subtracting \(c_iP\) has **no effect** on the determinant, and centers just that derivative with the true single-step posterior. This permits using a one-sided \(Q_i\) at the first argument and the relative estimates of (190') at the other.

We give details on the available pointwise bounds. Use a nonnegative \(F_i\) as in (306'), with
\[
             m\int_*\! F_i\le C_e,
\]
where \(\int_*\) uses the data under \(\tau\) and \(da\) on the first side. The following choices suffice. Include (188') for the bounded feature \(W\) in Hilbert–Schmidt norm, rescaled by a constant, with the positive contraction multiplying by \(\Gamma^{e/2}\) on each side. Thus (190') holds for testing \(\Gamma^{-h}V\Gamma^{-h}\). Also include (188') for the scalar \(\ell\) with contraction 1. In these two uses take exponent \(e/2\) in (190'), or loosen it to \(e\) for bounded tests on the first matrix. Include the bound of (192') for the actual pairing of two \(V\)'s, realized by the feature \(W\) with powers \(\Gamma^{2h_0-1/2}\) on each side of the contraction. Uniformity in (187') in all cases follows from (181') with small enough fixed heat fractions. The tensor calculations can be performed on the full space of real matrices. The symmetries of the thermal basis act orthogonally on these features, by conjugation, and each coordinate has an orbit of size at least \(m/6\). Thus the sum bounds indeed give the single-coordinate estimate. We may enlarge \(F_i\) by \(\gamma Q_i\) using (316').

For later use this gives
\[
 \begin{split}
       0<g\le C_e,\quad |[P,\bar A'_j]|&\le C_e\sqrt{F'_j}\,g^{1-e},\\
          g|\bar C_{ij}|^2&\le C_e F_i F'_j g^{1-4e},\\
  \|\Gamma^{-h}A_i\Gamma^{-h}\|_2+
      \|\Gamma^{-h}\bar A_i\Gamma^{-h}\|_2
                                &\le C_e\sqrt{F_i}.
 \end{split}                                                       \tag{339'}
\]
The first two lines use (190')–(192') with **both** reference centerings. For the last, the uncorrected term is immediate from (188'). The scalar estimate gives \(|c_i|\le C_e\sqrt{F_i}\,\gamma^{-e/2}\). Also
\[
        \|\Gamma^{-h}P\Gamma^{-h}\|_2
               \le C_e \gamma^{1-h/h_0}
\]
by interpolating the matrix coefficients in the diagonal basis of \(\Gamma\) by Hölder, between \(\|P\|_2\le\gamma\) and (337'). Since \(1-h/h_0\ge e\), this treats the correction.

### Two estimates near small eigenvalues

**PROVED.** First let \(\pi_j\) be the eigenvalues of \(P\). In this basis,
\[
        |(A_i)_{jk}|\le C_e\sqrt{F_i}\,(\pi_j\pi_k)^{(1-e)/2}.
                                                                    \tag{340'}
\]
To see this for \(\bar A_i\), use (190') on the matrix coefficient of \(V\), an allowed test since the two test vectors can be multiplied by \(\Gamma^h\). Its absolute first moment is at most \(\sqrt{\pi_j\pi_k}\) by positivity and Schwarz. The correction is diagonal and \(\pi_j\le\gamma\), so the scalar estimate suffices. By (317') the quantities
\[
         B_{jk}=2|(A_i)_{jk}|^2/(\pi_j+\pi_k)
\]
sum to \(\gamma Q_i\). They are at most \(C_e F_i(\pi_j\pi_k)^{1/2-e}\). The weights converting them to the sum \(\gamma N_i\) are at most \(C(1+|\log\pi_j|+|\log\pi_k|)\), by splitting into ratios at most two and larger ratios. Consequently for \(0<\alpha<1\), with \(e<1/4\),
\[
                \gamma N_i\le C_{\alpha,e}
                      F_i^\alpha(\gamma Q_i)^{1-\alpha}.          \tag{341'}
\]
Indeed apply Hölder to \(B_{jk}^{1-\alpha}\) and the remaining factor, using the trace bounds on all small powers of \(P\) to sum \(B_{jk}\) times the log weight to power \(1/\alpha\). This proof only needs a very weak positive power of \(\pi_j\pi_k\) in \(B_{jk}\).

For two different data sets there is also, for each \(0<\alpha<1\), a choice of \(e\) and the above \(F\)'s such that
\[
        \boxed{\quad
           g|\bar C_{ij}|^2
                \le C_\alpha\,F'_j F_i^\alpha
                                     (\gamma Q_i)^{1-\alpha} .\quad} \tag{342'}
\]
The same bound holds with the roles reversed. Here the test used against \(A_i\) will depend on the other data and on the first posterior. This is the reason for the variational definition of \(Q_i\).

For a cutoff \(0<d\le1\) put \(G_d=\Gamma^{-1/2}{\bf1}_{\Gamma\ge d}\). Temporarily replace both \(\Gamma^{-1/2}\)'s in a pairing by \(G_d\), indicating this by a subscript \(d\). In the four entries of (338'), the errors after dividing out the relevant factors \(\sqrt F\) are bounded by \(C_e d^{1/8}\) for \(e<1/16\). Indeed multiply each of the matrices weighted as in (339') by \(\Gamma^{h-1/4}\) on both sides and use the discarded factor on one of the two legs. This applies also to \(P,P'\) by (337'). In particular \(g_d=[P,P']_d\ge0\) and \(g_d\le g+C_e d^{1/8}\).

Now let \(B=G_d\bar A'_j G_d\). For any unit vectors \(v,w\),
\[
 \begin{split}
 |v^* B w|
 &\le C_e\sqrt{F'_j}\,d^{-2e}
               \langle v,G_d P'G_d v\rangle^{(1-e)/2},\\
 {\rm Tr}\,P B^2
 &\le C_e F'_j d^{-4e}\, g_d^{1-e}.                             \tag{343'}
 \end{split}
\]
For the first bound, apply (190') on the other side using \(\Gamma^{-h}V'\Gamma^{-h}\) and the two vectors \(\Gamma^h G_d v,\Gamma^h G_d w\) of norms at most \(d^{-e}\). The absolute first moment of the full pairing with \(V'\) is at most
\[
        \langle v,G_d P'G_d v\rangle^{1/2}
                \langle w,G_d P'G_d w\rangle^{1/2}
          \le C_e d^{-e}\langle v,G_d P'G_d v\rangle^{1/2}
\]
by positivity and (337'). The power of \(d^{-1}\) needed is at most \(2e\). Take the supremum over \(w\), use an eigenbasis of \(P\) for \(v\), and sum with weights \(\pi_j\), applying concavity and \({\rm Tr}P=\gamma\le C_e\). This gives the second bound. For \(B=G_d P'G_d\) the same second bound holds without the factor \(F'_j\), by positivity and \(\|B\|\le C_e d^{-2e}\), using also the uniform bound on \(g_d\).

Use \(|{\rm Tr}A_i B|^2\le\gamma Q_i\,{\rm Tr}\,P B^2\) by (314'). Set \(w_*=\gamma Q_i/F_i\in[0,1]\) when \(F_i>0\). Combining (343') with the discarded coefficients gives the two simultaneous bounds
\[
   \frac{|[A_i,\bar A'_j]|}{\sqrt{F_i F'_j}}+
   \frac{|[A_i,P']|}{\sqrt{F_i}}
     \ \le\ C_e\left(
             d^{1/8}+\sqrt{w_*}\,d^{-2e}
                            (g+C_e d^{1/8})^{(1-e)/2}\right).
\]
If \(F_i F'_j=0\) use (339') directly, and if \(w_*=0\) use \(A_i=0\) by (317'). Otherwise take \(d=(w_* \min(g,1))^8\). The last right side is at most
\[
      C_e w_*^{1/2-16e} g^{1/2-17e}.
\]
By (338') and the first line of (339') this implies
\[
     g|\bar C_{ij}|^2\le C_e F_i F'_j
                          w_*^{1-32e}g^{-36e}.
\]
Geometrically interpolate with the second line of (339') to cancel the power of \(g\). The power retained on \(w_*\) tends to one as \(e\downarrow0\). This proves (342'). The small eigenvalues of \(\Gamma\) and those of \(P\) have played different roles in the two bounds.

### Integrating the estimates

**PROVED.** Use the measure \(m\,da\) times the one-sided reference data probability on each side independently. Then \(F_i\) has bounded integral, \(\mathfrak q_i,\mathfrak n_i\) have densities \(2\gamma Q_i,2\gamma N_i\) and \(\bar{\mathfrak b}_{ij}\) has density \(8g|\bar C_{ij}|^2\) against the product. Equations (341') and (342') integrated in the second argument give both one-sided bounds in (334') by choosing \(\alpha\le1/r\) and applying Hölder with \(F_i,\gamma Q_i\). For the two-sided bound take the geometric mean of the two versions of (342'). On multiplying the \(q\)-th power of the density ratio by the reference densities \(2\gamma Q_i,2\gamma'Q'_j\), the bound factors, using
\[
                  F_i^{q(1+\alpha)/2}
                           (\gamma Q_i)^{1-q(1+\alpha)/2}
\]
on the first side. Choose \(\alpha>0\) so the second exponent is nonnegative. Another use of Hölder proves the assertion. In particular, together with (316'), on an arbitrary varying set of powers the entropy and the variational budgets have the comparison
\[
      \mathcal Q(E)\le\mathcal N(E)\le C_\epsilon
                                     \mathcal Q(E)^{1-\epsilon}.     \tag{344'}
\]
No estimate uniform as \(q\uparrow2\) or \(\epsilon\downarrow0\) has been used.


## A limit experiment indexed by revealed spectral entropy

**PROVED under (181').** At fixed shape in (329'), \(S=S(\Gamma)\) is finite. Parameterize power at the cutoff by
\[
          t_n(a)=\mathcal N([0,a])=S(\Gamma_n)-\mathbb E S(\sigma_a),
               \quad S_n=t_n(2\beta)\longrightarrow S .           \tag{345'}
\]
Here \(\Gamma_n\) denotes the cutoff state. The limit follows from (316') including its comparison above \(2\beta\), and the heat entropy tails. Use \(0\le a\le 2\beta\) and extend all measures in the new variables by zero as needed. For \(S=0\) the total \(B\) tends to zero. Otherwise take a further subsequence. There is a nonnegative limiting density \(J(t,v)\) on \([0,S]^2\) for the **full** pair average in (65), in these coordinates. It satisfies
\[
 \begin{split}
    & J\in L^q\quad(1\le q<2),\qquad
              \int J(t,v)\,dv\le1 \quad\text{a.e.},\\
    & \int_{E\times E}J\,dt\,dv\ge c_\epsilon |E|^{4+\epsilon}
                          \quad\text{for every measurable }E,\\
    & \int_{[0,S]^2} J(t,v)\,dt\,dv=\mathcal B.                    \tag{346'}
 \end{split}
\]
Here the convergence can be taken against every bounded measurable test in the new coordinates, with the test fixed through the limit. For **any prescribed pair sequence** there are likewise further limits in \(L^q,\ q<2\), in the sense of testing against bounded functions. These have marginals in \(L^r\) for every finite \(r\), with uniform bounds. For coincident spatial links of the same direction the second line holds for their density too, with **either** face at each end of the pair. No claim that the marginal is at most one is needed for a prescribed pair.

Indeed \(\mathcal N\) has a density, so \(t_n\) pushes its restriction to Lebesgue measure on \([0,S_n]\) by continuity, including if there are flat intervals. Push (334') forward, using conditional Jensen again. Take weak limits in the reflexive \(L^q\) spaces on one fixed larger interval or square by boundedness and diagonal extraction as \(q\uparrow 2\), also for marginal exponents tending to infinity. The absolute mass errors in (309') do not affect any fixed bounded tests. This proves the upper and compactness assertions except for the pair-average marginal bound, which follows by (316'). For the lower bound take the inverse image of \(E\) in the original powers. Its \(\mathcal N\)-measure is \(|E\cap[0,S_n]|\). Apply (322') to bound \(U_E\) of that proof below by \(c_\epsilon |E\cap[0,S_n]|^{2+\epsilon}\), using the inverse image in the notation \(U_E\). For the average apply the trace lower bound in the proof of (321') to the **square** of that set. For coincident links apply (214') to the randomized experiment as in (321'), using its face exchange symmetry. Both give lower bounds by \(c_\epsilon\min(1,U_E)^{2+\epsilon}\). Decrease the two initial exponents to obtain (346'). For instance the first marginal density of \(J\) is strictly positive almost everywhere on \([0,S]\). The result allows \(t_n\) to change rapidly in a narrow range of the original powers.

### Identifying the limiting rectangles

**PROVED.** On a probability space extending the single-row law of (329') there is a random row \(r\) of law \(\mu\) and an increasing filtration with posterior laws \(\xi_t\) of \(r\), \(0\le t\le S\), such that
\[
   \xi_0=\mu,\qquad \xi_S=\delta_r,\qquad
    \Sigma_t=\int |w\rangle\langle w|\,d\xi_t(w),\qquad
                  \mathbb E S(\Sigma_t)=S-t .                     \tag{347'}
\]
In particular \(\Sigma_t\) is a density-matrix martingale. If \(\xi'_v\) is from an independent copy, then with the nonnegative kernel in (329'),
\[
 \boxed{\begin{split}
    D_{t,v} &=\iint k(x,y)^2\,d\xi_t(x)d\xi'_v(y),\\
      \int_0^t\int_0^v J(\tau,w)\,dw\,d\tau
          &=\mathbb E D_{t,v}\log D_{t,v}.
 \end{split}}                                                      \tag{348'}
\]
Each formula uses fixed times. For almost sure definitions the kernel may be any measurable version because the barycenter of \(\xi_t\otimes\xi'_v\) is \(\mu\otimes\mu\). One may use just the filtration generated by the posterior matrices through the current time. In particular at time \(t\) the entire posterior \(\xi_t\) is determined by \(\Sigma_t\) up to null events. The experiment need not be unique as the cutoff sequence varies.

To prove this, put the Gaussian observations on each single step in increasing order of power by using \(a x+W_a\), with independent real Brownian coordinates \(W_a\). Only finite or countable observation lists are initially needed. Independent Gaussian increments show that the final reading is sufficient for the input given all preceding ones, by the product likelihood \(\exp(x\cdot(a x+W_a)-a\|x\|^2/2)\) evaluated at the final reading. Equivalently use only Gaussian increments at the specified power values. At each cutoff use the one-step law, choose the latent face uniformly between its two ends given the step as in (309'), and take \(r_n\) at the chosen face. Its conditional mean outer product is exactly \(\sigma_a\). Take any countable dense set of times including \(0,S\), with \(a_n(t)\) the first power in \([0,2\beta]\) at the requested value \(t\wedge S_n\) of \(t_n\). We may simply choose \(2\beta\) at \(S\), preserving the order on using the minimum at earlier times (use the left endpoint 0 at time zero). If \(S_n>S\) this just changes the attained value at \(S\) to \(S_n\), with a difference tending to zero.

Extract a joint limit of the latent \(r_n\) and of all these posterior probabilities on the unit sphere with its norm topology. Tightness of each posterior as a random measure follows from tightness of the barycenter by Markov's inequality on the complements of successively larger compact sets, with summable exceptional bounds. More explicitly one can impose mass at least \(1-2^{-j}\) on the \(j\)-th compact with failure at most \(\epsilon 2^{-j}\), by choosing the barycenter tail at most \(\epsilon 4^{-j}\). These closed constraints give a tight closed family of probabilities and hence a compact family in the weak topology. Extract on the countable product by ordinary probability compactness on Polish spaces. All the conditional identities for bounded continuous functions of the row tested against bounded continuous functions of finitely many earlier and current posterior probabilities pass to the limit, since integration of a bounded continuous function against a probability is continuous. Extension by the generating algebra gives the conditional law assertion for the filtration of the posterior probabilities.

The finite blocks of their mean projectors converge in law by this extraction, and the mean tail entropies vanish uniformly by (319') applied also to the limiting mean \(\Gamma\). For clarity the tail sum of powers of ordered eigenvalues is bounded as there, and convergence of individual eigenvalues follows by truncating to the first \(k\) basis entries first. The expected trace lost by this truncation tends uniformly to zero by the thermal tails, and the trace-norm difference is at most twice its square root by factoring through the square root of the matrix. Thus (345') gives the entropy equality in (347'). The endpoint has entropy zero, so the final mean projector is pure almost surely. One can also see directly that the mean square of the Hilbert–Schmidt difference of the row projector from its posterior mean is the expectation of \(1-{\rm Tr}\Sigma_S^2\), which vanishes.

In this model, a posterior with barycenter \(\mu\) is determined almost surely by all the integrals of \(b_i b_j\). In fact the linear span of these products is dense in \(L^1(\mu)\). Approximate a bounded function and the constant 1 separately in \(L^2\) by the basis in (327') and use Schwarz on the product. The expected error in integrating against the posterior is bounded by the \(L^1(\mu)\) error. Apply this to a countable determining family of bounded functions. This proves determination by \(\Sigma_t\), since its entries give the required integrals times \(\sqrt{p_i p_j}\). Applying the same observation to a single row proves the endpoint assertion \(\xi_S=\delta_r\).

For other times use the filtration generated by the observations on the dense set at or before that time, and the corresponding conditional probabilities. Continuity in mean square of the matrices on the initial dense set follows from
\[
       \mathbb E\|\Sigma_t-\Sigma_v\|_2^2\le 2|t-v| .
\]
Indeed in any finite compression the Hessian of negative entropy is at least the squared Hilbert–Schmidt norm by (317') on positive matrices of norm at most one. This gives the conditional Jensen deficit bound by integrating the Hessian along segments, using continuity at zero eigenvalues. Increase the compressions using (319'). Now use mean-square convergence of bounded martingales up to each new time, or the orthogonal projections onto the increasing spaces of square-integrable random variables. The limiting conditional expectations of the row projectors are those of the indicated filtration by density of finite histories. The entropy equality extends by the same tail estimate. This construction only requires the usual conditional probabilities for random variables in a separable complete metric space, and makes no assertion of sample-path continuity.

Finally on the initial countable set the reported randomized pair at cutoff has likelihood ratio the two posterior integrals of \(k_n^2\), the cutoff version of \(k^2\). This follows from the independent completions given the latent faces and sufficiency of the last readings. Replace \(k_n\) by a fixed finite expansion. The mean absolute error after squaring and integrating the difference is bounded by twice the \(L^2\) tail of \(k_n\) because the two posteriors are independent in the reference and have the correct barycenters. The finite expansions in retained coordinates pass to the limit by the joint convergence and the coordinate bounds. The same tail argument applies to \(k\). Uniform integrability of the log-likelihood contribution follows by Jensen from (237') before applying the two channels. Hence the information converges to the right side of (348'). At cutoff it equals the rectangular integral of the reported randomized squared covariances by Gaussian differentiation as in (315'), and then (309') applies. Possible level intervals where \(t_n\) is flat carry no mass in the randomized comparison by (334'). This proves (348') on the dense set. It extends to all times by absolute continuity on the left and continuity in probability of the finite expansions with the same moment bounds on the right. In particular the full covariance measurement provides a continuous family of information values after the change of variable, although nothing here fixes the original powers at which the entropy is revealed.


## What the original observations resolve on a growing spatial patch

**PROVED below.** There is an intermediate range of powers where the original measurements have a nontrivial limiting channel. I describe it on local linearized curvature variables, including their full posterior given all the observations. The limit permits **all** the distant exact lattice variables as extra data. It identifies both the power required to measure those fluctuations and the directions of their responses among all the observed links. The proof is local. It does not need a matched history, an earlier heat count or a limiting continuum field theory. The mechanism is integration by parts with a transverse test in four dimensions, with the observation score retained on the two faces. In the limit that score gives a mass term on a hyperplane.

Here are precise statements. Use a length \(r\) in lattice units with
\[
                  r\to\infty,\qquad r^7=o(\beta).                 \tag{349'}
\]
Take it integral. In a chart about a specified lower vertex of the first mark, fix the actual tree frames of (29), in the order time then spatial axes. As before the root is at the selected vertex and the frame there is one. For a smooth compactly supported real spatial two-form \(k\) on \(\mathbb R^3\), write \(h=d^* k\) for the continuum one-form with components given by the formal Lebesgue adjoint. Use imaginary quaternion colors, allowing \(k\) and \(h\) a separate real coefficient for each color. Put
\[
 k_r(x)=r^{-1}k(x/r),\qquad j_r=d^* k_r,\qquad
 H_r(k)=\sqrt\beta\sum_{e\text{ lower}}
                  j_r(e)\cdot{\rm Im}\,\bar U_e .                  \tag{350'}
\]
Here \(j_r\) uses the **lattice** adjoint on the three-plane. All tests are fixed, and fit in the chart for large \(n\). The current \(j_r\) has zero lattice divergence. The colors at the root are retained in these formulas. Scalar products of the colored readings made with the same frame are invariant. In \(L^q\), for every fixed finite \(q\), (350') also equals \(\sum_p k_r(p)\cdot B_p+o(1)\) on that plane, as seen just below. We use the link definition to include an assertion about information of a continuous variable without any added regularization.

Let \(H\) be the vector of (350') for a finite family, with linearly independent \(h_i\) in the real \(L^2\) space of vector fields, including the colors. Define, by Fourier multipliers with \(\partial_j\) having symbol \(i\xi_j\),
\[
 C_\lambda=(2|\xi|+2\lambda)^{-1},\qquad
          V_\lambda(i,j)=\langle h_i,C_\lambda h_j\rangle,
                 \qquad C=C_0,\quad 0\le\lambda<\infty .          \tag{351'}
\]
These are positive definite matrices. Use the two lists of the problem. Set \(a=\lambda_n\beta/r\), \(\lambda_n\to\lambda\), and write \(Z\) for the first noisy list alone. Permit also arbitrary distant data, forming \(\mathcal D\) together with \(Z\). The additional data can include all raw links outside a box of radius \(R_n r\) in space-time, \(R_n\to\infty\), and independent randomization, or any observation of those variables. In particular take the entire exact opposite step, or its noisy reading at **any** power. One can always shrink the omitted box to lie inside a single chart, keeping \(R_n\to\infty\). For \(0\le\lambda<\infty\),
\[
 \boxed{\begin{split}
 &\mathbb E d_{\rm TV}\left(\mathcal L(H\mid\mathcal D),
               {\cal N}(\mathbb E[H\mid Z],V_\lambda)\right)\to0,\\
 &\mathbb E\,{\rm Cov}(H\mid\mathcal D)\to V_\lambda,\qquad
    I(H;\mathcal D)\to\tfrac12\log\det(V_0 V_\lambda^{-1}).
 \end{split}}                                                      \tag{352'}
\]
In particular \(H\) itself tends to \({\cal N}(0,V_0)\) in variation. The conditional centered second moments converge in every finite \(L^q\), and the two conditional means given \(\mathcal D\) and given \(Z\) agree to \(o_{L^q}(1)\). For \(\lambda_n\to\infty\), the mean squared error given just \(Z\) tends to zero. Consequently the difference of mean squared errors with and without arbitrary distant data tends to zero **uniformly over the entire power interval**. The finite-\(\lambda\) information formula gives \(I(H;\mathcal D\mid Z)=o(1)\) uniformly on compact sets of \(\lambda_n\). A squared-response version will include the endpoints as well.

### Transverse sources and integration by parts

**PROVED.** Use the frames just specified on enlarged charts. The bounds (29)–(33) apply with the following modifications when the radius \(D_0\) is any fixed multiple of \(r\). In (29) and (32)–(33) the proof gives the same estimates with \(D_0\) for the radius. The difference between the framed linear curl and \(B_p\) is \(O_q(D_0/\sqrt\beta)\) by expansion of a plaquette product, (29), and the identity \({\rm Re}(U-1)=-|U-1|^2/2\). Since \(\|k_r\|_1=O(r^2)\), this proves the claimed replacement in (350'), also on the plane at time one. For an average as in (30) with **any** orientation, first do (30) in the order beginning with those two axes. A change of tree of side \(O(D_0)\) changes a frame by \(O_q(D_0^{3/2}/\sqrt\beta)\), since a changed path is a product of \(O(D_0)\) links in the original tree gauge. Thus the common-frame version of (30) has right side
\[
                      C_q(D_0^{-2}+D_0^{3/2}/\sqrt\beta).
                                                                    \tag{353'}
\]
All such \(O_q\)'s denote bounds in \(L^q\). No simultaneous estimate at all lattice translations is used.

Take first a single test \(k\), as a cochain at time zero with spatial components only, denoted by \(K\). We may instead take time one. Set \(D_0=Lr\), for a sufficiently large fixed \(L\). With \(G,\chi\) of (31) in **four** dimensions put
\[
       P=(G\chi(\cdot/D_0))*K,\qquad
       Y=d^*P,\qquad T_3=dP,\qquad
       K=dY+d^*T_3+K_{\rm out}.                                   \tag{354'}
\]
Then \(Y\) has only spatial components since \(K\) does, and is the truncated convolution applied to \(j_r\) on its plane. The one-norms of \(Y,T_3\) are \(O(D_0 r^2)\), by the first-difference estimate on \(G\) in (31). Also \(\|Y\|_\infty\le C_L/r\), by convolving \(j_r=O(r^{-2})\) with the bound \(C/(1+|x|^2)\) on a three-dimensional patch. The remainder is supported in the enlarged chart of radius \(O(D_0)\) with sup norm \(O(r^2 D_0^{-4})\) by the same cutoff estimate as in (31). By (32), (33), (353') and the preceding replacement,
\[
 \begin{split}
 D_Y&=\beta^{-1/2}\sum_{e,c} Y_e^c D_e^c,\\
 H_r(k)&=-D_Y\mathcal S
               +O_q\big(L^{-2}+C_L r^{7/2}/\sqrt\beta\big).
 \end{split}                                                       \tag{355'}
\]
Here \(D_e^c\) uses the \(c\)-th imaginary basis element as in (33), \(\mathcal S=-\beta\sum q_f\), and \(H_r\) is on the same plane as \(K\). In detail the errors from the local equations have size at most \(C D_0 r^2\sqrt{D_0/\beta}\), and (353') on the remainder costs \(C r^2(D_0^{-2}+D_0^{3/2}/\sqrt\beta)\). The field \(D_Y\) has zero divergence for product Haar.

For any other such test \(k'\) on either plane \(t=0,1\),
\[
 \begin{split}
 D_Y H_{r,t}(k')&=\langle Y_t,j'_r\rangle
                               +O_q(C_L r^{3/2}/\sqrt\beta),\\
 |D_{Y'}D_Y H_{r,t}(k')|&\le C_{L,Y,Y',k'} r/\sqrt\beta .
 \end{split}                                                       \tag{356'}
\]
In the second bound the constant depends on the fixed tests and cutoffs defining the two rows. To verify the first line, in the moving frame the derivative of a tree path times its inverse is a signed sum of \(Y_e/\sqrt\beta\) along that path, with norm \(O_L(1/\sqrt\beta)\). The formula follows by differentiating products using the tree prefixes, also for reverse edges. For the link \(e=(x,w)\) the variation is
\((b_x+Y_e/\sqrt\beta)\bar U_e-\bar U_e b_w\),
where the \(b\)'s are these path sums. Replacing \(\bar U_e\) by one, the difference \(b_x-b_w\) drops out by zero divergence. For the error use (29) and \(\|j_r'\|_1=O(r)\). The coefficients of the link variation in this frame are deterministic, so a further variation gives \(O_L(1/\beta)\) per link before the weights, proving the second line.

Here and in what follows, the limit of the deterministic main term in (356'), first removing the mesh and then \(L\to\infty\), is \(\langle h',Ch\rangle\). More precisely, embed a spatial array \(Y_t\) by giving the value \(rY_t(x)\) to the cube \(x/r+[0,1/r)^3\). Then
\[
 \limsup_n\|rY_t(\lfloor r\,\cdot\rfloor)-Ch\|_{L^2(\mathbb R^3)}
                    \le C_k L^{-1/2},\qquad t=0,1.               \tag{357'}
\]
To see this, removing the cutoff changes the array only at spatial distances \(\gtrsim Lr\), there by \(O(r/(1+|x|^2))\) before embedding, using \(\|j_r\|_1=O(r)\). This gives the stated tail. For the uncut convolution the Fourier multiplier on the three-plane is
\[
  g_s(\theta)=\int_{-\pi}^{\pi}
          \frac{e^{is v}}{\sum_{a=1}^3 |e^{i\theta_a}-1|^2+
                                      |e^{iv}-1|^2}\,\frac{dv}{2\pi},
\]
where \(s\) is the difference of the two time indices. Thus \(r^{-1}g_s(\xi/r)\to1/(2|\xi|)\) by rescaling the integral at each \(\xi\ne0\), with bound \(C/|\xi|\) on \([-\pi r,\pi r]^3\) by comparison to the quadratic. Also \(r^{-1}\widehat j_r(\xi/r)\to\widehat h(\xi)\) by Riemann sums, bounded there by \(C_A(1+|\xi|)^{-A}\) at each fixed \(A\) by summation by parts on the smooth sampled differences. Fourier inversion and the square-norm identity show local convergence of the embedded arrays and convergence of their norms by dominated convergence, since \(1/|\xi|\) is locally square integrable in dimension three. This proves (357'). The embedding of \(r^2 j'_r\) converges in \(L^2\) to \(h'\), giving the scalar assertion.

Finally \(H_{r,t}\) has uniformly bounded moments of every fixed order. For an even exponent \(p\) use (355') at fixed \(L\) against \(H_{r,t}^{p-1}\) and integrate the leading term by parts. The result bounds \(\|H_{r,t}\|_p^p\) by \(C_p(\|H_{r,t}\|_p^{p-1}+\|H_{r,t}\|_p^{p-2})\) using (356') and Hölder. A second-moment calculation against either plane, sending \(L\to\infty\) after (349'), gives precisely the limiting cross moment \(\langle h',Ch\rangle\) by (356')–(357'). Hence the two planes in their respective tree frames give the same \(H\) to \(o_{L^q}(1)\), first by squaring the difference and then by the higher moments.


### The observations and their score

**PROVED.** Let \(x_{e,t}\) be the measured spatial signals on the first step, so \(x_{e,1}\) has already been transported to the lower frames, and let \(G_{e,t}\) be the corresponding original standard quaternion Gaussian noises. Define
\[
 W_{r,t}(g)= r^{-3/2}\sum_e [g]_{r,e}\cdot{\rm Im}
                   (g_z^0 G_{e,t}(g_w^0)^{-1}),\qquad e=(z,w),
                                                                    \tag{358'}
\]
where \(g^0\) denotes the true lower tree and the test in brackets is averaged on the scaled cube at the edge base, with that direction and color. Sum on a transverse chart expanding to all space in scaled units. On the torus one may use a centered fundamental cell, with the tree extended by the same path prescription. Conditional on the true field these functionals are Gaussian with deterministic covariances tending to the \(L^2\) scalar products, by orthogonality and the convergence of cell averaging in \(L^2\) (approximate by compact continuous tests). Their \(L^q\) norms are bounded by \(C_q\|g\|_2\). They are independent between planes and independent of the field.

For the log likelihood \(\mathcal S_Z\) at the first mark, with measurements held fixed when varying the field, we have
\[
 D_Y\mathcal S_Z=\sqrt{\lambda_n}\sum_{t=0,1} W_{r,t}(Ch)
                                 +O_q(C_{k,q}\sqrt{\lambda_n}L^{-1/2})
                                 +o_{L^q}(1)                      \tag{359'}
\]
at bounded \(\lambda_n\), with the little-oh for each fixed \(L\). Indeed the norm of each signal is constant. The derivative of its Gaussian log likelihood at the true signal thus pairs its variation with \(\sqrt a\,G_{e,t}\). Only spatial links are varied. In the lower frames the coefficient at time zero, apart from \(\sqrt{a/\beta}\), is \(Y_{e,0}\bar U_e\). On the upper face rotate the coefficient from that face's tree to the frame given by the lower tree followed by the time link at the site. These two paths differ in \(L^q\) by \(O_L(r^{3/2}/\sqrt\beta)\) by (29) as in (353'). Hence in both planes one may replace the coefficients by the imaginary quaternions \(Y_{e,t}\), with errors \(O_q(C_L r^{3/2}|Y_{e,t}|/\sqrt\beta)\). Conditional on the field the noises are independent and centered, giving the corresponding square-sum bound by Gaussian moments and the triangle inequality in \(L^{q/2}\) for \(q\ge2\). Use \(a/\beta=\lambda_n/r\) and (357') to get (359'). In particular the estimate applies in the joint law of signals, noises and any additional exterior data. None of the additional data require a derivative.

Next suppose \(\lambda_n\) is bounded below by a positive constant. Let \(\widehat g\) be the tree formed from the **lower observations** normalized separately to length one, with any default at zero. Put
\[
 \begin{split}
 H^\sharp_{r,t}(k)&=\sqrt\beta\sum_e j_r(e)\cdot{\rm Im}
                 (\widehat g_z x_{e,t}\widehat g_w^{-1}),\\
 \widehat H_{r,t}(k)&=\sqrt\beta\sum_e j_r(e)\cdot{\rm Im}
                 (\widehat g_z (Z_{e,t}/\sqrt a)\widehat g_w^{-1}).
 \end{split}
\]
The following relations hold in every finite \(L^q\), including for \(\lambda_n\to\infty\),
\[
 \begin{split}
            H^\sharp_{r,t}(k)&=H_r(k)+o(1),\\
            \widehat H_{r,t}(k)&=H_r(k)+
                                  \lambda_n^{-1/2}W_{r,t}(h)+o(1).
 \end{split}                                                       \tag{360'}
\]
These estimates include the effect of using the same noisy lower links for the frame and for the reading.

To check them, the chord error in one normalized observed link is \(\le 2|G_{e,0}|/\sqrt a\). Conditional on the field, the expected quaternion after normalization is a real multiple \(1-O(1/a)\) of the true link, by spherical symmetry and the squared chord bound, also for the inverse. Thus for a tree path of length \(O(r)\) the error is \(O_q(\sqrt{r/a}+r/a)\). Indeed reveal its distinct links successively. For each real component the martingale differences of the conditional products have conditional moments of order \(j\) at most \(C_j a^{-j/2}\), \(j\ge2\), by the norm bound on the other factors. Expanding the even moments of partial sums, the term linear in the last increment vanishes. Induction on even order \(p\), interpolating the lower orders, bounds the sum of the remaining terms through \(s\) steps by
\(C_p a^{-p/2}\sum_{v\le s}\sum_{j=2}^p (1+v)^{(p-j)/2}
\le C'_p a^{-p/2}(1+s)^{p/2}\).
The product of the conditional means gives the bias term.

On both faces, the change from its true tree frame to the noisy lower frame, including the temporal links on the upper face, has \(L^q\) error \(O_q(r/\sqrt\beta)\) on the patch. For the temporal correction one can use the sharper estimate \(O_q(\sqrt{r/\beta})\): move the time link back along the spatial coordinate segments of the tree one at a time. Each comparison is a rectangle of width one as in (29). Write a frame change as \(1+E_z\). In the variation of the link product, the imaginary parts of the terms \(E_z+\overline E_w\) against the identity cancel in (350') by zero divergence. The remaining terms cost \(O_q(r^2/\beta)\) per link using (29) and Hölder, hence \(O_q(r^3/\sqrt\beta)\) after summation and scaling. This proves the first line of (360'). For the second, the error in using the true lower frame on the noise can even be summed absolutely. It costs \(O_q(r^{5/2}/\sqrt\beta)\) since \(\sqrt{\beta/a}=O(\sqrt r)\). The resulting Gaussian sum gives (358') to \(o_{L^q}(1)\) by \(L^2\) convergence of \(r^2j_r\) to \(h\). This proves (360') and the large-\(\lambda_n\) prediction assertion.

### A conditional normal law in variation

**PROVED.** For \(0<\lambda<\infty\) and each \(h_i\), choose compact smooth curl tests \(f_i=d^* k'_i\) approximating \(C_\lambda h_i\) arbitrarily closely in the three norms
\[
                     \|f\|_2,\qquad \|C^{1/2} f\|_2,\qquad
                                     \|C f\|_2 .                   \tag{361'}
\]
Here closeness is measured on the difference. For existence first cut the multiplier away from zero and infinity by smooth radial cutoffs. The three errors tend to zero by dominated convergence and local integrability in dimension three. Apply the cut multiplier to the original two-form \(k_i\), giving a rapidly decreasing smooth two-form. Cutting it off in position on successively larger balls gives convergence with all rapidly decreasing function seminorms, sufficient for (361') by the Fourier integral. The tests can all be real.

Use (354') with the modified two-forms \(k_i-2\lambda k'_i\), and define measurable predictors
\[
      P_i(Z)=\lambda\big(\widehat H_{r,0}(k'_i)+
                              \widehat H_{r,1}(k'_i)\big).
\]
For \(\lambda=0\) omit the modifications and use \(P_i=0\). Work in coordinates with \(V_\lambda=1\) (identity matrix) by a fixed invertible change of test family. With \(D_i\) the resulting derivations and \(A_{ij}=D_i H_j\), the following hold, for any fixed finite \(q\):
\[
 \begin{split}
 -D_i(\mathcal S+\mathcal S_Z)&=H_i-P_i(Z)+o_{L^q}(1),\\
                        A_{ij}&=\delta_{ij}+o_{L^q}(1),\qquad
                         D_b A_{ij}=o(1).
 \end{split}                                                       \tag{362'}
\]
In (362') first take the mesh limit, then \(L\to\infty\), then the approximation errors in (361') to zero, using upper limits for nonnegative errors. Indeed, in the first line (355') supplies \(H_i-2\lambda H_r(k'_i)\), while (359') supplies the negative of the sum of noises with multiplier \(\sqrt\lambda C(h_i-2\lambda f_i)\). In (360') the predictor uses the sum with multiplier \(\lambda\lambda_n^{-1/2} f_i\). These agree to the indicated precision since
\[
                   C(h_i-2\lambda C_\lambda h_i)= C_\lambda h_i .
\]
Likewise (356') gives the limiting derivative \(\langle h_j,C(h_i-2\lambda f_i)\rangle\) to cutoff precision. This proves (362'). At zero use \(\sqrt{\lambda_n}\to0\) in (359'). The higher moments of \(H\) are bounded independently of these choices. The predictors have bounded second moments in the iterated limits by (360'), (361') and the cross moments computed after (357').

Here are details on passing to variation. Use a smooth cutoff \(\chi_0(A)\) supported where \(\|A-1\|<1/2\) in Euclidean matrix norm, equal to one for \(\|A-1\|\le1/4\), with \(0\le\chi_0\le1\). Take the approximations close and \(L\) large. For each such fixed choice the deterministic part of \(A\) in (356') is eventually within \(1/8\) of the identity, so \(\mathbb E(1-\chi_0)=O_s(\beta^{-s})\) for every \(s\), by the error in (356') and (349'). Set \(B_{ij}^0=\chi_0(A)(A^{-1})_{ij}\), extended by zero. For any smooth bounded test \(\Phi(H)\) with bounded derivatives, allowing measurable dependence on \(\mathcal D\) held fixed, the conditional identity is
\[
 \mathbb E[\chi_0\,\partial_i\Phi(H)\mid\mathcal D]
 =\mathbb E\left[\Phi(H)
     \sum_j\big(-B^0_{ij}D_j(\mathcal S+\mathcal S_Z)-D_j B^0_{ij}\big)
                                      \ \middle|\ \mathcal D\right].
                                                                    \tag{363'}
\]
Indeed only interior variables are differentiated. One may first condition on exterior links and fix the data in the likelihood, integrate against Haar using (355'), then condition down. By (362') the sum on the right differs from \(H_i-P_i\) by an error going to zero in \(L^1\) in the stated limits. For the product use the bounded cutoff inverse, convergence of \(A\) in \(L^2\) and bounded second moments. The derivatives of \(B^0\) tend uniformly to zero by (356').

For a smooth compactly supported function \(b\) of the vector \(H-P\), \(|b|\le1\), replace the coordinates successively by independent standard normals. At each replacement solve \(v'(x)-xv(x)=b_0(x)-\int b_0\,d\gamma\) in that coordinate with the other arguments fixed, where \(b_0\) includes the previous Gaussian integrations and \(\gamma\) is standard normal. A solution is \(e^{x^2/2}\) times the integral of the centered right side against \(e^{-s^2/2}\,ds\) up to \(x\). The integral from \(x\) to infinity works with a minus sign. The two tail bounds give absolute bounds on \(v,xv,v'\), uniformly in the other arguments. Derivatives in those arguments are bounded for each fixed test by the same formula. Applying (363') to this solution, each replacement costs at most a constant times the conditional mean absolute error there plus the conditional missing mass \(\mathbb E[1-\chi_0\mid\mathcal D]\). These bounds are independent of \(b\), so they give a conditional variation bound. One may take a countable dense set on compact sets of smooth tests to use simultaneous versions, since finite measures on Euclidean space are regular. This proves that the mean conditional distance to \({\cal N}(P,V_\lambda)\) goes to zero in the stated limits, returning to the original coordinates.

The predictors are common to conditioning on \(\mathcal D\) and on \(Z\). Testing truncated first moments and then removing the truncation by uniform second moments shows that both conditional means approach these predictors in \(L^1\) in the iterated limits. Two fixed-covariance normal translates have variation bounded by a constant times the distance of the means by integrating the first derivative of the density. Thus \(P\) may be replaced by \(\mathbb E[H\mid Z]\), leaving no approximations or cutoffs in the result. The higher moments of \(H\) and conditional Jensen now give the claimed \(L^q\) statements by truncation, including those for centered second moments. At \(a=0\), with no additional data, the zero-mean assertion follows also by simultaneous color conjugation at the root. This proves all the distributional claims of (352').


### Entropy without smoothing the target

**PROVED.** Here it is important that a rare set of bad Jacobians in (363') may have high log density. We give a coarse density estimate for the whole distribution first. Let \(d\) be the number of real readings in \(H\). For all sufficiently large \(r\) one can select \(d\) distinct, mutually separated, non-tree lower links with one color specified at each, such that the determinant of their \(d\) columns in the map from the non-tree imaginary parts to \(H\) has absolute value at least \(c(\sqrt\beta/r^2)^d\). In fact a compactly supported divergence-free spatial field with components 1 and 2 zero would be constant in coordinate 3 and hence zero. Thus the component evaluations in directions 1 and 2, with individual colors, span the dual of the space of the \(h_i\)'s. Choose a basis of evaluations, perturbing positions a little to make them distinct and off the plane \(x_3=0\). Approximate by the grid. The tree uses only direction 3 away from that plane, and \(r^2j_r\) converges locally uniformly to the respective \(h_i\). This proves the determinant claim.

Condition on all links except the selected ones and on the observations. The selected link laws relative to Haar are products with log Lipschitz constants \(\le C\beta+C\sqrt a|Z_e|\), since a plaquette contains at most one selected link and the upper readings use other links. Each density is bounded above by \(C(1+\beta+\sqrt a\,|Z_e|)^3\) by integrating on a ball of inverse Lipschitz scale at a maximum. The frames in (350') are fixed under this conditioning, so the \(d\) imaginary three-vectors have joint density bounded by a fixed multiple of the product of these bounds times
\(\prod_{i\le d}{\bf1}_{|v_i|<1}(1-|v_i|^2)^{-1/2}\)
from the two graphs of the sphere. This belongs to every \(L^b\), \(1<b<2\), with a polynomial bound on the expected \(b\)-th power of the norm by Gaussian moments. Use the \(d\) specified colors as coordinates for \(H\), retaining the other \(2d\) entries. Their ranges are bounded. Changing variables and integrating out those entries costs at most another fixed polynomial in \(\beta\) by the determinant bound and Hölder. The remaining links include every allowed exterior link. Conditional mixing therefore gives for the density \(p_{\mathcal D}\) of \(H\) given \(\mathcal D\)
\[
                 \mathbb E\int p_{\mathcal D}^b\le C\beta^C
                                     \qquad(1<b<2).              \tag{364'}
\]
The same argument permits the exterior randomization by conditioning on its seed.

For a bound without the polynomial loss take **one fixed** sufficiently good choice of the approximations in (362') and the cutoff in (363'). Split the conditional density into \(p_0,p_1\) with weights \(\chi_0,1-\chi_0\). Then \(\mathbb E\int p_1=O_s(\beta^{-s})\) at all fixed orders, so by interpolation of integrals on the joint space and (364'), \(\mathbb E\int p_1^{b'}=o(1)\) for \(1<b'<b\). For \(p_0\) the distributional derivatives are signed measures by (363') with total variations bounded by conditional expectations of the absolute values of the corresponding sums there. Those bounds have every fixed finite moment uniformly for this fixed choice by (355'), (356'), (359') and the moment bounds on the fixed \(H_r\) tests. To see the consequence directly, translation by \(z\) changes \(p_0\) in \(L^1\) by at most \(K|z|\), with \(K\) the sum of the derivative bounds. Mollify to prove it first for smooth densities and then pass to the limit in \(L^1\). Convolution by a smooth probability bump of radius \(s\) costs at most \(Ks\) in \(L^1\) and has sup norm at most \(C s^{-d}\). Choosing \(C s^{-d}=t/2\) gives
\(\int_{\{p_0>t\}}p_0\le C' K t^{-1/d}\)
for \(t>1\). Integrating this tail gives
\[
                 \sup_n\mathbb E\int p_{\mathcal D}^{1+\epsilon}
                             <\infty                             \tag{365'}
\]
for some \(\epsilon>0\), on the tail of cutoffs. All these estimates also apply without the exterior data or observations.

This bound makes the contributions of very large densities to the entropy uniformly small. For very small densities on compact sets use continuity of \(x\log x\) at zero. On the complement of a large ball, for \(0<x\le1\) use \(x|\log x|\le C e^{-|v|^2/2}+|v|^2x\) at position \(v\), by cutting at \(e^{-|v|^2}\). The fourth moments are uniformly bounded in mean. These bounds hold as well for the normal densities of (352') with the conditional means. Truncating both position and density therefore proves convergence of the mean conditional entropies by the variation estimate, using uniform continuity on bounded density intervals. The unconditional entropy converges by the case \(a=0\). Subtract the two entropies to obtain the log determinant in (352'). This finishes the proof.

### Directions of response and a consequence for the two marks

**PROVED.** Fix one of the tests and use \(H=H_r(k)\) here for a scalar. Let \(\mathcal E\) be additional distant data as in (352'), fixed as a channel while varying \(a\), with independent observation noises. Denote by \(X\) the full real vector of the first step. Put \(\lambda=ar/\beta\). For \(0<\lambda\le2r\) form the entire vector
\[
       D_r(\lambda)=\sqrt{\beta/r}\,
                         {\rm Cov}(H,X\mid Z,\mathcal E).           \tag{366'}
\]
The following deterministic-profile formula uses the measured lower tree. For a spatial colored test \(f\) in \(L^2\), let \(U_{r,t} f\) be the real array of coefficients
\[
    (U_{r,t} f)\cdot X
       = r^{-3/2}\sum_{e=(z,w)} [f]_{r,e}\cdot
                       {\rm Im}(\widehat g_z x_{e,t}\widehat g_w^{-1}),
\]
supported on plane \(t\), with the convention of (358'). This is a random linear map in \(f\) measurable given \(Z\), with norm at most one, by the orthogonal maps in it. Then, including the full original power interval,
\[
 \boxed{\quad
   \int_0^{2r}\mathbb E\left|
        D_r(\lambda)-\sum_{t=0,1} U_{r,t} C_\lambda h
                        \right|^2\,d\lambda\longrightarrow0 .
      \quad}                                                       \tag{367'}
\]
The norm includes all quaternion entries of all links. In particular no trace over unreported directions of this response has been dropped.

For the proof use the integrated Gaussian derivative for the prediction error of \(H\), as in D 19833–19848, or by differentiating the numerator and denominator heat equations as in (35). Conditional on \(\mathcal E\) the prior is fixed and independent of the fresh noise, and \(H\) is bounded at each cutoff. Thus the integral of the squared norm of (366') on any interval is the drop in the mean squared prediction error there. On the full interval it tends to \(\langle h,Ch\rangle\) by (352') at zero and (360') at the upper endpoint. On any fixed compact subinterval of \((0,\infty)\), test (366') against \(U_{r,t} f\) with \(f=d^* k'\) compact smooth as above. In that test replace \([f]_{r,e}\) by \(r^2j'_r(e)\), at vanishing integrated cost by Schwarz, the squared norm bound and \(L^2\) convergence of the coefficients. The scalar product after replacement is precisely
\[
                {\rm Cov}(H,H^\sharp_{r,t}(k')\mid Z,\mathcal E).
\]
Its expectation tends to \(\langle f,C_\lambda h\rangle\) by (360') and (352') applied to the joint tests, uniformly on the compact subinterval by the sequential formulation. For linearly dependent currents one can either take a basis or use the second-moment formula after (357') to discard any combination of current zero. Bounded step functions in \(\lambda\) with these test values suffice to approximate \(C_\lambda h\) in the joint square norm on the compact interval, by (361') and continuity. Thus the integrated cross term of (367') tends there to \(2\int\|C_\lambda h\|_2^2\,d\lambda\), which is also the integrated limit of the squared norm of the approximant by its disjoint supports, cell averaging and domination. On the full half-line
\[
              2\int_0^\infty\|C_\lambda h\|_2^2\,d\lambda
                                    =\langle h,Ch\rangle
\]
by integrating the multiplier. Use the contraction of the approximants and Schwarz to discard the tails of the cross term. Expanding the square proves (367').

Here is a direct consequence for the original two-step posterior, **without** the extra data. Use \(Z'_b\) on the other mark and let \(Y_j\) now denote a component there. Then
\[
 \begin{split}
   \sup_{0\le a\le2\beta}
     \int_0^{2\beta}\sum_j\mathbb E
                |{\rm Cov}(H,Y_j\mid Z_a,Z'_b)|^2\,db &\longrightarrow0,\\
   \sup_{\epsilon\beta/r\le a\le2\beta}
     \int_0^{2\beta}\sum_j\mathbb E
       \left|\sum_i w_{r,t,i}(Z_a)
                      {\rm Cov}(X_i,Y_j\mid Z_a,Z'_b)\right|^2\,db
                                                   &\longrightarrow0
                         \qquad(\epsilon>0).                      \tag{368'}
 \end{split}
\]
Indices here are real component indices, and \(w_{r,t}(Z_a)\cdot X=H^\sharp_{r,t}(k)\). The first integrated sum is bounded by the difference of mean squared errors in predicting \(H\) with \(Z_a\) alone and after adding the entire exact opposite step. Use the derivative identity just used with the roles of the channels interchanged. The difference tends to zero uniformly by (352') and the large-power bound. Conditional on \(Z_a\) the weights in the second line are fixed. Apply the same identity to \(H^\sharp-H\) and use its second moment in (360') to replace \(H\). This proves (368'). In particular one may keep only the real half traces in the sum on \(j\) with the same conclusion. The full covariance matrix of the quaternion coordinates contains the scalar covariances in (65).

**ARGUED — limitation.** The power \(\beta/r\) is a sharp scale for the local transverse variables (350') measured via the **whole** actual step. The distant step adds vanishing information on them in the finite-\(\lambda\) regime. This is compatible with substantial information between the steps. The second line of (368') is a **projection** on the first side, and the direction uses the data. Bounds giving \(o(1)\) on a fixed family of such projections cannot be added with order \(l^3/r^3\) choices of patch, still less with all the translations and scales, to give a vanishing bound in (65).


## A strengthening at the borderline \(\log p+O(1)\)

**PROVED below subject to the cited, unrefereed thermal and momentum inputs.** In the matched families with the ordinary representatives of D 18022–18026, integer translation lists (1082), restricted motion and (1889), there is the following alternative. Write \(L=pu\) in physical units. Either some such representative succeeds or
\[
   \boxed{\quad
          B_{\rm link}(u,p)-\log p\ \longrightarrow\ +\infty
                 \qquad(p\to\infty,\quad L\to\infty).
          \quad}                                                   \tag{369'}
\]
Here \(B_{\rm link}\) is the **ordered lower limit** of (65). In fact in the second case \(M(u;L^3)/p\to\infty\) uniformly in the representatives. In particular a **bounded excess** over \(\log p\), anywhere on such a sequence, suffices for the requested conclusion. No positive saving is needed on that sequence. I do not know how to obtain the bounded excess. The strength of the alternative depends on the additional D inputs, including availability of (1082) on extractions realizing the readings. In this section success means \(\mathcal C\) of R 356–374. For the conclusion about the link test I use R 1630–1648, 1705–1735 as given.

The mechanism is arithmetic. A linear count would make the moving states in a fixed scaled energy band lie on a finite set of rational lines in momentum space. Exchanging a time period with an orthogonal period, with translations on closing, then makes the counts at a *single integer momentum* compact in a topology retaining integrality. A second exchange compares two spatial sizes. The relative weight at labels divisible by a prime and labels indivisible by that prime has a forbidden denominator. Thus the entire band has to be stationary. One must still deal with the cost in rank in a propagation criterion. I do this by using the stationarity to increase low energies on a larger section.

**CITED.** I use the following statements of the drafts.

* D 17743–17773, 17778–17790, 17905–17921, 18022–18026, 26453–26462 and 29553–29564 supply the actual integer labels, convergence including rational shifts, motion of the positions restricted to any prescribed labels with the whole pressure subtraction, and the momentum cone. I use all positive lengths for the compactness and list statements, with large lengths for the cone. The thresholds and cone constants are to be common for the family.
* R 80–98, 101–122 give the pressure and motion conventions. With two spectators fixed, the same-volume comparison uses \(F_2(t;y)=e^{t\kappa(y)}M(t;y)\) and a closing inserts just the unitary phases. In particular \(\kappa\) is nonnegative decreasing, \((1-v)\kappa(v)\le\log M(v;1)\) for \(0<v<1\). For \(D_i(y;v)=E_i(y)+\kappa(v)-\kappa(y)\), the ratio bound on motion between \(y_1,y_2>v\) is the larger of \((y_1-v)/(y_2-v)\) and its reciprocal. Use energies above the top throughout. The bound on the restricted list uses the same correction by D 17919–17921. For motion on any fixed compact of positive rescaled sizes it will suffice to take a fixed small positive rescaled \(v\). I use R 624–700, in particular the sufficient condition (20), for the final propagation. No gain in the rank cost of that condition is assumed.

**PROVED — normalization.** Suppose there is a sequence with \(N=p\to\infty,\ L\to\infty\) and
\[
                        M(1/N;1,1,1)\le C N .                     \tag{370'}
\]
Use \(L\) as length unit separately for each reading, so energies in this proof are multiplied by \(L\), and \(1/N\) is the given time. \(C\ge1\) is fixed. Readings at different \(N\)'s may be from different representatives. All changes of shape for a **given** \(N\) use its own single representative. Constants in estimates below may depend on \(C\).

On any fixed compact of strictly positive rescaled spatial lengths, and changing one side at a time with the others as spectators, the relevant \(\kappa\)'s are \(O(\log N)\). Also the log counts at fixed positive rescaled times are \(O(\log N)\). Here are details to handle even compacts far inside the unit box. First change one unit side, on an interval with ends fixed independent of \(N\) containing 1. Take \(v>0\) below half the least side and \(1/2\). Then \(\kappa(v)=O(\log N)\) by (370') and crossing with the unit length. Restricted motion gives
\[
 \begin{split}
  c E_i(1)-C'\log N &\le E_i(y)\le C' E_i(1)+C'\log N,\\
         |E_i(y')-E_i(y)|&\le C'|y'-y|(E_i(y)+\log N).             \tag{371'}
 \end{split}
\]
For the second line use also the secant bound for decreasing convex \(\kappa\) from \(v\). This gives \(M(a/N;y)\le C' N\) for a sufficiently large constant \(a\), by summing the lower energy bound in the exponent. Thus a second side can be varied from 1 with this new one-count bound, and then a third. The same proof applies if a chosen side is changed last. In fact, to bound \(\kappa(v)\) for any prescribed fixed lower \(v<1\) one can first reach the two spectators with the third side 1. The log-count assertion follows. The constants are uniform on the indicated compact sets. By (1889), taking each axis of the section in turn, its integer momentum labels satisfy
\[
                       |k_i|\le C'(E_i+\log N).                   \tag{372'}
\]
In (372') and below a component of a vector may be used on the left. A bar or inverse on a residue will mean multiplicative inverse on the units. Write \(e(x)=\exp(2\pi i x)\) and \(e_q(x)=e(x/q)\) for integer arguments modulo \(q\).

### Projected directions with bounded heights

**PROVED.** On the unit section, denote the three momentum components by \(k,l,s\). Suppress the state index in sums. At each fixed \(A<\infty\), for \(E\le A N\) and \(s\ne0\),
\[
    k/s,\ l/s\ \in \mathcal R_A,\qquad
   \#\{\text{states at any one specified }s\ne0,\ E\le A N\}
                                                    \le C_A ,       \tag{373'}
\]
where \(\mathcal R_A\) is a fixed **finite** set of rational numbers. Moreover there are \(a_0,C_0,c_0>0\) with
\[
             \sum_{\text{specified }s\ne0} e^{-a_0 E/N}
                         \le C_0 e^{-c_0 |s|/N}.                  \tag{374'}
\]
The sum notation in (374') means all states at that one label. Permute the axes freely. Both conclusions hold uniformly on any fixed compact of positive rescaled spatial lengths, with changed constants and finite sets, by (371') applied separately to the exact joint labels. For (374') in this extension use the lower energy estimate, increasing \(a_0\).

Here is the proof on the unit section. There are arbitrarily many distinct primes in \([\gamma N,N/2]\) as \(N\to\infty\), for a fixed \(\gamma>0\) sufficiently small. Indeed for \(m=\lfloor N/4\rfloor\), \({2m\choose m}\ge 4^m/(2m+1)\). The contribution to its log from the prime powers with exponent at least two is \(O(\sqrt{2m}\log(2m))\), since each power contributes at most once by the floor formula. The sum of \(\log q\) over primes \(q\le x\) is \(O(x)\), by bounding products on dyadic intervals \((2^{j-1},2^j]\) by the corresponding middle binomial coefficients. This proves the assertion.

For prime \(q\) in this interval take time \(1/q\). Let \(w_{a,b}\) be the heat weight at residues \(k=a,\ (l,s)=b\bmod q\), with \(b\) a vector of two residues. Put \(m_b=\sum_a w_{a,b}\), \(c_b(d)=\sum_a w_{a,b}e_q(ad)\). The basic identity is
\[
               c_b(d)=c_{db}(\bar d)\qquad(d\text{ a unit}).       \tag{375'}
\]
It holds for composite \(q\) too. In fact at shifts \((d,j_1,j_2)/q\) in the three directions, take the first spatial axis as time. The spatial period in the former time axis is 1, and the closing at duration \(1/q\) now has fractions \((\bar d,\bar d j_1,\bar d j_2)/q\). The periods so obtained lie in the original lattice and the determinants agree, by using \(\bar d\) copies of the shifted period modulo full spatial periods. Taking the two Fourier coefficients gives (375'). This uses only a temporal closing in both descriptions. The same argument holds if the two spectator sizes differ from one, since the \(j\)'s describe fractions of those sizes. At fixed \(q\) one can choose grids divisible as required before the matched limit. Compare R 723–745.

For every \(b\ne0\), \(m_b\le C_1\). To see this with the two prescribed components \(l,s\) and \(s\ne0\bmod q\), exchange in the \(l\) direction, leaving the other transverse closing zero. For the coefficient at \(s\) the moduli at nonzero shifts \(d\) are at most the weights at \(ds\) by (375'), summed over the unused labels. Invert in \(d\) and add the zero shift, obtaining \(m_b\le 2M(1/q)/q\) as in R 745. Switch the prescribed components when needed.

If a state in the band of (373') has \(b\ne0\), then
\[
    \sum_{d\ne0}m_{db}^2
        \ \ge\ \sum_{d\ne0}|c_b(d)|^2
        \ =\ q\sum_a w_{a,b}^2-m_b^2
        \ \ge\ q e^{-2A/\gamma}-C_1^2 .                           \tag{376'}
\]
Consequently the line of \(b\) carries at least \(c_A N\) mass off the origin, and there are only boundedly many such lines modulo \(q\). For the **true** directions of nonzero \((l,s)\) in the band, use four distinct primes in this interval. By (372') this pair can vanish modulo at most one of them, for large \(N\). On any three at which it does not vanish its triple of lines determines its actual rational direction. Indeed any determinant between two such pairs has magnitude \(O_A(N^2)\), and if divisible by the three primes is zero. Thus the number of true directions is bounded. At a prescribed nonzero integer \(s\), the mass in the band is also bounded, by this finite number and the bound on each \(m_b\) using a prime not dividing \(s\). Each state costs at least \(e^{-A/\gamma}\).

The bound on direction **height** takes one more step. Choose \(A'>A\) large enough that the entire \(E>A'N\) tail at \(1/q\) is bounded by \(C N e^{-A'}<c_A N/2\), using (370'). The true directions through \(A'N\) have bounded number by the preceding argument. Choose a prime in the same interval on which no two distinct such directions coincide and no chosen representative vanishes. This is possible since a nonzero determinant of representatives excludes at most two such primes, and a nonzero component at most one, for large \(N\). The representatives can be taken primitive with entries \(O_{A'}(N)\), so multiplying by a scalar to reach any other pair can only keep its direction or give the zero pair. Each direction occurring through \(AN\) therefore contributes at least \(c_A N/2\) mass off the origin through \(A'N\) **on its own true line**. Each distinct pair there contributes at most \(C_1\) to that mass, and all entries are \(O_{A'}(N)\). The primitive integer vector on the line must have bounded length. This proves the finite set assertion for \(l/s\) and by permutation for \(k/s\).

For (374') one needs constants independent of the band. Keep a single prime in the stated interval and fix \(s\ne0\bmod q\). With heat at a sufficiently late \(a_0/N\), a bound per \(s\) will follow if the number of possible second labels in a band, or their weighted aggregate there, grows at most exponentially in its band parameter. Here one can use just (376') over the finite field. In the band \(jN\le E<(j+1)N\), if \(q e^{-2(j+1)/\gamma}\ge 2 C_1^2\), there are \(O(e^{2(j+1)/\gamma})\) projected lines with nonzero \(b\) in that band, and at this \(s\) at most one residue pair per such line. Their total heat at \(1/q\) is at most \(C_1\) times that number. Otherwise even \(C N\) is \(O(e^{2(j+1)/\gamma})\). For a prescribed **integer** \(s\ne0\) of size at most \(N^2\), choose a prime not dividing it. For \(|s|>N^2\), (372') puts its states above \(cN^2\), so the whole bound \(C N\) at \(1/N\) suffices after increasing time. Thus a uniform bound follows by summing the bands at sufficiently large fixed \(a_0\), reserving another \(1/N\) of time to obtain the exponential factor in \(|s|/N\) from (372'). This proves (374').


### Retaining the integer multiplicities

**PROVED.** Fix a spatial section \((1,1,y)\), with \(s\) the momentum on side \(y\). Keep \(y\) fixed for now. Put
\[
    H_N(s;a)=\sum_{s_i=s} e^{-a E_i/N}\quad(s\ne0),\qquad
                         H_N(0;a)=0 .                              \tag{377'}
\]
Zero at 0 here is a deliberate deletion. Use \(\widehat{\mathbb Z}\) for the compatible residue lists, with probability \(dh\) uniform modulo every integer. This is the compact inverse limit of the finite residue groups, equivalently the product of the prime-adic integer groups with their uniform measures, by the Chinese remainder theorem. Write \(\hat s\) for the list of an integer \(s\). For each \(a\) sufficiently large, on every \(|s|\le T N\) the functions in (377') can, to arbitrary accuracy in the norm
\[
                  \frac1N\sum_{|s|\le TN}|\ \cdot\ | ,              \tag{378'}
\]
be approximated uniformly for large \(N\) by functions of \((s/N,\hat s)\) in a **common compact subset** of continuous functions on \([-T,T]\times\widehat{\mathbb Z}\). The compact subset may depend on the accuracy. This assertion concerns the original individual integer labels. Weak convergence of the empirical measures alone would be insufficient.

*Proof, periodized sums.* Use \(a>a_0+2\) from (374') for this section, increasing the lower bound on \(a\) to ensure the total heat at \((a-1)/N\) is \(O(N)\) by (371'). Take a small fixed interval \(I\) of positive length about \(1/a\), so \(q/N\in I\) implies \(a_q=N/q\in(a-1,a+1)\). We first consider
\[
                        \sum_{j\in\mathbb Z} H_N(s+jq;a_q).        \tag{379'}
\]
It is uniformly bounded by (374'), including when \(q\mid s\). Use only \(q\)'s coprime to the product \(W\) of the primes \(\le D\), where \(D\) will be chosen fixed and large. Denote the set of these \(q\)'s in \(NI\) by \(\mathcal Q_N\), so \(|\mathcal Q_N|/N\to |I|\varphi(W)/W>0\), with \(\varphi\) Euler's totient.

For \(s\) coprime to \(q\) write \(w_{k',s'}\) for the heat by residues of the first and third labels, summing out the middle one, at time \(1/q\). Write \(m_{s'}=\sum_{k'}w_{k',s'}\). Then (379') equals \(m_s\), interpreting its subscript modulo \(q\). Use (373') through \(A N\). For \(D\) large in terms of that finite slope set, its denominators are invertible and its distinct rationals remain distinct modulo \(q\), since no prime factor of \(q\) divides a nonzero cross difference. Hence
\[
                 m_s=\sum_{r\in\mathcal R_A} w_{rs,s}
                                      +O(e^{-c A}).               \tag{380'}
\]
In fact any omitted term costs its earlier weight times \(e^{-(a_q-a_0)A}\), and the earlier sum on this residue is bounded by (374'). The set can be enlarged by any fixed finite number of slopes, with \(D\) increased.

For each \(r\) use the inverse transform of (375') in the first direction. The nonunit shifts cost at most \(m_s\delta(q)\), where \(\delta(q)=1-\varphi(q)/q\). In the remaining terms put \(s'=ds\bmod q\). If the other first label at residue \(s'\) has slope \(r'\), its phase in that transform is \(e_q(r's-rs')\). More precisely, through \(A'N\) take the actual projected slopes \(r'\in\mathcal R_{A'}\), denoting their heat at residue \(s'\) in this band by \(w^{[A']}_{r',s'}\). For \(D\) large enough for both sets, we obtain
\[
 w_{rs,s}=
  \sum_{r'\in\mathcal R_{A'}} e_q(r's)\,
       \frac1q\sum_{s'\in(\mathbb Z/q)^\times}
                         w^{[A']}_{r',s'} e_q(-rs')
                        + O\big(\delta(q)+e^{-c A'}\big).         \tag{381'}
\]
The high-energy error here uses the total earlier heat \(O(N)\) divided by \(q\), or (374') on each unit residue. The coefficients in front of the functions of \(s\) are bounded independently of \(q,N\). Choose \(A\) first and \(A'\) then large enough to make the tail errors, even after summing (381'), as small as desired. In particular no comparison of \(e^{-c A}\) with the size of \(\mathcal R_A\) is needed.

For fixed \(r'=b/d\), \(e_q(r's)\) is \(e(bs/(dq))\) times a character of \(s\bmod d\) since \(b+j q\) is divisible by \(d\) for an appropriate \(j\bmod d\). Each right side without its errors, including their fixed finite sum over \(r\), is thus uniformly bounded and uniformly Lipschitz in \(s/N\) on each residue class of a fixed modulus. They have compact closure as functions of the pair of arguments in (378') by equicontinuity. These same bounds apply to averages over \(q\).

The failure of coprimality of \(s,q\) and the missing shifts give arbitrarily small **averaged** error. For fixed \(q\) the number of noncoprime \(s\) in the interval of (378') divided by \(N\) is \(O_{T,I}(\delta(q))\), by covering by complete periods. Both (379') and the approximants are bounded there. Also
\[
       \limsup_N\frac1{|\mathcal Q_N|}\sum_{q\in\mathcal Q_N}
                    \delta(q)\le \sum_{\ell>D,\ \ell\ {\rm prime}}
                                                \ell^{-2}.        \tag{382'}
\]
Indeed use \(\delta(q)\le\sum_{\ell\mid q,\ \ell\ {\rm prime}}\ell^{-1}\) and for each prime \(\ell>D\) count multiples in \(\mathcal Q_N\) by their classes modulo \(W\ell\). Their number differs from \(N |I|\varphi(W)/(W\ell)\) by \(O(W)\). The accumulated errors after division are \(O_{I,W}(\log N/N)\). All coefficient bounds in (380')–(381') once the two bands are fixed are independent of \(D\). This proves the approximation assertion for the average of (379') by taking \(D\) sufficiently large.

*Proof, removing all nonzero aliases.* First make \(I\) small enough that changing \(a_q\) to \(a\) in (379') costs arbitrarily little, uniformly. This uses (374') at an earlier time to bound the derivative, with \(x e^{-x}\) bounded on the positive axis. The tail in \(|j|>J\) costs \(o_J(1)\) uniformly on \(|s|\le TN\) by the same bound, with \(I\) separated from zero. For each fixed nonzero \(j\), the function
\[
              \frac1{|\mathcal Q_N|}\sum_{q\in\mathcal Q_N}
                                        H_N(s+jq;a)
\]
is itself approximable as required. In fact its arguments run over integers in an interval translated by \(s\), with fixed congruence classes modulo \(|j|W\) determined by \(s\bmod |j|W\). On each such class of \(s\), translating the interval changes the sum only at the two endpoints. The change divided by \(|\mathcal Q_N|\) is \(O_{I,W,j}((1+|\Delta s|)/N)\) by boundedness. Linear interpolation on the scaled grid of each class gives a uniformly bounded Lipschitz family. Subtract these averages for \(0<|j|\le J\). The only argument not translated through an interval of positive length is the desired \(s\) itself. This proves (378')'s approximation assertion.

*Proof, integrality after extraction.* Here are the details connecting this compactness to the energy measures. At every \(s\ne0\) put a unit point at \(E_i/(Ny)\) per state with \(s_i=s\), giving a counting measure \(\nu_{N,s}^y\), and put \(\nu_{N,0}^y=0\). These lie in a compact set of locally finite measures on \([0,\infty)\) for vague convergence, consisting entirely of integer counting measures. Indeed (374') gives uniform local mass bounds, and on every bounded energy interval one may extract the finitely many point positions in a slightly larger interval, then use a diagonal choice. Take the closure, retaining the same exponential moment bound by truncation. On this compact space the readings \(\int e^{-\tau z}\,d\nu(z)\) are continuous for \(\tau\) sufficiently large by the earlier moment bound. For (377') take \(\tau=ay\).

On each bounded \(x\)-interval extract a weak limit of
\[
   \frac1N\sum_s\delta_{(s/N,\hat s,\nu^y_{N,s})} ,
\]
restricting the first coordinate to the interval. The first two coordinates have marginal \(dx\,dh\), by Riemann sums on each residue class, then uniform approximation by functions of finite residues. Use nested intervals and a common subsequence. For each sufficiently large integer \(\tau\), the reading just given is almost surely a function of \((x,h)\) in this limit. Indeed, for each accuracy use (378') and take a further limit of the continuous approximants in their compact set. The \(L^1\) error in the weak limit is at most that accuracy by continuity. Thus the reading belongs to the closed \(L^1\) subspace measurable in the first two variables. These countably many readings determine the measure, by taking moments of \(e^{-z}\) after weighting with a sufficiently late exponential. The map to the readings is continuous injective on the compact set and has continuous inverse on its image. It follows that in this limit we have a measurable
\[
               (x,h)\ \longmapsto\ \nu_y(x,h),
         \qquad \nu_y(x,h)\text{ an integer counting measure}.       \tag{383'}
\]
In particular the empirical mean measure at given \((x,h)\) has integer multiplicities, including at energy zero. The exponential tails in \(|x|\) for late readings pass by (374'). We may impose this conclusion simultaneously for countably many \(y\)'s on a further subsequence. No independence of the two coordinates of an individual state's labels was used.


### The denominator obstruction

**PROVED.** Take the extractions including all positive rational \(y\), and at a countable dense set of sufficiently late \(\tau\)'s also extract the limits of
\[
                 \frac1N\sum_{s_i=0} e^{-\tau E_i/(Ny)}
\]
on these sections. For \(d\ge1,\ (j,d)=1\) define the (possibly complex) coefficient
\[
       F_y^d(x)=\int e(jh/d)\,\nu_y(x,h)\,dh,\qquad
                       \bar\nu_y(x)=F_y^1(x).
\]
In the character, \(h\bmod d\) is used. The notation anticipating independence of the primitive numerator \(j\) is justified by
\[
            \boxed{\qquad F_y^d(x)=d^{-2}\bar\nu_{y/d}(x/d^2).
                        \qquad}                                   \tag{384'}
\]
This is an equality of locally finite energy measures for almost every \(x\). The variable is \(E/(Ny)\) on the left and \(E/(N(y/d))\) on the right.

*Proof.* Exchange **in the \(y\) direction** now. More explicitly start with section \((1,1,w)\), \(1<w<2\), and time \(t=\tau/(Nw)\). Choose \(q=Nwy/\tau+O_d(1)\) so that \(1+j q\equiv0\bmod d\), which implies \((d,q)=1\). One closing has fraction \(d/q\). After exchange it has section \((1,1,q t)\), time \(w/q\) and closing fraction
\[
                            j/d+1/(d q).
\]
Indeed this is the inverse of \(d\bmod q\) divided by \(q\), so the same period-basis change as in (375') applies, with no need for equal durations before and after the change. In a second experiment with the **same starting section and time** use fraction \(1/q'\) where \(q'=q/d+O(1)\) is an integer. The exchange gives section \((1,1,q't)\), time \(w/q'\) and closing fraction \(1/q'\). Each torus has the same four-volume, and the pair bulk subtraction with the two unit spectators is common.

Normalize the masses in this argument by \(N\). For fixed sufficiently large \(\tau\) depending on \(y,d\), the difference of the two starting masses tends to zero. Indeed the fractions differ by \(O(1/N^2)\) and the normalized sum of \(|s_i|\) with the heat weights is \(O(N)\) by (371')–(372') at an earlier time. The factor \(e^{t\kappa(w)}\) is \(1+o(1)\). On each exchanged side the corresponding factor also tends to one, and one may use the limiting spatial lengths \(y,y/d\) in place of \(qt,q't\), keeping time times that length equal to \(\tau/N\). To see this directly, apply (371') within every exact momentum list. The change of the exponent at corresponding positions is \(O((1+E_i/N)/N)\). With earlier time to absorb \(1+E_i/N\) the normalized change is \(o(1)\), uniformly in \(w\). Phase errors \(O(1/N^2)\) in the fractions can again be discarded.

Thus, with \(z=\tau/(d w y)\), the Fourier transform in \(x\), at \(z\) with the plus convention, of \(\int e^{-\tau v} F_y^d(x)(dv)\), plus the limiting zero-label mass, equals that of \(\int e^{-\tau v}\bar\nu_{y/d}(x)(dv)\) at \(d^2 z\), plus its zero-label mass. This follows by (383') with the tail (374'), since \(N/(dq)\to z,\ N/q'\to d^2 z\). It holds at the extracted late \(\tau\)'s for all \(1<w<2\). In particular no limit of the starting spectrum on the \(w\)-section is needed. Both transforms are holomorphic on a strip about the real \(z\) axis by (374'). The equality therefore holds for all real \(z\). Fourier uniqueness separates the two atoms at \(x=0\) from the absolutely continuous parts, giving (384') on the late Laplace readings, with the factor \(d^{-2}\) from spatial dilation. Use a common full-measure set for the countable readings and characters, and continuity and uniqueness of Laplace transforms as for (383'), to conclude (384'). This argument kept the order of the limits, including at the denominators growing with \(N\).

*Proof of the contradiction by divisibility.* Fix a prime \(b\), and use \(\widehat{\mathbb Z}=\mathbb Z_b\times H_b\) with \(H_b=\prod_{\ell\ne b}\mathbb Z_\ell\), the product over the other primes. By (384') at given denominator all primitive numerators have identical coefficients. Thus for fixed \(x\) outside a null set the density of the measure in (383') is invariant, up to null sets, under multiplication of its \(b\)-component by units. Indeed this transformation permutes characters preserving orders, and finite Fourier inversion on every residue quotient proves invariance of the measure, first on bounded energy sets. Consequently it depends on that component only through its valuation, almost surely. One can average over the compact unit group, uniform on finite unit quotients, to obtain this version. For instance use a countable determining set of energy tests and Fubini. The orbit at valuation \(i\) has positive measure, and the exceptional component exactly zero has measure zero. Denote the versions at valuation \(i=0,1\), with other coordinates \(h'\in H_b\), by \(V_{y,i}(x,h')\). **These are integer counting measures**, since (383') is one and the version equals it almost everywhere on that positive-measure fiber.

The exact consequence of (384') is
\[
 V_{b,1}(b^2 x,h')-V_{b,0}(b^2 x,h')
                          =\frac1b V_{1,0}(x,h').                  \tag{385'}
\]
For details, take a character on \(H_b\) of order \(d\), \(b\nmid d\). For the conditional value at valuation zero the coefficient is \(F_y^d-F_y^{bd}\), by subtracting the indicator of multiples of \(b\) from 1 and normalizing. At valuation one use the difference of indicators for multiples of \(b\) and \(b^2\). After subtracting the valuation-zero coefficient the result is
\[
                              b(F_y^{bd}-F_y^{b^2d}).
\]
These formulas also follow by expanding the two indicators as averages of all characters of the corresponding moduli. By (384') at \(y=b\), argument \(b^2 x\), this last expression equals
\[
                 b^{-1}\big(F_1^d(x)-F_1^{bd}(x)\big).
\]
Fourier uniqueness on \(H_b\) proves (385').

Fix any finite bound on energy in (383') at \(y=1\). By (374') there is a bound on the number of points through it, independent of \(b\). For every prime larger than this bound, (385') forces that count on the unit section to vanish almost everywhere on \(v_b(h)=0\), since the integer on its right before division must be divisible by \(b\). The excluded set has relative measure \(1/b\). Let \(b\to\infty\), then increase the energy bound. Thus
\[
                          \nu_1(x,h)=0\quad\text{a.e.}            \tag{386'}
\]
One cannot deduce this by just treating (384') as a constraint on real densities.

**PROVED — exclusion of each moving state.** On the sequence (370') one has
\[
                 \frac{1}{N}\inf_{\mathbf k_i\ne0}
                                 E_i(1,1,1)\ \longrightarrow\infty. \tag{387'}
\]
If there is a countersequence at a fixed \(A\), one component, say \(s\), is nonzero on it after taking a subsequence and permuting. Choose a prime as in (376') not dividing that \(s\). At this residue \(m_s\) is at least \(e^{-A/\gamma}\). To see that the corresponding total moving mass is large, prescribe also the second residue of the same state. The inverse transform in that second direction used just before (376') now gives
\[
              q e^{-A/\gamma}\le m_s+\sum_{s'\ne0\bmod q}m_{s'}
                             \le 2\sum_{s'\ne0\bmod q}m_{s'} .
\]
Remove the \(E>A'N\) tail as in (376'), with \(A'\) fixed sufficiently large. There remain at least \(c_A N\) states of nonzero integer \(s\) through \(A'N\), hence with \(|s|=O_A(N)\) by (372'). This contradicts (383'), (386') on a further subsequence, testing with an energy bump equal to one on that bounded scaled band and a spatial bump on the indicated interval. This proves (387'), with infinity allowed. It persists on every fixed compact of positive rescaled spatial lengths by (371') and preservation of the restricted positions. In particular, at times in fixed compact subintervals of \((0,\infty)\) the cost in **absolute** mass of dropping any temporal translation in \(F_2\) is at most \(\exp[-\omega(N)]\), where \(\omega(N)/N\to\infty\). Use half the time for (387') and half for the log-count bound. The pressure prefactor costs only \(e^{O(\log N)}\).


### From exclusion of motion to a sufficient estimate

**PROVED.** Fix an integer \(K\ge2\), independently of \(N\), to be chosen large. In the above length units,
\[
 \left|e^{-\rho h} M(h;K,K,K)
       -e^{-\rho' h}M(K^3 h;1,1,1)\right|
                   \le e^{-\omega(N)}\quad(1\le h\le 2),           \tag{388'}
\]
where \(\rho,\rho'\ge0\) are \(O_K(\log N)\) and independent of \(h\). To prove this, with the two spectators fixed, compare
\[
                   F_2(t;K)\quad\hbox{and}\quad F_2(Kt;1).
\]
Insert a \(1/K\) closing in the first expression. The exchange gives \(F_2(1;Kt)\) with the reciprocal closing, using exactly the basis change of (384'). Both shifts can be dropped by (387') at cost \(e^{-\omega(N)}\), since all lengths and times now stay in a fixed compact. The ordinary crossed sum is \(F_2(Kt;1)\). Therefore
\[
             M(t;K)=e^{t(K\kappa(1)-\kappa(K))}M(Kt;1)
                                             +O(e^{-\omega(N)}).
\]
Apply successively at \(t=h,Kh,K^2h\) to the three sides, using each pair subtraction with its own spectators. The accumulated prefactor has log linear in \(h\) and \(O_K(\log N)\). Move it to obtain (388').

Use \(m=K^3 N\), with \(N\) integer, and compare sums of the polynomial from R 673–677,
\[
       P_m(z)=z^m\sum_{j=0}^m {m+j-1\choose j}(1-z)^j ,
\]
at \(z=\exp[-(E_i(K,K,K)+\rho)/m]\) and \(z'=\exp[-(K^3 E_i(1,1,1)+\rho')/m]\). Here and below absent states give zero. The polynomial has powers from \(m\) to \(2m\) and coefficient sum in modulus \(e^{O(m)}\) by the binomial theorem, so (388') gives difference \(o(1)\). On \([0,1]\) it is between zero and one by the full binomial series. It exceeds \(1/2\) for \(z\ge e^{-a}\) with a fixed sufficiently small \(a>0\) and large \(m\), by summing the omitted terms with binomial coefficients bounded by \(2^{m+j}\). For \(z\le e^{-b}\) with fixed sufficiently large \(b\), it is at most \(e^{-m}z^{m/2}\) by the same coefficient bound. Consequently the second sum is at most
\[
                    e^b C N+e^{-m}M(K^3/2;1,1,1).
\]
Indeed for \(z'>e^{-b}\) the original energy is \(\le b N\), so (370') applies. Hence with \(r=\lceil 4 e^b C N\rceil\) one has
\[
                        E_{r+1}(K,K,K)\ge a K^3 N/2              \tag{389'}
\]
for large \(N\), using \(\rho=o(m)\). In particular **the constant in \(r/N\) does not grow with \(K\)**. This use of a fixed large section avoids paying for all the stationary energies above a prescribed multiple of \(N\) on the initial unit section.

Take the fixed prime \(P\), enlargement \(R_*\) and rank constant \(C_*\) of R (20), using \(R_*\) to avoid collision with the source letter. Its time is now \(t=K/P\) and its sections lie in \([K,R_* K]^3\). In moving each side from \(K\), use \(v=K/2\) in the motion bound, so each multiplicative loss is at most \(2R_*\), independent of \(K\), with all additive losses \(O_{K,R_*}(\log N)\). Thus (389') gives \(E_{r+1}\ge c K^3 N\) throughout with \(c>0\) independent of \(K\), for sufficiently large \(N\) depending on \(K\). Use time \(t/2\) for the log-count bound and the remaining time for this energy estimate and (387'). The tail above \(r\) and each moving residue weight in (20) are at most \(e^{-D_*}\) with
\[
                              D_*=c' K^4 N/P
\]
for some fixed \(c'>0\). The estimates concern every reading required there by convergence of the translated lists. Choose \(K\) sufficiently large that \(D_*\ge C_* r\) on the tail. Then take \(N\) large. R (20) implies success. In fact this proves success for each sufficiently late representative of a sequence satisfying (370'), since otherwise we could have started on the nonsuccessful subsequence.

This establishes (369') under the stated inputs. If the claimed divergence for the ordered lower limit fails, select infinitely many fixed shapes with \(B_{\rm link}(u,p)\le\log p+C'\). At each such shape take an ordered extraction approaching the lower limit, and use the cited compactness to extend to the ordinary data. The lower inequality of R (66) gives (370') with a common constant, even allowing a fixed slack in the extraction. A successful ordinary representative gives the requested existence test by R (61) with (65). Conversely on a successful representative R 356–374 gives the bounded counts at fixed aspects on large cubes, including earlier times for R (66), so one can also arrange a sequence with bounded excess, by choosing the lengths separately after the aspects. The proof of the new implication used no assumption of continuity of spectra in the choice of representative.

**CHECKED by the row 2474 assistant — unsuccessful shorter argument.** A Fourier coefficient in a spectator shift before exchanging the other two periods need not be a positive heat moment in the new direction. The shift can now specify a spatial boundary condition. Positivity of each such untransformed trace does not give positivity after subtraction. That would invalidate a direct attempt to move the projected count this way. Equations (375') and (384') only use exchanges where the selected translations still appear as temporal closings. For (371') on restricted positions the input instead is D 17905–17921.


## A slowly growing allowance above \(\log p\)

**PROVED below under the same inputs.** There are \(\epsilon>0,\ L_0<\infty\) and \(p_0<\infty\) such that if no representative succeeds, then
\[
 \begin{split}
        M(u;(pu)^3)&\ge p(\log\log p)^\epsilon,\\
        B_{\rm link}(u,p)&\ge\log p+\epsilon\log\log\log p
                    \qquad(p\ge p_0,\ pu\ge L_0).                 \tag{390'}
 \end{split}
\]
The first line holds on every such representative. \(L_0\) can be taken above the common spatial length threshold needed in (1889) and the fixed thermal thresholds. I obtain no numerical value for \(\epsilon\). In particular an upper bound \(B_{\rm link}(u,p)\le\log p+o(\log\log\log p)\) on a sequence in this range suffices for success.

The proof quantifies the preceding argument. Two points are important. One can compare characters directly between the two sizes used in (385'), avoiding a very short section at which one would need separate momentum estimates. Also, instead of using a prime larger than the number of states, one can use **many small primes** whose product exceeds that number. I include the quantitative proof separately so that (369') does not depend on its error estimates.

**PROVED — conventions for the argument by contradiction.** It is enough to exclude a nonsuccessful sequence with \(N=p\to\infty,\ L\ge L_0\) and (370') with \(C=C_N\ge1\) satisfying \(\log C=o(\log\log\log N)\). Indeed failure of all choices of positive \(\epsilon\) would give such a sequence by a diagonal choice. As before no common representative across the sequence is needed. I use three classes of upper bounds, for quantities at least one or with one added, denoted by
\[
    \mathcal A=(\log\log N)^{o(1)},\qquad
    \mathcal D=(\log N)^{o(1)},\qquad
    \mathcal F=\exp((\log N)^{o(1)}).
\]
Membership just means bounded by some sequence in the indicated class, using uniform bounds when indices range in a given construction. The letters in this section are unrelated to defects or field names above. Each class is closed under fixed powers, finite sums and products. Exponentiating a bound of the first or second class gives one of the next class. A product of \(\mathcal D\)-many \(\mathcal F\) bounds with a common \(\mathcal F\) bound is still of class \(\mathcal F\). Every \(\mathcal F\) bound is \(N^{o(1)}\). Expressions such as “to arbitrary reciprocal \(\mathcal D\) accuracy” mean for **any specified** \(D_N\ge1\) in this class, to error at most \(1/D_N\) on a tail. Fixed powers or extra factors from the same class can always be included when specifying an accuracy. In particular \(\log\log N\) belongs to \(\mathcal D\), and \(\log N\) to \(\mathcal F\).

We will prove
\[
 \inf_{\mathbf k_i\ne0} E_i(1,1,1)>A N
                \quad\text{eventually for each }A\ge1
                             \text{ of class }\mathcal A.          \tag{391'}
\]
The proof until the last propagation uses just a single variable side \(y\), with the other two sides one, in addition to the unit cube.

**PROVED — uniform bounds.** The following details on the growth of constants will be useful.

1. At a unit section the cone (372') has fixed constants since \(\kappa(\delta_0)\le C'\log N\), now with \(C'\) independent of \(C_N\) on the tail. The interval of primes used in (376') has \(\gg N/\log N\) members by the same proof. For bands \(E\le JN\), \(J\ge1\) of class \(\mathcal D\), the number and the heights of the slopes in (373') are bounded by
\[
                         \exp[O(J+1+\log C)].                      \tag{392'}
\]
Indeed \(C_1=O(C)\), so the lower mass from (376') is \(N\exp[-O(J+1+\log C)]\) and the number of lines is bounded by (392'). Taking triples only raises this bound to a fixed power. The determinant estimate still excludes at most two primes per nonzero determinant since the entries are \(O((1+J)N)=N^{1+o(1)}\). For the height argument take \(A'\) there a sufficiently large fixed multiple of \(J+1+\log C\). The number of excluded primes is at most \(\mathcal F\), so the argument and the stated height bound follow. The per-label bound (374') holds with an absolute sufficiently large \(a_0\), a fixed positive \(c_0\) and \(C_0\le C'(1+C)^{C'}\). This follows from its band proof, in which the only additional factors are powers of \(C_1,C\).

2. For \(1\le y\le Y\) with \(Y\) of class \(\mathcal A\), the same per-label bound holds for
\[
                \mathsf H_y(s;\tau)=
                  \sum_{s_i=s} e^{-\tau E_i(y)/(Ny)}
                    \quad (s\ne0),\qquad \mathsf H_y(0;\tau)=0,   \tag{393'}
\]
when \(\tau\ge c_* Y^2\), with \(c_*\) a sufficiently large fixed constant. In this and the following estimates one can take \(\tau\) up to any specified class \(\mathcal D\) bound. Indeed by (1) at \(v=1/4\) on unit spectators, \(E_i(y)\ge E_i(1)/(2y)-O(\log N)\) on each exact joint list. This also bounds the total heat, **including** the omitted zero label, by \(O(C N)\). By (372') at \(y\), more precisely,
\[
                    |s_i|\le C' y(E_i(y)+\log N).
\]
Here use \(\kappa(\delta_0 y)\le\kappa(\delta_0)\). We can pay for a strip \(|\operatorname{Im} z|\le c \tau/y^2\) for a phase \(e(zs_i/N)\) from half the heat with the same \(O(C N)\) bound, by increasing \(c_*\). Any band \(E_i(y)\le J N\) with \(J\) of class \(\mathcal D\) has a set of slopes of cardinal and height \(\le\exp[O(YJ+1+\log C)]\), by motion back to 1. For \(J\) of class \(\mathcal A\) these bounds and the count per \(s\ne0\) are of class \(\mathcal D\).

3. If (391') fails, pass to a subsequence with a state through \(A N\) and nonzero \(s\). Then there are at least \(N\exp[-O(A+1+\log C)]\) states with \(s\ne0\) through \(A_1 N\), with \(A_1\ge A\) of class \(\mathcal A\). This is the last inverse transform before (387') with \(A_1\) a sufficiently large fixed multiple of \(A+1+\log C\). Their \(|s|/N\) are bounded by \(T\) of class \(\mathcal A\), which we can take \(\ge2\). Fix a bound \(D_0\) of class \(\mathcal D\) both on the reciprocal fraction just obtained and on the maximum number of states at a specified \(s\ne0\) on the unit section through \((A_1+3)N\). We may take
\[
                      \log D_0=O(A_1+1+\log C).
\]
Increase \(T,D_0\) if necessary within these bounds. Choose \(0<x_0<1\) with \(1/x_0\) of class \(\mathcal D\) sufficiently large that at least \(N/(2D_0)\) states through \(A_1 N\) remain at \(x_0\le |s|/N\le T\), by the per-label bound. Fix a Lipschitz function \(0\le\psi\le1\) of real \(x\), equal to one on \(x_0\le|x|\le T\), supported in \(x_0/2\le |x|\le 2T\), with Lipschitz bound \(O(1/x_0)\).

### Fourier comparisons with errors smaller than any reciprocal \(\mathcal F\) bound

**PROVED.** Let \(b\) be any prime with \(b\le Y\), \(Y\) of class \(\mathcal A\), and use \(\tau\ge c_*Y^2\) of class \(\mathcal D\), increasing \(c_*\) as needed. Use the normalized transform
\[
   A_y(j/d,z)=N^{-1}\sum_i
       e^{-\tau E_i(y)/(Ny)}
                    e(j s_i/d+z s_i/N) ,                         \tag{394'}
\]
**including** \(s_i=0\). Denominators \(d\ge1\) may have any fixed class \(\mathcal F\) bound and the numerators are primitive modulo them. We will use both of the following comparisons:
\[
 \begin{split}
       A_y(j/d,z)&=A_y(j'/d,z)+O(N^{-c})\quad (y=1,b),\\
       A_1(j/d,z)&=A_b(j'/(bd),z/b^2)+O(N^{-c}).                  \tag{395'}
 \end{split}
\]
In the second line \(j'\) is primitive modulo \(bd\). They hold on \(|z|\le N^\eta\) for fixed sufficiently small \(\eta>0\), with a fixed \(c>0\). There is no arithmetic progression estimate for primes in this step.

Here are the estimates. For either comparison write \(y,d\) for the left size and denominator, \(y',d'\) for the right. Thus \(y'=r y,\ d'=r d\) with \(r=1\) or \(b\). Take
\[
      \tau/(d y^2)\ \le\ z\ \le N^\eta,
           \qquad w=\frac{\tau}{d y z},\qquad t=\frac{\tau}{Nw}.
\]
Then \(N^{-2\eta}\le w\le y\). Start on \((1,1,w)\). Take \(q\) within \(d\) of \(Nwy/\tau\) with \(j q\equiv-1\bmod d\), and \(q'\) within \(d'\) of \(Nwy'/\tau\) with \(j'q'\equiv-1\bmod d'\). The starting shifts \(d/q,d'/q'\) differ by \(O(N^{-2+6\eta})\), since \(q,q'\ge N^{1-3\eta}\) and all fixed class \(\mathcal F\) factors are \(N^{o(1)}\) (enlarging the exponent within the displayed slack using \(w\ge N^{-2\eta}\)). The reciprocal closing on the first exchanged section is \(j/d+1/(dq)\), and \(1/(dq)=z/N+O(N^{-2+6\eta})\). On the second it is \(j'/d'+z/(Nr^2)+O(N^{-2+6\eta})\).

For the starting heat bound take the motion correction at \(v=1/N\), or at \(2/N\) if using a strict interior value. Its size is \(O(\log N)\) by (370') and crossing. The comparison D 16718–16748, 17919–17921 applies for each positive choice within a representative, with compactness given for positive lengths. Thus
\[
       E_i(w)\ge c\min(w,1/w) E_i(1)-O(\log N)
\]
on each exact list. It follows that the initial total heat is \(O(CN)\) and its sum weighted by \(|s_i|\) is \(O(C N^2)\), using (372') on the **unit** section, the available earlier heat and \(t\log N=o(1)\). Thus both normalized initial sums agree to \(O(N^{-c})\). This use of transfer back to the unit section avoids requiring (1889) at a small \(w\).

On the exchanged sides the lengths \(q t,q't\) differ from \(y,y'\) by at most \(N^{-1+3\eta}\), and the time times this length is exactly \(\tau/N\). The proof of (371') between each such pair of close lengths uses the fixed \(v=1/4\), with the secant from that point and multiplicative error \(O(N^{-1+3\eta})\). Thus it changes the normalized sums by \(O(N^{-c})\) by earlier heat, and the phase errors have the same bound. All pressure exponents in these calculations are \(O(N^{-1+4\eta})\) using the unit spectators. This proves (395') on the indicated positive interval.

To include zero, rescale the complex variable by \(z=(\tau/y^2)\zeta\). Both sides are bounded by \(O(C)\) on a strip of fixed width by item 2 above, and the positive interval proved so far includes \(\zeta\in[1,2]\). Smallness by a fixed power of \(N\) propagates to \([0,1]\) in that variable by the two-constants inequality on a fixed half disk with diameter in \([1,2]\) and a fixed finite chain of overlapping disks by three circles. Indeed on a compact subdisk of the half disk the harmonic measure of its middle diameter is bounded below, and at each three-circles step the old exponent is multiplied by a positive constant with only the factor \(O(C)=N^{o(1)}\) in the upper bound. Complex conjugation and negating both primitive numerators give the negative interval. This proves (395').

Consequently, for a compactly supported Lipschitz test \(f\) on \(\mathbb R\) with size, support radius and Lipschitz constant bounded by \(\mathcal F\) bounds, one can replace \(e(zs_i/N)\) on the two sides by \(f(s_i/N), f(s_i/(Nr^2))\), respectively, still with errors bounded by a negative power of \(N\). Indeed the Fourier transform is integrable by Schwarz with weight \(1+|z|^2\) and the \(L^2\) bound on the weak first derivative. Its integral of absolute values beyond \(N^\eta\) is \(O(N^{-\eta/2+o(1)})\). When \(f\) vanishes at zero this proves the desired comparisons for (393') with its deletion. We will sum such errors over \(\mathcal F\)-many tests with common bounds.


### A quantitative version of retaining one label

Call a test on \((x,h)\) finite in the following sense when it is a sum of at most an \(\mathcal F\) bound of terms
\[
                        f(x)e(j h/d)                               \tag{396'}
\]
with common \(\mathcal F\) bounds on denominators and on the sup norms and Lipschitz constants on the interval in use. We can use real parts, complex conjugates and products of up to \(\mathcal D\)-many such tests with common bounds and retain this property. For support radius in \(\mathcal F\), the integral of such a test against \(dx\,dh\) differs from \(N^{-1}\) times its sum over \((s/N,\hat s)\) by \(O(N^{-1+o(1)})\). Indeed for one term use the Riemann sums separately on the classes modulo \(d\), with step \(d/N\). The same estimate holds on subintervals with sharp ends.

**PROVED.** For the \(y,\tau\) of (395'), and \(|s|\le TN\) with \(T\) even allowed to be of class \(\mathcal D\), \(\mathsf H_y(s;\tau)\) can be approximated uniformly for \(s\ne0\) to arbitrary reciprocal \(\mathcal F\) accuracy by (396') evaluated at \((s/N,\hat s)\). Uniformity of the bounds in (396') holds for common input bounds.

*Proof.* We detail the growth control in (379')–(382'). Write \(a=\tau/y\), and choose the interval \(I\) about \(1/a\) of sufficiently small width, with reciprocal width of class \(\mathcal F\). In (379') keep \(a_q=N/q\) until taking averages. Uniformly there is slack of at least one in the earlier \(a\) needed in the heat and derivative estimates, by choosing \(c_*\) large. On changing \(a_q\) to \(a\), the cost on (379') is at most
\[
                         C_2 (1+a)|a_q-a|
\]
with \(C_2\) polynomial in \(1+C\). This is the derivative estimate after (382'), summing the exponential in \(|s+jq|/N\) over a progression of step \(q/N\asymp1/a\). Thus the width of \(I\) can give the required accuracy. The sum (379') itself is bounded by a class \(\mathcal D\) bound, with the zero label deleted.

For \((s,q)=1\), apply (380'), (381') with successive bands \(J N,J' N\), each parameter of class \(\mathcal D\). For the first tail a factor \(e^{-cJ}\) with the preceding progression bound suffices. The number and heights of slopes are now of class \(\mathcal F\) by (392') and item 2. For the second tail, on each fixed \(r\) the earlier total heat divided by \(q\) costs at most a class \(\mathcal D\) bound, times \(e^{-cJ'}\). Thus one can take \(J'\) of class \(\mathcal D\) to get the required accuracy after summing over \(r\), since logs of \(\mathcal F\) bounds belong to \(\mathcal D\). This fixes all denominators and differences needed in the argument, each of class \(\mathcal F\).

Use integers \(q\) in the interval \(NI\) with no prime divisor \(\le D\), where \(D\ge\log N\), of class \(\mathcal F\), can be taken as large as needed within that class. This \(D\) exceeds every absolute nonzero cross difference and denominator in the above bands. Hence \(\delta(q)=O(\log N/D)\). The main terms of (380')–(381'), omitting their errors, are finite tests (396') uniformly, since the factor \(e_q(r's)\) has real-coordinate frequency \(O(N|r'|/q)\) and a residual character of order at most the denominator of \(r'\). Even averaging over \(q\) does not require \(N\) terms. Group by that residual character for each slope, averaging its Lipschitz coefficient. The common bound on the absolute value and the coefficient bounds before taking this average are of class \(\mathcal F\) **independently of \(D\)** once the bands and \(I\) are fixed.

For clarity, the following elementary sieve estimates suffice even though the product of all the small primes need not be small. Put \(P_D=\prod_{\ell\le D,\ \ell\ {\rm prime}}\ell\). Then
\[
          \varphi(P_D)/P_D\ \ge c(1+\log D)^{-C'} .
\]
In fact the dyadic binomial bound in the proof before (375') implies \(O(2^j/j)\) primes in \((2^{j-1},2^j]\) for \(j\ge2\). Sum their reciprocals and take logs of the product. Truncate the indicator of \((q,P_D)=1\) in inclusion-exclusion just before order \(k\). The pointwise error is at most the number of \(k\)-subsets of primes \(\le D\) dividing \(q\), by the alternating binomial identity. Its sum over the interval divided by \(N|I|\) is bounded by
\[
                \frac{(1+\log D)^k}{k!}
                       +O\big(D^k/(N|I|)\big).                    \tag{397'}
\]
The corresponding error for the Euler product is bounded by the first term. The count for the retained terms costs \(O(k D^k/(N|I|))\) in total rounding errors. Take \(k\) a sufficiently large constant times \(1+\log D\), rounded up. Then \(k\) is of class \(\mathcal D,\ D^k\) of class \(\mathcal F\), and the error can be taken \(\le D^{-4}+N^{-1+o(1)}\) by the factorial bound from integrating \(\log x\). In particular \(|\mathcal Q_N|\gg N|I|(1+\log D)^{-C'}\). For each \(0<|s|\le TN\), at most \(O(\log N)\) prime divisors can exclude coprimality, each \(>D\) in a bad pair with one of these \(q\)'s. Counting their multiples in the original interval gives the upper bound
\[
  C'(1+\log D)^{C'}\log N\left(D^{-1}+\frac{1}{N|I|}\right)
\]
for the bad fraction. It is therefore possible to choose \(D\) of class \(\mathcal F\) making all bad-pair and nonunit-shift errors small enough, including after multiplication by the already fixed class \(\mathcal F\) bounds. For instance a sufficiently high fixed power of the product of those bounds, the desired inverse accuracy and \(1+\log N\) suffices. This proves the quantitative periodized approximation.

It remains to remove the nonzero aliases. Change to \(a\) as above. Keep \(|j|\le J_0\) with \(J_0\) of class \(\mathcal D\), using the exponential spatial tail with \(T,a\) of class \(\mathcal D\). The choices of \(J_0\) and \(I\) need no information on \(D\). For \(0<|j|\le J_0\), replace the rough-number indicator in the sum over \(q\) of \(H_N(s+jq;a)\) in the notation of (377') by the truncated inclusion-exclusion just used. Its uniform cost after division by \(|\mathcal Q_N|\) is sufficiently small by (397') and boundedness, increasing \(D\) or the constant in \(k\) as necessary. We have at most \(k D^k\) terms, each a sum with \(q\) in the interval divisible by a fixed \(d\le D^k\). The same translated-interval argument as after (382') now uses modulus \(|j|d\) and yields Lipschitz interpolations on each residue class with class \(\mathcal F\) bounds. Indeed the grid step is \(|j|d/N\), and one step changes the normalized sum by at most twice the individual heat bound divided by \(|\mathcal Q_N|\). Expand the residue classes by finite Fourier inversion. There are still at most class \(\mathcal F\) many terms and all needed denominators and bounds are of that class. This proves the assertion. The use of (397') was only to smooth the **aliases**, with an error estimated using their actual sup bound, and to count the available denominators.

### Approximate integer counts on real and residue coordinates

**PROVED.** Use \(y=1\) and all the primes \(b\le Y\) to be specified below. There is a common smoothed counting function on energy \(v=E_i(y)/(Ny)\) and real tests \(P_y(x,h)\) of the form (396') with the following properties. Each prescribed error below may be made as small as any specified reciprocal \(\mathcal D\) bound. Work on \(|x|\le T'=2T Y^2+2\), of class \(\mathcal A\).

* The counting function has the form \(G(v)=\sum_{j\ge1} a_j e^{-j\tau_0 v}\), a finite sum of degree of class \(\mathcal D\), with \(\sum |a_j|\) of class \(\mathcal F\), and \(\tau_0\) of class \(\mathcal A,\ \tau_0\ge c_*Y^2\). For \(s\ne0\), \(P_y(s/N,\hat s)\) approximates the sum of \(G\) at that label uniformly. The sum approximates a count with a smooth transition from one to zero at an energy between \(A_1+1\) and \(A_1+3\), also uniformly. Here the error of this second approximation is to the count **with** that transition.
* Against \(dx\,dh\) on this interval, 
\[
       \int {\rm dist}(P_y,\mathbb Z)^2\le\text{prescribed error}. \tag{398'}
\]
The second moments are bounded by class \(\mathcal D\) bounds independently of the accuracy. For \(y=1\), \(\int(|P_1|-2D_0)_+^2\) can likewise be made at most the prescribed error (enlarge \(D_0\) initially if necessary). We have
\[
                \int\psi(x)P_1(x,h)\,dx\,dh\ge1/(3D_0).           \tag{399'}
\]

*Proof.* Through \(A_1+3\) the number per nonzero label for each \(y\) is at most a common \(D_1\) of class \(\mathcal D\), by the earlier heat (393') with \(\tau=\tau_0=c_*Y^2\), since \(Y,A_1\) have class \(\mathcal A\). For \(y=1\) we have the original bound \(D_0\). Smooth the indicator of \(v\le\theta\) across \([\theta,\theta+\delta]\), with \(\theta\) uniform in \([A_1+1,A_1+2]\), \(0<\delta<1\), Lipschitz cost \(O(1/\delta)\). The average normalized number of nonzero labels with any state in the transition, summed over the sections, is \(O(Y T' D_1\delta)\). Choose \(\delta^{-1}\) of class \(\mathcal D\) large enough and fix a common \(\theta\) achieving that average bound. Thus outside a set of labels as small in normalized size as required, the smoothed count is integer.

In the variable \(z=e^{-\tau_0 v}\), the cutoff function divided by \(z\) and set to zero at zero has Lipschitz and size bounds of class \(\mathcal D\), since \(e^{2\tau_0(A_1+3)}/\delta\) is of that class. Approximate it to arbitrary reciprocal \(\mathcal D\) accuracy by a Bernstein polynomial of degree in \(\mathcal D\). The uniform error is bounded by the Lipschitz constant times the square root of the binomial variance after dividing by the degree, by writing the polynomial as the binomial average of sampled values. Multiply by \(z\). The error in \(G\) against the smooth cutoff is now bounded by that accuracy times \(e^{-\tau_0 v}\), summable with the stated per-label bound. The coefficient sum in modulus is at most exponential in the degree times the size bound by the binomial theorem. Apply the quantitative one-label approximation at each power, to sufficient reciprocal \(\mathcal F\) accuracy to absorb the coefficients. This constructs the tests \(P_y\), taking real parts. They are bounded at the sampled nonzero labels by \(D_1+1\), and \(D_0+1\) for \(y=1\). Their values at \(s=0\) may be of class \(\mathcal F\), whose contribution to any moment of order in \(\mathcal D\) after division by \(N\) is \(O(N^{-1+o(1)})\).

It follows by the Riemann estimate for (396') that even moments of degree \(2m\), \(m\) of class \(\mathcal D\), on the continuous product space are bounded by
\[
              (2T'+2)(D_1+1)^{2m}+O(N^{-1+o(1)})
\]
with \(D_0\) in place of \(D_1\) on the unit section. This proves the stated excess bound above \(2D_0\) by choosing \(m\) sufficiently large in that class, taking \(D_0\ge4\). It also permits comparison of \(\cos(2\pi P_y)\) between the grid and the continuous space. Truncate the Taylor polynomial just before order \(2m\), with remainder bounded everywhere by \((2\pi |P_y|)^{2m}/(2m)!\). Choose \(m\) sufficiently large in \(\mathcal D\) relative to \(D_1,T'\) and the inverse desired error, and apply the moment bound and (396') to this polynomial. On the grid the integral of \(1-\cos(2\pi P_y)\) is as small as required by the choice of transition and approximation. This proves (398') since the periodic function bounds a positive constant times squared distance to the integers. Finally at the nonzero sampled labels counted with \(\psi\), the smoothed count retains the \(N/(2D_0)\) states from item 3. The approximation and Riemann errors can be made small enough to give (399').


### Testing divisibility with the approximating polynomials themselves

**PROVED.** Use the weight \(\psi(x)\) and the two functions
\[
                  U_1(x,h)=P_1(x,h),\qquad
                  U_b(x,h)=P_b(b^2 x,h).
\]
All norms and integrals in this argument, unless otherwise indicated, use \(\psi(x)dx\) and the relevant uniform probability on residues. We may require the errors in constructing the \(P\)'s as small as needed in the reciprocal \(\mathcal D\) class. Their stated second moment bounds have a common \(\mathcal D\) majorant fixed before these choices.

Use \(H_b\) and valuation as at (385'). Let \(W_{y,i}(x,h')\) be the conditional average of \(U_y\) on \(v_b(h)=i\), retaining \(x,h'\), with \(i=0,1\), \(y=1,b\). The \(b\) dependence for \(y=1\) is implicit. We claim, to arbitrary reciprocal \(\mathcal D\) accuracy,
\[
 \begin{split}
        \|{\rm dist}(W_{y,i},\mathbb Z)\|_2&\le\text{accuracy},\\
        \| b(W_{b,1}-W_{b,0})-W_{1,0}\|_2&\le\text{accuracy}.       \tag{400'}
 \end{split}
\]
Here is a verification, including how errors from the very large coefficients of the approximants are avoided.

For any test \(Q(x,h)\) of form (396') set
\[
 {\cal J}_y(Q)=
  \frac1{y^2 N}\sum_{s\ne0}\psi(s/(y^2N))\, Q(s/(y^2N),\hat s)
                   \sum_{s_i=s} G(E_i(y)/(Ny)).
\]
Then
\[
     \left| \int Q U_y -{\cal J}_y(Q)\right|
          \le e\,(1+\|Q\|_2)+N^{-1+o(1)} ,                        \tag{401'}
\]
where \(e\) can be made as small as desired in the reciprocal \(\mathcal D\) class. Indeed use the Riemann estimate for \(\psi Q U_y\) with spacing \(1/(y^2N)\), then use the uniform grid approximation by \(P_y\) and Schwarz, applying the Riemann estimate to \(\psi |Q|^2\) as well. The resulting factor \(O(\sqrt T+1)\) can be absorbed in the requested grid accuracy. The weight vanishes at zero. The estimates are uniform for the tests constructed below.

In \({\cal J}_y\) the value on \(f(x)e(jh/d)\) is independent of the primitive numerator up to an error \(O(N^{-c'})\) with \(c'>0\), by (395') on every power of \(G\). The function tested at \(s/N\) is the product with \(\psi\), with the indicated rescaling of \(x\). Fourier testing as after (395') applies. Likewise, for \(d\) arbitrary and \(j,j'\) primitive at the respective denominators,
\[
    {\cal J}_b(f(x)e(j'h/(bd)))=
                   b^{-2}{\cal J}_1(f(x)e(jh/d))+O(N^{-c'}).       \tag{402'}
\]
The factor is the grid normalization. These errors can be summed over any test with the stated bounds. In contrast, the error of (401') will be used on **whole tests**, not summed in absolute value over their individual frequencies.

Let \(\mathcal U\) average over multiplication by \(b\)-adic units on the \(b\)-component, keeping the others fixed. This orthogonal projection preserves the class (396'), since each character is averaged over a subset of characters at the same denominator. The test \(Q=U_y-\mathcal U U_y\) has \({\cal J}_y(Q)=O(N^{-c''})\) for some \(c''>0\), by primitive numerator independence term by term. Its norm is bounded by the available second moment bound. Hence (401') gives
\[
           \|U_y-\mathcal U U_y\|_2^2
                        =\int Q U_y\le e(1+\|Q\|_2)+o(e).
\]
Since valuations 0 and 1 have inverse probabilities \(O(b)\), we get the first line of (400') from (398') and the distance function being 1-Lipschitz. We also have, at valuation zero for \(U_1\), \(L^2\) proximity to \(W_{1,0}\) to the same accuracy.

For the second line let \(Q(x,h')\) be a real test of the form (396') on \(H_b\), thus using only denominators prime to \(b\). Write \(R_i(h)\) for the indicator of \(v_b(h)=i\) divided by its probability. Apply (402') and numerator independence to get
\[
     b\,{\cal J}_b(Q(R_1-R_0))-{\cal J}_1(QR_0)=O(N^{-c''}).
                                                                    \tag{403'}
\]
Indeed for a character of order \(d\) on \(H_b\), the difference of normalized indicators gives \(b\) times the difference at orders \(bd,b^2 d\) as at (385'). The extra \(b\) outside cancels \(b^{-2}\) in (402'), giving the difference at orders \(d,bd\) in \({\cal J}_1\). This is precisely its valuation-zero reading. Now choose \(Q=b(W_{b,1}-W_{b,0})-W_{1,0}\). It is of form (396') by finite averaging and removing the \(b\)-part of each denominator. Its norm and those of the full tests in (403') have the needed a priori \(\mathcal D\) bounds by conditional Schwarz and the valuation probabilities. Thus (401') gives the required small bound on \(\|Q\|_2^2\). This proves (400').

We finish (391'). Let \(P\) be the nearest integer to \(U_1(x,h)\) with a fixed rule at ties. By (400'), proximity on valuation zero and the first line of (400') for \(y=b\),
\[
    \int {\bf1}_{v_b(h)=0}\,{\rm dist}(P,b\mathbb Z)^2
                         \le\text{arbitrary reciprocal }\mathcal D
                              \text{ accuracy}.                    \tag{404'}
\]
Here we also used (398'), and the factor \(b\le Y\) can be included in the chosen precision. Thus the measure of failure of **exact** divisibility of \(P\) by \(b\), where \(b\nmid h\), satisfies the same estimate. The measure of \(|P|> 2D_0+1\) is similarly small by the excess bound in (398').

Take \(Y\) large of class \(\mathcal A\) with \(Y/(1+\log D_0+\log T)\to\infty\), possible by the choice of \(D_0\). Use all primes in \([\gamma Y,Y]\) with the fixed small \(\gamma\) used for the prime counts. Their product \(R\ge e^{cY}\). Under \(dh\), the integral of the square root of the product of those primes **dividing** \(h\) is at most
\[
                 \prod_{b\mid R}(1+b^{-1/2})\le \exp(O(\sqrt Y)),
\]
where the product uses primes only, by independence on these finite quotients. Hence off a set of \(dh\)-probability at most \(\exp[-c'Y]\), the product of those **not** dividing \(h\) exceeds \(\sqrt R\), which is larger than \(2D_0+1\). On that event, outside the small error sets just estimated, the integer \(P\) must be zero. More precisely the exceptional weighted measure is at most \(4T e^{-c'Y}\) plus \(Y+1\) times the requested accuracy. On \(|P|\le 2D_0+1\) this gives an \(L^1\) bound smaller than \(1/(12D_0)\) for large \(N\) by taking the accuracy sufficiently small. On the remaining set use the \(L^2\) excess estimate above \(2D_0\) and Schwarz, making its \(L^1\) contribution also below \(1/(12D_0)\). The error of replacing \(U_1\) by \(P\) is bounded the same way by (398'). All inverse accuracies here depend only on class \(\mathcal D\) bounds fixed before constructing the approximants, including the earlier-heat bound through \(A_1+3\) for this \(Y\). This contradicts (399') and completes (391').

### The rank cost with growing \(K\)

**PROVED.** Choose \(K\) of class \(\mathcal A\), integer, tending to infinity with \(K^4/(1+C)\to\infty\). The estimates (388')–(389') still apply. To detail uniformity, in all the comparisons there and up to the use of R (20), the needed spatial lengths are between one and a fixed constant times \(K^3\). Changing them from one at a time with \(v=1/4\) gives lower bounds \(E_i\ge c K^{-9} E_i(1,1,1)-O(\log N)\) on each restricted list. Indeed each multiplier is at least \(c K^{-3}\), and after each change time in the one-count bound can be multiplied by \(C' K^3\), maintaining an \(O(CN)\) bound with an absolute implied constant by summing the comparison. The accumulated additive correction in these short-time exponents is \(O(K^9\log N/N)=o(1)\). This justifies the \(O(\log N)\) bounds on the \(\kappa(1/4)\)'s used at the next change. By (391'), at fixed positive rescaled times the moving part can therefore be made smaller than \(e^{-D K^3 N}\) for **every** fixed \(D\), even with the \(e^{O(K^3\log N)}\) pressure factors of (388'). This follows by using a sufficiently high fixed power of \(K\) for \(A\) in (391'). The filter proof with \(m=K^3N\) gives (389') with \(r=\lceil 4 e^b C N\rceil\) exactly as written there, with \(b\) again the fixed large constant in that proof. The final motion at \(v=K/2\), costs at earlier time and use of (20) are uniform by the same bounds. Thus \(D_*/r\to\infty\). This proves (390') by contradiction, using R (66) and the ordered extraction as at (369').

**ARGUED — what the gain does not give.** This argument rules out borderline behavior in a nonsuccessful family under the cited inputs. It does not give the required upper estimate along even one sequence. It also does not show failure. In particular a one-sided lower bound conditional on nonsuccess is not a lower bound that can be used to infer nonsuccess.


## Discarding the high stationary population in the short-time count

**PROVED under the same inputs.** The quantitative argument can be run without controlling the stationary population on the scale of \(p\). Again use \(L=pu\) as unit and \(N=p\), with \(L\ge L_0\), and take any fixed \(0<\delta<1\). Define on the unit section
\[
 \begin{split}
   J_N&=\sum_{\mathbf k_i\ne0}e^{-E_i/N},\qquad
   H_N=\log M(1/N),\qquad h_N=\log M(1),\\
   R_N&=\#\{i:\mathbf k_i=0,\ E_i\le N\}.
 \end{split}
\]
The notation \(H_N\) here is a scalar and does not denote the label function (377'). There is an \(\epsilon>0\) such that for large \(N\)
\[
 \boxed{\quad H_N\le N^{2-\delta},\qquad
       \max\{J_N,h_N,R_N\}\le N(\log\log N)^\epsilon
                        \quad\Longrightarrow\quad \mathcal C .
          \quad}                                                   \tag{405'}
\]
In particular the rank measurement in this statement extends only through physical energy \(1/u\). The first condition is much weaker than a linear upper bound on the earlier heat count. It is also dispensable in the form given here if an appropriate bound on the pressure correction at somewhat longer times is available, as specified below. \(J_N\) can be measured by subtracting from the ordinary heat sum its average over all three closing translations, by (1082).

**PROVED — excluding motion without the stationary terms.** As in (390') suppose \(\max\{J_N,h_N,R_N\}\le CN\) with \(C\) of class \(\mathcal A\). In this part we use just the bound on \(J_N\), and the following pressure bound with the unit spectators:
\[
         \kappa(N^{-\lambda};1,1)\le N^{1-\lambda}                \tag{406'}
\]
for some fixed sufficiently small \(\lambda>0\). Indeed \(x\kappa(x)\) decreases by R 122, and \((1-1/N)\kappa(1/N)\le H_N\). Thus the first condition of (405') implies (406') for sufficiently small \(\lambda\). In applying R 122 at small lengths one may use all positive lengths as in D 29397 and the proof of R 122, since the compactness here is that of (1082). More explicitly, D 16718–16748 gives (1017) at every fixed earlier positive length with its own one-count bound, and the opening in R 122 at fixed two spectators uses only those inequalities.

We claim that (391') still holds. Throughout (373')–(382'), (392')–(393') and the proof of (396')–(397') use just the moving mass. In (376') the full sum over projected nonzero lines is bounded by \(J_N\), and the two-residue bound before (376') is at most twice \(J_N/q\) for the required nonzero component by that very proof. The tails for nonzero pairs or labels use just \(J_N\), as does the argument extracting many nonzero \(s\)'s from one. The label size now obeys \(|s_i|\le C'(E_i+N^{1-\lambda})\) on the unit section by (1889). The height and prime exclusions for \(\mathcal D\) bands are unchanged, and at \(|s|\ge N\) the same exponential spatial tail in (374') holds by absorbing the smaller additive term on the tail in \(N\). Motion at \(v=N^{-\lambda}\) keeps the additive cost \(O(N^{1-\lambda})\) instead of \(O(\log N)\). At the stated times for (393') the change from this error is \(o(1)\) in the exponent. For all earlier-heat arguments with a nonzero label, motion preserves that label. Thus the bounded earlier sums needed there indeed use no stationary population.

The part requiring a new argument is (395'). A small error in length cannot now simply be multiplied by the **total** heat. The comparisons for Lipschitz tests **vanishing at zero** suffice, and they still hold with power-saving errors. To see this use the following common grid. Keep \(\tau\) fixed in the comparison and put
\[
                        \Delta=\sqrt{\tau/N}.
\]
For the two sides \((y,d,j),(y',d',j')\), as in (395') with \(y'=r y,\ d'=r d\), choose
\[
 \begin{split}
     Y_1=m\Delta,\quad & |Y_1-y|\le d\Delta,\qquad j m\equiv-1\bmod d,\\
     Y_2=m'\Delta,\quad & |Y_2-y'|\le d'\Delta,\qquad
                                           j'm'\equiv-1\bmod d'.
 \end{split}
\]
They do **not** depend on \(z\). For \(\tau/(d y^2)\le z\le N^\eta\), take \(w=k\Delta\) within \(dd'\Delta\) of \(\tau/(d y z)\), with \(k\equiv1\) modulo both denominators. Use \(0<\eta\) sufficiently small relative to \(\lambda\). Then \(t=\tau/(Nw)=\Delta/k\), so \(q=km,\ q'=km'\) give *exactly* the two lengths \(Y_1,Y_2\) after exchange. The congruences are as required in (395').

Work with the pair bulk subtraction and divide by \(N\). On the starting section, the two shifts change the mass only through its nonzero \(s\) terms. Their difference as fractions is at most \(N^{-3/2+O(\eta)+o(1)}\), since each rounding in length costs \(N^{-1/2+o(1)}\) and the lengths and reciprocals are bounded by \(N^{2\eta+o(1)}\). The starting heat with nonzero \(s\) is \(O(CN)\), and its first moment in \(|s|\) is \(O(CN^2)\), by motion from the unit section with \(v=N^{-\lambda}\) and (406'). Indeed \(w\gg v,\ t\kappa(v)=o(1)\), and \(t\min(w,1/w)\) gives the required time above \(1/N\). This proves a power-saving bound for the change of normalized starting mass.

On the exchanged sides the terms at \(s=0\) now give constants
\[
        Z_i^0=\frac{e^{\tau\kappa(Y_i)/(NY_i)}}{N}
             \sum_{s_j=0}\exp[-\tau E_j(Y_i)/(N Y_i)],\quad i=1,2,
\]
independent of \(k\). **Leave them unchanged.** On the other terms replacing \(Y_1,Y_2\) by \(y,y'\) costs a power-saving error as in (395'), since this time the relative length errors are \(N^{-1/2+o(1)}\) and (406') suffices in the secant estimate. Also the errors in the two reciprocal fractions relative to \(j/d+z/N,\ j'/d'+z/(Nr^2)\) are at most \(N^{-3/2+O(\eta)+o(1)}\). The pressure factors on these terms can be removed at cost \(O(N^{-\lambda+o(1)})\). Denoting by \(A^+\) the transforms (394') with the \(s=0\) terms deleted, this gives
\[
        A_y^+(j/d,z)-A_{y'}^+(j'/d',z/r^2)
                      + Z_1^0-Z_2^0=O(N^{-c}).                   \tag{407'}
\]
The constant difference itself is \(O(C)\) by evaluating this relation at just one point in the interval. The strip bounds with \(s\ne0\) are the same as before. Thus (407') continues to zero with a power saving. For the negative frequencies one can choose the same \(Y_i\) by using starting numerators \(-d,-d'\) and **negative** real inverse terms \(-1/(dq),-1/(d'q')\) with unchanged residues \(j/d,j'/d'\). This requires \(k\equiv-1\) instead of \(1\) modulo the two denominators, and is available with exactly the same rounding. In particular the constant difference in (407') is the **same** on both sides of the origin.

Pair with the Lipschitz tests after (395') that vanish at zero. The constant in (407') drops out by Fourier inversion, with the same tail estimates. This suffices for (401')–(404'), since \(\psi\) is supported away from zero. Every actual tested heat sum from (393') has its zero label removed. We have therefore proved (391') from \(J_N\le C N\) and (406') alone. Equivalently at any prescribed \(A\) of class \(\mathcal A\), even **one** moving level through \(AN\) contradicts these two bounds on such a sequence.

**PROVED — the stationary count needed for propagation.** Return to (405'). For unit or enlarged sides bounded by a fixed multiple of \(K^3\) as at the end of (390'), first use the one-count inequality of R 86 in each changed side. It bounds the log count at \(1/N\) by \(O(K^9 H_N)\). Consequently the corrections \(\kappa(v)\) with such spectators at fixed \(v=1/4\), or larger lengths, are \(O(K^9 H_N/N)\) by R 122 and crossing at the remaining side 1. These are \(O(N^{1-\delta+o(1)})\). Motion and (391') give moving energies above \(A N\) for every \(A\) of class \(\mathcal A\) throughout the required shapes. The **moving** heat at times bounded away from zero there is exponentially small, with log below \(-A N\) for every such \(A\). Indeed use (1) and \(J_N\) at the matched labels to bound the moving mass first at \(c K^9/N\) for a sufficiently large constant \(c\), then use the energy bound. These estimates again suffice to drop the shifts in (388'), including all pressure factors. The approximation is in absolute mass even if the stationary mass is large.

Choose \(K\) of class \(\mathcal A\) with \(K^3/(1+C)\to\infty\). Use in (388') the polynomial test with \(m=\lfloor c_1 K^3N\rfloor\) and \(c_1\) a fixed small positive number with \(b c_1<1\), where \(b\) is the large constant in the polynomial proof. The large \(z'\) count now costs at most \(R_N\) by (391'), since only \(E_i(1,1,1)\le N\) enters. The remaining tail costs
\[
              e^{-m} M(K^3/2;1,1,1)\le e^{-m+h_N}=o(1).
\]
Thus (389') holds with a changed fixed constant and \(r=\lceil4 C N\rceil\). The pressure shifts in (388') are \(O(N^{1-\delta+o(1)})=o(N)\) as shown above. The energy bound through the enlargement \([K,R_*K]^3\) follows as before.

To control \(M(t/2)\) for R (20) one more comparison is needed. For any of these sections with lengths \(K l_i,\ 1\le l_i\le R_*\), repeat the three exchanges of (388') at \(h=t/2=K/(2P)\) with \(l_i\) in place of the final unit lengths. Each exchange now has duration \(l_i\) in the other reading and spatial length at most a fixed multiple of \(K^3\), and free times after each ordinary crossing multiplied by \(K\). Hence
\[
       M(t/2;K{\bf l})\le
                  e^{o(N)} M(K^3 t/2;{\bf l})+o(1).
\]
On \({\bf l}\) the lower energy comparison to the unit section has fixed multiplicative cost and additive cost \(O(N^{1-\delta+o(1)})\). Since \(K^3 t/2\to\infty\) is of class \(\mathcal A\), the last log count is \(\le h_N+o(N)\). Thus the required earlier log is \(o(K^4 N)\), enough for (20). This proves (405') by the same diagonal argument as (390').


**PROVED — replacement of the first condition in (405').** One may use (406') with any fixed sufficiently small \(\lambda>0\) in place of \(H_N\le N^{2-\delta}\), allowing the exponent and threshold to depend on \(\lambda\). The only later use of the latter hypothesis was the bound on \(\kappa(1/4)\) with enlarged spectators. In the present units let \(p_j\) denote the bulk densities in R 90–96, with the fourth power of the length unit included. By R 1827–1831 applied at \(2R=1\), \(p_3(1,1,1)\le C'\kappa(1/2;1,1)\). Thus
\[
 p_3(1/4,1,1)=p_2(1,1)+4\kappa(1/4;1,1)
                                  \le C' N^{1-\lambda}.
\]
Use monotonicity of densities in both spectators to bound \(\kappa(1/4;b,c)\le (bc/4)p_3(1/4,1,1)\) for \(b,c\ge1\). This gives the needed bound with \(\lambda\) in place of \(\delta\), so the remaining proof applies.


## Charging the interpolation cost at different spatial lengths

**PROVED below, subject to the same unrefereed inputs.** There is a further gain of order \(\log N\) in the stationary rank allowance when measured against an energy, with a mild condition on two logarithmic costs. The mechanism is to open just **one** direction. At first one can afford to restart the propagation of R 624–700 at a reduced exponent if too many interpolation nodes would be needed. Each such restart consumes a large number of positions in a certain energy interval. A comparison of counts at different lengths makes those costs summable against the **initial** rank, with bounded overlap. No estimate on the spacing between consecutive levels is required.

Here and through (419') the unit length \(L\) is as before, the two spectators are fixed at one, \(s\) denotes the other spatial length and \(E_i(s), M(t;s),\kappa(s),F_2(t;s)\) use these units and spectators. The parameter \(N\) is now any large **real** number. Let \(P\) be the sufficiently large fixed prime used in the one-direction argument below, \(m_P(s)\) the lowest energy with momentum on side \(s\) nonzero **modulo \(P\)** (infinity for the empty list). Fix \(0<\lambda<1\). For some \(c_\lambda>0\), uniformly for large \(N\), the following conditions suffice for \(\mathcal C\):
\[
 \boxed{\begin{split}
    m_P(1)&\ge N, \\
    r=\#\{i:E_i(1)\le N\}&\le c_\lambda N\log N,\\
    \log M(1;1)+\kappa(1/8)&\le N^{1-\lambda}.
 \end{split}}                                                     \tag{408'}
\]
Use the large-length regime as in (390'), with full positive-length lists. The rank counts *all* positions. In particular we do not require the count at time \(1/N\) to be bounded by anything near the right side of the rank inequality. The log bound here is at time **one**, plus a pair pressure. A bound \(H_N\le N^{2-\delta}\) as in (405') handles the pressure for a slightly smaller fixed exponent by R 122. We do not need an integer-momentum cone for (408') once its three hypotheses are supplied.

**CITED.** I use motion at restricted positions D 17919–17921, R 101–122, and the crossing with shifts of D 17315–17323, 17755–17773. For the propagation I use the interpolation and binomial arguments of R 624–681, and the continuation with one active side in R 914, 937–951. I give the details needed below since the hypotheses at the start and the control of the number of nodes are different. The endpoint criteria used are R 608–622 and the opening estimate in R 1827–1831.

### Starting estimates and a comparison of counts

**PROVED.** Set \(k=4,\ 0<\eta<\lambda/4\). Fix large constants \(P,R\) as above, in the order specified below. For
\[
      w_j=w_0 k^j,\qquad w_0=4,\qquad
      0\le j\le J=\lfloor\eta\log_k N\rfloor,\qquad
      {\cal I}_j=[P w_j, R P w_j]
\]
we have, with a sufficiently small fixed \(d_0>0\) and \(D_0=d_0 N\),
\[
 \begin{split}
    M(w_j;s)&\le r+1,\\
    I(w_j;s)&=\sum_{i:\ P\nmid k_i(s)}e^{-w_j E_i(s)}
                           \le e^{-D_0}\qquad(s\in{\cal I}_j).
 \end{split}                                                       \tag{409'}
\]
In fact, with \(v=1/8\), (1) of R applied to the whole list above \(r\) or to the indicated residue positions gives
\[
       E_i(s)\ge c\,N/s-\kappa(v),\qquad
                1/4\le s\le R P w_J
\]
with a fixed \(c>0\) for these lists, and the last term can be absorbed. For \(s\ge1\),
\[
            \log M(1;s)\le s\kappa(1)+\log M(1;1)=o(N)
                     \qquad(s\le RPw_J)
\]
by crossing. This proves (409') with room in the exponent. It also gives \(m_P(s)\ge c' N/s\) for \(1\le s\le RPw_J\).

For \(j\) in this range we shall maintain, for exponents \(D_j\ge D_0\),
\[
          I(w_j;s)\le e^{-D_j}\quad(s\in{\cal I}_j),\qquad
                       D_{j+1}\le kD_j .                           \tag{410'}
\]
We need a comparison that is available at every such stage, **even one where the interpolation is too expensive**. Write
\[
                  n_s(e)=\#\{i:E_i(s)\le e\}.
\]
For constants \(b_*>0,\ C_0>1\) independent of large \(P\) we have, for any fixed \(0<b\le b_*\),
\[
       n_s(bD_j/w_j)\le
              n_{s/P}(C_0 bD_j/(P w_j))
                         \qquad(s\in{\cal I}_j).                    \tag{411'}
\]
The large-\(N\) threshold can depend on \(b,P,R\). We will need only finitely many \(b\)'s.

To prove this, put \(w=w_j,\ D=D_j,\ v'=s/P\), and compare
\[
               F_2(h;s),\qquad F_2(v';P h)=F_2(P h;v')
                         \qquad(w\le h\le2w).
\]
A closing of fraction \(1/P\) in each of the first two readings gives equality. On side \(s\) removing the closing costs at most \(2e^{-D}\) in the top normalization. The same holds on side \(P h\) since \(v'\ge w\), by (410'). The exponents \(h\kappa(s),v'\kappa(P h),P h\kappa(v')\) are \(o(D)\) by (408') and \(j\le J\). Thus the difference on removing the two closings is at most \(e^{-D/2}\) for large \(N\). In the two time orientations with orders \(h/w\), make both lists have bases at most one by multiplying by \(e^{-(h/w)\rho}\), with
\[
                \rho=\max(w\kappa(s),P w\kappa(v')).
\]
Their bases are \(e^{-w E_i(s)-\rho_1}\), \(e^{-P w E_i(v')-\rho_2}\), with \(0\le\rho_i\le\rho=o(D)\).

Use \(P_m\) from the proof of (389') on the \(m\)-th roots of those bases. To recall its bounds, there are absolute \(a>0,\ A>1,\ c>0,\ C<\infty\) such that the coefficient sum in modulus is \(\le e^{Cm}\), it is in \([0,1]\) and is \(\ge1-e^{-cm}\) on \([e^{-a},1]\), and is \(\le e^{-m}z^{m/2}\) for \(z\le e^{-A}\). The strengthened first estimate follows by the very same geometric sum for the omitted terms. Use \(m=\lceil C_2 b D\rceil\), with \(C_2>2/a,\ c C_2>2\), taking \(b_*\) sufficiently small in terms of \(C,C_2\). On each list the sum of square roots of the bases is \(e^{o(D)}\), by the earlier log bound at 1 (also for \(v'\)). The polynomial comparison makes an error \(\le e^{-D/4}\) by decreasing \(b_*\). Its left side counts through \(bD/w\) up to an exponentially small relative error, in the sense of a lower bound. Its right side is at most the count at \(C_0 bD/(P w)\) plus \(e^{-m+o(D)}\), for an absolute sufficiently large \(C_0\). The left count is \(\le e^{o(D)+bD/w}\) by the time-one bound. Thus \(c C_2>2\) makes the absolute error from the relative one \(o(1)\). Integrality gives (411').


Take \(P>2 C_0\) also satisfying the large-prime convention of R 624–681. Choose a fixed \(0<b_0\le b_*\) small enough to use as the count threshold \(\delta\) there. Choose \(R\) sufficiently large for that argument, increasing it below if necessary, and choose \(d_0\) sufficiently small for (409') and the following initial comparison.

**PROVED.** At every stage of (410') through \(J\) one has
\[
                n_s(b_0D_j/w_j)\le r\qquad(s\in{\cal I}_j).         \tag{412'}
\]
Indeed apply (411') with \(b=b_0\). If \(s/P\ge P w_0\), this length belongs to some \({\cal I}_i,\ i\le j\), by overlap. Its new cutoff is at most \(b_0 D_i/w_i\) since \(D_j/w_j\) never increases. Repeat with the latter cutoff. At the first length below \(P w_0\), still \(\ge w_0\), the cutoff is at most \(b_0 d_0 N/w_0\). This costs at most \(r\) positions by the initial motion estimate on this fixed interval, by small \(d_0\). Each pass divided the length by \(P\), so only finitely many are needed. This proof uses the hypotheses of (410') on the current and earlier stages only.

### Growth on an inexpensive step

**PROVED.** There are fixed \(0<b_1<b_0\) and \(\rho_0>0\) such that if for every \(s\in{\cal S}_j=[P k w_j,P k^2 w_j]\)
\[
             n_s(b_0D_j/w_j)-n_s(b_1D_j/w_j)
                                       \le \rho_0 D_j,             \tag{413'}
\]
then we can take \(D_{j+1}=2D_j\) in (410') for \(j+1\le J\). If (413') fails we take \(D_{j+1}=D_0\) using (409'). All constants in these choices, including the possibly very small \(b_1\), are independent of \(N\).

Here is the growth proof. Write \(w=w_j,\ D=D_j,\ x=k w,\ B=RPw\). For \(x\le h\le4x\) use
\[
        P_h(y)=e^{-hy\kappa(x)/x}F_2(h;y),\qquad
        Q_h(y)=e^{-hy\kappa(x)/x}F_2(y/P;P h).
\]
In the \(y\) direction these are positive moments with exponents \(\le0\), by crossing in the first case and decrease of \(\kappa\). For \(B/2\le y\le B\), exchange with a nonzero closing of denominator \(P\) and use (410') on \(y,P h\) at time \(w\). Removing the two shifts costs at most \(4e^{-kD}\) with the indicated subtractions, since \(y/P\ge k w\). This uses that a sum of powers of order \(\ge k\) of a list of total \(\le e^{-D}\) is at most \(e^{-kD}\).

Start the moments at \(B/2\), with stride \(B/(8m)\) and \(m=\lceil\rho D\rceil\) for a small fixed \(\rho>0\). In the \(Q_h\) measure the energy tail above \(b_0D/w\) at \(P h\) costs at most
\[
                 (r+1)e^{-(R/2-1)b_0D}\le e^{-2kD}
\]
by (409') and large \(R\). Choose a node at the stride base of each position in the interval of (413'), using at most \(m/2\) nodes by taking \(\rho_0=\rho/3\). Use the remaining nodes at the base corresponding to \(E=0\). Every position through \(b_1D/w\) has its stride base within
\[
                   \frac{B}{8mP}\frac{b_1 D}{w}
                              \le R b_1/(8\rho)
\]
of that base. Thus the integral of \(\prod_{i\le m}(z-z_i)^2\), with \(z\) the stride base, is at most \(2e^{-kD}\) for small enough \(b_1\), since the whole starting mass is at most \(r+1\), with \(\log(r+1)=o(D)\).

As in R 652–660 the integral for \(P_h\) is at most \((2+4\cdot4^m)e^{-kD}\) by comparing moments. For \(B\le y\le kB\), interpolate \(z^{8m(y-B/2)/B}\) at the nodes with double multiplicities. The coefficient norm is \(e^{O_k(m)}\) and the error is bounded by \(e^{O_k(m)}\prod(z-z_i)^2\). Indeed for exponent \(a\in[4m,8km]\) the divided differences of order \(j\le2m\) are bounded by \(a^j/j!\), by the derivative bound also at coincident nodes. Expanding the Newton terms costs at most \(2^j\) each apart from those coefficients. The moment comparisons thus give
\[
             |P_h(y)-Q_h(y)|\le e^{-kD+O_k(m)}.                   \tag{414'}
\]
Choose \(\rho\) small in terms of this absolute loss before choosing \(b_1\). In particular the exponent is at most \(-3D\) for large \(N\). At \(h=x\) the version of \(P_x\) with **each** nonzero closing of denominator \(P\) already equals \(Q_x\) up to \(2 e^{-kD}\), by reciprocal shift and (410') on \(P x\). Therefore subtraction of the average over all \(P\) closings gives \(I(x;y)\le e^{-2D}\) after undoing the factor \(e^{-y\kappa(x)+x\kappa(y)}\), since \(y\kappa(x)=o(D)\) by (408') and the size range. On the old part of \({\cal I}_{j+1}\) use time powers. This proves the growth assertion. Only the active residue is being propagated.

### The sum over costly steps

**PROVED.** Choose \(s_j\in{\cal S}_j\) witnessing failure of (413') whenever it fails. At every other step choose any \(s_j\in{\cal S}_j\). Put
\[
       A_j=n_{s_j}(b_0D_j/w_j),\qquad
       B_j=n_{s_j}(b_1D_j/w_j).
\]
For some **fixed positive integer** \(M_0\) one has
\[
                            A_j\le B_{j-M_0}\quad(j\ge M_0).        \tag{415'}
\]
To see this choose a fixed integer \(l\) sufficiently large and put \(M_0=\lceil l\log_k P\rceil\). Reduce \(s_j\) by \(P\) successively \(l\) times. At step \(i<l\) the length \(s_j/P^i\) belongs to \({\cal S}_{j_i}\) for some \(j-M_0\le j_i\le j\), with \(j_0=j\) and nonincreasing indices. Indeed the intervals \({\cal S}\) touch consecutively and the reduced length is still at least \(P k w_{j-M_0}\). Apply (411') there with
\[
                                 b=b_0(C_0/P)^i .
\]
The new threshold can be increased at the next stage to \(b_0(C_0/P)^{i+1}D_{j_{i+1}}/w_{j_{i+1}}\) by the rate monotonicity in (410'). The final length \(s_j/P^l\) is within a fixed factor \(k^2\) in either direction of \(s_{j-M_0}\), independently of \(l\). The final cutoff is at most
\[
                       b_0(C_0/P)^l D_{j-M_0}/w_{j-M_0}.
\]
Move this last count to \(s_{j-M_0}\) by (1) of R at \(v=1/8\). The multiplicative cost is bounded by a fixed constant independent of \(l\), and the additive cost is \(O_k(N^{1-\lambda})=o(D_{j-M_0}/w_{j-M_0})\). Choose \(l\) large enough for the resulting cutoff to be at most \(b_1 D_{j-M_0}/w_{j-M_0}\) for large \(N\). This proves (415'). All the constants \(b\) used in (411') now form a fixed finite set.

We have \(B_j\le A_j\le r\) by (412'), so telescoping in classes modulo \(M_0\) gives
\[
        \sum_{j<J:\ \text{(413') fails}} D_j
             \le \rho_0^{-1}\sum_{j<J}(A_j-B_j)
             \le \rho_0^{-1} M_0 r .                              \tag{416'}
\]
In particular this bound includes the cost of **all the growth steps lost to restarts**. Before a failure with exponent \(2^a D_0\) there have been \(a\) consecutive growth steps since the last restart or the beginning. Their number plus one is at most \(2^a\). Therefore the total number of steps up through the last failure is at most \(M_0 r/(\rho_0 D_0)\). Choose \(c_\lambda\) in (408') small enough that this is less than \(J/2\) for large \(N\). The remaining steps of exponential growth give
\[
                     D_J\gg r,\qquad D_J/w_J\ge c N^{1-\eta},     \tag{417'}
\]
where in the first assertion even \(D_J/r\to\infty\).


### Continuing and returning

**PROVED.** At \(J\) we have exactly the three induction conditions of R 632–639 on this one axis by (409'), (410'), (412') with \(b_0\) as \(\delta\). Now continue along this axis with \(m=r\) and \(w\) multiplied by \(k\) each time. This is the one-axis use in R 914 with the all-node rule in R 652–660, 700. More explicitly, the product integral on the truncated \(Q_h\) is zero, and the count on the extension is carried by the polynomial of R 673–680, with \(P\) sufficiently large for \(b_0\). For the latter choice one can choose \(b_0\) before \(P\), as in R 624–630. The logarithmic shifts now cost \(O_{P,R}(\log(r+1))\) by \((Pw-w)\kappa(w)\le\log(r+1)\). The new exponent is \(kD-O_{P,R}(r+1)\), so (417') makes all the rates \(D/w\) at least half the starting rate, by summing the geometric losses. This gives an energy bound directly on each nonzero residue by its individual weight. Combining with the initial motion bound up to \(RPw_J\) yields
\[
                m_P(y)\ge\mu=c' N^{1-\eta}\qquad(y\ge 1).          \tag{418'}
\]
The arbitrarily large lengths here are essential. We have not assumed a small stationary count through the same fixed energy on every long section.

Return by the argument of R 940–951, with a modification at the initial endpoint. On the fixed interval \(1/4\le s\le P\), \(M(Y;s)\le r+1\) for all \(Y\) above a fixed \(Y_0\). Indeed the lower energy bound of motion from the unit list is \(c_P E_i(1)-O_P(N^{1-\lambda})\). At a fixed sufficiently large time the log count is \(O_P(N^{1-\lambda})\) by \(\log M(1;1)\), and at twice that time the tail above \(r\) is \(o(1)\). Take \(Y_0\ge1\).

Let \(1/4\le u'\le u\le1/2\), with \(0<\kappa(u)\le\kappa(u')\le 2\kappa(u)\). Write \(H=1+\log(r+1)\), and choose
\[
                   Y=\max\{P Y_0,\ K H/\kappa(u)\}
\]
for a sufficiently large fixed \(K\). By exchange, (418') on length \(Y\) and crossing,
\[
 \begin{split}
  e^{Y\kappa(u)}\le F_2(u;Y)
      &\le F_2(Y/P;P u)+2 e^{u\kappa(Y)} I(u;Y)\\
      &\le (r+1)e^{Y\kappa(u)/P}
         +2(r+1)e^{(u-u')\kappa(Y)+Y\kappa(u')-(u-u')\mu}.
 \end{split}
\]
In the last term use \(I(u;Y)\le e^{-(u-u')\mu} M(u';Y)\). The first term costs at most half of the left side. Since \(\kappa(Y)\le N^{1-\lambda}=o(\mu)\) we obtain
\[
                 u-u'\le C \frac{H+\kappa(u)}{\mu}.
\]
Partition the interval into dyadic bins of positive \(\kappa\) by monotonicity. If \(\kappa(1/2)>0\), the sum of the terms \(C\kappa(u)/\mu\) over the bins is \(O(N^{1-\lambda}/\mu)=o(1)\). Thus at least \(c\mu/H\) bins are needed. Since \(\kappa(1/4)\le N^{1-\lambda}\) this gives, also in the zero case,
\[
             A(1)=p_3(1,1,1)\le C\kappa(1/2)
                         \le \exp(-c''N^{1-\eta}/\log N).          \tag{419'}
\]
For the first inequality use the single-pair opening in R 1827–1831, which uses just the drop of \(p_j\) increments and the identity for \(\kappa\).

Finally \(M(2;1)\le r+1\) by (408') and time powers on the tail. Lengthen the three sides from one to two with time two. As for R 398–401, the log mass with all-open subtraction increases by at most the increase in four-volume times \(p_3(1,1,1)\) by crossing. The initial log top correction is at most \(2p_3(1,1,1)\), and the final one is nonnegative. Thus \(M(2;2,2,2)\le(r+1)e^{16 A(1)}\) and \(A(2)\le16 A(1)\). This meets the first test in R (19), proving (408'). In particular we did not need to bound the absolute value of \(M(1;1)\) by \(r+1\) from the hypotheses on its logarithm.

**CHECKED by this run — where positive powers enter.** The direct comparison (411') uses the closings only while the two sides \(s,P h\) are in the current interval. It needs no extrapolation. Positivity for the two ordinary moment lists in the growing variable is used in (414'). No Fourier coefficient in a spectator of a changed spatial quotient is required. The interval \({\cal S}_j\) in (413') contains all \(P h\) used there because \(k=4\). The continuation only needs the active residue and one fixed pair of spectators.


## Consequence for the excess in the link test

**PROVED under the same draft inputs as (390').** In the nonsuccess case the lower bounds in (390') can be strengthened, with new positive constants, to
\[
 \boxed{\begin{split}
   M(u;(pu)^3)&\ge p\exp\big((\log\log p)^\epsilon\big),\\
   B_{\rm link}(u,p)&\ge\log p+(\log\log p)^\epsilon
       \qquad(p\ge p_0,\quad pu\ge L_0).
 \end{split}}                                                      \tag{420'}
\]
In particular for some positive \(\epsilon\), even an excess \(o((\log\log p)^\epsilon)\) along a sequence would suffice for the desired existence conclusion. This still does not supply that upper bound.

Here is the deduction, including the dependence on \(C\) in the arithmetic argument. With \(N=p\), one actually has (391') from
\[
       J_N\le C N,\qquad 1+\log C\ \text{of class }\mathcal A,
                  \qquad \text{and (406')}.                        \tag{421'}
\]
Indeed check (392') and item 2 there. The per-label and heat constants polynomial in \(C\) are of class \(\mathcal D\); the bound on the logarithm of the number and heights of slopes is \(O(YJ+1+\log C)\), of class \(\mathcal D\) for the large bands and \(\mathcal A\) for the initial bands. In item 3, \(A_1\) remains of class \(\mathcal A\), as does \(\log D_0\). In (395') and (407') the loss \(C\) is \(N^{o(1)}\). In the approximation (396')–(397') the polynomial-in-\(C\) bounds are again of class \(\mathcal D\) as required, including in choosing the two cutoff bands, the interval width and the alias truncation. Thus \(D_1\) after (399') is still of class \(\mathcal D\), and the choice of \(Y\) in (404') still only has to dominate class \(\mathcal A\) bounds. The remainder of (391') uses just those estimates. The previous need for **\(C\) itself** in \(\mathcal A\) arose in taking the spatial enlargement \(K\) for the all-node propagation. It is absent from (421').

If (420') fails, by the diagonal choice, the lower inequality in R (66) and ordered extraction we obtain \(M(1/N;1,1,1)\le CN\) with \(1+\log C\) of class \(\mathcal A\) on a sequence of nonsuccessful representatives. This gives (421') and the last bound in (408') with room to spare. The count through \(N\) is at most \(e C N=o(N\log N)\), since \(C\) is of class \(\mathcal D\). The moving energies exceed \(N\) by (391'). Apply (408') to get a contradiction. More generally for any fixed \(0<\delta<1\) we have, for some \(\epsilon,c>0\), the sufficient test
\[
 \begin{split}
      H_N&\le N^{2-\delta},\qquad h_N\le N^{1-\delta},\\
      J_N&\le N\exp((\log\log N)^\epsilon),\qquad
                  R_N\le c N\log N .                              \tag{422'}
 \end{split}
\]
Here use the notation of (405'). Take \(\lambda\) smaller than \(\delta\) and sufficiently small for (406'). The pressure bound at \(1/8\) required in (408') follows as above, with \(\lambda\) reduced if necessary. Now use (421') on a countersequence with the exponent tending to zero, so the entire count through \(N\) is stationary. This proves (422'). The same proof allows replacing the first bound of (422') by (406'), changing constants. Condition (405') still allows a larger \(h_N\).


## A power bound for the moving population

**PROVED below under the cited D and R inputs.** The cost in the moving part can be raised to a **power strictly larger than one**. This proof is considerably shorter than the profinite argument. It uses a range of physical sizes for the momentum cone, whereas (391') only needed the cone from the unit section upwards.

Use the notation of (405') with length unit \(L\). Fix \(\delta,\sigma>0\), with \(\delta<1\). For some \(\epsilon>0\), uniformly for large integer \(N\), we have
\[
 \boxed{\quad L\ge N^\sigma,\quad H_N\le N^{2-\delta},\quad
           J_N\le N^{1+\epsilon}
        \quad\Longrightarrow\quad
          \inf_{\mathbf k_i\ne0} E_i(1,1,1)\ge\epsilon N\log N .
        \quad}                                                     \tag{423'}
\]
As before the energies include the factor \(L\). The threshold can depend on the units of physical length. The exponents need not be optimal. No hypothesis on the count of stationary levels through \(N\) is needed for this exclusion.

The mechanism is as follows. On the prime grids the Fourier rule (375') sends a concentration at a projective slope into a large weight on a **coordinate plane**. Several grids force a true zero component. Exchange in precisely this direction, making the exchanged side short. The momentum bound then leaves too few transverse labels at the significant energies. An average over denominators removes contributions off the original coordinate plane. I include the details to distinguish an exact zero component from small momentum, and a true integer label from its residue.

### A coordinate-plane estimate

**PROVED.** It suffices to rule out a sequence with the two first bounds of (423') and
\[
          J_N\le N^{1+o(1)},\qquad
            \exists\ \mathbf k_i\ne0,\qquad E_i=o(N\log N).        \tag{424'}
\]
This gives a common positive \(\epsilon\) by the diagonal argument, applied to the two uses of the exponent simultaneously. Write \(\mathbf k=(k,l,s)\), permuting to arrange \(s\ne0\) for the specified state. Put \(C=\max(1,J_N/N)=N^{o(1)}\). For this proof an upper bound \(N^{o(1)}\) allows arbitrary fixed constants and powers of \(\log N\). A lower bound \(N^{1-o(1)}\) is understood along this sequence.

By R 122 as in (406') choose \(0<\lambda<\delta/3\) fixed so that
\[
              \kappa(N^{-\lambda};1,1)\le N^{1-\lambda}.
\]
On the unit section \(|k|,|l|,|s|\le C'(E+N^{1-\lambda})\) by D 29553–29564. On this same section for a fixed sufficiently large \(a_0\) and some \(c>0\), we will use
\[
       \sum_{s_i=s} e^{-a_0 E_i/N}
                    \le N^{o(1)} e^{-c|s|/N}\qquad(s\ne0) .       \tag{425'}
\]
This holds for all three labels. Here is a reminder of the estimates proving it, with the needed growth. Take any prime \(q\in[\gamma N,N/2]\) as before (375'). At time \(1/q\) each nonzero prescribed pair of residues has weight at most \(2J_N/q\le C' C\), by the inverse transform just after (375'), since the nonzero coordinate remains nonzero under every unit multiplier. In (376') the mass of all nonzero projected pairs is at most \(J_N\). Thus for the band \(jN\le E<(j+1)N\), if \(q e^{-2(j+1)/\gamma}\ge 2(C'C)^2\), the number of projected lines needed for its nonzero pairs is at most \(C'' C^2 e^{2(j+1)/\gamma}\). This uses Parseval (376') with \(A=j+1\) and the bound \(C'C\) on each pair. At prescribed \(s\ne0\bmod q\) each line uses at most one pair there. If the inequality fails, even \(J_N\le NC\) is bounded by a fixed power of \(1+C\) times \(C''e^{2(j+1)/\gamma}\). Choose a prime not dividing \(s\) for any prescribed \(0<|s|\le N^2\), and sum the bands at sufficiently late \(a_0/N\) as at (374'). For \(|s|>N^2\) use just \(J_N\) and the cone. Reserving a fixed multiple of \(1/N\) for the exponential factor gives (425').

There must be at least
\[
           N^{1-o(1)}\quad\hbox{positions at }
           k=0,\quad s\ne0,\quad E\le B N,\qquad B=o(\log N).      \tag{426'}
\]
We prove this now. For every prime in the indicated interval except possibly one, the specified \(s\) in (424') is nonzero modulo the prime. Its state has weight \(N^{-o(1)}\) at \(1/q\), uniformly. As in the argument just before (387'), Fourier inversion in the \(k\) direction gives
\[
       \sum_{s_i\ne0\bmod q} e^{-E_i/q}\ \ge\ N^{1-o(1)} .
\]
Indeed \(q\) times the weight at the two residues \((k,s)\) is at most twice the left side. Retain \(E_i\le B_1 N\) for \(B_1=o(\log N)\) chosen sufficiently large. This loses at most \(J_N e^{-B_1}\), which can be made less than half the lower bound since the logarithms of the factors relative to \(N\) are \(o(\log N)\). The projected line estimate used for (425'), now on \((k,s)\) through \(B_1 N\), shows that only \(N^{o(1)}\) values of \(k/s\bmod q\) occur in the retained mass. In particular at least one finite-field slope has total weight at least \(N^{1-o(1)}\).

Here is the additional identity that extracts the coordinate plane. Write \(w_{k,s}\) for weights at the two residues, summing out \(l\), \(m_s=\sum_k w_{k,s}\), and let
\[
               W_r=\sum_{s\ne0\bmod q} w_{r s,s}
                         \quad (r\in\mathbb Z/q).
\]
All these use the full heat at \(1/q\). Invert (375') at \(k=0\), for \(s\ne0\bmod q\), to obtain
\[
        q w_{0,s}=m_s+\sum_r e_q(r s)\, W_r .
\]
In fact for \(d\ne0\) the exchanged residue is \(s'=ds\), so \(k'=rs'\) has phase \(e_q(k'/d)=e_q(rs)\). Multiply by \(e_q(-r_0s)\) and sum over \(s\ne0\). By the triangle inequality and finite Fourier inversion,
\[
                  \sum_{s\ne0} w_{0,s}
                           \ge W_{r_0}-2J_N/q.                     \tag{427'}
\]
The omitted value \(s=0\) costs only \(\sum_r W_r\), since this Fourier sum does not include the stationary origin. Use the large slope weight above and enlarge \(B_1\) to \(B=o(\log N)\) to remove the tail at the same cost argument. This gives at least \(N^{1-o(1)}\) positions through \(B N\) with \(k=0\bmod q,\ s\ne0\bmod q\), for each of the primes under consideration. The choices of \(B_1,B\) can use uniform bounds over these primes.

There are \(\gg N/\log N\) such primes by the binomial argument before (375'). Each nonzero integer \(k\) in the band has size \(O((1+B)N)\) by the cone and is divisible by at most one of these primes. The number of all moving states in the band is \(\le e^B J_N\le N^{1+o(1)}\). Summing over primes, their contributions with \(k\ne0\) thus account for at most \(N^{1+o(1)}\) out of \(N^{2-o(1)}\) incidences. Each position with \(k=0\) accounts for at most \(N\). This proves (426').

### Exchange to a short section

**PROVED.** Take \(0<\gamma_1<\min(\sigma,\lambda,1/8)\), set \(Q=N^{1-\gamma_1}\), and take a prime \(d\) of size comparable to \(N^{\gamma_1}\) so that at least \(N^{1-o(1)}\) of (426') have \(d\nmid s\). Indeed there are unboundedly many such primes by the same elementary prime count, and each specified nonzero \(s\) there can exclude only a bounded number by its size. Use this prime throughout the following average. Fix \(a\ge 4a_0+4\). For every integer \(q\in[Q,2Q]\) divisible by \(d\), put
\[
               w=q a/N,\qquad \mathbf L_w=(w,1,1) .
\]
Exchange with active fraction \(1/q\) in the first direction and spectator fraction \(j/d\) on the third, and subtract the average in \(j\) from the result at \(j=0\). Since \(d\mid q\), the exchanged spatial section is rectangular and the spectator fraction stays \(j/d\). Exactly,
\[
 e^{(a/N)\kappa(1)}
   \sum_{d\nmid s_i} e^{-a E_i(1)/N}e_q(k_i)
       =
 e^{\kappa(w)/q}
   \sum_{d\nmid s_i} e^{-E_i(w)/q}e_q(k_i) .                       \tag{428'}
\]
Here \(E_i(w)\) denotes the list on \(\mathbf L_w\), with its own momenta. The same label indices can be used when comparing lists by motion. This is the basis change of (375'), now with first spatial length 1 and time \(a/N\). Both sides use the two-spectator subtraction. Both prefactors are \(1+o(1)\) by the pressure estimate since \(w\gg N^{-\lambda}\) and \(1/q\ll N^{-1+\lambda}\).

The right side has modulus at most \(N^{1-\gamma_1+o(1)}\), uniformly. To see this, by (1) with \(v=N^{-\lambda}\) and D 17919–17921,
\[
                     E_i(w)\ge (w/2) E_i(1)-N^{1-\lambda}
\]
on each exact list. Thus the moving weight at time \(1/(2q)\) there is \(\le 2J_N\), and the contribution at \(1/q\) from \(E_i(w)>C' q\log N\) is negligible for a sufficiently large fixed \(C'\). The full earlier log count is \(\le H_N+o(1)\) by the same estimate. To use the cone on the **third** side of length 1, crossing and R 122 give
\[
    \kappa(\delta_0;w,1)\le C''(1+H_N)/q
                    =O(N^{1-\delta+\gamma_1})=o(Q).
\]
Indeed first bound \(\kappa(1/(2q);w,1)\) by the earlier log count divided by \(1-1/(2q)\). The smallest physical length on \(\mathbf L_w\) is \(wL\to\infty\). Hence (1889) applies and every significant \(s_i\) has \(|s_i|\le C''' Q\log N\). At **each** nonzero integer \(s\), the weight at \(1/q\) is bounded by \(N^{o(1)}\) using the motion estimate and (425') at time \(a/(2N)\) on the original section. This proves the claimed bound for the right side. No smoothness of the spectra in \(q\) is needed.

Finally average (428') over the indicated multiples of \(d\). For any nonzero integer \(k\) the mean of \(e_q(k)\) has modulus
\[
                  O\left(\min(1,Q/|k|)+
                            \frac{d}{Q}+\frac{d|k|}{Q^2}\right).
\]
Indeed compare the sum to the uniform integral on \([Q,2Q]\), using the derivative bound \(2\pi |k|/Q^2\) and the two end errors. In the integral substitute \(Q/q\) and integrate by parts once. By (425') the total contribution on the left with \(k\ne0\) is bounded by
\[
                 N^{o(1)}(Q+Nd/Q+d N^2/Q^2)
                             \le N^{1-\gamma_1+o(1)} .             \tag{429'}
\]
Here summing the reciprocal in the first term costs at most a logarithm with the exponential tail in (425'). But the \(k=0\) contribution is real positive and at least \(N^{1-o(1)}e^{-a B}=N^{1-o(1)}\) by (426') and the choice of \(d\). This is a contradiction and proves (423').

**CHECKED by this run.** It is important to use a closing of denominator divisible by \(d\) for (428'). Arbitrary spectator shifts would in general introduce spatial skew on the short section. Also the frequency bound on \(s\) is on length 1, whose pressure correction has **changed spectators**. Using the cube pressure there without the intermediate crossing estimate would not be justified.


## A \(\log\log p\) gain, and a test using two different counts

**PROVED.** With the inputs of (423') and (408'), for any fixed \(\delta,\sigma>0\) with \(\delta<1\) and for sufficiently large \(N\), there is a sufficient test
\[
 \boxed{\begin{split}
   &L\ge N^\sigma,\qquad H_N\le N^{2-\delta},\qquad
                                      h_N\le N^{1-\delta},\\
   &J_N\le N^{1+\epsilon},\qquad R_N\le c N\log N
                                      \quad\Longrightarrow\quad\mathcal C .
 \end{split}}                                                      \tag{430'}
\]
Use \(c,\epsilon>0\) sufficiently small in terms of the fixed exponents. Indeed the first line bounds the log and pressure in (408') by \(N^{1-\lambda}\) after reducing \(\lambda\), and by (423') there are no moving states through \(N\).

**PROVED, additionally using D 36491–36504, 36519 for the uniform assertion about short physical lengths.** On the matched family of those estimates, failure on all the representatives implies, for \(p\ge p_0,\ pu\ge L_0\),
\[
 \boxed{\quad
    M(u;(pu)^3)\ge c p\log p,\qquad
     B_{\rm link}(u,p)\ge\log p+\log\log p-C .
       \quad}                                                     \tag{431'}
\]
Here as before the first bound holds uniformly on the representatives, and \(B_{\rm link}\) is the ordered lower limit of (65). The second assertion uses the availability of the representatives on the extractions as in (369'). For \(pu\ge p^\sigma\) with fixed \(\sigma>0\) the short-length input is unnecessary.

To see this, (2345) of D gives \(p_1(u_*)\ge c_*>0\) at one fixed \(u_*>0\), uniformly. For \(0<u\le u_*\), \(p_1(u)\ge c_* u_*^2/u^2\) by R 122, available for these positive lengths by D 36519 and the motion argument of (406'). Thus (257') gives
\[
                \log M(u;(pu)^3)\ge c' p^3 u^2=c' p L^2
\]
in this range. For \(u>u_*\), \(L\ge p^{1/2}\) for large \(p\), so use (430') with \(N=p\). If \(M(u;(pu)^3)<c p\log p\) with a sufficiently small fixed \(c>0\), the log bounds are immediate, \(J_N\) is at most the same count and \(R_N\le e c p\log p\). This proves the assertion by R (66) as before. In particular
\[
        B_{\rm link}(u,p)\le\log p+\log\log p-\omega(1)
\]
on just a sequence in the stated range suffices for success. As in (369') all choices of \(u,p\) for these estimates are made outside the two ordered limits. This conditional strengthening of the threshold does not prove that such a sequence exists.


### Separating the energy of a moving state from the rank cutoff

**PROVED.** There is another logarithm available. In (408'), let \(D\ge N\) with \(D\le N^{1+\theta}\) for some fixed \(0<\theta<\lambda/16\). One may replace the first two conditions by
\[
       m_P(1)\ge D,\qquad
              \#\{i:E_i(1)\le N\}\le c_\lambda D\log N .          \tag{432'}
\]
Here \(\theta\) can be set, for example, to \(\lambda/32\). Thus the rank is measured at a potentially **lower** energy than the one that pays for the exponents.

We give the adjustments to avoid a scale issue in using (412'). Choose \(\lambda/8<\eta<\lambda/4\). Keep \(w_0=4\) and \(J\) as before but use \(D_0=d_0 D\). In (409') the moving estimate holds with the new \(D_0\) by the same motion argument. The bound \(M(w_j;s)\le r+1\) still uses \(E_i(1)>N\) on the tail, and its proof is unchanged. For an initial stretch of indices \(0\le j\le j_*\) simply use \(D_j=D_0\), where \(j_*\) is the first index with \(k^{j_*}\ge D/N\). This leaves at least a fixed positive multiple of \(\log N\) further steps. On the initial stretch we do not need (412'). On all steps the comparison (411') holds. Indeed \(o(N)\) there is still \(o(D_j)\), and the relative count error was converted to an absolute one using the \(e^{bD_j/w_j}\) bound with the fixed choice \(c C_2>2\).

For \(j\ge j_*\), apply (411') as in (412'). While reducing the side, if the next index \(i\) would be below \(j_*\), we must retain the gain in the cutoff, instead of raising it to \(b_0D_i/w_i\). A simpler way is to take one extra comparison at a **fixed fraction of the original absolute energy \(N\)** whenever the cutoff is already small enough. More precisely maintain the upper bound
\[
                 b_0\min(D_i/w_i,\ d_0 N/w_0)
\]
on the cutoff at stage \(i\). It holds initially by \(k^{j_*}\ge D/N\) and rate monotonicity. At a stage with \(D_i/w_i\le d_0 N/w_0\) use (411') as written. Otherwise use its proof with the threshold \(b_0 d_0 N/w_0\), taking
\[
                  b=\frac{b_0 d_0 N w_i}{w_0 D_i}\le b_0 .
\]
Although this can now tend to zero, \(bD_i\ge b_0 d_0 N\). Every additive shift and earlier log bound in the proof is \(o(N)=o(bD_i)\). The coefficient cost uses \(b\le b_*\), and all absolute errors still tend to zero. This verifies the comparison uniformly for these choices. Since \(C_0/P<1\), the minimum bound persists. At the last fixed length below \(P w_0\) the cutoff costs at most \(r\) as required.

Thus (412') holds from \(j_*\) on. Use the growth and restart argument from there, telescoping just on this final interval in (416'). In (415') the additive motion error is still \(o(D_{j-M_0}/w_{j-M_0})\). With \(c_\lambda\) decreased if necessary at least a fixed positive multiple of \(\log N\) consecutive growth steps remain, so that \(D_J/r\to\infty\), and the rate in (417') is at least as large as before. The continuation and the return need only the same initial \(N\) for the log and tail bounds. This proves (432').

**PROVED — sharpened consequences.** In (430') one may therefore require only
\[
                           R_N\le c N(\log N)^2 .                  \tag{433'}
\]
Indeed take \(D=\epsilon N\log N\) from (423') in (432') and decrease \(c\). With the same uniformity conditions as (431'), this gives the following necessary lower bounds for failure:
\[
 \boxed{\quad
    M(u;(pu)^3)\ge c p(\log p)^2,\qquad
     B_{\rm link}(u,p)\ge\log p+2\log\log p-C .
       \quad}                                                     \tag{434'}
\]
Use \(R_N\le e M(1/N;1,1,1)\) and \(J_N\le M(1/N;1,1,1)\), and argue exactly as for (431'). The proof of (434') is independent of the profinite approach (379')–(404'). For that proof only the elementary prime estimate, reciprocal identity and line bound at (375')–(376') of the earlier arithmetic argument, and the explicit polynomial bounds at (389'), are needed.

