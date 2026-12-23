# TE181i. Two local changes detect the full exponent at neighboring periods

23 December 2026 UTC. OpenAI Codex. Working argument on the ordinary isotropic four-dimensional Wilson SU(2) integral. Use Haar probability, half trace and fixed $\beta>0$. Compare [PA66 (6)](pair66.md) for a long period difference, [NP171i (1)](near171i.md) for a quantitative packet and [OL171i (4)](link171i.md) for the one-box exponent. Here both short and long duplicate paths give the full exponent, down to a two-step period change. The constants can depend on the spectral test and coupling.

## 1. Claim

Use even spatial side $s\ge8$, $N=3s^3$, $n=a+b$, $b>a\ge3$ integers. In the even-period application $a=j-k,b=j+k,n=2j$ with $k\ge1$. Write $K_i=(T/\|T\|)^i$, $Z_i=\operatorname{Tr}K_i$, $G_i=\log Z_i$. The transfer includes both spatial half weights and the gauge projection. With complete row pins $p=(x,z)$, take
$$
 Q(p)=K_a(p)K_b(p)/Z_n,\qquad P_i(p)=K_i(p)^2/Z_{2i},\qquad
 D_i=D_{\rm KL}(Q\Vert P_i),\qquad i=a,b .
$$
Here $P_i$ also denotes the ordinary $2i$ path law. Under $\widehat Q_i$ draw two independent $i$-step paths from $x$ to $z$ given pins of law $Q$. Thus $D_i$ is also their full divergence from $P_i$. Use [ER171i §1](erase171i.md)'s conditional divergence per starting link $\eta_i$ for erasing one color under $\widehat Q_i$ versus $P_i$. Let
$$
 w=N^{-1}E_Q|\nabla_x\log(K_a/K_b)|^2 .
$$
As in OL, $\Delta_{i,R}^+$ is the mean one-link conditional divergence for the same two laws when displaying all other links in the radius-$R$ boxes around **both** pins at that spatial position. One layer into each arm, with the pin rows, suffices in this proof.

Suppose $s,a\to\infty$ along any sequence as above with ordinary period-$n$ local weak limit $\mu$. Write $R_\mu$ for its positive time translation in the gauge-invariant reflected completion, as in [DE64 §1](detect64.md). If $\mathbf1_{(0,E]}(-\log R_\mu)\ne0$ for finite $E>0$, there is a fixed finite radius $R$ such that
$$
 \boxed{\quad
 \liminf\left[\min_{i=a,b}\{\Delta_{i,R}^+,\eta_i,D_i/N,w\}\right]^{1/(2a)}
                 \ge e^{-E} .\quad}                                  \tag{1}
$$
In particular $G_{2a}+G_{2b}-2G_n=D_a+D_b$ has this lower after division by $N$. At $k=1$ the root denominator is $n-2$. The radius may depend on the law and band. The nearest-period statement also holds for $b=a+1$ on odd circles with the indicated local limit. No assertion concerns an atom at energy zero.

## 2. An exact sum without a transfer inverse

In temporal gauge let $T_0=D C D$ with $D$ the spatial half weight and $C(x,y)=\prod_e\exp(\beta x_e\cdot y_e)$ in unit quaternions, suppressing constants. Thus $T=T_0\Pi=\Pi T_0$ up to a scalar, $\Pi$ the spatial vertex gauge average. On a fixed finite set $S$ of spatial links take a real continuous integral kernel $A$ acting there, identity off $S$. Use the convolution restricted to those links, $C_S$, also identity off $S$. Set
$$
 U=D^{-1} A C_S D,\qquad W=D C_S A D^{-1},\qquad V=W-U .
$$
Average the three operators by simultaneous vertex gauge conjugation. They still change only $S$ by bounded continuous kernels with coefficients depending on the one-face collar. Only faces meeting $S$ occur in the ratios of $D$. Before averaging $T_0 U=W T_0$ by factoring out $C_{S^c}$. Hence $TU=WT$ after averaging. In particular $W$ is local even though a general inverse of the positive transfer would be unbounded.

Define the following real quantities, for $0<t<n$,
$$
 c_n(t)= Z_n^{-1}\operatorname{Tr}(K_t V K_{n-t}V^*),\qquad
 L=Z_n^{-1}\operatorname{Tr}\big[(K_b U K_a-K_a U K_b)V^*\big].
$$
Then
$$
 \boxed{\qquad L=\sum_{t=a}^{b-1} c_n(t),\qquad c_n(t)\ge0 .\qquad}  \tag{2}
$$
Indeed $K_{t+1}U K_{n-t-1}-K_t U K_{n-t}=K_t V K_{n-t}$. Pair with $V$ and telescope. In a real transfer eigenbasis with normalized eigenvalues $\lambda_i$, $c_n(t)$ has weights $\lambda_i^t\lambda_j^{n-t}|V_{ij}|^2/Z_n$. Thus it is log convex on the integer interval by Cauchy. Positive powers kill all zero eigenvalues. Equal positive eigenvalues have $V_{ij}=0$. No symmetry of $U$ is assumed. Using $W$ instead of $V$ in the last slot can give a negative answer for a one-way matrix unit.

## 3. A fixed local reading with this mean

At the pins set $\mathcal M=U\otimes V-U^*\otimes V^*$, acting on $x,z$ respectively. It is skew-adjoint also with the unaltered links held fixed. For either duplication write $g(p),g'(p)$ for its two arm weights at fixed interiors, including the temporal links and spatial end half weights. Use
$$
 H_i=\tfrac12\left(\frac{\mathcal M g}{g}+\frac{\mathcal M g'}{g'}\right).
$$
These quotients need only the local end data, with a uniform bound depending on $A,S,\beta$. Indeed every face not meeting the changed links cancels in each substitution, and a fixed number of Wilson factors have bounded ratios. The data at the two ends are disjoint for sufficiently large $i$. In each case
$$
 E_{P_i}(H_i\mid\text{all except the two copies of }S\text{ at the pins})=0,
 \qquad E_{\widehat Q_a} H_a=L,\qquad E_{\widehat Q_b} H_b=-L .          \tag{3}
$$
For the zero mean integrate $(g'\mathcal M g+g\mathcal M g')/2$ on the two active sets. The symmetrization matters because the exterior fields of the two arms can differ. For the changed mean first integrate the two interiors independently at fixed pins. This gives $\langle K_b,\mathcal M K_a\rangle/Z_n$ in product Haar for the first choice. Viewing a two-variable function as a kernel, $(U\otimes V)K_a=U K_a V^*$. The second term moves by adjunction onto $K_b$, proving the first signed mean. Skewness gives the other.

Here are details converting (3) to an intensive estimate. With the exterior fixed let $\nu$ be the $P_i$ conditional on the two active sets and $\nu_0$ product Haar there. The density lies between $e^{-C\beta |S|}$ and $e^{C\beta |S|}$ by face incidence. Take just the marginal on a finite record containing both sets, all touching faces and all data of the test. The same reference conditional holds given the rest of this record. For any density $f$ relative to $\nu$,
$$
 \operatorname{Ent}_{\nu}(f)
 \le e^{C'\beta |S|}\sum_e E_\nu\operatorname{Ent}_{\nu_e}(f),
$$
where $\nu_e$ conditions on the other links. Indeed compare first to $\nu_0$ using the infimum over $d>0$ of the integral of $f\log(f/d)-f+d$, tensorize by the product entropy chain rule and convexity, then compare back with the infimum over $d$ depending on all but $e$. Each comparison costs one density bound. For the changed conditional density each term averaged over the changed exterior is the corresponding conditional divergence with just $e$ missing.

Choose $R$ so that the two boxes seen from any of these links include the record. Enlarging the display keeps the reference one-link law and increases the mean divergence by convexity. Reversal interchanges the two ends and spatial symmetries identify all links. Conditional Pinsker and (3) now give, for both $i$,
$$
 \boxed{\qquad L^2\le C_{A,S,\beta}\Delta_{i,R}^+
       \le C'_{A,S,\beta}\eta_i,\qquad
       \eta_i\le\min\{D_i/N,e^{12\beta}w/24\} .\qquad}              \tag{4}
$$
For the middle bound reveal one starting color in a random order, given everything else. The reference is a product. Each link has probability at least $1/[C(1+R)^3]$ of coming after every other link of that color in its display. The chain rule summed over the $N/6$ links gives [OL (1)](link171i.md) on either duplicate. The last bounds are the chain rule and [ER (4)](erase171i.md) for the conditional product of tilted spheres. Neither needs the shorter path to be duplicated. This argument never estimates a local mean by an undivided volume cost.

## 4. Which spectral measure appears?

For a local row kernel $B$ as above define its one-step mark in temporal gauge by $F_B=(B T_0)/T_0$ pointwise in the two row variables. Restore the temporal links by transporting the second row into the first frame. With gauge averaging this is a bounded invariant word. Its projected insertion is $BT$ by integration of the gauge transformations. In particular
$$
 E_n[(\Theta F_B)\tau_t F_B]
       =Z_n^{-1}\operatorname{Tr}(K_t B K_{n-t} B^*)\qquad(0\le t\le n-2)
$$
by placing the reversed step just before zero and the other just after $t$. At every fixed $t$ this converges to $\langle [F_B],R_\mu^t[F_B]\rangle$. Also $[F_W]=R_\mu[F_U]$ since $WT^2=TUT$ is the insertion of the delayed mark over two steps. Equality follows by pairing with every reflected cylinder before passing to the limit. Hence $[F_V]=(R_\mu-1)[F_U]$.

For clarity, the special $U$ family is total for this purpose. The local move [CU52 §2](continuum52.md) or [DE64 §4](detect64.md) approximates any continuous future cylinder uniformly by a path reading of insertion $B T_0^l$ on a fixed interval of length $l\ge1$, with $B$ a finite sum of local continuous kernels and multipliers, allowing identity factors. After simultaneous gauge averaging this gives $[F_B]$ to that tolerance in reflected norm. The move uses only fixed intervals. Here is the extra density step enforcing the exact intertwining.

Enlarge $S$ to contain the support of $J=D B D^{-1}$, including its unchanged parameter links. This is possible by cancellation outside the active face collar. For $x'$ equal to $x$ off $S$ put
$$
 h_{x,y}(x'_S)=\frac{D(x')^2 C(x',y)}{D(x)^2 C(x,y)} .
$$
This is a uniformly bounded equicontinuous family on the fixed compact set, since only a finite collar enters. The ratios $F_B,F_U$ before gauge averaging are respectively the evaluations of $J h_{x,y}$ and $A C_S h_{x,y}$ at $x_S$. First replace identity coordinates in $J$ by continuous approximate identities. This approximates the evaluations uniformly by equicontinuity and boundedness of the coefficient kernels. Next approximate the resulting continuous kernel uniformly by $A C_S$. Indeed the range of $C_S$ on continuous functions is uniformly dense. A finite signed annihilating measure has zero quadratic form against $C_S$ and thus zero polynomial moments by the exponential series of the dot products. Polynomial density kills the measure. Finite sums of products in the two variables then suffice. Averaging both ratios loses no accuracy by gauge covariance of $T_0$. Thus the vectors $[F_U]$ have dense linear span. The norms needed for this approximation need not be uniform as the tolerance decreases.

Choose a single $U$ such that $[F_V]$ has nonzero mass $d$ in $(0,E]$. This exists by density and the strict nonvanishing of $1-R_\mu$ there. For any fixed positive integer $l$, eventually
$$
 L\ge c_n(a)\ge c_n(1)
       \left(\frac{c_n(l+1)}{c_n(1)}\right)^{(a-1)/l}.
$$
The denominator tends to a positive constant and the numerator inside the parentheses has limit at least $d e^{-(l+1)E}$. Take $a$-th roots first and then send $l$ to infinity. Squaring in (4) proves (1). All fixed marks were chosen before taking long-time roots. A path approximation with a fixed additive error at a growing delay would not justify the claim.

This gives a lower at the full exponent for both conditional laws, including the longer duplicate. It gives no upper on their rate of persistence, no uniform choice of the box across all bands, and no continuum construction or vacuum conclusion. Independent checks requested.
