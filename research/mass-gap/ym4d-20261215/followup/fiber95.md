# FT95. A local entropy test under a change of law

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use [AM95](modes95.md) throughout, including its sizes, annulus, $E,W,m,b$, and (1)–(2). Write $P_*$ for the **full** two short circles with their displays, extended by independent uniform choices of one small root per cube. Orient both $d$-arcs of a pair from the first row of that pair to its second, reversing links as needed. Use probability laws $Q$ satisfying the following.

1. $D(Q\Vert P_*)=O(S)$. Each individual arc together with its endpoints and their displays has marginal independent of the root choices, which have the original product law. This need not hold for the joint law of the two arcs.
2. At each small root the two ordered products of temporal links of a pair agree within chord distance $d^{-30}$ under $Q$.

## 1. Coordinates and assertion

On both sides adjoin observations of every **clean** spatial tree link $X$ on every row in each small cube,
$$
          Z=\lambda X+\sqrt H N,\qquad
          N\sim {\cal N}(0,I_4),\qquad H=d^2 g,\quad g=(\log(2d))^{1/4}.
$$
Here use ambient quaternions and fresh independent noises given the links and roots. The divergence is unchanged. At **fixed** observations use their unit directions to gauge the tree, transporting displays with the same gauges. Keep all clean links free, including the ones on the tree. Keep the temporal links fixed in this frame. Transport each pair to its first row frame by the temporal links at the root along arc one. Transport the other interior from the same starting frame along arc two, leaving a possible rotation on its last step. A rooted gauge has value one at the root. Thus the alignment uses no auxiliary noise. The frame changes on links preserve Haar, and on dropping sets of measure zero scaled principal logs give ordinary real coordinates with sine Jacobians.

Let $q,y$ denote the clean and displayed normalized pin coordinates in $B$ in these frozen frames, with the indicated alignment. Use either of two tests, separately in each cube. Transpose of the inclusion is written $E^*$. In the table $\varphi$ denotes a Gaussian density in the tested variable $w$.
$$
\begin{array}{c|c|c|c}
 & w & \text{mean of }\varphi & \text{covariance of }\varphi\\ \hline
 \text{display} & E^* y & 0 & E^* S_P E\\
 \text{posterior} & E^* q & E^* D_P y/(2t) & E^* D_P E
\end{array}                                                        \tag{1}
$$
In both cases keep fixed all roots, auxiliary data, temporal and exterior variables. Keep fixed the linear complement defined below. For the second test this includes all displays. Call everything fixed $\mathcal F$. All these specifications refer to the finite lattice.

**Test.** On a random cube under $Q$ the projections of $q,y$ onto $W$ differ by $o_{\mathbb P}(\sqrt m)$ from those measured in their own respective tree frames as in AM95, with the same short root alignments. Suppose $w$ and the mean in (1) divided by $\sqrt m$ are tight on a random cube. For any probability densities $n_i$ in $w_i$ measurable in $\mathcal F$, if on a uniform random cube $i$
$$
              m^{-1}\log(n_i(w_i)/\varphi_i(w_i))
                        \ge r_d-o_{\mathbb P}(1)                    \tag{2}
$$
for a bounded deterministic sequence, then
$$
 D(Q\Vert P_*)\ge bm(r_d-o(1)).
$$
In the posterior test the same lower bound holds for $D(Q\Vert P_*)-D(Q_{\rm displays}\Vert P_{*,{\rm displays}})$. The claim allows $n_i$ chosen as mixtures over unobserved rotations with **fixed** mixing weights.

## 2. What can move

In the display case set $v=E(E^* S_P E)^{-1}\delta w$ and move $(q,y)$ by $(B_P v,S_P v)$. In the posterior case set $v=E(E^* D_P E)^{-1}\delta w$ and move $(q,y)$ by $(D_P v,0)$. Extend the clean shifts along each arc by (2) of AM95 without twisting. Multiply normalized shifts by $\sqrt d$ to add to the actual scaled logarithms. The linear complement is the full list of spatial and display coordinates minus this lift of $w$. It is a complement because the tested coordinate of the lift is exactly $w$. Its Jacobian relative to fixed Lebesgue measures is constant along each fibre. All shifts vanish in the boundary band. Hence no face touching an external link sees a change. The joint conditional reference on the $w_i$ is a product, including the log chart domains, since no term of the action or of either observation likelihood couples two moving cubes. This uses the original reference with **no** agreement constraint.

For the untwisted linearized Wilson action including the quadratic display cost, the exact change is that of $-\log\varphi$. Indeed the mixed linear face is a spatial time difference plus a gradient of the temporal deviations. The latter pairs to zero with all shifts. For spatial faces use $C^* C$ on transverse fields, and for the time differences sum by parts against the harmonic interpolation. Only the pin precision $G_P$ remains in the first variation from the clean action, even if the unshifted interior is far from harmonic. Add the variation of $\|y-q\|^2/(4t)$ in the band. In the display case the clean linear term cancels and the display term is $\langle v,y\rangle$. In the posterior case the resulting term is $\langle v,q-D_P y/(2t)\rangle$. The quadratic term in either case is half the pairing of $\delta w$ with its precision image in (1). No commutation of $EE^*$ with a multiplier has been used.

## 3. Bounds under the tilted law

All probability orders in this note refer to $Q$ and the uniform cube. Constants can depend on the fixed annulus, $K,t$ and the entropy bound. We need bounds even where a short posterior may put little prior mass.

For scaled elementary chords $F=\lambda|1-U_p|$ on **any** set $I$ of distinct faces,
$$
                E_{P_*}\exp(c\sum_I F^2)\le \exp(C|I|).            \tag{3}
$$
To extend [H17.3](heat17.md) first use one orientation. In each direction of length $h$ write the transfer trace with the patterns $M_j$ of reduced couplings in successive layers. For crossings the steps with link-dependent couplings $\beta/2$ or $\beta$ are positive by the same link expansion and gauge projection as there. For tangential insertions the positive steps are $T^{1/2}M_jT^{1/2}$ with $M_j$ the multiplier. Trace Hölder bounds the partition by the geometric mean of the partitions with each single layer repeated $h$ times. Iterate in the four directions. Already repeated patterns stay repeated. The log partition ratio is now bounded by the average over sites of the zero or fully repeated log ratio, the latter at most $C$ times the volume by H17.1. Use Hölder over six orientations and independence of the circles. For $F=\lambda\theta/\sqrt d$ with $\theta$ a display noise angle, (3) follows directly from [CH94 (2)](chart94.md), conditional on the clean field.

In each cube take a fixed array of $n$ such quantities, either the internal faces on all rows ($n\asymp d^7$), the spatial faces at pins ($n\asymp d^6$), or the display noise angles ($n\asymp d^6$). For each array type, set
$$
 Y_i=\max\big(0,\ \max_{\varnothing\ne I\subset [n]}
     \{c\sum_{j\in I}F_j^2-C'|I|\log(en/|I|)\}\big)
$$
in cube $i$. Then $E_{P_*}\exp(\sum_iY_i)\le e^{Cb}$ by expanding the product of the upper sums over subsets, applying (3) to their disjoint union and using $\binom nj\le(en/j)^j$ with $C'$ large. The entropy inequality gives $E_Q\sum_i Y_i\le O(S+b)$, hence $Y_i=O_{\mathbb P}(m)$ for a random cube. In decreasing order $F_{(j)}^2\le C(\log(en/j)+Y_i/j)$. Thus
$$
                  \sum F^4=O_{\mathbb P}(n+m^2)=O_{\mathbb P}(n).  \tag{4}
$$
In particular this bound is valid on pins separately, where the square of the entropy allowance is as large as the sample size.

Write a temporal link in the tree frame as $\exp(v/\lambda)h$ with $h$ the root temporal link before aligning rows. In the clean tree frames the fourth **averages** of scaled spatial logs and of $v$ are $O_{\mathbb P}(l^4)$, also for the pin spatial logs separately. To see this, close the link by the two ordered paths. For a spatial link slide it past each later run. This gives width-one strips of length at most $l$ each. For a temporal link use the strips along the tree path itself. The scaled angle is at most a constant times the sum of the corresponding $F$'s. Each face is used at most $Cl$ times **in expectation over the root**, when summing over all target positions. Indeed at a run in direction $j$ the earlier coordinates fix the earlier target coordinates up to bounded shifts, later coordinates fix the later root coordinates and cancel the multiplicity of the later target coordinates, and there are at most $l$ choices along the run. The same count holds for paths to vertices. Apply the fourth-power sum bound with factor $Cl^3$ and Markov in the root after restricting to (4). Do this per arc with (4) restricted to that arc and its endpoints, whose data are independent of the roots. No root independence for the joint pair of arcs is needed.

The relative vertex gauges from clean trees to the frozen ones have scaled angles of fourth average $O_{\mathbb P}(l^2 H^2)$ on all rows and separately on pins. Conditional on the clean variables, the independent unit directions in the clean tree frame are normalized Gaussian perturbations of identity of scale $\sqrt H/\lambda$. Each has fourth chord moment $O(H^2/\lambda^4)$ by splitting at half unit perturbation, and drift from identity $O(H/\lambda^2)$ by symmetry and the chord identity. A path product of length $r\le 3l$ has fourth chord moment $O(r^2 H^2/\lambda^4)$. For example, telescope the product, subtract its conditional drifts and apply the fourth-moment martingale inequality to the four components, using $(\sum |D_j|^2)^2\le r\sum |D_j|^4$ for the differences. The drifts cost $O((rH/\lambda^2)^4)$, smaller here. Chords and angles are comparable.

Consequently in the frozen frames, the fourth averages of scaled clean logs, temporal deviations and pin display logs are
$$
                         O_{\mathbb P}(d^8 g^2),                    \tag{5}
$$
also separately on pins for the spatial logs. Use the triangle inequality, (4) for pin noise and the two vertex gauges at a link. The largest scaled norm on all these lists, including clean-to-frozen vertex angles, is $O_{\mathbb P}(d^{15/4}\sqrt g)=o_{\mathbb P}(\lambda)$ by summing fourth powers.

For a display's **own** gauge versus the clean tree, the crude path sum of display increments suffices. Its scaled vertex angles have fourth average $O_{\mathbb P}(l^4d^2)=O_{\mathbb P}(d^{10})$ by the path count above and (4). The same bound holds versus the frozen frame and gives maximum $O_{\mathbb P}(d^4)$ on the pins. In switching either clean or displayed logs to their own frames, first-order expansion gives a gradient plus an error bounded by $C/\lambda$ times the sum of squares of the scaled link and endpoint gauge angles. The gradient disappears. The squared normalized transverse error divided by $m$ is $O_{\mathbb P}(d^2 d^{10}/\beta)=o_{\mathbb P}(1)$. This proves the frame claim, before or after the short rotations.

## 4. Conditional density comparison

Take the fibre through the sample, changing $w$ to any $w'$ with $|w'-w|\le C_0\sqrt m$ for a fixed constant. Denote the list of spatial log shifts by $\Delta$ including displays. Uniformly,
$$
 \|\Delta\|_2\le C d\sqrt m,\quad
 \|\Delta_{\rm pins}\|_2\le C\sqrt{dm},\quad
 \|\Delta\|_\infty\le C\sqrt d,\quad
 \|\Delta\|_4\le C d^{3/2},\quad
 \|\delta F_{\rm lin}\|_2\le C\sqrt m.                              \tag{6}
$$
Here $F_{\rm lin}$ is the untwisted linear face list. The first two bounds use the bounded matrices, (2) of AM95 and the number of rows. Each spatial basis vector is bounded entrywise by $Cl^{-3/2}$ and there are $O(m)$ of them, giving the third bound by Cauchy. Interpolation gives the fourth. The last follows by the clean quadratic action on the lift. All changed variables remain in the charts with probability tending to one, uniformly over the shifts.

We verify that the log density change differs from the Gaussian change of §2 by $o_{\mathbb P}(m)$ uniformly. First consider the ordinary Wilson action. The scaled quaternion face vector $\lambda(U_p-1)$ has linear part $F_{\rm lin}$ up to signs and orthogonal frames. In mixed faces factor out the common root link to rotate the next spatial link. Replacing the last rotation by identity costs $O(d^{-30})$ times the corresponding scaled coordinate in the linear part by assumption 2. This has negligible squared-action effect even summed over the cube, by (5)–(6). For the rest let $z$ be the scaled clean logs and temporal deviations. Taylor expansion of the products, each coordinate of bounded incidence, gives a remainder $R$ with
$$
 \|R\|_2\le C\|z\|_4^2/\lambda,\qquad
 \|\delta R\|_2\le C(\|z\|_4+\|\Delta\|_4)\|\Delta\|_4/\lambda .
$$
The squared-action error **in the change**, using the actual chord norm $O_{\mathbb P}(d^{7/2})$ from (4) and $\|z\|_4=O_{\mathbb P}(d^{15/4}\sqrt g)$, is bounded in probability order by
$$
 C\left(\frac{d^9g}{\lambda}+
         \frac{d^{35/4}\sqrt g}{\lambda}+
         \frac{d^{21/2}g}{\lambda^2}\right)=o(m).                   \tag{7}
$$
Indeed pair the old remainder with the linear shift, and its increment with the old face and linear shift, then square the increment. The smallness uses $\lambda/(d^6 J)\to\infty$. A bound on the entire action error by absolute values would be too large here.

The spatial and display Haar log factors at both points cost $O_{\mathbb P}(d^{11}g/\beta)=o(m)$ after dropping constants. For the heat factors the radial image sum of CH94 §1 in a fixed small ball has log equal, up to a constant, to $-\theta^2/(4\tau)+O(\theta^2+\tau)$, $\tau=td/\beta$. The nonzero images paired at zero give exponentially small relative error uniformly there by the mean value bound on their numerators. For scaled logs $x,y'$ in these balls,
$$
 \big|\lambda^2\operatorname{dist}(\exp(x/\lambda),\exp(y'/\lambda))^2
                 -|x-y'|^2\big|\le C(|x|+|y'|)^4/\beta .
$$
The cubic term vanishes by simultaneous inversion, an isometry. Therefore (5) on pins and (6) cost at most $O_{\mathbb P}(d^{13}g^2/\beta+d^{10}g/\beta+d^6\tau)=o(m)$ in replacing heat by its stated quadratic at both points.

Finally the auxiliary likelihood has quadratic cost at most $C\|\Delta\|_2^2/H=O(m/g)$, since the exponential on imaginary quaternions has derivative norm at most one. Its other term pairs the original ambient noises $N$ with the change of $\lambda X$ divided by $\sqrt H$. Replace that change by the imaginary shift in the **clean** tree frame transported back to the original frame. The error in the pairing is bounded by
$$
 O_{\mathbb P}(d^{7/2})\,
 O_{\mathbb P}(d^{15/4}\sqrt g/\lambda)\,C d\sqrt{m/H}
                   =O_{\mathbb P}(d^{35/4}/\lambda)=o(m)
$$
by the noise norm, derivative continuity, the maximum bound after (5) and (6). The replacement on tree links has rank at most $12\dim E$ as the shift varies and lies in a space fixed conditional on the original fields and roots, independent of $N$. This holds because the temporal alignments use only root links. The projection of $N$ has norm $O_{\mathbb P}(\sqrt m)$, so the remaining pairing is $O_{\mathbb P}(m/\sqrt g)=o(m)$. This step would fail for the ambient norm of all the noises.

## 5. Normalization and divergence

Let $p_i$ be the exact conditional density under $P_*$ given $\mathcal F$. Fix a large constant $C_1$ and restrict to $|w|,|\operatorname{mean}(\varphi)|\le C_1\sqrt m$. At a point satisfying the uniform change bound to accuracy $\eta m$, choose $C_0$ in §4 large enough to include at least half the Gaussian mass in the ball of changes. Integration on that ball gives
$$
                         p_i(w)\le 2e^{\eta m}\varphi_i(w).
$$
Only an upper bound at the sampled point is needed. Define the event by this last inequality and $\log(n_i/\varphi_i)\ge m(r_d-\eta)$, so it depends just on $\mathcal F,w_i$. Its conditional reference probability is at most $2e^{-m(r_d-2\eta)}$ by integration of $n_i$. Under $Q$ its average probability is arbitrarily near one in the limit by (2), first choosing $C_1$ sufficiently large. By the binary entropy bound the conditional marginal divergence is at least the conditional $Q$-probability of this event times $m(r_d-2\eta)-\log 2$ with a further loss at most $\log 2$ (use zero if the bound is negative). Sum over cubes by the product property of the conditional reference, then average and drop the nonnegative divergence on $\mathcal F$. In the posterior case one may retain the display divergence there. Let $C_1$ increase and $\eta$ decrease after the size limit. This proves the test. No probability lower bound on good samples under the reference and no independence of cubes under $Q$ were assumed.
