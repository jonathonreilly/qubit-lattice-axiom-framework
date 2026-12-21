# CB136. A neutral test on the ordinary Wilson circle, with negligible initial winding cost

21 December 2026 UTC. Working proof for the supplied model, including the two-coordinate witness supplied in the hostile reading. No empirical or framework input. The smallness estimate in §4 remains open.

## 1. Hide the relative flat sign only

Use the full normalized pure SU(2) Wilson transfer $R$ of [SP136](slope136.md) on a spatial cube of even side $s$. Let $M\ge8$ be divisible by four and take $K=R^{M/2}$, $Z=\operatorname{Tr}K^2$. Use real Haar coordinates throughout. Write $S_a$ for the eight flat spatial center flips as in [J9](joint9.md). Generate the two antipodes of the ordinary periodic Wilson law and apply an independent uniform $S_a$ to the first row. The resulting joint and product densities are
$$
 A(x,y)=\tfrac1{8Z}\sum_a K(S_a x,y)^2,\qquad
 H(x,y)=q(x)q(y),\qquad q(x)=K^2(x,x)/Z .
$$
Here $K^2(x,x)$ means operator composition on the diagonal. The relative sign is hidden. In particular the square **precedes** the sign average. For every prefix $z$ in $Y$ alone the eight choices at $X$ have the same conditional weight, since the law of $X$ given the unflipped $Y$ is being randomized. More precisely, given the displayed $X=x$ before observing $z$ the latent sign is uniform by marginal invariance. **After** observing $(x,z)$ the latent sign weights are proportional to the ordinary prefix densities at $S_a x$. Keep these updated weights in the link forecast. Equivalently use the complete orbit of the unaltered $X$, retaining the same ordinary $Y$. No sampling of a twisted field is needed.

Define $v_i$ and $C=E_A[1\wedge\sum_i v_i]$ exactly as in [ST134 §1](stopped134.md) using $A,H$, so $v_i=\int(f_i-h_i)^2/[2(f_i+h_i)]$ for the two current conditional densities. Values are invariant under the displayed sign, so this expectation can be evaluated on the original histories. Write $B=A-H$. The stopped likelihood proof there gives
$$
 \tfrac12\int \frac{B^2}{A+H}\le6C,\qquad
 \|B\|_1\le 2\sqrt{6C},\qquad
 Z\le 8(1-6C)^{-2}\quad (6C<1).                                      \tag{1}
$$
Indeed the second inequality uses Cauchy. For the third, affinity is at least $1-6C$. Nonnegativity of $K$ bounds $\sqrt A$ by $\sqrt{8/Z}$ times the kernel of $P_0 K$, where $P_0$ averages the flat flips. Pair against $\sqrt q\otimes\sqrt q$ and use $\|P_0K\|=1$. The factor eight cannot be removed from the last estimate by sign invariance alone.

## 2. Two bounded readings detect a hidden neutral state

Let $\lambda>0$ be any eigenvalue of $K$ on the neutral complement. Choose a real orthonormal pair $u,v$ of Perron vector and associated eigenvector. Then
$$
                   \frac{4\lambda^2}{(1+\lambda)^2}
                               \le Z\|B\|_1 .                         \tag{2}
$$
Neither a supremum bound on the eigenvectors nor a lower bound on their overlap with chosen packets enters.

To see this, diagonalize $K$ and the commuting flips with eigenvalues $\lambda_i$ and characters $e_i$. In quadratic forms on bounded tests
$$
        Z A=\sum_{e_i=e_j}\lambda_i\lambda_j
                          (\phi_i\phi_j)^{\otimes2}.
$$
The notation denotes a real rank-one kernel. Use Hilbert–Schmidt convergence followed by first-norm convergence of squares, or finite partial sums in this eigenbasis. The off-diagonal terms involving the chosen pair contribute $2\lambda(uv)^{\otimes2}$. In the diagonal terms subtracting $Z H$ exactly projects away the coefficient vector $(\lambda_i)_i/\sqrt Z$ from the features $(\lambda_i\phi_i^2)_i$. Projection onto the unit vector proportional to $(\lambda,-1)$ in the selected two slots therefore gives the additional lower bound $\lambda^2(u^2-v^2)^{\otimes2}/(1+\lambda^2)$. These two lower bounds add because their feature coordinates are disjoint.

Put $w=(u^2-v^2,2uv)^T$, $h=u^2+v^2=|w|$, $g=w/h$ wherever $h>0$ and zero otherwise. Set
$$
 J=\int hgg^T,\qquad D=\operatorname{diag}(\lambda^2/(1+\lambda^2),\lambda/2).
$$
Test $Z B$ on each coordinate of $g$ and add. Since $|g(x)\cdot g(y)|\le1$ and $\operatorname{Tr}J=2$,
$$
 Z\|B\|_1\ge\operatorname{Tr}(JDJ)
          \ge (\operatorname{Tr}J)^2/\operatorname{Tr}D^{-1}
          =4\lambda^2/(1+\lambda)^2
$$
by matrix Cauchy. This works also for essentially disjoint or very small supports. For two states in different characters the off-diagonal coordinates are gone and this inference fails.

In particular
$$
                C\le1/2400\quad\Longrightarrow\quad
                  \theta(10M;s^3)<1/4.                              \tag{3}
$$
Indeed $Z\le 8(400/399)^2<8.05$ and $\sqrt{Z\|B\|_1}<0.9$ by (1). Thus every such $\lambda\le9/11$. Sum $\lambda^{20}\le(9/11)^{18}\lambda^2$ over the entire neutral complement and use $8.05(9/11)^{18}<1/4$. There is no factor for the number of states.

**A stronger exponent at higher precision.** For $e=\|\sqrt A-\sqrt H\|_2\le\sqrt{12C}$, the same eigenvalue is $O(e)$ as $C\to0$. Here is a bound even for a rare state. Replace the previous two tests by
$$
 g=\frac{(\lambda v^2,\sqrt\lambda\,uv)}{u^2+\lambda v^2},\quad
 t=\int\frac{u^2v^2}{u^2+\lambda v^2},\quad d_0=\int q g_1 .
$$
Use zero on a double zero. Since $|g|^2=g_1\le1$, expanding $A-H$ in the difference of square roots gives $\int B(x,y)g(x)\cdot g(y)\le2e d_0+e^2$ by Cauchy. The diagonal features after projection are precisely $\lambda_i(\phi_i^2-q)$. Keeping the first coordinate on those for $u,v$, and the second coordinate on their off-diagonal term, gives
$$
 Z(2e d_0+e^2)\ge(\lambda t-d_0)^2+\lambda^2(1-t-d_0)^2+2\lambda^2t^2
       \ge [d_0^2+\lambda^2(1-d_0)^2]/2 .
$$
The last step pairs each square with one $\lambda^2t^2$. Thus for $J_*=\sqrt{4Z^2+2Z}$,
$$
 (d_0-2Ze)^2+\lambda^2(1-d_0)^2\le J_*^2e^2,\qquad
 \lambda\le J_*e/[1-(2Z+J_*)e]
$$
when the denominator is positive. For $e\le1/100$, use $Z\le8/(1-e^2/2)^2$ from the affinity to obtain $\lambda<1/4$ and $\theta(3M;s^3)\le8.05/256<1/4$. This option shortens the period at a tighter tolerance.

## 3. Three long paths leaving a triangular order

For each large even side $s$, choose a deterministic link order with a tree, three wrap seeds and only plaquette closings thereafter as in [CP110 §§2–3](period110.md). The following choice has
$$
     \sum_{\rm seeds} E_A v_i \le C_1\exp(-c s^3/\beta)
           \qquad(2\le\beta\le c_1 s^3) .                            \tag{4}
$$
It works also on the ordinary law with the sign displayed. Its purpose is to discard the **first three charges in this ordered sum**. All three actual seed values are still kept in every later prefix. This argument by itself removes no charged eigenstate.

Use integer coordinates from zero through $s-1$. Begin with the three positive coordinate cycles meeting at zero. For each axis replace an internal segment by a path visiting every vertex of a rectangular box. For example take $h=2\lfloor s/16\rfloor$ and the axial interval $[s/2,s/2+h-1]$ with both transverse intervals $[0,h-1]$. The three boxes are disjoint and each misses the two other axes. In the first transverse layer follow the usual path through successive parallel rows, reversing direction after each row and joining their ends. Start at the lower corner. In successive layers alternate this path and its reverse, joining matching ends along the axis. Since the number of layers is even, the path ends at the old axis in the last layer. The three new cycles share just the root and each has at least $h^3-1$ private edges.

Delete the three old wrap edges, keeping them as seeds. The remaining three paths form a tree on their vertices. For every unused vertex take one incoming edge from a nonnegative neighbor of coordinate sum one less. These edges extend the tree since their parent chains strictly descend until they hit the tree. Reveal this tree from the root, then the wraps. Inside each box one can complete each transverse plane by plaquettes. The one connection between consecutive rows propagates along the rows, then the one connection between consecutive planes propagates throughout the plane. The old axes are thus present. Every nonorigin vertex now has a known incoming edge from a smaller coordinate sum, including each box minimum. To fill a second incoming edge in a different coordinate at that vertex, the opposite two edges of the square are already known by induction on that sum. Finally propagate each known wrap over the transverse grid by wrap plaquettes. Skip known links. This uses a distinct closing face at every new step. Gauge invariance at the new vertex makes every tree cost zero, even given $X$.

For each cycle select at least $c_2s^3$ private edges such that no two lie on a common face, by greedy selection at degree at most 18. At fixed tree assignments the seeds correspond to the three based products by separate Haar-preserving maps. Root-fixed gauge averaging makes all the tree assignments independent Haar, independent of the based products even given $X$. Discard the tree pins **before** conditioning on all links except the selected edges of the current cycle. Earlier products are exterior measurable. With or without the remote sign-averaged pin the conditional selected links are independent normalized six-face laws, with quaternion field length at most $6\beta$. Equivalently condition first on the full latent sign. All fixed intermediate products on the path can be absorbed by left and right rotations. CP110's character contraction and two-factor Fourier tail bound after (3a) put the resulting density within $C e^{-c s^3/\beta}$ of one uniformly, taking $c_1$ small. This survives averaging over the true exterior and the latent sign. The triangular cost between the two mixtures is bounded by half their first-norm difference, proving (4). A raw edge conditioned with the tree pins still present would not have this convolution law.

## 4. What remains at fixed physical time

Choose $M/m\to A_*>0$ and $s/m\to D_*<\infty$ with $10M\le\eta s$ for J9, both on the specified meshes. Use the phase tuning of [MP112](match112.md), with its additional (3a) inputs if omitting the seeds. Those give $\beta_m=o(s^3)$, while MP112 (2) alone would not. At every triangular link apply [LC135 (3)–(4)](local135.md) with $\ell=12\log(2N m)$, $N=3s^3$, **using the sign-averaged conditional means before evaluating the discriminator**. The law of $Y$ is unchanged, hence so are the closing face tails. Every conditional forecast is still a mixture of normalized six-face laws, and each polynomial vector has $O(\log^3 m)$ entries. Thus on the additional inputs it suffices to prove
$$
      \boxed{\qquad E_A[1\wedge\sum_{\rm triangular}v_i^\circ]
                             \le 1/3000 .\qquad}                      \tag{5}
$$
Without those inputs add the three original seed costs in mean to the left side. The omitted errors tend to zero. By (3) and [SP136 (1)–(2)](slope136.md) the resulting physical rate on the indicated phase inputs is at least $1/(8D_*)$ after arbitrary waits, taking space first at each cutoff. The price is a much smaller period-to-side ratio than ST134 and a tighter tolerance. At the original aspect one still obtains (3) without this propagation claim. A separate full finite-cube gap is stronger.

For independent estimation one ordinary two-row history suffices for the outer law. At a prefix the first forecast uses a conditional draw given the displayed orbit and prior links. One may sum the eight posterior weights exactly if given the eight prefix integrals. Independent replicas inside a product must draw fresh latent signs from that posterior, then fresh conditional fields. Sharing a sign would square before averaging. The LC135 §4 mean error and ideal cost per independent draw apply to these mixtures. There is no bound here on generating the exact conditional fields efficiently.

**Failure tests.** A hidden neutral level of physical energy tending to zero makes the right-hand conclusion of (3) impossible, even with vanishing local overlap. The zero-deleted massless gas fails for the first momentum at $10M\le\eta s$, also with a parity projection retaining its second excitation. A massive gas can pass at a sufficiently large fixed $A_*$ and fixed aspect. For trivial flips the upper in ST134 (1) applies directly. Tensoring with independent symmetric binary modes carrying three separate signs can raise the ordinary heat almost eightfold, while their sign-averaged joint law is exactly a product. This verifies why the new test escapes that particular obstruction. Charged levels detectable in other correlations can still make it fail. The blind test has no implication for extra invariant states outside the indicated completion.

**Decision.** [DW136](critic136.md) rules out a full ordinary seed in a larger coupling window. Try (5) there before treating failure as evidence against the physical phase. Test triangular increments late in the order, retaining the dependence of the eight weights on the entire prefix. A hidden neutral mode cannot be discarded by the orbit average. [Finite controls](blind136.py) check the graph order, coefficients and distinctions between projections. All claims are working mathematics.
