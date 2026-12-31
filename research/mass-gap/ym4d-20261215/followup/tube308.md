# EQ308. A common transport for a filled Wilson tube

31 December 2026 UTC. Working argument given [RC307 (1)](reciprocal307.md), [TA305 §§1–3](arms305.md), [DB305 §5](dense305.md) and their named inputs including [PR176i (1)](perimeter176i.md) and [W10](ward10.md). [Finite challenges](tube308.py). Same-family derivations and line-by-line criticism only. No empirical premise or independent verification.

## 1. After an adjacent strip has already been seen

Use stationary time first at fixed periodic spatial side $s$ for isotropic pure four-dimensional Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr} U_f/2)$ once per positive face. Use both spatial half weights and integrated temporal links in $T$, $P=\Omega^{-1}(T/\|T\|)\Omega$ with positive unit Perron vector, $\pi=\Omega^2\,dX$. Retain temporal links in Gibbs calculations. Set $R=\lfloor\beta^{2/7}\rfloor$, $d=64R$ for sufficiently large $\beta$.

On row zero take the product of a longitudinal interval of $n\ge1$ edges with a connected nearest-neighbor graph on $p\ge2$ sites of the transverse spatial plane. Observe **all** links of this product, including transverse cycles in every column. Denote the observation by $B$. Use an embedded product, $s\ge200R+2n+4p$. For any real unit $v$ in $L^2(\pi)$ at time $-M$, $M\ge d$, and any adaptive order disclosing these links using just replies and independent randomness, write $\Delta_l$ for the successive changes in the conditional expectation of $v$. Then
$$
 \boxed{\quad
 E\sum_l|\Delta_l|^2\ \le\
 \sup_{E F(B)=0,\ \|F(B)\|_2=1}\|P^dF(B)\|_2^2
 \ \le\ C n\left(p^5\beta^{-6/7}+p^{11}/\beta\right).
 \quad}                                                             \tag{1}
$$
For three collinear sites one may disclose a whole strip first and charge just the additional questions on the adjacent strip sharing its middle rail. This bounds the **mean** over the previous strip, even against $P^u f/\|P^u f\|_2$ for arbitrary integer $u\ge0$ with positive denominator. It does not condition on the neighboring time copy in [PA307](paired307.md), uniformly bound a specified prefix, or allow source interleaving. At inverse spacing $m\to\infty$, $\beta\asymp\log m$, $M/m\to A>0$, $s\ge2M$ with the size condition, the right side vanishes for fixed cross section and $n=o(\beta^{6/7})$, or e.g. $p\le\beta^{1/42}$ and $n=o(\beta^{31/42})$.

The first inequality is martingale orthogonality, duality and contraction as in [RL307 §1](critic307.md). We may take $p\le\beta^{1/11}$, $n\le\beta/p^{11}$ since otherwise contraction suffices. Write $\|\cdot\|_q$ below for the norm under the unnormalized weight $w=g(X_{-d})h(X_d)$ for arbitrary nonnegative row units. Its mass is at most one. Constants may depend on a fixed moment order, never on the graph. Leave free all links internal to the union of spacetime cubes of radius $10R$ about the graph vertices. The remaining links form the exterior. We estimate conditional laws in this exterior with the weight still outside the conditional expectation.

## 2. One choice cancels all long rotations

Choose a transverse root $0$ and a spanning tree. The observation tree consists of the longitudinal root rail and that transverse tree in each column. Let $G_b$ be the root rail to column $b$, $P_{v,b}$ the transverse tree path to vertex $v$ there. For each non-tree edge $e:x\to y$ take $Q_e=G_x U_e G_y^{-1}=q_e+u_e$ in real and imaginary quaternions, with $G_x=G_bP_{v,b}$ for $x=(v,b)$. Orient rails forward. For a rail $v\ne0$ abbreviate $Q_e$ by $Q_{v,b}$ and put $Q_{0,b}=1$. Denote by $J_e$ the signed closed edge chain of this loop. Its common root prefix cancels. Its column is $b=b(e)$ including $b=n$ for terminal transverse chords. The conditional joint law has independent Haar tree coordinates independent of the rooted $Q$'s by the vertex gauges fixing the root. The free root gauge simultaneously conjugates every $Q_e$.

Let $\mathcal G$ be the scalar four-dimensional lattice Green function of the positive unnormalized Laplacian. Define
$$
 K(v,z)=\sum_{k\in\mathbb Z}\mathcal G(k,v-z,0).
$$
This is the three-dimensional Green kernel restricted to the transverse sites (the last coordinate is time). Sum the four-dimensional difference equation along the first axis. The longitudinal second differences telescope, and the sum decays at infinity by the inverse-square bound. Equivalently $6K$ counts expected visits of three-dimensional simple random walk. This follows by iterating the difference equation, since the walk escapes any fixed ball in probability by Fourier inversion of its step characteristic function to the $k$th power and dominated convergence.

For $z$ in the cross section let $a_z$ be the probability that this walk started at $z$ makes no further visit to the set. There are almost surely finitely many visits by finiteness of the kernel. Decomposing the last one gives $6\sum_z K(v,z)a_z=1$ for every starting vertex $v$ there. Thus $\alpha_z=a_z/\sum a$ are probabilities with $K\alpha$ constant, even for irregular sections.

Drive one chord $a$ at column $j$. Use $h^\infty=\Delta^{-1}J_a$ on edges and
$$
 C_e=C_{ae}=\langle J_e,h^\infty\rangle,\qquad
 t_{v,k}^\infty=h^\infty(\text{rail }v\text{ at }k),\qquad
 F_k=t_{0,k}^\infty+\sum_{v\ne0}\alpha_v C_{a,(v,k)}
$$
on the doubly infinite extension of the rails. Then
$$
                  \boxed{\ \sum_{k\in\mathbb Z}F_k=0.\ }             \tag{2}
$$
Each rail loop pairs to the rail difference $t_{v,k}^\infty-t_{0,k}^\infty$ plus the difference of two consecutive transverse path sums. After telescoping there remains the $\alpha$ average of the integrated longitudinal field. A transverse drive has none. A rail drive gives the difference of two columns of $K$, annihilated by the same $\alpha$ for every drive. Uniform weights need not work. On three successive collinear sites the difference between the central and outer row sums is $K(0,1)-K(0,2)>0$. To see strictness subtract the reflection of the Green function across coordinate $3/2$ from itself in the half space containing zero. It decays at infinity, has a positive source, and each missing neighbor on the cut has value the negative of the inside value. A negative minimum is impossible, and a zero minimum propagates to the source, also impossible.

## 3. One frame and the driven Wilson force

Write $Z_e=\sqrt\beta\,u_e$. Sorting the transverse tree loop of length $O(p)$ by adjacent coordinate exchanges writes each transverse $Q$ as a product of at most $Cp^2$ transported unit faces or inverses. At each exchange multiply by the loop comparing the old and new path, transported along its current prefix, of length $O(p)$ after the common $G_b$. For rail loops use just the ribbon along the tree path, with at most $p$ faces. All exchanges lie in the Wilson chart, even when the observed section has holes. Thus in every fixed norm
$$
 \|1-Q_e\|_q\le Cp^2/\sqrt\beta,\qquad
 \|1-Q_{v,b}\|_q\le Cp/\sqrt\beta.                                  \tag{3}
$$
Use the same signed fillings to define $h$ for drive $a$ as the sum of the translated **cut** face potentials of RC307 at radius $R$. Put $c_e=\langle J_e,h\rangle$, $t_{v,b}=h(\text{rail }v\text{ at }b)$ and $D_b=1+|b-j|$. The following bounds use [WH304 §2](wilson304.md):
$$
\begin{aligned}
 |h|+|h^\infty|&\le Cp^2D_b^{-3},\qquad |h|+|h^\infty|\le CpD_b^{-2},\\
 |C_e|&\le Cp^3D_b^{-3},\qquad |C_{a,(v,b)}|\le Cp^2D_b^{-3},\\
 |C_e-c_e|&\le Cp^4D_b^{-4}\,1_{\{D_b\ge R/2\}},\qquad
 |F_b|\le Cp^2D_b^{-3}.                                             \tag{4}
\end{aligned}
$$
For the second potential bound use the $O(p)$ boundary edges of $J_a$ against the Green function, then the first bound for the cut difference beyond $R/2$ as $p=o(R)$. Use one boundary and one filling against a first difference for $C$, both fillings and one difference of a face potential for $C-c$. The cut leaves every pairing unchanged for $D_b<R/2$.

Take a smooth conjugation-equivariant imaginary logarithm $\ell$ near identity extended with cutoff to zero away from that chart. Put
$$
 W(Q_b)=\exp\left(\sum_v\alpha_v\ell(Q_{v,b})\right),\quad
 H_0=1,\quad H_{b+1}=H_b W(Q_b),\quad
 S_e=H_bQ_e H_b^{-1},\qquad Y_e=\sqrt\beta\,\operatorname{Im} S_e.
$$
The column change preserves Haar and is triangular with $H_{b+1}=W(S_b)H_b$. By (3), $\|H_b-H_j\|_q\le Cp|b-j|/\sqrt\beta$. Every single bare derivative of $H_b$ is bounded uniformly. Indeed $H_b G_b$ is a product of local links, with each factor the left translate of the root rail by $W$ evaluated on the loops transported just to that column's root. Each bare edge occurs in at most two columns, with bounded multiplicity in each individual loop. Sum their derivative bounds with the probabilities $\alpha_v$ and include the final $G_b^{-1}$.

For a unit basis color $i$ put $v_j=\operatorname{Ad}_{H_j^{-1}}i$. On observed links $e:x\to y$ let the field $D$ use left generator $h(e)\operatorname{Ad}_{G_x^{-1}}v_j/\sqrt\beta$. Off the graph, for each filling face of $a$ use its signed RC307 field in the local ordered tree at that face, with color transported from $v_j$ by $G_j$ and the filling connector to its base. Sum them. For Wilson action $\mathcal S$,
$$
 \|D\mathcal S-\operatorname{div}D-Y_a^i\|_2
             \le C(p^2\beta^{-3/7}+p^5/\sqrt\beta).                 \tag{5}
$$
In fact use those local fields first on **all** links. For the action, rotating each force costs at most the sum of its three scalar errors. Multiplying the filling faces instead of adding their imaginary parts costs $O_2(p^4/\sqrt\beta)$ after scaling, by telescoping with (3)'s unit-face argument. On graph links in column $b$ the replacement of each local transport by the observation tree costs $O_q((p^2+p D_b)/\sqrt\beta)$ in rotation. Cancel the common prefix, commute $O(p)$ transverse steps past $O(D_b)$ longitudinal steps, and sort the remaining transverse steps. Each swap costs a single face chord. Against $O(D_b^{-3})$ per face at $O(p)$ edges per column and the bounded fourth norm of the scaled ordinary single-link force, this gives the $p^5/\sqrt\beta$ term. The support is inside the free tubes. The local fields have zero divergence at fixed color. Off the graph, differentiating a color can hit only the $O(p)$ connector steps for its face. Their summed cost is $O(p^3/\sqrt\beta)$. On the graph the usual tree variation is divergence free at fixed $v_j$ (a last inverse step gives a right variation). Differentiating $v_j$ costs $O(p^3/\sqrt\beta)$ by the bare derivative bound and (4). This proves (5).

## 4. Correct the paths, including the first conditioned strip

Write $L_b=\sum_{0\le k<b} t_{0,k}$. Inserting along the three paths of $Q_e$ gives
$$
 DZ_e=c_e q_e v_j+(2L_b+B_e)v_j\times u_e,\qquad |B_e|\le Cp^2D_b^{-2}.
$$
Indeed the two signed path sums are the sum along $G_x$ plus $h(e)$, and the sum along $G_y$. Their difference is $c_e$ and their sum is $2L_b+B_e$. Only $O(p)$ local edges remain in $B_e$. Prescribe on the positive chart
$$
 \dot Y_e=C_e i+2\chi\,i\times Y_e/\sqrt\beta,\qquad
 \chi=-\sum_{k<0} F_k,\qquad |\chi|\le Cp^2(1+j)^{-2}.
$$
The simultaneous rotation integrates to zero against any test derivative under the exterior law with any common radial cutoff, by root gauge symmetry. This is one rotation for the entire observation.

For the translation part alone write $\Gamma_b=\sqrt\beta H_b^{-1}\dot H_b$. Differentiating $H_{k+1}=W(S_k)H_k$ gives
$$
 \left\|\Gamma_b-\sum_{0\le k<b,v\ne0}\alpha_v C_{a,(v,k)}v_j\right\|_q
                 \le Cp^3/\sqrt\beta .                              \tag{6}
$$
Indeed each derivative is the right logarithmic derivative of $W$ in the imaginary coordinate of rail $v$ along $i$, conjugated by $H_{k+1}^{-1}$ and multiplied by $C_{a,(v,k)}$. Before conjugation this derivative is $\alpha_v i$ up to
$O(\alpha_v(|1-S_{v,k}|+\sum_z\alpha_z|1-S_{z,k}|))$ by the chain rule. Use a smooth bounded extension of the single log derivative below real part $1/2$, agreeing above, so this estimate holds globally. Now (3), $\|H_{k+1}-H_j\|_q$ and (4) prove (6). Also $|\Gamma_b|\le Cp^2\sum_{0\le k<b}D_k^{-3}$ everywhere.

Pulling back as in [MR307 §3](midpoint307.md), the additional change required in $Z_e$ is
$$
 E_e=C_e(\operatorname{Ad}_{H_b^{-1}}i-v_j)+(C_e-c_e q_e)v_j
      +A_e\times u_e,\qquad
 A_e=2\chi i-2\Gamma_b-(2L_b+B_e)v_j .
$$
For $b<j$, $|A_e|\le Cp^2D_b^{-2}$ directly from the prefix bounds. For $b\ge j$, use (2) and (6). Replacing the cut $t_{0,k}$ by its uncut value costs $Cp^2R^{-2}$ in summed absolute value. The remaining tail $\sum_{k\ge b} F_k$ costs $Cp^2D_b^{-2}$. The term $\chi(i-v_j)$ costs $O_q(p^3/\sqrt\beta)$ by the bound on $H_j-H_0$. Hence
$$
 \begin{aligned}
 \|A_e\|_q &\le C(p^2D_b^{-2}+1_{b\ge j}p^3/\sqrt\beta),\\
 \|E_e\|_q &\le C\left(|C_e-c_e|+p^4D_b^{-2}/\sqrt\beta+
                              1_{b\ge j}p^5/\beta\right).            \tag{7}
 \end{aligned}
$$
Here $|1-q_e|=|1-Q_e|^2/2$ and $p^3\le\sqrt\beta$ absorb $|c_e|(1-q_e)$. The unscaled bare derivative of $E_e$ in its own chord has weighted fixed-order norm at most $C(p^3D_b^{-2}+1_{b\ge j}p^3/\sqrt\beta)$. Indeed $H_b,\Gamma_b$ use strictly earlier chords. For $b<j$ the derivative of $v_j$ has bounded norm and $|2L_b+B_e|\le Cp^2D_b^{-2}$. For $b\ge j$ that derivative vanishes. The derivatives of $u_e,q_e$ are bounded.

Correct each private chord $e$ by a variation $V_e$ with left generator
$\operatorname{Ad}_{G_x^{-1}}(q_e I+[\,\cdot\,\times u_e])^{-1}E_e/\sqrt\beta$ on $q_e\ge1/2$, cut smoothly to zero before $1/4$. Other $Z$ coordinates are unchanged. The second norm of $T_e=V_e\mathcal S-\operatorname{div}V_e$ is bounded by the right side of (7)'s second line. Use Hölder, the bounded fourth norm of the scaled link force, the smooth cutoff inverse and the derivative estimate.

Use triangle for $b<j$, then sum in squares over later columns of each parity. Indeed if $j\le b<b'-1$, $T_e$ from column $b$ is independent **as a function** of every private link in column $b'$ with other links fixed. Its coefficients see only earlier and current chords, and its force sees at most the adjacent columns. Thus integrating by parts in any such later link gives $E[wT_e T_{e'}]=0$, before the common cutoff. No statistical independence of the columns is needed. There are $O(p)$ chords per column. This gives
$$
 \left\|\sum_e T_e\right\|_2
 \le C(p^5R^{-3}+p^5/\sqrt\beta+p^6\sqrt n/\beta)
 \le C' p^5/\sqrt\beta,                                             \tag{8}
$$
where $n\le\beta/p^{11}$. This is why transverse chords on adjacent columns do not invalidate the estimate.

## 5. From the force to all normalized signals

For $\mathcal D=D+\sum V_e$, (5) and (8) bound $\mathcal D\mathcal S-\operatorname{div}\mathcal D-Y_a^i$ in second norm by $C(p^2\beta^{-3/7}+p^5/\sqrt\beta)$. The covariance $C$ has $C\ge I/16$ because the private-edge submatrix of the $J_e$ is the identity and $\Delta\le16 I$. On the common positive chart $\mathcal D Y$ is the prescribed change. Apply [DB305 §5](dense305.md) with covariance $C\otimes I_3$ and product cutoff on the $q_e$, zero through $1/2$, one from $3/4$. Its score identity holds after integration of the common rotation. The omitted region has $w$ mass at most $C_N np(p^2/\sqrt\beta)^N$ for every fixed $N$ by (3). All first variation bounds on the cutoff are at most polynomial in $\beta$ by the displayed sums, bounded extensions and $n,p\le\beta$, so this also absorbs the cutoff derivatives.

Summing the squared errors over $O(np)$ driven coordinates and applying the Gaussian variance bound there gives weighted squared Hellinger cost $O(n(p^5\beta^{-6/7}+p^{11}/\beta))$ versus one Gaussian read back by the positive chart and triangular inverse (fixed fallback off chart), with an independent Haar tree. At $w=1$ convexity gives the same bound for the stationary marginal versus this reference. Triangle gives TA305 (1) and its two-arm argument proves (1). No division by the mass of the two arms was made.

## 6. Decision and falsifiers

In the alternating parity example of RL307 §5 one can put a rare sign in the final unresolved edge of the second strip by using a parity over its new edges and at least one earlier edge as the retained label. For a precise comparison use a row of bits uniform conditional on that parity, with any positive probabilities for the two parities. Evolve parity by retaining it with probability $e^{-E/m}$ each step and otherwise redrawing from its marginal. Redraw the bits conditionally each step. Every strict subset of the participating bits is uniform independently of parity, so the last increment for the normalized centered parity has square mean $e^{-2EM/m}$ even after any normalized wait. This violates (1) even for fixed $E>0$ in the vanishing regime. Yet a sign placed on a separate invisible factor leaves (1) intact by conditioning the source on the Wilson row. Then $E=2\pi m/s$ with $s/m\to\infty$ gives no fixed loss and $E=0$ adds an invariant. Neither bit model has the pure Wilson specification. The nonzero free Bose modes still violate [GA30.5](activation30.md#limits-and-discrimination) by the cube of modes of energies at most the inverse logarithmic period.

**Decision.** Remove the need for two different midpoints at a shared rail. This covers a disclosed neighboring strip in the stationary mean and even a growing filled cross section, without charging a rare source by reciprocal mass. It does not control an arbitrary conditioning graph. Next attack the missing longitudinal seam when all other columns have already been disclosed, or suppress the bulk score price for longer connected tubes by comparing exterior laws to each other instead of to a Gaussian. A fixed per-face Gaussian comparison eventually exhausts (1). GA30.5, uniform physical loss on the complement, an interacting total match and the simple unselected vacuum remain open.
