# AC123b. Arbitrary raw second norms with an exceptional boundary lift

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match123. Same-lineage working argument with [AC123](match123.md) and the arbitrary-pin estimate [PX114i (1)](pins114i.md). No independent verification.

## 1. A common record for every pair

Use AC123's ordinary Wilson law, regions, observation $A$, conditional copies and crossing $\mathcal E$. Assume also PX114i (1) for finite Wilson boxes with arbitrary tangential pins. It is a bound for the specification, independent of which surrounding law supplies the pins. For all sufficiently large $\beta,d$, there are constants $c,C>0$ and a single event $D$ measurable from the **adjoints alone** with
$$
 \rho=\min(1,C(1+n)^3e^{-c\beta d}),\qquad P(D)\le\sqrt\rho .
$$
Retain the collar adjoints always. Only on $D$ retain also the SU(2) links on $\partial B$ (one lift sign per boundary link given the adjoints). Denote this record by $Z$. Uniformly over all $F(X),G(Y)$ of raw second norms at most one,
$$
 \boxed{\quad
  \left|E\{[F-E(F\mid Z)]G\}\right|\le 4\sqrt\rho .
 \quad}                                                        \tag{1}
$$
In particular this is an operator norm estimate, including normalized indicators of arbitrarily small probability. The event $D$ is independent of the choice of readings in the sense that the same rule works for all of them. Its evaluation may use the exact Wilson law.

## 2. Uniform estimate for a single field

We need an event $H$ on the middle of the collar with
$$
   \mathcal E\subset H(U)\cup H(V),\qquad
   P(H\mid X,Y)\le\rho\quad\text{almost surely}.                 \tag{2}
$$
Take a large fixed positive integer $l$. For a prescribed simple sequence of $l$ neighboring faces in a cube of radius $r=l+3$ about a vertex of the first face, call it expensive if its sum of face costs $h_p$ is at least $l$. By AC123 (1) its probability is at most $e^{C_0l-\beta l/12}$. Given arbitrary tangential links of the cube of radius $2r$, the same probability is at most
$$
  \exp\{C_0l-\beta l/12+C_1\beta+C_2r^3\beta^{17/80}(\log\beta)^{3/4}\}
        \le e^{-\beta l/24} .                                   \tag{3}
$$
Indeed take the whole space for the second event in PX114i (1) and average over the other pin in the original law. The coefficient $C_1$ is absolute because the outside radius to clearance ratio is two. Fix $l$ large enough to absorb $C_1$, then take $\beta$ large enough for the remaining terms. This order matters.

Along a crossing, retain a simple consecutive subpath with all face centers at maximum-norm distance from $B$ between $d/4$ and $3d/4$, of length at least $k=\lfloor d/3\rfloor$. The distance changes by at most one per step, so take the last entrance from below before first exceeding the upper level. Truncate to $k$ faces. For $d\ge100r$ all the radius-$2r$ cubes about chosen vertices fit strictly between the walls. Partition this path in order into $a=\lfloor k/l\rfloor$ consecutive pieces of $l$ faces, ignoring the remainder. On a marked path every piece is expensive in at least one copy, since the two costs on each face sum to two. Define $H$ for one field as existence of any such **geometric** path with at least $a/2$ expensive pieces. This definition does not test the second copy.

For any prescribed path and prescribed subset of $\lceil a/2\rceil$ pieces, retain greedily at least $c_1 k/l^5$ pieces with disjoint radius-$2r$ cubes separated by at least two lattice steps. Indeed a chosen center discards at most $C r^4$ other choices by counting distinct first faces within distance $4r+3$. Conditional on all exterior and surface links of these cubes, the interiors are independent Wilson specifications. Both $X,Y$ are outside them. Charge (3) for every retained piece and integrate the pins. A union bound over $2^a$ subsets and at most $C(1+n+d)^4 20^k$ paths gives
$$
 P(H\mid X,Y)\le C(1+n+d)^4 20^k 2^a e^{-c_2\beta k/l^4}.
$$
To get the cubic prefactor stated above, start the subpath at the first face after the last visit below $d/4$ before the first exit above $3d/4$. Its center lies in a layer of width one. Include this start restriction in $H$ throughout. Thus $C(1+n+d)^3$ suffices, and the factor $(1+d)^3$ and all path counts are absorbed by decreasing $c$ and increasing the fixed lower bound on $\beta$. This proves (2).

## 3. Averaging the second replica

Set $p(A)=P(H\mid A)$, $D=\{p(A)>\sqrt\rho\}$. Markov gives the claimed size. Versions may be averaged under vertex gauges since $H$ is invariant. On $D$ the conditional mean given $Z$ equals $M=E(F\mid U_{\partial B})$ by the Gibbs rule. Its replacement costs zero against $G$, even with the factor $1_D$. On $D^c$ it equals $QF$ of AC123. The involution there preserves $A$, so the remaining error equals
$$
 E\{1_{D^c}1_{\mathcal E}[F(U)-F(V)]G(U)\}.                     \tag{4}
$$
For the same-copy term restricted to $H(U)$ use (2) against $|F(U)G(U)|$ for cost at most $\rho$. Off $H(U)$, the conditional chance of $H(V)$ given all of $U$ is $p(A)\le\sqrt\rho$ on $D^c$, giving cost at most $\sqrt\rho$. For the cross term on $H(U)$, Cauchy costs at most $\sqrt\rho$ by (2) applied to $|G(U)|^2$. On $H(V)$ use $|F(V)|^2$ instead. Hence the direct bound is $\rho+3\sqrt\rho$.

Since $\rho\le1$ this gives (1). More generally taking $D=\{p>t\}$, $0<t\le1$, yields $P(D)\le\rho/t$ and error at most $(\sqrt\rho+\sqrt t)^2$. Indeed on $H(U)$ in the cross term the squared $G$ factor costs $\rho$ and the squared $F(V)$ factor with $1_{H(U)}1_{D^c}$ costs $t$ by conditional independence. Interchange the roles on $H(V)$.

### With no arbitrary-pin input

There is also a direct correction assuming only AC123. In one copy let $H$ mean some simple inner-to-outer path has total cost at least its length. Then (1) of AC123 and the path count give $P(H)\le\eta$ and $\mathcal E\subset H(U)\cup H(V)$. Fix $0<t<1$, use $D=\{P(H\mid A)>t\}$, and set
$$
 F^*=1_{D\cup H} M+1_{(D\cup H)^c}QF .
$$
It uses one additional flag $1_H$ computed on the lifted collar and retains the inner boundary lifts only on $D\cup H$, of probability at most $\eta/t+\eta$. Its raw norm is at most $\sqrt2$. The error is at most $t+\sqrt{3t}$.

Indeed the replacement on $D\cup H$ is exact by the Gibbs rule. On $D^c$ the remaining integrand is
$$
  1_{H(U)^c}(F(U)-F(V))G(U).
$$
On $\mathcal E$ the same-copy product costs at most $t$, since $H(V)$ is then necessary. On $\mathcal E^c$ swap the same-copy term, denoting the first swapped field by $U'$, extended by $U'=U$ on $\mathcal E$. This moves the flag as well. The remaining terms are $F(V)G(U)$ times
$$
  1_{\mathcal E^c}1_{H(U')^c}-1_{H(U)^c}.
$$
Its modulus is at most one and its support is contained in $H(U)\cup H(V)\cup H(U')$, of conditional probability at most $3t$ given $A$ on $D^c$. Here the involution preserves the law conditional on $A$. Apply Cauchy conditionally using $E[|F(V)G(U)|^2\mid A]=E[|F|^2\mid A]E[|G|^2\mid A]$, then Cauchy over $A$. This gives the claim without assuming the flag remains fixed by the exchange. Unlike (1), the fallback decision requires a test of the actual lifts on every draw.

## 4. Matched scope

Under the same buffer and reflection assumptions as [AC123 §2](match123.md), (1) gives
$$
 \|[F]-[E(F\mid Z)]\|^2\le4\sqrt\rho
$$
for every raw unit reading, since the reflected residual is in $Y$ and has raw norm at most one by orthogonal projection. Hence at $\beta\ge b\log m$, $b>0$, a single sufficiently large constant collar thickness gives totality on the **entire raw second-norm buffered completion** for this enlarged record. At arbitrary $\beta\to\infty$ choose $d=o(m)$ as in AC123 with the constants here. Apply to each whole bounded-support word including any products satisfying the same raw bound. Common time pairings, the constant and the simple vacuum on MA63's inputs transfer. These statements concern local measurements of the actual marginal, with no modification to its action.

The exceptional lift is needed by this proof even though its average number of signs can tend to zero. At logarithmic running take the fixed width large enough that $O(m^3)\sqrt\rho\to0$. In particular (2) controls $H$ under either squared input. It does **not** imply the same bound for $p(A)$ under a squared input, which changes the law of the common adjoints. For an abstract example, let a rare visible label $A=1$ have probability $s$. Conditional on this label draw an independent fair choice between a bad state and a good state. On the good state let $X=Y$ be a fair sign, elsewhere set $X=Y=0$. Then $P(H\mid X,Y)$ for the bad state is at most $s$, while $p(A)=1/2$ on the whole support of $X^2$. The normalized signs remain perfectly correlated and have conditional mean zero given $A$. This example distinguishes the probability statements alone. It need not satisfy the geometric swap.

Even an abstract exchange on the good event need not suffice. Take $P(A=1)=s$, set $H=X=Y=0$ at $A=0$, and at $A=1$ draw $H$ of probability $1-\delta$, $X=Y=1-H$. For $0<s,\delta<1$, $P(H=1\mid X,Y)\le s$. In two conditional copies declare a crossing if their flags differ. Off crossing the two inner values agree so the identity exchanges them. Yet $F=X/\sqrt{s\delta}$ and $G=Y/\sqrt{s\delta}$ have unit raw norms and the error against $G$ on replacing $F$ by its conditional mean given $A$ is $1-\delta$. The pairing of every $A$-measurable raw unit with $G$ is at most $\sqrt\delta$. These are abstract probability tests, with no Wilson realization claimed. For the gap and no-gap controls use the separating Markov rows in AC123. No physical gap estimate follows.

[Finite algebra controls](extension123.py) test the tilted probabilities, adaptive cost and two-copy terms. The additional input is PX114i, applied locally on disjoint cubes before any adjoints are revealed. The exchange sources are those of AC123.
