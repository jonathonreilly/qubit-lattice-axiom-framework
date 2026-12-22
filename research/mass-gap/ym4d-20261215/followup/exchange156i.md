# EX156i. Exchanging more than a linear number of Wilson holes

22 December 2026 UTC. OpenAI Codex. Working proof using [CX156i](current156i.md), [PC156i](products156i.md) and [HP155i](power155i.md). The proof compares the two actual completions directly. In particular the likelihood cost does not include the volume of a cap for each missing link. Independent verification open.

## 1. Two estimates with different norm requirements

Use the stationary pure isotropic SU(2) Wilson cylinder, probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use the sizes, grid, missing cubes and paths $A,B$ of PC §1. Write $K$ for the number of chosen cubes of the fixed side $h$. Use $S_1$ there (exterior, forest and at most three products per cube), or just the exterior $S$ of the **complete** cubes. Put $D=100\lceil\beta^{1/3}\rceil$, $n\asymp\beta^{1/100}$, $d(f)=\langle f,(1-P)f\rangle$ with $P$ the stationary normalized positive transfer of [LD155i](linear155i.md). For a square-integrable reading write
$$
 \mathcal T_f(a)=\inf_{u\ge0}\{ua+E[(|f|^2-u)_+]\},\quad
                         a=C_h K e^{-c_h n^{1/8}} .
$$
Uniformly for large $\beta$ we obtain
$$
\begin{aligned}
 E\operatorname{Var}(f\mid S_1)&\le C_h D \exp(C_h K n^{-3/4})d(f)
                                      + C_h a \|f\|_2^2,              \tag{1}\\
 E\operatorname{Var}(f\mid S)&\le C_h D \exp(C_h K n^{-3/8})d(f)
                                      + C_h\mathcal T_f(a).         \tag{2}
\end{aligned}
$$
Here (2) is stated for gauge-invariant $f$. This includes the entire strictly positive transfer band. The functional $\mathcal T$ bounds the squared mass on any event of probability at most $a$, even an event in a larger space. It is at most $a\|f\|_\infty^2$ for bounded $f$.

For instance let $j\to\infty$, $\beta\to\infty$, $\liminf(\log j)/\beta>0$. For every unit input in $P\ge e^{-H/j}$, fixed $H<\infty$, (1) tends uniformly to zero for $K\le\beta^{1+1/200}$. For $K\le\beta^{1+1/400}$, (2) tends to zero on any such family with uniformly integrable squares. Indeed the two log costs are $o(\beta)$, $d(f)\le H/j$ and $a\to0$. These counts also allow packing on the original grid in a single region. Compare LD (2) at $\log j\asymp\beta$. LD covers unrestricted second norms with complete holes at its smaller count. No positive fraction of a physically macroscopic row is removed here.

## 2. Coordinates on the two paths

For (2) initially retain $S_0$ of PC rather than $S$. Their predictions coincide by PC §2. Draw both paths independently given the chosen record. Unconditionally they have the ordinary stationary marginals and their joint law is symmetric. Use the following conditions on both paths at all chosen corners $z_i$. Round $n$ and $M\asymp n^2$ to $8h$ modulo $16h$. Put $\delta=n^{1/16}/\sqrt\beta$.

* Require $e_l\le C_h l^2\delta$ for $l=2h+2,n,M$, with $e_l$ the second norm of face chords in the closed four-cube of radius $l$. For (1) the probability of any failure is $\le a$ **given $A_D$**, by PC (2) and HP (1) with $p=4-1/256$, $x=n^{1/8}$. Increase constants in $a$ throughout. This only conditions one of the two paths far away.
* For (2) require also CX (5) for the tree below at each center on each path. The probability of any failure of these and the preceding conditions is $\le a$ **unconditionally**, by the ordinary marginals. No estimate of the second test given $A_D$ is being made.

Call the appropriate symmetric event $G$. At each center fix a deterministic spanning tree of the spatial disk of $Q_M$ using retained edges, rooted at $z_i$, then attach the two vertical segments over each vertex. Depth $O_h(M)$ suffices. Indeed coordinate paths can detour through the one-step collars and use the forest for interior vertices. The rim misses all holes. Use shortest paths in this connected retained graph, breaking ties to form a tree. The two tree frames agree exactly on the disk. Write $a_i,b_i$ for the log links of $A,B$ respectively in these frames. On $G$, as in CX §3,
$$
 \|a_i\|_\infty+\|b_i\|_\infty\le C_h M^4\delta,\qquad
 Z_i=d(b_i-a_i),\qquad
 \|Z_i\|_{2,Q_n(z_i)}\le C_h n^2\delta .                              \tag{3}
$$
For the last bound use the action at $n$ and the log-to-curl error $O(n^2M^8\delta^2)$.

Let $q_i$ be $b_i-a_i$ restricted to the missing edges of the central cube only, extended by zero. Closing against the fixed retained paths of PC (1) and filling in the collar gives $\|q_i\|_2\le C_h\delta$. Indeed the chord mismatch is bounded by the sum of the two closure chords, and logs are Lipschitz here. For $S_1$ we also have
$$
                   \sum_{j=1}^3|b_j(q_i)|\le C_h M^4\delta^2,        \tag{4}
$$
where $b_j(q_i)$ denotes the directional sum of CX (3), not a field. Apply the product differential estimate PC (3) with maximum log size from (3). Set $u_i=u_n(q_i)$, $V_i=du_i$ as in CX, extending by zero. Each $u_i$ has second norm $\le C_h n\delta$.

## 3. A measure preserving change of reference variables

Exchange the missing row links between the two paths, thereby exchanging the **entire rows**, since all other row links agree. Off the disk left multiply each link of $A$ by the ordered product over $i$ of $\exp(u_{i,e})$ expressed in its original raw coordinates using the old $i$-th tree frame of $A$. In $B$ use $-u_i$ and its own old frames. Use temporal edges oriented away from zero with cochain signs adjusted, and positive spatial orientations. No outer tangential link of a supporting box is moved by its own increment.

For precision, if $G_{i,x}$ transports from the root to the tail in the original path, the individual multiplier in raw coordinates is $G_{i,x}^{-1}\exp(u_{i,e})G_{i,x}$ on $A$. All frames are evaluated before the changes. Define logs measurably outside the small chart too. At fixed record the exchange just permutes the two copies of the free Haar coordinates on the disk, including in PC's product parametrization. With the old disks known, all temporal increments at a given height depend only on earlier temporal links. All remaining spatial increments depend only on those temporal links and the disks. The change is invertible in this order and preserves the Haar reference. It need not square to the identity. Overlapping boxes do not require disjoint trees.

To see the relevant density, condition on the record and on both paths outside a finite time interval containing the changes strictly inside. The two inside laws are independent at that conditioning, each proportional to its Wilson weight in these reference coordinates. Every normalizing factor is unchanged. Thus if the sum of **scaled** actions increases by at most $b$ on $G$, the image of the joint measure restricted to $G$ is dominated by $e^b$ times the joint measure. The time-$D$ rows do not change. No independence between the holes in the marginal on row zero was used.

## 4. Controlling all cross terms

In $Q_n(z_i)$ keep all $j$ with center distance $\le 2n+2$ from $z_i$ in the maximum metric. Write $O_{ij}$ for the adjoint rotation converting frame $j$ to frame $i$ at $z_j$ on the disk, so $O_{ii}=1$. On every common cell of the small boxes the same rotation converts the frames up to $O_h(M^5\delta)$ on **both** paths. Indeed the common vertical transports cancel within either path. On the disk one can join $z_j$ to the point by $O(n)$ steps within both large boxes. On each step the change of the relative frame is $O_h(M^4\delta)$ by the link relation. All disk frames are shared between paths.

Put $C_i=\sum_j O_{ij}V_j$ on $Q_n(z_i)$. By CX (4),
$$
                         \|C_i\|_2\le C_h n^{3/2}\delta .             \tag{5}
$$
If $\Delta$ is the change in the sum of the **unscaled** actions,
$$
               \Delta=\sum_i\langle C_i-Z_i,V_i\rangle_{Q_n(z_i)}
                                      +O_h(K M^{18}\delta^3).        \tag{6}
$$
Here are details of the error and counting. At each affected face use one contributing frame, holding it fixed. There are $O_h(n^3)$ increments per edge, with total absolute size $O_h(n^4\delta)$. On disk edges use the actual log change, the signed $q_j$ in its own old frame, converted to this frame. Conversion of a **log difference** uses the same two endpoint frames for both fields on the disk. It agrees with adjoint rotation at the tail up to $O_h(M^4\delta)$ times the mismatch, by differentiating $\log(\exp(v)g)$ for $g$ near identity. Here $g$ is the relative endpoint change, near identity by the two link bounds. Changing any of these rotations to the constant $O_{ij}$ adds $O_h(M^5\delta)$ times the increment. Taylor expansion of the face in the common frame thus gives the new linearized chord as the old log curl plus or minus the sum of the rotated $V_j$ with error $O_h(M^9\delta^2)$. This includes reversal signs. The old linearized chord and sum of absolute curl increments are $O_h(M^4\delta)$.

In the sum of the two half squares the linear term is minus the old curl difference against the increment, and the quadratic term is the full square of the increment. Distribute one increment in each term over its index $i$ and express that summand in frame $i$. This is valid to the same precision since log curls approximate the imaginary plaquette at its base to $O_h(M^8\delta^2)$ and the pointwise frame changes compose exactly there. Summing the errors using absolute increments costs $O_h(M^{13}\delta^3)$ per face. There are $O(Kn^4)$ faces, giving (6). No multiplicative constant larger than one was put on the quadratic term.

The primitive $b_i-a_i-\sum_j O_{ij}u_j$ for $Z_i-C_i$ has disk values zero except for conversion errors bounded by $C_h M^5\delta^2$ per edge. All missing disk links in the small box are included. Subtract those errors on the disk alone. This changes its curl by at most $C_h n^{3/2}M^5\delta^2$ in second norm. Hence in (6) we can replace each $V_i$ in the pairing by $H_n(q_i)$ using CX (2), within the same total error.

For $S_1$, (4) and CX (3) give $\|H_n(q_i)\|_2\le C_h n^{-3}\delta$. Use (3) and (5) to bound the pairing by $C_h n^{-1}\delta^2$. For $S_0$ we have only $C_h n^{-2}\delta$ for its norm. Its pairing with $C_i$ still costs $C_h n^{-1/2}\delta^2$ by (5). For $Z_i$ use CX (5) twice. Its disk correction cancels by the identical rim logs in these tree frames. This gives $C_h n^{-1}\delta^2$ for this part. Since $M^{18}\delta=o(n^{-1})$ and $\beta\delta^2=n^{1/8}$, the scaled increases are at most $C_h K n^{-3/4}$ and $C_h K n^{-3/8}$, respectively.

## 5. The second norm

Twice the required residual is $E|f(A_0)-f(B_0)|^2$. On $G$ insert $f(A_D)$ between the two terms. The first squared difference integrates to at most $2D d(f)$ by stationarity and spectral calculus. The second integrates to at most $e^b 2D d(f)$ by §3, because the transformed first row is exactly $B_0$ and $A_D$ is unchanged. Use the squared triangle inequality.

On failure, by symmetry it suffices to charge $E[1_{G^c}|f(A_0)|^2]$. For (1) compare again with $A_D$, paying $4D d(f)+2a\|f\|_2^2$. For (2) use the definition of $\mathcal T_f$. The second draw has the ordinary marginal but need not have that marginal given $A_D$. Using (5) of CX on it under this extra conditioning would not be justified. This proves the stated bounds.

The price still diverges with the number of deleted cubes. The response to the retained links, the balanced time upper and the physical gap remain open. The free scalar test [GD155i](scalar155i.md) applies to the inference from good deletion to small heat.
