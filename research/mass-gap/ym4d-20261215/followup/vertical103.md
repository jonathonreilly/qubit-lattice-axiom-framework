# VT103. The leading small-coupling-parameter constant for the slowest lattice signal

20 December 2026 UTC. Working argument pending independent review. Use [TL103](tensor103.md)'s ordinary four-dimensional isotropic Wilson SU(2) system at probability Haar, plaquette exponent $\beta$ times half trace, symmetric gauge-projected transfer $T$ and $R=T/\|T\|$. No empirical input or framework axiom. Here small $\beta$ means **strong** bare coupling.

For every even spatial side $n\ge6$ let $\lambda_\perp$ be the norm of $R$ on the full orthogonal complement of the positive Perron vacuum. Put $a=I_2(\beta)/I_1(\beta)$ and $\delta=\beta^{1/8}$. For all sufficiently small $\beta>0$, **uniformly in $n$**,
$$
 \boxed{(1-C\beta)a^4\le\lambda_\perp\le a^4 e^\delta .}        \tag{1}
$$
Thus the lattice energy is $4\log(4/\beta)+O(\beta^{1/8})$, since $a=\beta/4+O(\beta^3)$. In particular every centered vector $v$ with $\langle v,R^w v\rangle>0$, for all integers $w,j\ge0$, satisfies
$$
 \frac{\langle v,R^{w+j}v\rangle}{\langle v,R^w v\rangle}
       \le (a^4e^\delta)^j .
$$
The upper on $\lambda_\perp$ uses the **whole** thermal trace. A single plaquette gives the other direction only. In contrast with TL103 the exponent now matches the leading coefficient as $\beta\downarrow0$. No competitive explicit interval at moderate coupling is asserted.

## 1. Compress pure tubes before pricing propagation

On a time circle of even period $B\ge6$, divide every plaquette factor by its Haar integral $2I_1(\beta)/\beta$. As in [OA60 §2](outside60.md), a face of degree $m\ge1$ contributes
$$
         (m+1)I_{m+1}(\beta)\chi_m(U_p)/I_1(\beta),
$$
where $\chi_m$ is the trace of the $m$th symmetric power and the constant term is one. Its absolute value is at most $(C\beta)^m$ for $0<\beta\le1$, directly by the power series and $|\chi_m|\le m+1$. On the finite lattice all expansions below before taking logarithms converge absolutely. A polymer is a nonempty assignment of positive degrees on a connected set of faces, adjacency by sharing a lattice link. Different polymers must have disjoint link supports. The weight $w$ is the Haar integral of the product. This gives the normalized partition by disjoint families, because distinct supports integrate separately.

At each time interval form the spatial graph of the **temporal** active faces only. Its vertices are the temporal links and an edge is the face over a spatial bond. Decompose this graph into nonempty connected components. These lie inside individual polymers, so mark every such component once by $z x_t$, with $t$ the interval. An isolated vertex with no active edges does not count. The link integral at a leaf vanishes. Hence in a nonzero term every component contains a cycle. A component of total harmonic degree four must be one elementary square of four fundamental faces, since the spatial girth is four and $n\ge6$. Call this a square. Every other temporal component has total degree $m\ge5$. Call each such component, and separately each individual active spatial face, a defect of its respective degree.

Integrating the four temporal links of a square gives exactly
$$
              a^4\chi_1(U_{p,t})\chi_1(U_{p,t+1}),              \tag{2}
$$
where $p$ is its spatial square. Orient the faces coherently. Each temporal link appears once in each sense, giving $1/2$ and the matching of the two color indices by orthogonality. This cancels the four factors of two, leaving the two boundary traces, real on SU(2). No other component uses these temporal links.

Join successive identical squares through a common row if no defect uses any of their four spatial links there. The intermediate row integral of the two characters is exactly one since the product around the square is Haar. These four links are unused elsewhere. In fact, at a square's outgoing end **either** a defect touches one of those four links **or** this continuation is forced. Otherwise each of the four links must be used by a face in the next temporal interval, because a singly used fundamental link has zero integral. Those four next faces are in one connected temporal component, necessarily the identical square in the absence of a defect. The same assertion holds backwards. Distinct squares on the same interval cannot use a common temporal vertex.

Consequently a polymer containing no defect is just one periodic tube of length $B$, weight $a^{4B}$. In any other nonzero polymer the squares split uniquely into maximal open runs of lengths $1\le l\le B$, cutting also at a defect even if the next square is identical. Each costs at most $4a^{4l}$ after all pure interiors have been integrated, since the two endpoint characters are bounded by two. This includes a run with coincident endpoint rows. Each outgoing end uses a spatial link touched by a defect. Distinct outgoing ends use distinct such links, and a degree-$m$ defect has at most $4m$ spatial links. A sharper count is useful. Assign each outgoing end first to any active spatial face sharing one of its links. Each such face can be assigned at most two ends. Indeed the ending squares are on the same interval and have disjoint vertex sets on that row, so the edges used on this face are vertex-disjoint. For any remaining end all four outgoing links must continue into the next interval. They belong to a single nonsquare temporal component, since together they form a connected cycle and continuation by the identical square was already joined. Assign it there. A degree-$m$ temporal defect can receive at most $m/4$ such ends by edge disjointness. Count all other contacts, including contacts between runs at a row with defects, when deciding connectivity.

## 2. The absolute sum after compression

Evaluate marks at the positive price $z_0=a^{-4}e^{-\delta}$, $x_t=1$. This gives a square run weight at most $4e^{-\delta l}$. Each defect costs at most $C^m\beta^{m/5}$, since $a\ge c\beta$ and a temporal one pays $a^{-4}$ only once, with $m-4\ge m/5$. Spatial faces pay no mark. Transfer $\beta^{2/5}$ per open run from the assigned defect. A spatial face of degree $m$ starts with $m$ powers of $\beta$ and retains at least $m-4/5\ge m/5$. A temporal defect retains at least $m/5-(2/5)m/4=m/10$ powers. The pieces and their weight majorants $u$ are

| Piece | $u$ | Upper on number of touched links |
|---|---:|---:|
| Defect of degree $m$ | $C^m\beta^{m/5}$ spatial, $C^m\beta^{m/10}$ temporal | $4m$ |
| Open run of length $l$ | $4\beta^{2/5} e^{-\delta l}$ | $16l$ |
| Isolated periodic tube | $e^{-\delta B}$ | $16B$ |

Use the original link support of every piece, including the links already integrated. For a fixed link there are at most $C_1^m$ defects of degree $m$ containing it. A face has bounded degree in the adjacency graph. Traverse a spanning tree of at most $m$ faces in at most $2m$ steps starting at a face containing the link, then use at most $2^m$ compositions for the positive multiplicities in first-visit order. There are at most $C_1 l$ runs of length $l$ containing the link, by choosing a nearby spatial square and the position of the interval within the run. A bounded number of isolated tubes can contain that link.

Set $\epsilon=\delta/100$. For all sufficiently small $\beta$ and then all even $B\ge B_0(\beta)$, uniformly in spatial side and link $b$,
$$
 \sum_{P\ni b}u(P)e^{2\epsilon |S_P|}
 \le C_2\left(\beta^{1/5}+\beta^{2/5}\delta^{-2}
                       + e^{-\delta B/2}\right)\le\epsilon .        \tag{3}
$$
Indeed temporal defects start at $m\ge5$, the run sum uses $\sum_{l\ge1} l e^{-\delta l/2}\le C\delta^{-2}$, and $2/5-2/8>1/8$. Taking $B_0$ of order $\delta^{-1}\log(1/\beta)$ with a sufficiently large constant suffices.

The connected piece families containing $b$, with extra factor $\exp(\epsilon\sum_P |S_P|)$, have sum at most $\epsilon$. Induct on the number of pieces allowed. Choose a root containing $b$. The connected components after its removal each meet a root link, so the sum of their individual prices is at most $\epsilon |S_{\rm root}|$. Ignoring incompatibilities costs at most the exponential of this sum by expansion over unordered collections. Original pieces are distinct and every original collection occurs at least once. Apply (3) to the root. This gives for polymers $\pi$ with $N_\pi$ temporal components
$$
          \sum_{S_\pi\ni b}|w_\pi| z_0^{N_\pi} e^{\epsilon|S_\pi|}
                      \le\epsilon.                              \tag{4}
$$
Every original assignment is recovered from the pieces. Each interior character pair has been integrated exactly once.

## 3. Passing through the logarithm

For clarity, the degree in the time marks does not count purely spatial assignments. Use the absolutely summable power series algebra in $z$ with norm $\sum_k|c_k|z_0^k$ and fix all $|x_t|\le1$. One may also keep separate absolute coefficients for the $x_t$ with radius one. By (4) deletion of a link changes the log by norm at most $\epsilon$. In detail for a set of allowed links $V$ let $\Xi(V)$ be its disjoint polymer sum. Write $\Xi(V)/\Xi(V\setminus b)$ as one plus the sum over polymers touching $b$ of their marked weights times $\Xi(V\setminus S_\pi)/\Xi(V\setminus b)$. Inductively the last ratio has norm at most $e^{\epsilon(|S_\pi|-1)}$ by deleting the remaining links. The norm of the increment from one is at most $\epsilon e^{-\epsilon}\le1-e^{-\epsilon}$. Hence its logarithm is defined by the convergent series and has norm at most $\epsilon$, proving the induction starting with the empty set. This also constructs the real logarithm on the nonnegative real axis within the polydisc, with no assumption of a unit constant coefficient in $z$.

For $B$ and $2B$ use identical $x_t$ modulo $B$. Setting any one of them to zero cuts all interactions across both corresponding lifts. The double partition then factors into two identical cut single partitions, as all remaining component marks are formed separately inside individual time intervals. Thus every term of the log difference must use every $x_t$ and has $z$-degree at least $B$. Evaluating at one and canceling the original face normalizers yields
$$
 0\le \log\operatorname{Tr}R^B\le 2\log Z_B-\log Z_{2B}
             \le 16\epsilon B n^3 z_0^{-B}.                     \tag{5}
$$
Here the partition functions $Z$ include the original weights. The first inequalities follow from the positive normalized spectrum with top one, and the last uses four links per lattice site. First take even $B\to\infty$ at fixed $n,\beta$. For any nonleading eigenvalue $\lambda$, $\lambda^B\le \exp(16\epsilon Bn^3 z_0^{-B})-1$ proves the upper of (1).

## 4. A lower on the actual slowest return

In temporal gauge the unprojected one-step kernel is $D(x)C(x,y)D(y)$, with $D$ the spatial half weight and $C$ product of $e^{\beta x_e\cdot y_e}$ on unit quaternions. Its strictly positive normalized top function $\psi$ is invariant under spatial gauges by uniqueness, and it has the physical Perron eigenvalue $\Lambda$. Inserting the gauge projection leaves all pairings between invariant functions unchanged. Fix the four links $S$ of a spatial square and let $\chi$ be the fundamental trace around it. Use $v=(\chi-c)\psi$, $c=\int\chi\psi^2$, a nonzero centered vector.

Write $f=D\psi$. Its log oscillation under changing the four links, uniformly in all the other links, is at most $40\beta$. Indeed $f=D^2 C f/\Lambda$ and only sixteen or fewer spatial plaquettes and four crossing terms change, by at most $2\beta$ each. Factor the crossing outside $S$ by independent standard four-dimensional Gaussians $g_e$ via
$$
 e^{\beta x\cdot y}=E_g e^{\sqrt\beta g\cdot x-\beta/2}
                            e^{\sqrt\beta g\cdot y-\beta/2}.
$$
Integrate the outside row variables against $f$ times these positive factors on either side. The two resulting functions on $S$ coincide, and after dividing by their Haar means both equal $b_g=1+O(\beta)$ uniformly in $g,n$, by the oscillation bound. Their squared means supply the same positive mixing weights for both numerator and denominator below.

Let $K$ be the normalized four-link convolution (each link divided by its Haar integral). It is positive semidefinite with $K\chi=a^4\chi$, since the tilted one-coordinate mean equals $I_2/I_1$. Haar gives $\int\chi=0,\int\chi^2=1$. The norm of $v$ is computed using the Perron equation on one side. Thus the Rayleigh quotient is a ratio of integrals of
$$
 \langle b_g(\chi-c),K b_g(\chi-c)\rangle,\qquad
 \langle b_g(\chi-c)^2,K b_g\rangle
$$
with those same weights. The one-sided formula for $c$ similarly averages $\langle b_g\chi,K b_g\rangle$ against the normalization $\langle b_g,K b_g\rangle$, so $c=O(\beta)$. The denominator integrand is $1+O(\beta)$. Projection onto the unit vector $\chi$ bounds the numerator below by $a^4|\langle\chi,b_g(\chi-c)\rangle|^2=a^4(1+O(\beta))$. All constants are volume independent. This proves (1).

## 5. Scope and checks

Compare Jens Langelage, Gernot Münster and Owe Philipsen, [Fig. 1 and (13)–(14)](https://arxiv.org/pdf/0805.1163#page=6), on the leading closed tube and the distinct capped correction. Their finite-order count does not by itself bound an arbitrary delayed return. The extra estimate here sums all pure lengths before absolute values on defects and takes the long-period limit before varying the side. The simpler tilt on total degree in TL103 loses a constant per propagation step. Default-branch and open-PR searches for Wilson strong coupling tube returned no hits. No priority claim.

A two-level factor of energy $E$ in lattice units would change the norm to at least $e^{-E}$ and add $\log(1+e^{-BE})$ to log heat. A vanishing $E$ fails (5) for all sufficiently large $B$ even with arbitrarily small overlap on the chosen plaquette. A level above the lower spectral bound is compatible. At physical spacing tending to zero in this small-$\beta$ range, (1) eliminates finite-energy centered signals. The result cannot provide nontrivial continuum matching. At large $\beta$ the defect price in (3) fails. Any extension must control interactions between repeated non-square sections, with cancellation before the absolute sum.

[Finite checks](vertical103.py) count allowed degree-four sections, verify the transfer of the degree budget and exercise the character contraction. No infinite-limit conclusion follows from these checks.
