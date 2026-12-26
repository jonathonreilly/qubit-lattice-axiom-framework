# FS208. Reconstructing the Wilson sign distribution with free cube constraints

26 December 2026 UTC. Working argument, OpenAI Codex. At large fixed $\beta$ the coupled error per face in recovering the physical plaquette signs from **projective** data decays exponentially in the width of a free cube calculation. In the information of opposite spatial rows there is also a cost of at most six global bits. The same estimate controls the error per face of a finite-range approximation to the hard sign log partition in mean absolute value. The calculations below use the ordinary isotropic four-dimensional SU(2) Wilson law on a periodic rectangle of even temporal period, probability Haar, cost $\beta h_f=\beta(1-\operatorname{Tr}U_f/2)$. No continuum, framework or small-volume assumption.

## 1. A free calculation with arbitrary previously fixed faces

All bits are in $\mathbb F_2$. Choose a measurable section for the projective links $A=\operatorname{Ad}U$. For its plaquette half traces write $(-1)^{b_f}j_f$ with $j_f\ge0$. In the actual field let $x_f$ be the bit of a negative half trace. Ignore the null tie sets. Then
$$
 x\in b+\operatorname{im}d_1,\qquad h_f(x)=1-(-1)^{x_f}j_f,\qquad d_2x=d_2b=\sigma .
$$
Here $d_i$ is cellular coboundary. The conditional law $p_A$ has weights $\exp(-\beta\sum h_f)$ on that affine space. Each element has the same number of link lifts. Both $j$ and the cube bits $\sigma$ are independent of the section and invariant under vertex rotations. Compare Andrei Alexandru and Richard Haymaker on [the cube constraint](https://arxiv.org/pdf/hep-lat/0111020#page=1) and [H18 §§2–3](heat18.md). The global periods are imposed on the actual law.

On a subcomplex $D$ use instead the following **free** probability $q_D$. Give $y$ on its faces weights $\exp(-\beta\sum_{D}h_f(y))$ subject only to $d_2y=\sigma$ on cubes in $D$. All sectors allowed by these constraints are summed. For any prescribed set $P$ of faces on the torus we may fix $y=x$ on $P\cap D$. The true restriction is feasible. This is a finite sum using $j,\sigma$ on the patch and the indicated prefix bits only.

Let $k\ge 6$, all four periods at least $16k$. Use either a full spatial slab of half-width $2k$ about a central row, or a coordinate box of radius $2k$ about a face's initial vertex. Include the closed cells contained in the specified region. Take as targets $S$ any subset of the central spatial faces in the slab or of faces within distance $k/2$ of the central vertex in the box, using maximum coordinate distance of initial vertices. Define
$$
       \theta=24^2\beta^2 e^{1-\beta},\qquad
       \epsilon_k=2\theta^k .
$$
Assume $\beta>1$ and $\theta\le1/2$. Draw $U$ from the actual law, then $y$ from this free law with the indicated pins. There is a coupling, still with those two marginal laws conditional on $A,x_P$, such that
$$
             \Pr(x_f\ne y_f)\le\epsilon_k\quad(f\in S).               \tag{1}
$$
The probability bound is averaged over the actual $A,x_P$. In fact one can preserve the joint law of $y$ with the **original exterior links** off $D$ and on its boundary, as well as $A,x_P$. In that joint law $y$ still uses fresh randomness given its input. Here $P$ is a deterministic set. No independence of its bit values is required.

**Proof.** Initially use the conditional draw above. Join faces in a common cube of $D$. Each component $F$ of $x+y$ is separately closed on the cubes of $D$. For each possible such set of size $l$ the conditional probability it is a component, given $U$, is at most
$$
          \min\{1,\exp[-2\beta(l-H_F(x))]\},
          \qquad H_F(x)=\sum_{f\in F}h_f(x).                        \tag{2}
$$
Indeed toggle precisely $F$ in $y$. It misses the pins, preserves every required cube equation and is an injection. On $F$ the old $y$ costs sum to $2l-H_F(x)$ and the new ones to $H_F(x)$. The freedom of the sectors matters for this step even when $F$ touches the patch boundary.

Raise the exponential in (2) to $(1-1/\beta)/2$ to majorize the minimum. By [LS139 (2) and §2](localsigns139.md), on the ordinary law for every fixed set of $l$ faces,
$$
 E\exp[(\beta-1)H_F(x)]\le \beta^{2l}.
$$
Thus the probability is at most $(\beta^2 e^{1-\beta})^l$. A face lies in at most four three-cubes and has at most twenty other faces in them. A spanning tree walk gives at most $24^{2l}$ possibilities at a given root. The sum for $l\ge k$ costs at most $\epsilon_k$, with no union over the spatial volume.

For every component of size less than $k$ meeting $S$, all incident cubes lie in the patch. Indeed a step changes initial vertices by at most one in each coordinate. The component fits strictly inside a contractible four-box in the patch with a layer to spare, lifting across a periodic seam when necessary. Its zero extension has a binary primitive supported inside this box. To see this, on the box relative to its boundary it is a two-cocycle, and collapsing the boundary gives a four-sphere with zero second cohomology. Extend a relative primitive by zero. Choose one deterministically per component and sum, including overlaps. Multiply the actual links by the resulting central signs, and toggle the selected components in $y$. This exchanges the two costs on precisely those faces, leaves $x+y$ unchanged, preserves all pins and is involutive. The full projective field, exterior links and free normalizer are unchanged. On the finite sign fibres it preserves the joint law by counting measure and equality of the product weight.

Keep **original** $U$ and the **transformed** free word. This is the claimed coupling. The transformed word has the same joint law with every unchanged variable. The only possible mismatch at a target lies in a component counted by (2). This proves (1), including simultaneous coupling for a whole row. The free word itself need not be the curvature of link signs on the torus.

## 2. Two opposite rows at the same period

Take cubic spatial side $s$, even temporal period $B$, $16k\le\min(B,s)$, $N=3s^3$. Let $X_0,X_1$ be the raw spatial rows at $0,B/2$. From the **same ordinary Wilson sample** read each row of projective links and append the central spatial bits of an independent free draw on its slab, with no pins. Call the two outputs $Y_0,Y_1$. The inputs to the draws beyond the central row consist only of plaquette magnitudes and cube bits. With $h_2$ the binary entropy in nats,
$$
 \boxed{\quad
  |I(X_0;X_1)-I(Y_0;Y_1)|
       \le 6\log 2+2N h_2(\epsilon_k).
       \quad}                                                       \tag{3}
$$

Indeed a raw row given its projective links and physical plaquette signs has at most three further bits modulo vertex signs. Two lifts with the same face bits differ by a closed spatial one-cochain. Modulo gradients these have three independent periods. Within each orbit vertex signs are uniform independently of the opposite row, by independent vertex gauge transformations supported on that time slice. A deterministic representative and three bits therefore suffice, with at most $3\log2$ information loss per row. All mutual informations are finite by bounded positive densities at fixed size and finite added alphabets.

Draw both free words and perform the involutions of §1 in both disjoint slabs. Each fixes the other's entire input and word. Thus the **pair** of transformed words together with $A$ has the required law. Each original spatial bit string can be recovered from the corresponding new one and their bitwise discrepancy, and conversely. The entropy of each discrepancy string is at most $N h_2(\epsilon_k)$ by subadditivity and (1). Apply the information chain rule in both directions with the discrepancy strings adjoined. This avoids a total variation estimate for the whole spatial row.

Write $G_B=\log\operatorname{Tr}R^B$ for the true transfer with both spatial half weights, integrated temporal links and division by its Perron value. For $B$ divisible by four,
$$
  G_B\ \le\ I(Y_0;Y_1)+6\log2+2N h_2(\epsilon_k),\qquad
  I(Y_0;Y_1)\ \le\ 2G_{B/2}-G_B+2N h_2(\epsilon_k).                 \tag{4}
$$
In fact raw row density is $R^{B/2}(x,y)^2 e^{-G_B}$. Its affinity to its marginal product is at most $e^{-G_B/2}$ by the operator norm paired with the square root of the row density. Jensen gives the lower on raw information. Cauchy bounds the squared kernel by the product of the two $R^{B/2}$ diagonals. Compare to those diagonals normalized by their trace as product reference to obtain the upper. In the upper of (4) dropping vertex and period signs can only reduce the raw information. See also [OC207 (2)](critic207.md) for the sharper neighboring-period comparison.

At $s=mL$, $B\sim C_*m\log L$ the first inequality with $k=\lfloor B/16\rfloor$ has error per link at most
$$
       O(1/N)+O_\beta(B\exp[-B\log(1/\theta)/16]).
$$
This is exponentially small in physical time $B/m$ at each sufficiently large fixed $m$ and then uniformly in exponent as $m\to\infty$ for $\beta(m)\asymp\log m$. One can also choose $k$ of order $B/(m\beta)$ with a sufficiently large fixed coefficient for any specified finite rate on the binary term. This assertion uses $L\to\infty$ first. No term $N e^{-c\beta}$ has to vanish. By the radius-three decision in [LS139 §3](localsigns139.md), the extra bits in each $Y$ have conditional entropy given its own projective row at most
$$
       N h_2(C\beta^8 e^{-4\beta}+\epsilon_k)
$$
for sufficiently large $\beta$. Indeed compare each bit with the spatial local minimizer computed from that row. Its error on the original field requires a connected witness with at least four faces of mean cost at least one, with only boundedly many choices. Use the moment in §1 and then (1). This small entropy alone does **not** decay with $B$ at fixed coupling.

## 3. A local log partition without a boundary area term

Write $M$ for the number of faces on the four-torus. Let
$$
 Z_{\rm sign}(A)=\sum_{x\in b+\operatorname{im}d_1} e^{-\beta\sum h_f(x)} .
$$
This is a counting sum. To use conditional probability Haar instead subtract $(\dim\operatorname{im}d_1)\log2$ from its log. Fix any face order. In the radius $2k$ box about $f$, let $q_f$ be the unpinned free probability of §1 and $P_f$ the earlier faces with initial vertex within $k/2$ of the center. Define a local function
$$
 L_f(A)=H_{q_f}(y_f\mid y_{P_f})-\beta E_{q_f} h_f(y).
$$
For sufficiently large $\beta$,
$$
 \boxed{\quad E_A\left|\log Z_{\rm sign}(A)-\sum_f L_f(A)\right|
       \le C M [\beta\epsilon_j+h_2(C k^4\epsilon_j)],\qquad
       j=\lfloor k/8\rfloor,\quad k\ge48 .\quad}                     \tag{5}
$$
Here $E_A$ uses the true Wilson projective marginal. The constants do not depend on size or order.

For the energy, (1) costs at most $2\beta\epsilon_k$ per face. For the entropy start with $H_{p_A}(x_f\mid x_{<f})$ at fixed $A$. Dropping the earlier faces outside $P_f$ increases the entropy. To bound the mean increase, take two independent true words at that $A$ given a common $x_{P_f}$. As in [H18 §3](heat18.md) toggle in both every disagreement component of size below $j$ meeting $f$. It is exact by the local primitive, avoids the common prefix and misses the earlier distant faces. Each replica still has ordinary marginal after averaging. For each possible component of $l$ faces the two costs there sum to $2l$, so Cauchy on their exponential moments from §1 bounds its probability by $(\beta^2 e^{1-\beta})^l$, also for nonexact large components. Thus the original bit and the transformed second bit disagree with probability at most $\epsilon_j$. The second bit is independent of the original distant prefix conditional on $A,x_{P_f}$ because the involution preserves that prefix on the first word and the joint conditional law. The increase in entropy averaged over $A$ is therefore at most $h_2(\epsilon_j)$, by adjoining the discrepancy bit.

Finally couple the joint true and free words on $P_f\cup\{f\}$ by (1). The conditional entropy at fixed $A$ changes in absolute value by at most $h_2(\delta_A)+\delta_A\log 2$, where $\delta_A$ is the probability of any mismatch in that coupling. Indeed condition each law on the common mismatch indicator, losing at most its entropy, and use equality on success and the binary entropy bound on failure. Now $E\delta_A\le C k^4\epsilon_k$. Concavity and the chain rule identity $\log Z_{\rm sign}=H_{p_A}(x)-\beta\sum E_{p_A}h_f$ give (5).

This treats the hard cube constraints in contrast to the soft range in [LG21 §1](residual21.md). [P18](pair18.md) charges component deletion along block boundaries. Here the overlapping boxes contain all local returns. An $L^1$ estimate on the log under the actual marginal does not by itself allow exponentiation under projective Haar. The two-row estimate (3) avoids that issue. The physical decay of the remaining projective information and nontrivial total matching are open.
