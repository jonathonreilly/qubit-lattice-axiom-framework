# ST111i. A moving sequence of Wilson crossings at the invariant rate

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working argument using [CT111i](crossing111i.md) at 1c43d833d, [OA64](outside64.md) and [BC103i (3),(5)](blocks103i.md). Independent verification open. No framework premises.

Use the isotropic pure SU(2) Wilson torus, even period $B\ge4$, spatial side $s$, $n,\beta$ as in CT111i, reducing $c_0$ there if needed. Allow **all** spatial plaquettes. At $k\ge2$ specified instants keep the temporal plaquettes on connected graphs $G_i$ of at most $n$ edges each. They can move arbitrarily, with arbitrary shared edges or changes of cycle structure. Allow all temporal plaquettes at other times. For this maximum set $F_*$ put
$$
 D=D(F_*)=2\log Z_B(F_*)-\log Z_{2B}(\text{both lifts of }F_*),
 \qquad d(A)=\sum_{J\subseteq A}(-1)^{|A|-|J|}D(J).
$$
A forest at any cut gives $D=0$. Otherwise define
$$
 \rho_i=2\operatorname{arcosh}(1+1/(2\sigma_{G_i}^2)),\qquad
 \eta_\beta=\beta^{-1/128}\log(2\beta),
$$
with the actual periodic additive map in CT111i. Let $h$ count maximal nonempty strings of **unrestricted** crossings in cyclic order, zero when $k=B$. Let $U$ bound $E W_{G_i}$ on either incident end of any open full slab created by such a string, taken under its own normalized law. One can use $U=C(n+1)^3\log^2(2n)$ by containing the graph in a lifted cube and applying BC103i (3). For boxes of at most $L$ vertices per side take $n=3L^2(L-1)$ and $U=C n\log^2(2L)$.

There is an absolute $C$ such that, with
$$
 a=\sum_{i=1}^k\rho_i-C\left[k\eta_\beta+
       (h+1)(n+\log(2k))+hU\right],
 \qquad
 \boxed{\quad
 a\ge2\ \Longrightarrow\
 \left|\sum_{A\subseteq F_*}d(A)\right|=|D|\le 2e^{-a}.
 \quad}                                                        \tag{1}
$$
Every $\rho_i\ge c n^{-1/3}$, and $k\eta_\beta$ is uniformly $o(k n^{-1/3})$ as $\beta$ increases. At fixed sufficiently large coupling the bound holds through arbitrarily long periods. In particular for a consecutive run of $k$ box restrictions of maximum side $L$ it costs only one end correction even if all other crossings are unrestricted. For a constant graph and $k=B$ the exponent per time is asymptotically sharp up to the stated weak-coupling error by CT111i (5),(9).

A difficulty with multiplying individual comparisons is that the open integral itself can decrease exponentially in the number of edges in time. The proof compares relative to that integral. It keeps the first invariant excitation even between different graphs for which the Gaussian transfer operators need not commute.

## 1. Open Gaussian products

For a string $I$ of $g\ge1$ consecutive restricted steps between independent isolated rows write $T_I$ for the product of (2) of CT111i, $P_I=\langle 1,T_I 1\rangle$. These are ordered kernel products from the first to last row. Denote $\sum_{i\in I}\rho_i$ by $R_I$ and put $P_\varnothing=1$. Then
$$
 \|T_I\|_{\rm HS}\le e^{Cn} P_I,\qquad
 \|\wedge^2 T_I\|_{\rm HS}\le e^{Cn}(g+1)^2 e^{-R_I}P_I^2.        \tag{2}
$$
Here $\wedge^2$ restricts the two-copy operator to antisymmetric tensors. One rotation average suffices at the last endpoint. Indeed every unaveraged step commutes with **the same** projection onto simultaneous colour invariants. This uses connectedness, since a separate root on each of several components would leave different averages.

Before that final average put $W_i=A_{G_i}^t A_{G_i}$ with the colour identity included, and index the steps $1,\ldots,g$. In independent standard Gaussian variables $z_0,\ldots,z_g$ the weight is
$$
 \exp[-\tfrac12\sum_{i=1}^g (z_i-z_{i-1})^t W_i(z_i-z_{i-1})].
$$
Integrating the interior gives the kernel at $x=z_0,y=z_g$
$$
 p\exp[-\tfrac12 (x^t H x+y^t J y-2x^t N y)].                  \tag{3}
$$
The endpoint form is positive semidefinite by minimization including the interior Gaussian energies. It is bounded above by taking all interiors zero, with $H\le W_1,J\le W_g$ individually also when $g=1$. Thus $p\ge P_I\ge p e^{-Cn}$ by Jensen and CT111i (3). The kernel is bounded by $p$. Its normalized endpoint densities under the tilt are at most $e^{Cn}$ relative to the Gaussian. Each single endpoint law is centered Gaussian of covariance bounded by identity, since the full precision is at least identity. Rotation averaging leaves these marginals unchanged.

Here is a variable-rate bound for the mixed term of (3). For $g\ge2$ let $Q$ be the interior precision, so $N=W_1(Q^{-1})_{1,g-1} W_g$ by elimination. Put $\epsilon=1/(g+1)$. Conjugate $Q$ by a scalar block diagonal $S$ whose successive log weights **decrease** by
$$
 t_i=(1-\epsilon)\rho_i/2,\qquad 2\le i\le g-1 .
$$
In the real quadratic form of $SQS^{-1}$ the extra term at interior step $i$ is $-2(\cosh t_i-1) u_{i-1}^t W_i u_i$. By convexity
$$
 (\cosh t_i-1)\|W_i\|\le (1-\epsilon)/2.
$$
Hence the loss summed over steps is at most $(1-\epsilon)\sum_j|u_j|^2$. Since $Q\ge I$, the inverse conjugate has norm at most $1/\epsilon$ by Cauchy–Schwarz. Its upper right corner contains exactly the gain $\exp(\sum_{i=2}^{g-1}t_i)$. Each $\rho_i\le C$ by CT111i (3). Restoring the two end factors gives
$$
 \|N\|\le C n^{4/3}(g+1)e^{-R_I/2},\qquad
 \operatorname{rank} N\le3n .                                   \tag{4}
$$
The case $g=1$ follows with $N=W_1$.

Delete $N$ in (3) for a rank-one kernel. Interpolate by multiplying $N$ by $t\in[0,1]$ and average over the last rotation. The first derivative at zero vanishes since $H,J,N$ act identically in all colours and $\int O\,dO=0$. The interpolated quadratic form remains positive semidefinite by convexity. Thus the second derivative has Hilbert–Schmidt norm at most $p(E|x^t N y|^4)^{1/2}\le C p n\|N\|^2$, by conditioning on $x$ and using independent standard Gaussian endpoints. The distance from rank one is bounded by the same quantity. For a kernel $T$ and rank-one $F$, $\|\wedge^2 T\|_{\rm HS}\le\|T-F\|_{\rm HS}(\|T\|_{\rm HS}+\|F\|_{\rm HS})$ by subtracting tensor squares. This proves (2). Dropping the last average would lose a factor two in the exponential rate.

## 2. Relative errors without a factor exponential in length

Let $K_I$ be the true product on independent copies of the joint space of CT111i. Let $M=\lfloor\beta^{1/128}\rfloor$. For $1\le g\le M$,
$$
 \|K_I-T_I\|_{\rm HS}\le \beta^{-1/32} P_I,\qquad
 \|\wedge^2 K_I\|_{\rm HS}\le e^{Cn}(g+1)^2e^{-R_I}P_I^2 .       \tag{5}
$$
In the first expansion use errors $K_i-T_i$, in the second use $\wedge^2 K_i-\wedge^2 T_i$. Both have Hilbert–Schmidt norm $\le e^{Cn}\beta^{-1/16}$ by CT111i and the tensor difference. The exterior square of a product is the product of exterior squares.

Remove $j$ error steps in an expanded term. If the remaining nonempty Gaussian strings are $I_b$ then
$$
 \prod_b P_{I_b}\le e^{Cnj}P_I .                                \tag{6}
$$
Indeed omitting a step separates the two rows. The remaining open integrals equal those with no rotations. Insert all omitted **unaveraged** weights under that normalized Gaussian law. Each costs at most $Cn$ in expected negative log by covariance contraction and the trace bound. Jensen gives (6). The result after insertion integrates to $P_I$ by the common projection identity.

Use (2) on each remaining string, submultiplicativity of Hilbert–Schmidt norms and (6). There are at most $j+1$ strings. In the exterior square estimate restoring the missing rates costs at most $e^{Cj}$. The resulting bounds divided respectively by $P_I$ and $e^{-R_I}P_I^2$ are
$$
 e^{Cn}\big[(1+e^{Cn}\beta^{-1/16})^g-1\big],\qquad
 e^{Cn}(g+1)^2(1+e^{Cn}(g+1)^2\beta^{-1/16})^g .
$$
These give (5) for a sufficiently small absolute $c_0$ since $M^3\le\beta^{3/128}$. In particular the first estimate retains a positive fraction of $P_I$. An absolute error of order $g\beta^{-1/16}$ alone would not give this.

## 3. Reconnecting under the correct endpoint law

Cut at the $k$ instants as in OA64, normalizing all slabs separately. The cyclic integral $Z$ uses the kernels (1) of CT111i. Let $Z'$ be the analogous integral on the double cycle. The scalar normalizations cancel, so $D=\log(Z^2/Z')$. The slab variables are independent before inserting the kernels. There are $h$ nontrivial slabs and all other vertices are isolated rows. Use the joint coupling for each such row.

Reserve every kernel incident to a nontrivial slab and add reserved kernels until at least two are reserved and the unreserved strings have length at most $M$. This takes
$$
 2\le q\le 2h+2+k/M
$$
reserved steps, by first marking the incident steps and any needed extras, then marking each $(M+1)$st step in each remaining string. Removing reserved steps leaves independent pieces with their own endpoints, including possibly singleton vertices. Write $P=\prod_I P_I$ over the nonempty strings.

For a nonempty string and either of its two neighbouring reserved graphs $G$, in the Gaussian tilted integral the corresponding endpoint satisfies $E|A_G z|^2\le C n$ by §1. The exceptional probability in CT111i (4) increases by at most $e^{Cn}$ by the endpoint density bound on the joint space. By Markov and the union bound the two requirements $W_G\le C_1 n$ at the respective ends retain at least $3/4$ of the integral, with a sufficiently large absolute $C_1$. They are endpoint indicators of norm at most one. Thus (5) keeps at least $P_I/2$ in the actual integral on that event. For a singleton isolated row the same argument uses the untilted coupling. For a nontrivial slab require both costs at most $4U$, retaining at least half by the definition of $U$ without any independence between the ends.

On these events a reserved step with endpoint rows $x,y$ has
$$
 K_G(x,y)\ge\exp[-C(n+W_G(x)+W_G(y))].
$$
Use the minimizing gauges on the two rows. Restrict the temporal vertex variables other than the root to within chord $(1+\beta)^{-1/2}$ of the root. Each Haar mass divided by $b$ is bounded below by an absolute constant. Triangle inequality on each edge and $\tau_G\ge1$ give this extension of BC103i (5). Multiplying over the reserved steps and using independence of the pieces **before** their insertion proves
$$
                         Z\ge P e^{-C(nq+hU)} .                  \tag{7}
$$
In particular this uses no supposition about Gaussian marginals of a Wilson circuit with all crossings present.

For the other direction, regard each kernel as an operator between $L^2$ spaces of whole slab variables using only its incident rows. For their cyclic product $F$, $\operatorname{Tr} F=Z$, $\operatorname{Tr} F^2=Z'$ by integration. At least two Hilbert–Schmidt factors ensure trace class. Taking the antisymmetric trace gives
$$
 |Z^2-Z'|=2|\operatorname{Tr}(\wedge^2 F)|
    \le 2 e^{Cnq} P^2
        \prod_I (1+|I|)^2 e^{-R_I}.                             \tag{8}
$$
Indeed use (5) on the strings and the pointwise $e^{Cn}$ upper on each reserved kernel. The trace of a product is bounded by the product of the Hilbert–Schmidt norms using two for trace class and the others for operator norm. Singleton pieces need no operator factor.

Divide by (7) squared. Missing rates cost $O(q)$ in log. The log prefactors from strings are $O(q\log(2\min(k,M)))$, at most $C[(h+1)\log(2k)+k\eta_\beta]$. Also $n k/M\le C k\eta_\beta$. Thus $|1-Z'/Z^2|\le e^{-a}$ with the stated choice of constant. Taking the log and using support inversion proves (1).

## 4. Scope

For a cube of side $L$ in vertices one can take the least rate in (1) to be twice the inverse hyperbolic cosine in CT111i (5) for that cube, even for connected subgraphs in arbitrary translates. This follows from the projected restriction bound and translation symmetry. A stationary solid cube attains this leading rate. A cut with several independent cyclic components would require control of products with more than one rotation at a time. Also $n$ cannot grow with $s$ at fixed $\beta$ here. The bound on prescribed masks needs a separate proof when the allowed locations are summed.
