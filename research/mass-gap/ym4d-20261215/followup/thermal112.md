# TD112. An exponential obstruction on the ordinary thermal diagonal

Working argument, 20 December 2026 UTC, OpenAI GPT-6.3 Astra max. Inputs at 416677b8f5d21ca9116ceb839717340d97e7c5b9. No independent verification. Use ordinary isotropic Wilson SU(2), Haar probability, action per face $\beta(1-\operatorname{Re}U_p)$ in quaternion notation. This addresses **averaging EO111 (7a)** on true thermal rows. The long-time upper of RL111 (2) remains a separate question.

## 1. Statement

Use the gauge-integrated one-step transfer $T$ with spatial half weights, $V=n^3$, $B\ge4$ even and $P$ the full ordinary period-$B$ Wilson law. Its time-zero spatial row $z$ has density $T^B(z,z)/\operatorname{Tr}T^B$. Take large $n,\beta$ with $\log\beta\le BV$, in particular the entire calibration interval of RL111 (1). Put
$$
 L_U(z)=\frac{T(z,U)^2}{T^2(z,z)},\qquad
 \rho(z)=\int L_U(z)\,d\sigma(U),\qquad Z_\sigma=E_P\rho ,
$$
with $\sigma$ a probability on rows independent of $z$. Here $T(z,U)^2$ is an ordinary square. There is an absolute $c>0$ such that for any $\sigma$ supported on at most $\exp(cV)$ points,
$$
 \boxed{\qquad E_P\sqrt{\rho}\ \le\ e^{-cV}\big(1+\sqrt{Z_\sigma}\big).\qquad} \tag{1}
$$
Constants can decrease between displays. In particular if $Z_\sigma\le e^{c V/2}$ then $\rho\le e^{-cV/2}$ except on a set of $P$-probability at most $2e^{-cV/2}$. If $Z_\sigma$ is larger, the mean already overshoots exponentially. These conclusions exclude even $o(1)$ thermal mean absolute relative error. They concern positive **two-step quadrature**, including its arbitrarily weighted averages over a short list of curves at the mesh cost in §4. They give no upper on the long-time integral of the square root of the pair density.

## 2. The derivative on the true two-step bridge

Let $S$ be spatial action without $\beta$. For row gauges $a,b$ define
$$
 \Delta_a(z,U)=\sum_{e=xy}(1-z_e\cdot a_x U_e a_y^{-1}),\quad
 H_z(U,a,b)=\beta[S(U)+\Delta_a+\Delta_b],\quad
 D_z=\int e^{-H_z}\,dU\,da\,db .
$$
Write $\mu_z$ for this normalized bridge and $\mu_{z,U}$ for its conditional gauges at fixed $U$. The spatial weight of $z$ cancels in $L_U=\int e^{-H_z}da\,db/D_z$. No pin has been given to either temporal gauge.

In each of $J\ge c_0 V$ separated translates of a fixed spatial cube take six disjoint spatial 12-faces $p_i$ based along the third axis, at heights $0,3,6,9,12,15$ relative to the first base. Make the cube sufficiently large for the two spatial difference stencils below, the fixed paths and all incident plaquettes. Leave gaps such that no plaquette meets the varied links of two cubes. In each cube transport all spatial links and faces to a fixed root by fixed paths inside it, using the same convention separately for $z$ and $U$. Paths to the bases of the six faces use just axis three. Let $F_p(x)$ denote $\sqrt\beta$ times the imaginary part of the transported plaquette of row $x$. With spatial cochains, $d$ the lattice exterior difference, $d^*$ its counting adjoint and $e_i$ the unit 2-form at $p_i$, set
$$
 M=dd^*+2I,\quad F_i(x)=F_{p_i}(x),\quad
 Y_i(x)=\langle M e_i,F_\cdot(x)\rangle,\qquad q_i=d^* M e_i .
$$
Collect the six columns in $3\times6$ matrices $F,Y$. Write $D_{x,h}$ for the three derivatives varying the spatial row $x$ by left multiplication in the three root colors separately with edge weights $h$. Thus on an edge starting at $v$ use the generator $h_e G_v(x)^{-1} b_j G_v(x)$ for color $b_j$, where $G_v$ is the path product from root to $v$. All these fields have bounded divergence since the stencils and paths are fixed. Set
$$
 C=\operatorname{Ad}(a_o)+\operatorname{Ad}(b_o),\qquad
 A(z)=E_{\mu_z}CC^t
$$
at the cube root $o$. This $C$ is constant under the spatial variations. Both matrices are common to all six columns of this cube. We have $0\le A\le4I$ and $\operatorname{tr}A\ge4$ because a relative rotation in three dimensions has an invariant axis.

The following two local identities have a common error bound. With $\mathcal H$ the sum of the **scaled** action costs of the spatial and temporal faces in a fixed enlargement of the cube in these two layers,
$$
 \begin{aligned}
 \beta^{-1/2}D_{U,d^*e_i}H_z
   &=Y_i(U)-C^t F_i(z)+O(\mathcal H/\sqrt\beta),\\
 \beta^{-1/2}D_{z,q_i}H_z
   &=2Y_i(z)-C Y_i(U)+O(\mathcal H/\sqrt\beta).
 \end{aligned}                                                       \tag{2}
$$
To check the expansions freeze the frames at the current configuration, then differentiate the original action. In these frames every needed spatial link differs from identity by at most $C_1\sqrt{\mathcal H/\beta}$, since its loop is filled by a bounded number of local plaquettes. Each transported temporal link $G_v(z)a_vG_v(U)^{-1}$ differs from $a_o$ by the same bound, by the temporal plaquettes along its path. Likewise for $b$. Taylor remainders in the first derivatives scaled by $\sqrt\beta$ are bounded by $C_2\mathcal H/\sqrt\beta$, also for large deviations by boundedness. Write $X_e(x)$ for the scaled imaginary spatial link in the frozen frame. To first order a positive spatial face is $(dX)_p$. The spatial variation in weight $h$ pairs $dh$ with $F_\cdot$. The $a$ temporal variation in $z$ pairs $h$ with $X(z)-\operatorname{Ad}(a_o)X(U)$ plus a vertex gradient from the temporal-link differences. That gradient vanishes in the pairing since $h$ is a spatial codifferential. Reverse $a$ for the $U$ variation. Thus $h=d^*e_i$ contributes $F_i$ and $h=q_i$ contributes $Y_i$ in the temporal terms. Only the first line contains a spatial action of the varied row. This proves (2).

Integrate the first line by parts under $\mu_z$, multiplying by $C$, with the bounded divergence term divided by $\sqrt\beta$. Then
$$
 E_{\mu_z} C Y_i(U)=A(z) F_i(z)+O((1+E_{\mu_z}\mathcal H)/\sqrt\beta).
$$
Differentiating the numerator and denominator of the actual ratio and using the second line of (2) cancels $2Y_i(z)$. It gives
$$
 \beta^{-1/2}D_{z,q_i}\log L_U
 =E_{\mu_{z,U}} C Y_i(U)-A(z)F_i(z)
 +O\left(\frac{1+ E_{\mu_z}\mathcal H+E_{\mu_{z,U}}\mathcal H}{\sqrt\beta}\right).              \tag{3}
$$
Both expectations use the same observed row. In particular the matrix $A$ remains inside the thermal average.


## 3. A fixed node cannot have substantial normalized overlap

Fix $U$ and put $m_U=E_P\sqrt{L_U}$, $Z_U=E_P L_U$, $dQ=dP\sqrt{L_U}/m_U$. We show for some absolute $\epsilon>0$
$$
 m_U\le e^{-\epsilon V}(1+\sqrt{Z_U}).                              \tag{4}
$$
Suppose the reverse strict inequality holds. Then
$$
 D(Q\Vert P)\le \log E_P(dQ/dP)^2=\log(Z_U/m_U^2)\le 2\epsilon V,\qquad
 m_U>e^{-\epsilon V},                                               \tag{5}
$$
by Jensen. This is a tilt of the whole original $B$ circle by a function of its ordinary row.

We first bound the averaged error in (3). The one-face bound CP110 (2) gives $E_P H_p\le C$ for each spatial or temporal face, where $H_p=\beta(1-\operatorname{Re}U_p)$, since $\log\beta\le BV$. We also have $E_Q \beta S(z)\le C V$. Indeed, weakening all spatial faces of row zero to half coupling yields
$$
 E_P e^{\beta S(z)/2}
 \le [Z_{\rm full}(\beta/2)/Z_{\rm full}(\beta)]^{1/B}
 \le e^{C V}.
$$
For the first inequality put the row multiplier between two square roots of the ordinary transfer and use Schatten Hölder with the $B-1$ other transfers. Replicating this multiplier at every time still weakens fewer faces than the full change. The second inequality is the tree estimate of CP110 §2. Apply the entropy inequality from (5).

Restrict $U'$ to radius $\beta^{-1/2}$ around $z$ linkwise, and both gauges to that radius about identity at each vertex. Product Haar volumes and the product Lipschitz inequality give
$$
 -\log D_z \le D_0(z)=C[V\log(2\beta)+\beta S(z)].
$$
Consequently $\mu_z(H_z>D_0+t)\le e^{-t}$, and
$$
 L_U\,\mu_{z,U}(H_z>D_0+t)\le e^{-t}.
$$
For the latter, the gauge volume is at most one at fixed $U$. Thus the second posterior, averaged against $Q$, has this tail at most $\min(1,e^{-t/2}/m_U)$ by $\sqrt L\,p\le\sqrt{Lp}$ for $0\le p\le1$. Integration, (5) and bounded overlap of the enlarged cubes show that the expectation under $Q$ of the sum of the absolute errors in (3), divided by $J$, is
$$
                         O(\log(2\beta)/\sqrt\beta).                \tag{6}
$$
This argument does not impose a typical-field hypothesis at the specified node $U$.

In each cube fix a rank-three orthogonal projection $\Pi$ in $\mathbb R^6$ with range in $\ker Y(U)$, possible for every fixed node. Use a smooth cutoff $\chi$ in $[0,1]$ of the total scaled action $H_{\rm loc}$ on a fixed list of **original $B$-circle faces**. Include all faces incident to the edges supporting $q_i$ at time zero and all six marked faces. Take $\chi=1$ at $H_{\rm loc}\le K$ and zero at $H_{\rm loc}\ge2K$ for a fixed large $K$. Define
$$
 \Psi_i=\chi(F(z)\Pi)_i,\qquad
 \mathcal B=\frac1{\sqrt\beta}\sum_{i,j}
 \big\{\operatorname{div}(\Psi_{ij}D_{z,q_i,j})
             -\Psi_{ij}D_{z,q_i,j} H_{\rm full}\big\},
 \quad H_{\rm full}=\sum_{p\text{ on }B\text{ circle}}H_p .
$$
Here $\Psi_{ij}$ is color $j$ of column $i$, and $D_{z,q_i,j}$ is the corresponding scalar vector field. All functions $\mathcal B$ are bounded by $C_K$. Indeed $|F_p|\le\sqrt{2H_p}$, $|D F_p|\le C\sqrt\beta$ on fixed paths, and $|D H_p|/\sqrt\beta\le C\sqrt{H_p}$ on every incident face. The same last estimate applies when differentiating the cutoff. No derivative of a temporal bridge posterior occurs in $\mathcal B$. The cutoff is only in this test.

Here are the two consequences of (5) used below. Choose disjoint sets of raw links large enough to contain the functions of the original circle used in each cube, separated so no original plaquette meets two sets. Conditional on all other links these sets are independent under $P$. By the entropy chain rule and nonnegativity of the extra dependence entropy, the sum of their conditional marginal entropies under $Q$ relative to those product factors, averaged over the $Q$ exterior, is at most $D(Q\Vert P)$. Thus replacing all the conditional marginals one at a time in an average of bounded single-cube tests costs at most $C\|\text{test}\|_\infty\sqrt{\epsilon V/J}$ by Pinsker and Cauchy. Under each conditional $P$ factor the mean of $\mathcal B$ is zero by Haar integration by parts. This yields
$$
                \left|J^{-1}\sum E_Q\mathcal B\right|\le C_K\sqrt\epsilon.       \tag{7}
$$
For the cutoff itself one must also control **the exterior distribution**. Include, for every cube, all links appearing in $H_{\rm loc}$ in the sets above and integrate conditional on the rest. A direct way to obtain the needed $Q$ tail, without assuming a uniform conditional energy bound, is to weaken all the marked faces simultaneously. For each orientation the replication proof of RP111 (5) applies to any set of that orientation, including temporal faces, by first using the in-plane directions. With at most six orientations, ordinary Hölder gives
$$
 E_P\exp\left(\tfrac1{12}\sum_{\rm cubes}H_{\rm loc}\right)
              \le \exp(CJ)
$$
since no face is counted twice and there are a bounded number per cube. Equivalently one can weaken complete spatial and temporal strips of the bounded number of time layers involved and replicate each layer in time. The entropy inequality gives $J^{-1}\sum E_Q H_{\rm loc}\le C$ for $\epsilon\le1$. Choose $K$ so the mean frequency $Q(H_{\rm loc}>K)$ is at most $1/8$.

For rank, choose one axis-one edge in each marked face. These six edges are pairwise noncofacial, are absent from the axis-three paths and do not affect the other five marked faces. The same holds between cubes. Conditional on every other raw link, these selected edges under $P$ are independent, each with a quaternion density $\exp(a\cdot x)/\int\exp(a\cdot x')dx'$ with $|a|\le6\beta$. Its supremum is at most $C\beta^{3/2}$ by CP110 §3. The matrix $F(z)$ on the ball $\|F\|_F^2\le 2K$ therefore has uniformly bounded conditional Lebesgue density there. In each column the change from the free edge to its transported plaquette preserves Haar, and the two inverse branches of scaled imaginary part have Jacobian bounded by $C\beta^{-3/2}$ there for large $\beta$. For every fixed $\Pi$ of rank three the volume inside this ball where $\lambda_{\min}(F\Pi F^t)<a_0$ tends to zero as $a_0\downarrow0$, uniformly in $\Pi$ by right orthogonal invariance of volume. The limiting singular variety has measure zero by the ordinary determinant polynomial on three columns. Choose $a_0>0$ so the conditional probability under $P$ is below $1/8$. Apply the conditional entropy argument again, this time with the six free links per cube as one set. The $Q$ average of these probabilities is at most $1/8+C\sqrt\epsilon$. The implication $H_{\rm loc}\le K\Rightarrow\|F\|_F^2\le2K$ now yields
$$
 J^{-1}\sum E_Q\big[\chi\,\operatorname{tr}(A F\Pi F^t)\big]\ge 2a_0                 \tag{8}
$$
for sufficiently small $\epsilon$, since on the good event $\operatorname{tr}A\ge4$ and the contraction is nonnegative everywhere.

Finally integration by parts under $Q$ gives
$$
 E_Q\mathcal B
  =-\tfrac12 E_Q\sum_i\Psi_i\cdot\beta^{-1/2} D_{z,q_i}\log L_U .
$$
The first term on the right of (3) vanishes in this contraction since $Y(U)\Pi=0$. The second contributes **plus** one half of the term in (8). The other terms cost $O_K(\log(2\beta)/\sqrt\beta)$ on average by (6). Choose $\epsilon$ sufficiently small after $K,a_0$ and then $\beta$ large. This contradicts (7), proving (4).

## 4. Cost, limits and tests

For $k$ nodes with weights $w_j$ apply $\sqrt{\sum w_j L_j}\le\sum \sqrt{w_j L_j}$ and Cauchy to (4). The result is $E_P\sqrt\rho\le\sqrt k\,e^{-\epsilon V}(1+\sqrt{Z_\sigma})$. This proves (1) after decreasing $c$. Markov gives the exceptional-set estimate in §1. For a probability on a continuous family one can first collapse each cell of a covering to a node. A radius $c_1/(\beta V)$ in the maximum link distance suffices for log error at most one in $L_U$ uniformly in $z$, by its six face incidences per varied link and positivity of the gauge integrations. Fixing an arbitrary tree representative or transferring each node separately by a gauge leaves $L_U$ unchanged. For $L$ angular orbits driven by $b$ circles of coefficient bound $D\ge1$ as in EO111 §§1–2, the Hölder bound there gives a sufficient covering count
$$
                  L\, [C bD(\beta V)^3]^b .
$$
Thus even a **thermal mean absolute relative** two-step comparison requires the logarithm of this count to be $\gtrsim V$. At $n=m^{12}$, $\log\beta=O(\log m)$, this excludes a single polynomial-frequency scalar and, for polynomial $D,b$, $\log L=o(V)$, it requires $b\gtrsim V/\log m$. The working EO111 orbit of frequency $K^{d-1}$ is not excluded. The uniform cube bound of EO111 (7b) was stronger in bandwidth and used worst-case rows. Here if $Z_\sigma$ is bounded, the thermal error $E_P|1-\rho|=1+Z_\sigma-2E_P\min(1,\rho)$ is within $O(e^{-cV})$ of its maximum at that mean. A scalar equality for the integrated trace alone would still permit the compensating overshoot.

The endpoint of this obstruction is the **two-step** comparison before taking large powers. The true paired integral at $2h=B$ in round 111 (2) has a different time separation. Neither (3) nor its projection argument identifies a surviving local response in that long bridge. For example a hidden sign of physical energy $S^{-2}$ would multiply the actual purity at physical length $\tau=B/m$ by $(1+e^{-2\tau/S^2})/(1+e^{-\tau/S^2})^2\to1/2$. A tensor of $\lfloor S^3\rfloor$ fixed-rate signs of energy $\mu$ gives log reciprocal purity $\sim 2 S^3 e^{-\tau\mu}$ for $\tau\to\infty$, tending to zero at $C_*\mu>3$ if $\tau\sim C_*\log S$. For the massless Bose control of GA30, each of order $(S/\tau)^3$ nonzero modes below $\tau^{-1}$ gives log reciprocal purity at least $\log[(1+e^{-1})/(1-e^{-1})]$. These controls are outside Wilson theory. Only a test retaining the long bridge can discriminate them. The thermal obstruction removes one proposed inexpensive approximation and does not prove or refute RL111 (2).

[Finite checks](thermal112.py) exercise local signs, gauge covariance, the common rotation and the distinction between typical errors and mean compensation. They supply no asymptotic premise.


## 5. Moving anchors and the true conditional thermal diagonal

Two extensions allow information before the test. They use different conditioning hypotheses.

**A pilot outside the varied cubes.** In each separated cube of §2 reserve a fixed set of raw time-zero spatial links. Include every link in the support of all the $q_i$, all links of the six marked faces, and the spatial paths and stencils entering the fields. One can take every time-zero spatial link in a slightly enlarged cube, with the spacing increased to ensure no plaquette meets two reserved sets. Keep $J\ge c_0 V$ with a fixed $c_0>0$. Let $\mathcal E$ be generated by all the remaining raw links of the original circle, including all temporal links and all other time rows. A pilot may be any function of $\mathcal E$ or of less information. Randomness independent of the original circle can also be included. Thus even the two neighboring physical rows can be used. Earlier labels are allowed when measurable there. Dependence on the reserved links through an address, a derivative coefficient or a changed gauge needs its own argument.

Allow a node $U$ and a nonnegative weight $w$ to be functions of the pilot. For $E_P w<\infty$ we have
$$
 E_P\sqrt{w L_U}\le e^{-\epsilon V}
            \big(\sqrt{E_P w}+\sqrt{E_P w L_U}\big).               \tag{9}
$$
Indeed suppose the left side $m$ is larger. Tilt $P$ by $\sqrt{w L_U}/m$. Then the entropy in (5) is bounded by $\log(E_P wL_U/m^2)\le2\epsilon V$, and the second posterior tail in (6) by $e^{-t/2}\sqrt{E_P w}/m$. The proof needs no global regularity of the pilot. Conditional on $\mathcal E$ the original reserved sets are independent under $P$ and the projections are fixed. For the first conditional entropy comparison in (7), each $\mathcal B$ depends only on its own reserved set and $\mathcal E$. The fields in its divergence vary only reserved links, so its conditional $P$ mean is zero. In the second comparison, all but the six selected edges per cube are conditioned on. This still fixes the pilot. The cutoff tail continues to use the **unconditional** entropy bound. In (3) and the final integration by parts neither $w$ nor $U$ is differentiated, by conditioning on $\mathcal E$ first. A measurable choice of rank-three projection is available by projecting the standard basis onto the kernel and applying Gram–Schmidt in order, skipping zeros. This proves (9). Summing as in §4 gives (1) even for an adaptively placed positive list, if the weights sum to one at each pilot. The error is averaged over the joint pilot and true row, with no assertion at every pilot value.

A consequence for **arbitrary** pilot predictions uses no bound on list length. Let $\nu_z(dU)=L_U(z)dU$ be the marginal midpoint law of the auxiliary two-step return at $z$, and let $\tau_{\mathcal E}$ be any probability kernel guessed from the pilot. Write $\operatorname{Aff}(\nu,\tau)=\int\sqrt{d\nu\,d\tau}$ for the Hellinger affinity. Then
$$
 E_P\operatorname{Aff}(\nu_z,\tau_{\mathcal E})\le e^{-\epsilon V}. \tag{10}
$$
To see this, write $g_{\mathcal E}(U)$ for the density of the absolutely continuous part of the guess relative to Haar. The singular part has zero overlap. With reference law $P(dX)\tau_{\mathcal E}(dU)$ on the whole original configuration $X$ and the guessed node, tilt by $\sqrt{L_U(z)/g_{\mathcal E}(U)}/m$ on its absolutely continuous part and by zero elsewhere. Here $m$ is the left side of (10), assumed greater than $e^{-\epsilon V}$. The squared unnormalized tilt integrates to at most $E_P\int L_U(z)dU=1$, giving entropy at most $2\epsilon V$. Its marginal on $X$ obeys the same entropy upper relative to $P$. The second posterior tail in (6) costs at most $e^{-t/2}/m$ since $\int\sqrt{g_{\mathcal E}}\,dU\le1$. Under the reference, conditioning on the pilot exterior and also $U$ preserves exactly the original independent conditional factors on the reserved sets. Thus (7)–(8) and the last integration by parts apply without differentiating the guess. This is the same contradiction. The reference density and singular restriction can equivalently be taken from the Lebesgue decomposition of the joint law of exterior and guess relative to the exterior law times Haar.

In particular except on pilot-row pairs of probability $e^{-\epsilon V/2}$ or less, the affinity is at most $e^{-\epsilon V/2}$. Under the **true** extension $P(dX)\nu_z(dU)$ take the guess equal to the true pilot conditional law of $U$. Then $I(U;z\mid\mathcal E)\ge 2\epsilon V$ by $D(\nu\Vert\tau)\ge-2\log\operatorname{Aff}(\nu,\tau)$ and Jensen. The midpoint $U$ is drawn anew from the two-step return. It is not a physical neighbor already known to the pilot.

**Prescribing all scalar outputs.** Independently of the pilot extension, fix any simultaneous output $y$ of EO111 §1 at the stated radix. Use $2h=B$ in EO111 (8) and the true scalar pair density there. Normalizing its pointwise root on the diagonal gives the scalar probability
$$
 p_y(t)\,dt=\frac{W(t,t)\,dt}{\operatorname{Tr}W}
    =\frac{T^B(X_y(t),X_y(t))\,dt}{\int T^B(X_y(u),X_y(u))\,du}.
$$
For any fixed $\sigma,\tau$, possibly chosen after knowing $y$, (1) with its node-count hypothesis and (10) for the fixed guess $\tau$ hold with $z=X_y(t)$ under $p_y$, after reducing the constants. Indeed for the comparison with the ordinary thermal row use EO111's coupling of the base-$K$ digits to a product Haar tree representative. Per unit motion of one link of $z$ the log of $T^B(z,z)$ changes by at most $6\beta$. The same holds for $T(z,U)^2$ and $T^2(z,z)$ separately. Thus the products of $T^B(z,z)$ with $1,\rho,\sqrt\rho$ or $\operatorname{Aff}(\nu_z,\tau)$ have log variations bounded by $18\beta$ per link, by positivity of integration, treating identically zero overlap separately. These functions are invariant under independent endpoint gauges of $z$. The digit coupling therefore compares each integral to its full Haar value within $\exp(\pm C\beta d K^{-1/3})$, where $d$ is EO111's angular dimension. At the radix there this is bounded by an absolute constant, absorbed by the exponential margins. This compares **ordinary normalized diagonal averages**, with no likelihood cost for selecting $y$. It does not combine arbitrary pilot dependence on the reserved row with this quadrature argument.

In both tests the proposed short replacement is being evaluated against a long-period anchor. The estimate controls neither $\operatorname{Tr}W$ itself nor the actual bridge of length $B$ by a two-step bridge. In particular it does not permit discarding the earlier posterior in SI111 (12).


**Sampling consequence of (10).** Suppose $N$ proposed rows $U_j$ have, conditional on the entire original configuration, respective probability densities $g_j>0$ depending only on the allowed pilot. No independence between these proposals is required. The importance average $H=N^{-1}\sum_j L_{U_j}(z)/g_j(U_j)$ then has conditional mean one. But $E\sqrt H\le \sqrt N e^{-\epsilon V}$ by subadditivity and (10). In particular $EH^2\ge e^{2\epsilon V}/N$ by $1=EH\le(E\sqrt H)^{2/3}(EH^2)^{1/3}$. For $N\le e^{\epsilon V/2}$ the probability of $H>e^{-\epsilon V/2}$ is at most $e^{-\epsilon V/2}$. This obstruction is about the two-step proposal and does not apply to the moving tilted laws of [TS112](tensor112.md).
