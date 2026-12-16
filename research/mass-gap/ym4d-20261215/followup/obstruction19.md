# A hard global-good-event obstruction, and local defect pressure by entropy repair

15 December 2026, adjoint worker. Same-lineage quantitative complement to [adjoint19](adjoint19.md) and [sharpen19](sharpen19.md). All periods at least four; probability Haar, actual normalized joint SO(3) Villain field/face-bit law $Q$ from A19.1–3. The obstruction in §1 uses only the exact conditional bit law. The repair in §2 uses the sharper simultaneous moment S19.3 and A19.4. Neither is a normalized heat bound.

## 1. The global event actually has exponentially small probability

Write $q_\beta=(1+e^{2\beta})^{-1}$. Conditional on **all adjoint links** $A$, each of the two values of every face bit has probability at least $q_\beta$, since $|r_f(A)|\le1$ and the Gibbs weight ratio lies between $e^{-2\beta}$ and $e^{2\beta}$. The bits are independent under this conditional law, regardless of whether the adjoint links are correlated. For a given cube its six distinct bits have a parity probability bounded above, for either value, by

$$p_*:=\tfrac12[1+(1-2q_\beta)^6]<1.$$

Indeed the expectation of the parity character is the product of the six one-bit expectations, each of absolute value at most $1-2q_\beta$. A face belongs to four distinct cubes, and each cube contains six faces. The cube intersection graph joined when cubes share a face thus has degree at most 18. Greedy selection gives a deterministic family of at least $4V/19$ cubes with pairwise disjoint face sets, where $V=\prod n_i$. Their parity bits are independent **conditional on $A$**. The uniform conditional estimate survives integrating over arbitrary $A$. Independently, requiring the preferred value at all $6V$ faces also has conditional probability at most $(1-q_\beta)^{6V}$. Hence

$$
 \boxed{Q(db=0)\le p_*^{4V/19}\le
  \exp[-\tfrac{2V}{19}(1-(1-2q_\beta)^6)],\qquad
 Q(b=\widehat b(A))\le(1-q_\beta)^{6V}\le e^{-6Vq_\beta}.} \tag{O19.1}
$$

These are actual upper bounds, not failures of union-bound estimates. In particular the global event used in A19.5 to identify the neutral magnetic sector vanishes whenever $Ve^{-2\beta}\to\infty$. This does not bound the probability of the spatial projection $G$ in the adjoint marginal, which ignores the randomly augmented bits. Nor does it invalidate a local or appropriately renormalized comparison. It does rule out a proof requiring that this particular global good event have probability tending to one in that regime.

For the actual raw pressure difference define

$$p_{\rm def}:= V^{-1}\log\frac{Z_{\rm ad}}{2^{-3V}W_0}
             =V^{-1}\log\frac1{Q(C_0)}.$$

A19.3 is essential for this scalar normalization; $C_0$ is the magnetic-zero closed class union. Since $C_0\subset\ker d$, O19.1 gives

$$ p_{\rm def}\ge -\tfrac4{19}\log p_*\ge
 \tfrac2{19}[1-(1-2q_\beta)^6]\sim\tfrac{24}{19}e^{-2\beta}.\tag{O19.2}$$

In particular the raw partition ratio necessarily contains an extensive defect correction. It need not be extensive *after* subtracting the difference of the true Perron tops. If $n=e^{c\beta+o(\beta)}$, $u=e^{d\beta+o(\beta)}$, $c,d\ge0$, the obstruction occurs for $3c+d>2$ at actual volume $V=n^3u$ (no claim at equality). As a purely hypothetical scaling check, use the one-loop SU(2) convention $\beta=4/g_0^2$, $b_0=22/(48\pi^2)$, $a\Lambda\approx\exp[-1/(2b_0g_0^2)]$ ignoring subexponential factors. Then a fixed nonzero spatial physical size would have $c=1/(8b_0)=3\pi^2/11\approx2.6917$. Even every fixed $u\ge4$ therefore falls far into the obstruction regime, let alone $u\asymp n$. This is a scale test only: no matching trajectory or validity of the one-loop expression nonperturbatively is assumed or established.

## 2. A small but extensive relative raw pressure via geometric entropy repair

The cube cost in S19.5 is $\alpha=6-3\sqrt3$. Fix a deterministic set $F$ of $s$ different bad cubes. On their simultaneous defect event,

$$\sum_{f\in S(F)} h_f^b\ge \alpha s/4,\qquad S(F)=\bigcup_{c\in F}\partial c,\quad |S(F)|\le6s,$$

since each face is counted at most four times. Thus S19.3 gives

$$Q(F\subset\{db\ne0\})\le \exp[-(\alpha(\beta-1)/4-27\log\beta-C)s].$$

No product of defect probabilities is used. Under four-dimensional cellular duality the 3-cochain $db$ is a set $E$ of dual edges; $d(db)=0$ means all dual vertices have even degree. Consider connected components in the dual edge graph (edges joined when sharing a vertex). A root-edge connected set of $s$ dual edges can be counted via a depth-first traversal of a spanning tree of the edge graph: degree at most 14, walk length $2s-2$, at most $14^{2s-2}$ sets. For a root in a component of size at least $s$, some connected subset of $s$ exists containing the root. Let

$$\eta_\beta=\alpha(\beta-1)/4-27\log\beta-C_1,$$

with $C_1$ including the counting factor and moment constants. For large enough $\beta$ so $\eta_\beta\ge1$, the probability that the root is in such a component is at most $e^{-s\eta_\beta}$. Each nonempty Eulerian component has at least four edges: the periods are at least four, the graph is simple with no triangle, and a nonempty finite even-degree graph contains a cycle. Thus

$$\mathbb E_Q\sum_{\gamma\subset E\text{ component}} |\gamma|^2
 =\sum_{e\text{ dual edge}}\mathbb E_Q[\mathbf1_{e\in E}|\gamma(e)|]
 \le C V e^{-4\eta_\beta}.\tag{O19.3}$$

Here the expectation of the root size is the sum of its size-tail probabilities (use the threshold 4 for the first four terms). Let $L=\min_i n_i$. The probability of any component of size at least $L$ is at most $4V e^{-L\eta_\beta}$.

A component of size $s<L$ lifts without winding to the infinite cubic dual lattice: along a spanning tree lift its vertices, and each remaining cycle has length at most $s$, too short to have a displacement by any period. Decompose the lifted Eulerian graph into edge-disjoint closed paths. A closed nearest-neighbor word of length $l$ in $\mathbb Z^4$ fills by at most $l^2$ unit squares: commute different-coordinate letters until axes are grouped (each interchange spans one elementary square), then cancel opposite signed steps in each coordinate block. Reduction has at most $l^2$ swaps, since the path is closed. Project the resulting square chain modulo two back to the torus. Boundary is the original component, and the number of squares is at most $\sum l^2\le s^2$. Dual squares correspond to primal faces. Fix deterministic tie-breaking for all choices.

Define $D=D(b)$ to be the sum of these filling cochains if all components have size less than $L$; otherwise set $D=b$ (legal although costly using the Borel lift convention of A19.1). In either case $dD=db$. The corrected bit record $b'=b+D$ (modulo two) is closed. Let $\mu=(6V)^{-1}\mathbb E_Q|D|$. By O19.3 and the large-component fallback,

$$ \mu\le \overline\mu:=C e^{-4\eta_\beta}+4V e^{-L\eta_\beta}. \tag{O19.4}$$

This does not require special winding-sector weights; the correction targets closure only. A more uniform all-period signed-fold/defect-polymer proof in this run handles wrapping clusters directly, whereas this elementary entropy construction retains the explicit $L$-tail.

Push the **joint** law $Q$ forward under $(A,b)\mapsto(A,b')$ to $Q'$. It is supported on $db'=0$. Since all conditional bit probabilities in Q are positive, the push-forward is absolutely continuous in bits at each fixed $A$ with the same adjoint marginal. The ordinary conditional entropy identity (natural logs) gives exactly

$$D_{\rm KL}(Q'\|Q)= H_Q(b\mid A)-H_Q(b'\mid A)
 +\mathbb E_Q\log\frac{Q(b\mid A)}{Q(b'\mid A)}.$$

Reconstruction $b=b'+D$ bounds the entropy difference above by $H_Q(D\mid b',A)\le H_Q(D)$. Every changed bit costs at most $2\beta$ in the log-ratio at the fixed field, by the exact conditional weight. Binary entropy subadditivity and concavity bound $H_Q(D)\le 6V H_2(\mu)$, with $H_2(x)=-x\log x-(1-x)\log(1-x)$. Data processing by the event $db=0$ (or entropy relative to the conditional law on it) gives

$$ -\log Q(db=0)\le D_{\rm KL}(Q'\|Q)
             \le 6V[2\beta\mu+H_2(\mu)].$$

Combined with A19.4 (all closed magnetic/electric class ratios bounded by the untwisted class), this yields the local repair pressure bound

$$\boxed{ p_{\rm def}\le\frac{\log 64}{V}+6[2\beta\overline\mu+H_2(\overline\mu)] }qquad (\eta_\beta\ge1,\ \overline\mu\le1/2).\tag{O19.5}$$

The condition on $\overline\mu$ is only to use the monotonically increasing entropy bound; otherwise the trivial upper bound $p_{\rm def}\le \log64/V+6(2\beta+\log 2)$ follows. In particular if $V e^{-L\eta_\beta}\le e^{-4\eta_\beta}$ then

$$p_{\rm def}\le \log64/V + C\beta^{109}e^{-\alpha\beta},$$

for sufficiently large $\beta$ (constants absorb $e^{\alpha+4C_1}$), since $e^{-4\eta_\beta}=C\beta^{108}e^{-\alpha\beta}$ and $H_2(x)\le x(1+\log(1/x))$. This wide isotropic/aspect regime includes the hypothetical exponentially growing $n,u$ with $u\asymp n$ in §1. In this regime the global good event can be exponentially tiny while its negative log probability **per spacetime site** is exponentially small in coupling. No assertion that $Q(db=0)$ itself is close to one follows; indeed O19.1 explicitly refutes that at such sizes.

## 3. What raw-pressure control does and does not buy

For the uncompressed adjoint raw top $\lambda_{\rm ad}$, define actual normalized heat $M_{\rm ad}(u)=Z_{\rm ad}(u)/\lambda_{\rm ad}^u$. At fixed $N=n^3,\beta$ and temporal periods $P\to\infty$, positivity/compactness yields

$$ p_{\rm def}(\infty)=N^{-1}\log\frac{\lambda_{\rm ad}}{2^{-3N}\lambda_0},\qquad
 \log\frac{M_{\rm ad}(u)}{M_0(u)}=Nu[p_{\rm def}(u)-p_{\rm def}(\infty)]. \tag{O19.6}$$

The entropy bound O19.5 alone does **not** cover the fixed-$n$ infinite-period limit (its wrapping fallback becomes ineffective); the separate signed-fold polymer pressure bound does. Even a uniform small bound on both raw pressures at all $u$, including infinity, would not control their difference to order $1/(Nu)$ at an exponential physical size. Also the uncompressed adjoint operator includes magnetic sectors absent from $K_0$; the $\log64/V$ price in O19.5, though negligible per volume, can be an order-one total heat effect. Any physical-scale reduction requires a normalized local defect pressure estimate within the desired sector, not a bare bound on how many defects appear. The exact equality O19.6 identifies why merely dividing raw bounds by their volume is not a substitute for comparing true tops.

## 4. Method record and checks

Reused the primary-source readings already saved in [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md), and de Forcrand–Jahn pp.4–6 eqs.1–5 as read in adjoint19. Distinct lines: weighted simultaneous comparisons of Euclidean/arithmetic/adelic tensors motivate accounting for the Hamming repair and entropy against the actual Gibbs likelihood; common-period and multiplicity checks motivate charging **both** finite-period and Perron normalizations. No independent-field replica was substituted for the actual adjoint experiment. Conditional bits are independent only given the common continuous field; the cube parity factorization is used only on face-disjoint cubes. Repair is a deterministic push-forward, not independent sampling. Independent entire experiments add KL costs and multiply global good-event probabilities, so replication worsens the obstruction. In a sign-trivial gapless continuous Gaussian oscillator control $p_{\rm def}=0$ and all pressure-comparison tests pass while its normalized heat still fails the short aspect; nothing here creates a positive physical edge. No new arithmetic source retrieval is claimed. [obstruction19.py](obstruction19.py) checks conditional parity, packing counts, geometric fill and entropy bound on finite toy data, and the scaling. These are diagnostics, not formal validation or independent mathematical standing.

Next obligation: a local, sector-selective defect expansion or other continuous-adjoint transfer estimate that controls the **finite-period minus stationary defect free energy** to the inverse spacetime-volume precision of O19.6, while retaining control in a nontrivial matched construction. The original SU(2) mass gap and the general compact simple gauge-group problem remain open in this research.
