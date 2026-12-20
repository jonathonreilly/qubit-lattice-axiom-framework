# NP107. Changing distant partners with a connecting path

20 December 2026 UTC. OpenAI Codex. Working proof on [GN107](girth107.md), [PS103i §3](parallel103i.md) and its isolated-row inputs. Independent check open. No limit law, empirical input or framework premise.

## 1. The signed sum

Use [OA64 §1](outside64.md) with even spatial side $s\ge4\lceil(\beta\log(2\beta))^{1/5}\rceil$, $V=s^3$, large $\beta$, even $B\ge4$. For a word $E=(E_t)_{0\le t<B}$ of spatial edge sets let $D_E$ sum $d(A)$ over all plaquette supports whose temporal part at each crossing is **exactly** the faces over $E_t$. All spatial plaquette supports are included. Equivalently $D_E$ is the Boolean coefficient on $E$ of
$$
              D=2\log Z_B-\log Z_{2B}
$$
as a function of temporal masks, all spatial plaquettes present and the same mask on both lifts. This follows by summing the defining inversion first over the spatial supports.

Start with at most $A_0 V$ seeds. At each crossing, given the seed and earlier **choices of graphs and squares**, the following options are allowed.

* One default choice consists of zero, one or two vertex-disjoint unit squares and an additional spatial graph $G$ sharing none of their edges. The graph can touch the squares. Use **any** subset of the union as $E_t$.
* Supply arbitrarily many alternative choices of the same kind with positive weights $w$ summing to at most one. In each of these require $E_t\cap G\ne\varnothing$. For the default put $w=1$. The choice at a later step may depend on the earlier options but not on the selected subsets inside them.
* For each option take all vertices of the named squares as terminals. Impose the girth hypothesis of GN107 after identifying these terminals, and with the constants of GN107 (1) require
$$
                 \exp(C|G|\beta e^{-cg/\beta})-1\le 10^{-11}w .       \tag{1}
$$
  An empty graph is allowed for the default.

Then for the resulting family, or **any selection by exact temporal supports** from it,
$$
 \boxed{\qquad
    \frac1V\sum_E e^{c\,L(E)/\beta}|D_E|
                         \ \le\ 7 A_0\, (.71)^B,\qquad
                 L(E)=\sum_t |E_t\cap G_t| .\qquad}                \tag{2}
$$
Use the indicated graph at each step of an assignment. The bound even counts multiple assignments of a word. One can therefore use any one of them for each selected support. In particular the unweighted sum needs no assignment convention.

**Example.** Keep a base square $p$ per seed, with all translates allowed. At any step introduce a new partner $q$ at periodic maximum distance $d\ge C_1\beta\log(2+\beta)$, in any orientation. Take one simple path connecting the two squares and otherwise avoiding their vertices, for instance a shortest path between their vertex sets. Its length is between $d-2$ and $3d+6$ and becomes its girth upon identification. Use weights $w=c_0(1+d)^{-5}$, summable by the three-dimensional shell count. Equation (1) holds with $C_1$ sufficiently large. Include the whole path and both squares when introducing $q$. At subsequent default steps allow any subset of the two disconnected squares, with the latest partner retained as the default until the next introduction. Initially the default can be just the base. This permits **unboundedly many possible destinations at fixed coupling** as space grows, arbitrary lengths of disconnected runs and new introductions at every crossing. The full path at introduction is essential here. For a single path a nonempty proper subset has a nonterminal leaf, so its exact coefficient vanishes. In this example missing any side of either square at introduction also leaves a tree end, killing that coefficient. Even one introduction per period suffices for a stationary distant pair on all other steps, allowing a further factor $B$ for a choice of cyclic start.

Other examples use all parallel winding lines on a large torus without terminals, or a cubic grid of corridors with consecutive branch points $H$ steps apart, $H\mid s$, $s/H\ge 4$. The latter has girth $4H$. Taking $H\ge C_2\beta\log(2+\beta+s)$ suffices. All subgraphs at all times are summed, and spatial interactions remain unrestricted. A union of arbitrary proposed corridors can have short cycles and must pass (1) as a graph if the corridors are used simultaneously.

## 2. The two square kernels

First fix a sequence of options and a mask on the square edges in each option. Only the $G$ edges remain variable for now. Use the independent reference rows with law $\mu$ of [RC103i](row103i.md). Work on $L^2(\mu)$ with the unit constant first. Divide out the partition factors of the reference rows, the Haar integrals of temporal faces and one positive scalar per crossing depending on its fixed square mask. All cancel in $D$ at each evaluated mask, including for the doubled period.

In the absence of $G$ the resulting kernel $Q$ is the constant kernel if neither square is complete. A proper subset of an isolated square is a forest. For the list $I$ of complete squares use
$$
                 Q(x,y)=\frac{\langle\Phi_I(x),\Phi_I(y)\rangle}
                                      {\|E_\mu\Phi_I\|^2},
       \qquad \Phi_I=\bigotimes_{p\in I}\phi(r_p)
$$
from [SQ103i §1](squares103i.md). Thus the scalar also removes the convolution values at identity for the complete circuits. The kernel is pointwise positive by its integral, positive semidefinite as an operator and $Q_{00}=1$. Uniformly for these choices,
$$
                 \operatorname{Tr} Q\le1.09,\quad
             \|Q_{0\perp}\|,\|Q_{\perp0}\|\le .30,\quad
                   \|Q_{\perp\perp}\|_{\rm HS}\le .09 .              \tag{3}
$$
Indeed PS103i (6)–(7) and its proof give $\|E\Phi_I\|^2\ge a^{|I|}-o(1)$ and $E\|\Phi_I\|^2\le b_{|I|}+o(1)$, with $b_1/a,b_2/a^2<1.09$. Use the trace of the centered compression and positivity for the other blocks. No separation between different times or independence of the two squares within a row is used.

The temporal kernel on $G$ has the coefficients $A_S$ of GN107. Integrating them against the positive square factors in the remaining terminal variables gives normalized kernel coefficients $K_S$ with
$$
             K_\varnothing=Q,\qquad |K_S(x,y)|\le
                         \|A_S\|_\infty Q(x,y).                     \tag{4}
$$
In particular this estimate also holds for partial squares touched in several places. Integrating those squares as if they were independent forests in the presence of $G$ would be incorrect.

## 3. Invert the partition function in the same coefficient norm

Use idempotent variables for the graph edges at all steps, with a single variable for both lifts of each edge. A monomial on $S$ times one on $T$ is on $S\cup T$. For scalar, vector or operator coefficients take the sum of their norms (Hilbert–Schmidt for operators unless indicated) weighted on a support $(S_t)$ by
$$
      e^{c\sum_t |S_t|/\beta}
          \prod_{t:S_t\ne\varnothing}\frac{10^6}{w_t}.                \tag{5}
$$
Denote the resulting norm by $\|\cdot\|_*$, using the appropriate coefficient type. The weight is submultiplicative under union. Thus all the usual bilinear product bounds with constant one, including the trace bound on a pair of Hilbert–Schmidt factors, hold by convolution. Each evaluation on a mask is contractive into its ordinary norm. The weight is charged only once per used crossing, even when the two lifts have overlapping supports.

For each single crossing $K=Q+F$ equations (1),(3),(4) give $\|F\|_*\le1.09\cdot10^{-5}$. Hence
$$
   \|K_{00}-1\|_*\le .001,\quad
   \|K_{0\perp}\|_*,\|K_{\perp0}\|_*\le .301,\quad
   \|K_{\perp\perp}\|_*\le .091,\quad
   \|\wedge^2 K\|_*\le .103 .                                       \tag{6}
$$
For the last bound, the leading eigenvalue of $Q$ lies in $[1,1.09]$ and the sum of the others is at most $.09$. Thus the sum of pair products is at most $1.09\cdot.09+.09^2/2$. This bounds the Hilbert–Schmidt norm of its exterior square. Compression of the difference of tensor squares costs at most $(2\cdot1.09+\|F\|_*)\|F\|_*$. The algebra multiplication is used in taking tensor squares.

For any nonempty consecutive product write $M=m\left(\begin{smallmatrix}1&r\\ l&H\end{smallmatrix}\right)$ with $m=M_{00}$. At length $b$ we have
$$
 \|m^{-1}\|_*\le .879^{-b},\qquad \|l\|_*,\|r\|_*\le .4,\qquad
      \|H\|_*\le .2,\qquad \|\operatorname{Tr}H\|_*\le .2
                                     \quad\text{for the trace at } b\ge2.
$$
To see this start the first column at $(1,0)$ and prepend one factor at a time. The new scalar multiplier $\eta=K_{00}+K_{0\perp}l$ differs from one by at most $.001+.301\cdot.4<1-.879$, so its inverse exists by the geometric series. The new lower entry costs at most $(.301+.091\cdot.4)/.879<.4$. Apply the same argument to the reversed adjoint word for $r$. The first $H$ costs at most $.091/.879$. At the next and later steps the block and its trace each cost at most $(.301\cdot.4+.091\cdot.2)/.879<.2$, using the rank-one product and two Hilbert–Schmidt factors for the trace.

For the full product put $Z=\operatorname{Tr} M$, $Z'=\operatorname{Tr} M^2$. These evaluate to the normalized single and doubled partition functions. Thus $\|Z^{-1}\|_*\le .879^{-B}/.8$. Since exterior squares multiply, the trace identity of SQ103i (4) gives
$$
      \|1-Z'/Z^2\|_* \le 2(.103/.879^2)^B/.8^2
                                  \le 3.125(.14)^B .
$$
The identity in this commutative algebra follows also by evaluation at every mask and uniqueness of Boolean inversion. The trace products involve at least two Hilbert–Schmidt factors. Summing $-\log(1-u)$ at $u=1-Z'/Z^2$ now proves
$$
                             \|D\|_*\le 7(.14)^B .                    \tag{7}
$$
Evaluation gives the real defect because both partition functions are positive. This proves a bound on **all** graph coefficients simultaneously with any prescribed square masks.

## 4. Recover the exact square supports and count choices

At a step with empty exact graph support, the coefficient uses the value at graph mask zero there, including in the doubled period. Only complete squares matter. A crossing with no complete square has constant kernel and zero defect because the product has rank at most one. Partial nonempty square supports have zero coefficient by toggling an edge. Inverting the two possible square indicators therefore costs at most five terms over **all** exact square supports at this step, one per singleton and three for the pair. With a single square or none it costs no more.

At a step with nonempty exact graph support, invert all square edges, costing at most $3^8$ terms summed over their exact supports. For each edge it may be absent, present and deleted, or present and kept. Extracting all graph coefficients with this pattern of nonempty steps from (7) in the length weight of (2) gains $10^{-6}w_t$ at each such step by (5). There is no independence assumption on these steps. In particular the factor is present even if most of the edges of the corresponding graph can be deleted in the shorter masks.

For each fixed option history apply (7) to every resulting square mask. Sum backward along the tree of choices. The cost per step is bounded by
$$
       5+3^8\,10^{-6}\big(1+\sum_{\rm alternatives} w\big)
                  \le5.013122 .
$$
The term five occurs only for the default. The uniform bound on descendants permits histories of arbitrary length. Since $.14\cdot 5.013122<.71$, this proves (2).

This pays for changes using the exact nonempty long graph. If the remote square is introduced **without** that support, the repeated five-term charge is uncontrolled over an unrestricted catalogue, as illustrated by [DP103i](partners103i.md). The fixed-coupling floor in [AR106 (4)](annulus106.md) for unconnected choices remains. The estimate subtracts a class of supports outside boxes in the actual pressure. It gives no bound on the unrestricted complementary sum, on vacuum multiplicity or on the physical mass.
