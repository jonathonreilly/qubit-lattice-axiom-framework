# DT96. Recovering transverse modes from a percolating set of exact Wilson links

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Use the ordinary Wilson torus and **joint** limit of [SI94](signed94.md) and [CB66](cubic66.md),
$$
 \lambda=\sqrt\beta,\quad J=\log(2\beta),\quad L=\lceil(\beta J)^{1/3}\rceil,
 \quad d,\beta\to\infty,\quad d^4\epsilon_*\to0,\quad
 \epsilon_*=\beta^{-1/3}J^{2/3}.
$$
Take period $4d$, even side $s\ge C\beta^{4/3}J^5$ or space first, $V=s^3$, $S=V/d^3$. Use the complete open spatial tiles of side $L$ with their fixed trees in the cited comparison. Let $a^j$ denote the spatial edge coordinates at time $j$ in the tile tree gauge, principal logs multiplied by $\lambda$, extended by zero on tree edges. Observe **only** an independent bond sample of the raw row $X_1$, mask included, at fixed probability $q>p_c^{\rm bond}(\mathbb Z^3)$. No gauge is given. Call this observation $M$. We will pay for a short additional message $J_1$.

In the large tiles take the real transverse band $B$ of [TP65 §2](pressure65.md) with
$$
          b\le d\omega\le B_0,\quad 0<b<B_0<\infty,\qquad
          2\cosh\omega-2=4\sum_i\sin^2(\pi j_i/(2L)).
$$
Include all three colours. Fix large $K$, then take the joint limit. There is a deterministic subspace $E$ of $B$, a finite message and a reconstruction $T(M,J_1)$ such that
$$
 \begin{gathered}
 \dim B-\dim E\le C_{B_0} S/K,\qquad
 \log|\operatorname{range}J_1|\le C S\log(2K)/K^3,\\
 E_P\|T(M,J_1)-\Pi_E a^1/\sqrt d\|^2
                         \le C_{B_0}S/K^2+o(S).
 \end{gathered}                                                     \tag{1}
$$
Here $\Pi_E$ is orthogonal projection and $P$ includes the masks. Constants on the leading terms do not depend on $K$. The little-oh may depend on all fixed parameters. The message is used in an information inequality in the companion argument. It is not assumed observable. Nothing is claimed about recovering individual missing links.

## 1. Spatial tests and the crossing input

Partition each tile along each axis into intervals of integer lengths between $\ell=\lceil Kd\rceil$ and $2\ell$, possible eventually. Call the product boxes cells. Take $E$ to be the kernel in $B$ of all traces on edges between cells. On a cut plane only $O_{B_0}((L/d)^2)$ tangential frequency pairs occur, and each gives at most a fixed number of component and colour patterns since normal frequencies only change their scalar coefficients there. This follows directly from the sine/cosine basis, as in [AM95 (3)](modes95.md), with **no** time extension constraints here. Summing over $O(L/\ell)$ planes per tile proves the dimension bound. The construction is identical in each colour. Every test in $E$ is divergence free separately inside each cell, by zero trace. In particular each directional component sums to zero there, by testing against the corresponding coordinate gradient.

Here is the only percolation input. With probability at least $1-C_K d^{-20}$ in each cell there is a choice of representatives $\rho(v)$ for all vertices, at distance $O_q(\log d)$ from $v$, such that for every internal edge $e=(v,w)$ there is an observed path from $\rho(v)$ to $\rho(w)$ inside the cell and within distance $O_q(\log d)$ of $v$. Take simple paths, length $O_q(\log^3 d)$. Use deterministic tie breaking. No independence across successful cells is required.

Indeed take a triadic side $r$ between $C_q\log d$ and $3C_q\log d$. Center a translate of that cube at each vertex, clamping its center coordinatewise to keep the cube in the cell. Neighboring centers differ by at most one. Use [Armstrong and Dario, Definition 2.6 and Lemma 2.7, p. 18](https://arxiv.org/pdf/1609.09431#page=18), including their references to Pisztora, Penrose–Pisztora and Antal–Pisztora. The failure probability per cube is at most $C_q e^{-c_q r}$ for supercritical independent bonds. Only the internal version of their conditions is needed. Each cube has a crossing cluster and a common interior subcube of side about $r/3$ for each neighboring pair has an open crossing of diameter at least $r/10$ connected to both clusters within the subcube. This follows from (i) and (ii) there, applying them to the **same** subcube inside the central portions of both. Thus the crossing clusters connect in their union. Translation is legitimate by the independent bond law. One can extend outside the cell by independent bonds for the probability bound and then test the required internal paths alone. The union bound gives the assertion. Use representatives from the respective clusters. A cell failing the internal path test is called bad and gets zero output.

## 2. What the observer can multiply

On a good cell assign to $e$ the group product over its observed path, using inverses on reversed edges. Gauge this array on a fixed coordinate tree of the **virtual** cell (the original grid of vertices $v$), starting from one corner in increasing axis order. Take $\lambda$ times the imaginary quaternion part of each resulting edge. This is a function of $M$.

For analysis only, work in the large-tile gauge and insert a connector along a coordinate path from $v$ to $\rho(v)$, then the observed path, then the reverse connector from $\rho(w)$ to $w$. Denote the product by $D_e$. The connector for each vertex is shared. This array differs from the observer's array by a vertex gauge, even for repeated representatives. Indeed a path changes only by the endpoint gauges, and the connectors add another pair of endpoint multipliers. Gauging both on the virtual tree therefore leaves only a **single** unknown colour rotation per cell. Write $T_v$ for the product of $D$ along the tree to $v$. The correctly oriented output is
$$
                        b_e=\lambda\operatorname{Im}(T_v D_e T_w^{-1}).
$$
Write $a=a^1$, and $b_e=0$ in bad cells. Intercell edges can throughout be set to zero in the output.

For the signed linear path sum $l_e$ over the three concatenated paths,
$$
                  l_e=a_e+(W F)_e,\qquad F=\operatorname{curl}a.   \tag{2}
$$
Indeed the discrepancy is a closed walk in a rectangular region of diameter $O(r)$ and length $O(r^3)$. Fill by sliding each edge to a coordinate tree in that region. Each slide uses $O(r)$ elementary faces by commuting a single step through the later runs. Tree contributions cancel. The matrix $W$ has row absolute sums $O(r^4)$, column sums $O(r^7)$ by locality, hence operator norm at most $C r^6$. Set its unused rows to zero. The identical filling bounds the chord error for group products by the sum of the elementary face chords counted with multiplicity, using bi-invariance and triangle inequality. No commutative Stokes identity for the group was used.

## 3. Nonlinear errors on a cell

All fourth and second norms here are under the true law at a fixed mask. We use
$$
 \|a_e\|_4\le C\sqrt L,\qquad
 \|\lambda(1-U_p)\|_4\le C .
$$
These are the large-tile tree estimate of [CH94 §3](chart94.md), using [JT65 (4)](joint65.md), and [H17.3](heat17.md). The input order is exactly the one there. By (2)'s group estimate and the ordinary edge bound,
$$
 \|D_e-1\|_4\le C(\sqrt L+r^4)/\lambda\le C\sqrt L/\lambda,
 \qquad \|T_v-1\|_4\le C\ell\sqrt L/\lambda .
$$
Also $\|T_v-T_w\|_4\le C\sqrt L/\lambda$ on neighboring vertices. In fact replace every $D$ in the fundamental loop by its original edge, at fourth-norm cost at most $C\ell r^4/\lambda$. The remaining coordinate-tree loop fills with at most $C\ell$ faces by sliding one edge. Add the bound on $D_e-1$ to bound the difference of the two tree paths. Here $\ell(1+r^4)=o(\sqrt L)$ at fixed $K$.

Expanding only a single concatenated path gives
$\|\lambda\operatorname{Im}(D_e-1)-l_e\|_2\le C r^6 L/\lambda$.
Indeed the first-order product remainder is bounded by a constant times the squared sum of the scaled lengths divided by $\lambda$ after rescaling, by telescoping and the one-factor Taylor bound. Put $z_v=\lambda\operatorname{Im}T_v$. The exact identity
$$
 T_vD_eT_w^{-1}-1=(T_v-T_w)T_w^{-1}+T_v(D_e-1)T_w^{-1}
$$
and Hölder now give
$$
          \|b_e-l_e-z_v+z_w\|_2
                 \le C(\ell+r^6)L/\lambda=o(1/d).                \tag{3}
$$
This uses $d^2 L/\lambda\to0$. Estimating both tree lengths separately in the first product would lose a factor $\ell$. The vertex difference is killed by $\Pi_E$, even with any constant colour matrix multiplying each cell. The squared error in (3) summed over the lattice and divided by $d$ is $o(S)$.

## 4. Projection and the price of alignment

Use the Gaussian comparison $Q$ at fixed temporal roots $H$ of CB66, with $D(P\Vert Q)=o(S)$ on the full coordinates. We use the following elementary consequence, also with an independent mask attached. For a centered Gaussian vector of covariance norm at most $u$ and trace at most $v$ the true mean squared norm is at most $C v+C u D(P\Vert Q)$, by the entropy inequality at $1/(4u)$ for the squared norm. Bounds may be uniform in $H$ with a trace depending on the mask, in which case average the trace after conditioning on the mask. A maximum over $n$ predetermined maps with common bounds adds $C u\log n$ by summing exponential moments.

The spatial face array $F$ has covariance norm at most one by the face projection of CB66 §1. Thus for fixed mask the projection of $WF$ onto $E$ divided by $\sqrt d$ has squared cost at most
$C r^{12}(\dim B+o(S))/d=o(S)$.
This holds also after bounded cellwise colour matrices from a finite list of at most $\exp(O_K(S))$ possibilities, even selected from the data, by the maximum bound.

We record a covariance estimate to handle bad cells and rotation errors. If $D$ multiplies each cell's internal edges by a colour matrix of norm at most $\delta$ and vanishes on seams, then
$$
       \|\operatorname{Cov}_Q(\Pi_E D a/\sqrt d\mid H)\|
                                      \le C K^2\delta^2.            \tag{4}
$$
Indeed for a unit test in $E$ the adjoint field $f$ after this multiplication is still transverse with zero directional means separately in the cells. The full transverse covariance divided by $d$ is bounded as a quadratic form by $C(I+d^{-2}\mathcal L^{-1})$, by [SI94 §1](signed94.md) and $\coth t\le 1+1/t$. Here $\mathcal L$ is the componentwise open edge Laplacian in the TP65 basis, eigenvalue $2\cosh\omega-2$. In the edge's own direction it has the sine basis with zero boundary extension, and in the others the cosine basis. Its energy dominates the internal nearest-neighbor difference squares of each component. Subtracting componentwise averages on the rectangular edge sets inside each cell and using the interval Poincaré inequality in each direction gives
$|\langle f,g\rangle|\le C\ell\|f\|\langle g,\mathcal Lg\rangle^{1/2}$.
This proves (4) by duality. The same proof on each basis test gives a trace bound with $C K^2$ times the sum of the squared norms of its adjoint fields. For $D$ indicating bad cells that sum in expectation is at most $C_K d^{-20}\dim E$, by mask independence. Thus ignoring bad cells costs $o(S)$ by the entropy bound. Together with (2)–(3) this proves the desired recovery if the rotations are known.

Finally send, per cell, the index of a rotation within operator error $\delta=K^{-2}$ of the correcting rotation. There is such a net of size at most $(C/\delta)^9$ by a grid on matrix entries. The message cost is as in (1) by the cell count. Apply the reported rotations, project and divide by $\sqrt d$. The remaining multipliers in the true frame are within $\delta$ of identity but their errors could still vary continuously with the data. For the **error term** applied to the correctly oriented fields, take the maximum over the vertices of the box of matrices with each entry in $[-\delta,\delta]$ independently per cell. Convexity of squared norm justifies this bound, with at most $2^{9}$ choices per cell and norms at most $3\delta$. The gradient in (3) still cancels, the remainder and face costs stay $o(S)$, and (4) with the maximum bound costs at most $C_{B_0} S K^2\delta^2+o(S)$. This proves (1). Conditioning on an exact rotation at every cell without pricing it would not justify the use of (1) for information.
