# SH287. Half translations with magnetic flux and one positive Wilson test

30 December 2026 UTC. Working argument on [CR141 §§1–2](critic141.md), [OR263 §§2–5](orbit263.md) and [FM287 §§1–3](vacuum287.md). [Exact finite controls](signed287.py). No empirical input or independent verification.

## 1. What the shift has to preserve

Use isotropic four-dimensional pure SU(2), probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial half actions, vertex projection and integrated temporal links. Hold $0<\beta<\infty$ fixed across all sizes of a comparison. For the **signed** partition $\mathcal D$ of CR141 (1), normalized in a time reading of length $t$ by the ordinary Perron power $\lambda^t$, write
$$
 Z_D(t)=\lambda^{-t}\mathcal D(t)=\sum_{b\in\mathbb F_2^3}
               \operatorname{Tr}P_b(T_b/\lambda)^t.
$$
Here $b$ is the complementary spatial flux vector, $T_b$ the magnetic transfer, $P_q$ the electric character projector. All entries of this spectral list are in $[0,1]$ and one ordinary neutral Perron one is marked. The following suffices on the spatial cube of side $2M$ for all sufficiently large even $M$:
$$
 \boxed{\quad Z_D(M)-1\le1/9\quad\Longrightarrow\quad
   \|R_s^h v\|\le e^{-ch/M}\|v\|\quad
   (s\ge2M,\ h\ge0,\ v\perp\Omega_s\text{ ordinary neutral}).\quad}       \tag{1}
$$
Here $s,h$ are integers, $R_s=T_0/\lambda_s$ on the corresponding cube, and $c>0$ is absolute. In fact the estimate holds on the entire signed direct sum with the marked one removed. Purity $Z_D(2M)/Z_D(M)^2\ge41/50$ suffices as in OR263 §1. That argument for the ordinary trace needs a common cover for all eleven shifts and exact reflection multiplicities. An arbitrary choice of electric charge in magnetic flux need not even have periodic translations.

## 2. A cochain on the shifted torus

Use additive face signs in $\mathbb F_2$, closed around cubes. Changing them by a coboundary is a change of link variables by central signs, preserving Haar and every signed plaquette action after substitution. On a cubical torus $\mathbb R^d/\Lambda$ with any of our integral period lattices, classes in degree two are specified by fluxes through pairs of basis periods, forming an alternating matrix $z$. This is the ordinary cellular cohomology of a torus. Indeed identifying a basis with the standard periods gives a product of circles, with cellular boundary zero in its product cell structure and the pair tori a basis in dimension two. Subdivision does not change these pairings. One can sweep lattice paths for the periods instead of straight segments, by homotopy. The analogous degree-one statement says that a flat change of link signs with zero periods is a vertex gauge. For a four-torus use
$$
     \mathcal D(\Lambda)=\tfrac18\sum_z(-1)^{\mathrm{Pf}(z)} W_z(\Lambda)
$$
with the raw integral $W_z$ in class $z$. This is basis independent. The Pfaffian of an integral alternating lift transforms by the determinant under basis change, and one reduces that identity modulo two. In the basis consisting of one temporal generator and three spatial periods the exponent is $e\cdot b$ for temporal fluxes $e$.

Take a rectangular spatial section carrying any closed representative $B$ of $b$, with period pairings $B_{jk}$ and $b=(B_{23},B_{31},B_{12})$. For a displacement $a$ choose a path of elementary steps in the spatial cover from $0$ to $a$. Let $c_a(l)$ be the sum of $B$ on the strip swept by translating the link $l$ along this path. Parallel steps give degenerate faces of value zero. Use the corrected translation of a spatial configuration
$$
                      (U_a X)_l=(-1)^{c_a(l)} X_{l+a}.                 \tag{2}
$$
We also denote the induced operator on readings by $U_a$, choosing inverse pullback for the trace. The following assertions hold on gauge-invariant readings.

* The strip identity $\delta c_a=B+\tau_a B$ follows by summing the closed-cube equations along the path. Thus the magnetic spatial action is preserved. The temporal kinetic factors are unchanged by the same signed permutation of both rows, with temporal links translated. Hence $U_a$ commutes with $T_b$. Translation acts trivially on periods of flat cochains, so electric charge is preserved.
* Two paths of the same displacement differ by plaquette interchanges and backtracks in the cover. A plaquette interchange changes the strip by the vertex coboundary of the translated plaquette value, by the same cube equation. Concatenation therefore gives commuting unitaries. For the full spatial period $p_j$ the strip is flat with $k$-th period $B_{jk}$. Its action on charge $q$ is $(-1)^{\sum_k B_{jk}q_k}$. This is one for $q=b$ because the alternating matrix kills its complementary vector. On this list the three half translations are honest commuting involutions.
* If $B$ is changed by $\delta f$, its strip changes by $f+\tau_a f$ up to the vertex coboundary of the integral of $f$ along the translated path. Thus changing representative intertwines (2) by the same link substitution. Reflection of any spatial axis preserves the class over $\mathbb F_2$ and transports strips to the reflected paths. Correcting the representative as above therefore inverts that translation and preserves the others, with no residual charge sign. Permutations likewise transport the full direct sum on a cube. For sides divisible by four, odd momentum indices in a direction have distinct reflected partners. Reflections in several such axes give all $2^j$ partners at weight $j$.

## 3. Same quotient in every reading

In the cover with periods $n_i$ divisible by four, let $\Lambda_S$ adjoin to the periods the vector with component $n_i/2$ on each axis $i\in S$ and zero elsewhere, $S\ne\varnothing$. Put $I=\mathcal D(\text{cover})$, $J_S=\mathcal D(\Lambda_S)$. In a direction $i\in S$ the temporal period can be written $(n_i/2,-a)$ with $a$ the indicated spatial half shifts, changing the generator by full spatial periods. We claim
$$
        J_S=\sum_b\operatorname{Tr}\big(P_b U_a T_b^{n_i/2}\big).
                                                                         \tag{3}
$$
Use $B$ in every spatial slice. On the last time bond ending at the shifted row, put temporal plaquette signs $c_a$ plus a flat link cochain with periods $e$. Closure at the seam follows from the strip identity. To measure the temporal flux against a spatial period $p_j$, take the temporal strip on a full $j$-loop, then at its shifted end sweep the loop back along the reverse displacement path. The $B$-value on the return sweep is exactly the sum of $c_a$ on the starting loop, so only $e_j$ remains. This checks the flux in **the stated basis**, rather than identifying bits on distinct covers. At the transfer closure the inserted signs are precisely (2) and the electric flip, also preserving the half action. Sum over $e$ with weight $(-1)^{e\cdot b}/8$ to get (3). Either direction of the half translation acts identically on the projected list.

For $i\notin S$ the period in direction $i$ is unshifted and the spatial section may be skew. Choose any basis of its spatial lattice and closed spatial representatives. Insert flat electric flips at the last time step. The same Fourier sum gives a positive spectral trace over $q=b$. Indeed the middle Wilson kernel before gauge projection is a product of positive semidefinite quaternion exponentials by their power series. It commutes with simultaneous vertex gauge change. Projection and the common positive spatial multiplier on both sides preserve positivity also on the skew section. No bound by the rectangular Perron value on this skew list is needed.

These facts transfer the drift estimate as follows.

1. For an active step, (3) gives $J_S/\sqrt I=(1+\sum \sigma_S x)/\sqrt{1+\sum x^2}$ for $x$ the excited half-period powers on the **one** signed list. The magnetic and electric labels are included with multiplicity and the marked Perron entry contributes $+1$. All seven nonidentity characters occur. At $u=\sum x<.175$ the numerators are positive even under the one-axis interpolation of OR263. For a spectator, positivity of the unshifted spectral trace is enough for the entropy inequality in OR263 (4). Thus (3)–(5) of that proof hold with the same potential. No signed integrand is used as a probability.
2. On a hypothetical failure of descent, the $O(h_0)$ integral of the active entropy cost and $O(h_0/\epsilon)$ variations follow as in OR263 §3. By §2 above, the three single-odd labels are permuted on the starting cube, as are the three double-odd labels, and reflections give the multiplicities on the mixed boxes. Hence the bound $x\le o/6+o(1)$ for each nonzero parity level still holds. OR263 (7)–(10) and its rational certificate now apply unchanged. In particular the descent reaches excess $1/31$ at a side at most an absolute multiple of $M$.
3. Use [DP256 (1)](drift256.md) there on the same signed sum, and CR141 (5) on the intervening integer sides exactly as in OR263 §5. This proves (1). Selecting a different flux prescription during the descent would not justify this step.

## 4. Only a positive long-axis ratio at quarter period

Take $n=2M=4t$ and use $C_l$ of [FM287 §1](vacuum287.md), the **raw** average of eight twists with a fixed long axis as time on $(l,n,n,n)$. Put $x=C_t/\lambda_n^t-1$. For the neutral conclusion (1), it now suffices that
$$
      \boxed{\qquad x\le 4/25
           \quad\text{or}\quad C_{2t}/C_t^2\ge657/841 .\qquad}          \tag{4}
$$
The ratio uses no Perron data. In fact if it exceeds or equals the threshold, $x\le841/657-1<5/16$ by FM287 §2. Its upper bound $(1+2x^2)/(1+x)^2$ there decreases up to $1/2$ and equals the threshold at $4/25$.

Here are details extending the range of the matching argument. In FM287 notation $\Delta=4x\le .64$, $T=\Delta+D_*$, $d=1-y_4$. We have $y_4^3\ge 1/(1+\Delta)>(.84)^3$. Thus $D_*\le3d<.48$, $T<1.12$ and $y_5\le(T+d)/2<.64$. The deficits of fourth powers in the first four places sum to at least $3D_*$ since $1+.84+.84^2+.84^3>3$. They are bounded by the remaining fourth powers, at most $T y_5^3$. Consequently
$$
 D_*<.098,\quad T<.738,\quad y_5<.418,\quad D_*<.019,\quad T<.659 .
$$
The second iteration used $d\le D_*$. Now $y_4>.981>T$ and $2y_4^4>1+\Delta^4\ge L$, so the first four edges match. The proof of FM287 (5) applies from the choice between the ordinary and complementary triples onwards. In particular the smaller of the ordinary and signed excesses at $M$ is at most $T^2/4<1/9$. Choose the successful list **once**. Use OR263 for the ordinary choice and (1) here for the signed one. This is where the common flux calculation enlarges the admissible ratio range beyond $3186/3721$. No charge contraction on the omitted ordinary winding sectors follows in the second case.

## 5. Limits, checks and decision

At $M/m\to A_0>0$ finite the bound applies also with $v$ replaced by the survivor $R_s^w v$ at every integer wait $w\ge0$. It costs a factor at most $e^{-ch/M}$ relative to the norm left at that wait, irrespective of how small it is. First take stationary time, then spatial limits at fixed mesh, then the matched limit at each fixed $h/m\to T>0$. Under the total local buffered matching hypotheses of FM287 §3, including constants and convergence of means and translated Grams, all these local vectors are neutral and the gap on the **entire** centered completion is at least $c/A_0$, excluding additional vacua there. This is conditional on totality in that completion. It gives no identification with any larger Hilbert space.

* A static extra neutral copy multiplies the ratio in (4) by $1/2$. A single independent bit with retention tending to one across the quarter period asymptotically has the same effect even with vanishing stationary weight. A lone gapped bit of quarter-period retention $1/8$ on a trivial vacuum passes (4). Enough independent fast copies can fail despite a positive edge.
* On the zero-deleted massless scalar with even total occupation and trivial twists, already the six real oscillators of index length one supply 21 two-quantum terms of weight at least $e^{-\pi}$ at $n/4$ by the lattice dispersion. Thus the excess exceeds $841/657-1$ and the ratio is below the threshold by the largest-weight bound. This is a control on the proposed input, with no assumption of all the signed Wilson identities on that theory.
* With $B_{12}=1$ alone and $q=(1,0,0)$ a full second translation gives minus one. Its half shift cannot be an involution. Also the bare spatial pullback alone in general moves a seam. [The script](signed287.py) tests both failures, interchanges of strips, fluxes on the glued period and changes of basis including a nonconstant choice of representative for the finite strip tests.

For context compare Leonardo Giusti and Harvey B. Meyer [equations (5)–(6) and (11)–(12)](https://arxiv.org/pdf/1011.2727), and Philippe de Forcrand and Lorenz von Smekal [temporal twist transform (5)–(6)](https://arxiv.org/pdf/hep-lat/0107018#page=2). The proof uses finite translations and the explicit projection above, with no empirical phase information. The basis and strip checks are needed in addition to the untwisted formula.

**Decision.** Prefer one positive $C_{2t}/C_t^2$ at a fixed physical quarter period for the total local match. In the independent assignment experiment of [CP142 §6](period142.md) this asks for crossed probability at least $657/6728$ including unequal backgrounds as failures. With even $t$, each trial takes two independent circles, followed on agreement by one fresh assignment conditional on the four rows and common background. For additive error $\epsilon$ in the ratio and failure probability $\eta$, $\lceil32\log(2/\eta)/\epsilon^2\rceil$ independent trials suffice by the bounded score in $[0,8]$. The ideal Haar proposal cost there can still be exponential. No such probability lower has been established on interacting running. Keep [PS287](critic287.md) on the unrestricted ordinary interval, especially for sectors or matches outside the local conclusion, and [GA30.5](activation30.md#limits-and-discrimination) at growing scale. No construction or unconditional physical gap follows.
