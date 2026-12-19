# IB74. The obstruction persists for gauge-invariant blocks

19 December 2026 UTC. Input 8f54d7d9. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent review open. [VB74 §2](visible74.md) changed a gauge coordinate. Here the detecting variables are norms of magnetic sums inside the two blocks. We use the first plaquette moment from [H17](heat17.md). Compare the magnetic phases of [PS71](phase71.md) and [GX71 §3](gibbs71.md). The order below requires no power relation between block size and coupling. The central point is to retain an **arbitrary conditioning outside the pair** in the local limit, with error in mean.

## 1. The block test

Use ordinary isotropic Wilson SU(2) on the tori tiled as in VB74. Let $\beta,k\to\infty$ jointly. Take two blocks $D,F$ sharing a coordinate face. Store in each block a variable built from its own links. Write $X,Y$ for these two variables and $Z$ for every other block's data. Let $Y'$ be a fresh sample conditional on $Z$, independent of $X,Y$ given $Z$. Put
$$
 A_{DF}= E\left\|\mathcal L(X\mid Y,Z)-
                    \mathcal L(X\mid Y',Z)_{\rm kernel}\right\|_{\rm TV}.
$$
In the second term evaluate the **same** conditional kernel of $X$ at $(Y',Z)$. There is no change to the joint law defining that kernel. This mean is bounded above by the usual worst conditional influence of $F$ on $D$, and by one.

Each of the following choices satisfies, uniformly over all such positions and orientations,
$$
                 \boxed{\displaystyle A_{DF}\longrightarrow 1.}   \tag{1}
$$

* The two variables retain all gauge-invariant readings of their own boundary links, for example the block wall configurations modulo independent vertex gauges. Only closed loops and invariant contractions internal to each wall will be needed.
* The two variables retain [WT74](weight74.md)'s unprocessed thin-wall labels, even with cells that are not equivariant. This gives another proof of the asymptotic obstruction there for the true weight in the indicated range.
* Either choice can retain additional data from its own block. $Z$ can include the full outside links. In the invariant case even fixed finite lists of invariant bits per block suffice for a strict failure of the row sum test, as specified in §4.

In particular the matrix of these means has lower limiting spectral radius at least eight when all the blocks use the first choice, by the minimum row sum bound. The estimate holds for typical conditional comparisons in the sense of (1), since the variation is bounded by one.

## 2. A conditional Gaussian limit on fixed zero-sum tests

Choose a root in the interface region, at tangential distance tending to infinity from every lateral edge. Every fixed box around this root eventually lies within $D\cup F$. Use positive lattice directions, write $d$ for the forward cubical coboundary, $d^*$ for its counting adjoint, and $\Delta=dd^*+d^*d$ for the nonnegative componentwise lattice Laplacian. Pair cochains using one orientation per cell and the real Euclidean inner product, including three color components. Use fixed paths from the root to the base of each face $p$ in such a box, with product $G_p$. Set
$$
       L=\sqrt\beta,\qquad F_p^0=L\,\operatorname{Im}(G_p U_p G_p^{-1}),
                 \qquad U(g)=\langle F^0,g\rangle .
$$
Here $U_p$ is the oriented plaquette holonomy. For every finitely supported real two-cochain $g$ with sum zero separately in each orientation and color, and any exterior data $Z$ as above,
$$
 \left\| E[e^{iU(g)}\mid Z]-
     \exp\{-\langle g,\mathcal P g\rangle/2\}\right\|_1\to0,\quad
 \mathcal P=dd^*\Delta^{-1}.                                      \tag{2}
$$
The last operator is the bounded Fourier projection onto exact two-forms, defined off zero frequency. The limit includes every fixed joint characteristic function by linear combination. It concerns fixed patches first.

We give the details. By H17 (1) applied at $\beta/2,\beta$, convexity gives $\beta E\sum_p(1-\operatorname{Re}U_p)\le C V$ for $V$ vertices. Translating each orientation gives $\|L(1-U_p)\|_2\le C$. For every fixed contractible loop the same estimate holds with a loop-dependent constant, by filling it with finitely many conjugated elementary faces and the chord triangle inequality. The boxes lift injectively for large $k$. For clarity, the filling can be obtained by interchanging adjacent lattice steps to sort the coordinate letters, inserting one face for each interchange of different axes, then cancelling opposite steps. Thus replacing any fixed transport to a face by another costs $O(L^{-1})$ in first norm for $F_p^0$, by multiplying the loop error by the second norm of the scaled curvature.

On each fixed cube,
$$
                  \|(d F^0)_{\rm cube}\|_1=O(L^{-1}).              \tag{3}
$$
Indeed by peeling the five faces spanning the boundary of the sixth, the oriented boundary product transported along appropriate paths is identity, with each face appearing once. This follows by cancellation of paired edges after attaching the faces of the disk one at a time along their common boundary arcs. In a product of unit quaternions the error after retaining just the linear increments about identity is bounded by the sum of products of pairs of chord distances, by telescoping. Take imaginary parts multiplied by $L$, use the second moments and then change the transports as just proved.

For a fixed finitely supported one-cochain $h$, vary each link at $x$ by left multiplication with infinitesimal imaginary quaternion $\operatorname{Ad}_{G_x^{-1}}h_{x,i}/L$, where $G_x$ is a fixed root path to $x$. Use the resulting vector field $\partial_h$ on the product of Haar spaces. Its divergence is $O_h(1/L)$ pointwise by differentiating the finitely many path coefficients in the left frames, whose constant generators preserve Haar measure. With $H=\sum_p(1-\operatorname{Re}U_p)$,
$$
       \partial_h(\beta H)=U(dh)+o_{L^1}(1),\qquad
       \partial_h U(g)=\langle dh,g\rangle+o_{L^1}(1).             \tag{4}
$$
To see the signs, a forward occurrence inserts the generator before the edge, and an inverse occurrence inserts its negative after the inverse. Move the insertion to the start of the face along the prefix and conjugate to the root. The resulting scaled generator is $\pm h_{x,i}$ up to a rotation around a fixed loop differing from identity by $O(1/L)$ in second norm. In the action derivative use $-\operatorname{Re}(aU)=a\cdot\operatorname{Im}U$ for imaginary $a$. The error after summing is $O(1/L)$ by Cauchy–Schwarz. For the second identity use $\operatorname{Im}(aU)=a+O(|a||U-1|)$. Differentiating a transport conjugation costs $O(1/L)$ times the norm of the scaled imaginary part, by the commutator. This proves (4) even for links occurring in their own coefficient paths.

Multiply by any $Z$-measurable test of modulus at most one. It is unchanged by the variations. Haar adjunction in the actual measure therefore gives, uniformly over those tests and $0\le t\le1$,
$$
 \left\|E[(U(dh)-it\langle dh,g\rangle)e^{itU(g)}\mid Z]\right\|_1=o(1).
                                                                    \tag{5}
$$
There is no need to assume flatness conditional on every rare exterior.

Here is why the zero-sum condition suffices. Put $J=I-\Delta/16$ on the infinite lattice, a walk staying still with probability $1/2$ and moving to each neighbor with probability $1/16$. Let $u_m=\sum_{l=0}^{m-1}J^l g/16$, $h=d^*u_m$. Then
$$
                 g=dh+d^*d u_m+J^m g,\qquad
                 \|J^m g\|_{\ell^1}\longrightarrow0.              \tag{6}
$$
For the last claim write each component as a finite sum of neighboring delta differences by the zero sum. Two walks started one step apart can be coupled to meet almost surely. Until meeting, interchange the probabilities $1/16$ of one positive step in the separating direction and an equal portion of the holding probability in the second walk, matching all other steps. The separation is a lazy symmetric one-dimensional walk stopped at zero. Its chance to hit $a$ before zero starting at one is $1/a$ by the linear hitting equation, with finite-interval exit almost sure. This proves the claim.

For fixed $m$ equation (3) handles the middle term in (6) by adjunction. The last term costs at most $C\|J^m g\|_{\ell^1}$ in first norm, by the uniform plaquette moment. Also $dh\to\mathcal P g$ in second counting norm by Fourier transformation, since the multiplier of $dd^*\Delta^{-1}$ is an orthogonal projection and that of $J^m$ vanishes almost everywhere. In (5) take the joint limit in $\beta,k$ first, then increase $m$. Consequently the conditional characteristic function $\phi(t)$ satisfies $\|\phi'(t)+t\langle g,\mathcal P g\rangle\phi(t)\|_1\to0$ uniformly for $0\le t\le1$. Here the derivative exists in first norm by integrability and the estimates use fixed $m$ before removing its error. The integrating factor with $\phi(0)=1$ proves (2).

For any fixed finite vector of such readings, conditional probabilities of Gaussian continuity sets converge in first norm to their Gaussian values. First use Fourier inversion on smooth compactly supported tests by (2) and dominated convergence. Approximate indicators above and below on compact sets and control the remaining mass in mean by the uniform second moments. This also holds after an error tending to zero in probability for the original law, by bounding the expected conditional probability of the discrepancy.

## 3. An almost common signal on the two sides

Call the direction across the interface time just in this section. On the adjacent inner layers of $D,F$ use tangential $12$ plaquettes. Choose smooth nonnegative nonzero compactly supported $b$ on $\mathbb R^3$. For fixed large integer $a$ take the same scalar weights on the two layers,
$$
       g_a(x)=a[b(x/a)-b((x-e_1)/a)] .
$$
Use all three colors with the same transports. Within a layer one can use only paths in that layer to its local root, and take the norm of the resulting sum. The connecting path from the common root to that local root is just one common rotation which drops out. This gives a gauge-invariant test from that block alone. The plaquettes and paths fit in its wall for all sufficiently large $k$. Fixed choices of paths can also be changed using the estimate preceding (3).

For fixed $a$, (2) gives a limiting pair of three-dimensional isotropic Gaussians independent across the three color pairs. Write $v_a$ for either variance per color and $c_a$ for the cross covariance. Put $r_i^2=4\sin^2(p_i/2)$, $A=\sum_{i=1}^3 r_i^2$. The diagonal entry of $\mathcal P$ on the $12$ component is $(r_1^2+r_2^2)/(A+4\sin^2(t/2))$. This follows by writing $d$ as exterior multiplication by the forward symbols and $d^*$ as contraction by their conjugates. Thus
$$
 v_a=\int |\widehat g_a(p)|^2
            \frac{r_1^2+r_2^2}{\sqrt{A(A+4)}}\,\frac{d^3 p}{(2\pi)^3},
 \quad 0\le v_a-c_a\le \tfrac12\int |\widehat g_a(p)|^2
                           (r_1^2+r_2^2)\,\frac{d^3p}{(2\pi)^3}.     \tag{7}
$$
Integrals are over the principal Brillouin cube. Integrate the reciprocal denominator in the normal frequency $t$ by $u=\tan(t/2)$. For the difference insert $1-\cos t$ and cancel against the normal part of the denominator.

The upper on the difference is $O(a)$ by Parseval, since the first differences of $g_a$ are $O(1/a)$ on $O(a^3)$ sites. Meanwhile $v_a\ge c a^2$. Indeed $a^{-3}\widehat g_a(p/a)$ tends uniformly on compact sets to $i p_1\widehat b(p)$ with the negative sign in the Fourier exponential, by the Riemann sum and the first difference. Restrict the rescaled variable to a small fixed ball off $p_1=0$ near zero where this has modulus bounded below. The multiplier in (7) there is at least $c/a$. This proves $c_a/v_a\to1$.

At fixed $a$, divide each vector length by $\sqrt{v_a}$ and bin by $K$ equal-probability intervals for the length of a standard three-dimensional normal. These are continuity sets. Each symbol is asymptotically uniform **conditional on $Z$ in mean**. The chance of unequal symbols in the limiting pair tends to zero as $a\to\infty$, since the normalized vectors approach one another in mean square and the marginal distribution has no atoms on the bin boundaries. In the case of the WT74 labels replace the links by cell representatives in this construction. At fixed $a$ the error in the scaled sums is at most $C_a\sqrt\beta$ times the cell diameter by telescoping the fixed words. This vanishes as $k\to\infty$. The exact invariant versions require no such replacement.

## 4. Passing to conditional variation

Let $S,T$ be the two symbols, obtained from $X,Y$ respectively. Jensen applied to the independent $Y'$ in the definition gives
$$
 \begin{aligned}
 A_{DF}
 &\ge E\|\mathcal L(X\mid Y,Z)-\mathcal L(X\mid Z)\|_{\rm TV}\\
 &\ge \Pr(S=T)-E\sum_{j=1}^K \Pr(S=j\mid Z)\Pr(T=j\mid Z).
 \end{aligned}                                                     \tag{8}
$$
The second line uses the equality event against the joint conditional law and the conditional product. The sum tends in mean to $1/K$ for fixed $a,K$ by §2. First take $\beta,k$ large, then $a$ large at fixed $K$. Finally increase $K$. This proves (1), since the full block variables can test each fixed choice. All positions can use translated and rotated versions of exactly the same finite patches, with margins tending uniformly to infinity.

Already $K=2$ and one sufficiently large **fixed** $a$ give a lower limit above $1/3$ in (8). One can store only these eight invariant bits, one on each face, in every block and take the other blocks' bits as $Z$. The resulting nonnegative influence matrix has lower limiting spectral radius at least $8/3$. In particular this version uses neither antipodal changes of exterior labels nor conditioning on a specially arranged background.

The obstruction concerns absolute one-block conditional comparisons **across a common boundary**. It does not concern tests restricted to block cores a positive fraction of the block length away, or a signed estimate using the relative orientation of propagating modes. Sending the patch size to infinity first, using a uniform-in-exterior Gaussian assertion or inferring long-range propagation from agreement across one step would exceed the proof. No mass-gap conclusion follows from the failure of this contraction test.

## 5. A conditional information lower bound proportional to the face area

The agreement cannot be explained by a single latent bit on the whole face. For the full invariant and WT74 block data in §1, with $Z$ still allowed to be the entire exterior of the pair, there is an absolute $c>0$ such that for all sufficiently large $k,\beta$,
$$
                       I(X;Y\mid Z)\ge c k^3 .                      \tag{9}
$$
The same lower holds if each block keeps just the invariant bits of the following separated patches. Only a fixed number of links per patch is needed. It is not asserted for the eight-bit test alone.

Take $K=2$ and fix $a$ large enough so that the Gaussian disagreement probability in §3 is below $1/200$. There is a **fixed** patch margin $M$ and fixed lower thresholds on $\beta,k$ with both of the following properties anywhere with that margin from the lateral edges. The disagreement probability is at most $1/100$. The entropy of the first bit conditioned on **all links outside a box of radius $M$ about the pair of readings** is at least $(3/4)\log 2$. Indeed the proof of (2) works for any conditioning outside expanding boxes about the patch. Otherwise take increasing margins and diverging thresholds witnessing failure, with the box containing both finite readings inside the two blocks. Equation (2) gives convergence in mean of the conditional bit probability to $1/2$, hence convergence of its mean binary entropy to $\log 2$. This contradiction gives fixed margins. One can take $M$ to include the whole fixed paths with room to spare. Enlarge the size thresholds so that the box fits also in the normal direction. No uniform statement over particular exterior assignments is used.

Pack $J\ge c_M k^3$ such patches with disjoint padded boxes by a regular grid in the middle half of the face. Denote the two lists of bits by $(S_i)$ and $(T_i)$. For any ordering the earlier $S$ bits and $Z$ are all outside the current box, so the chain rule gives
$$
 \begin{aligned}
 I(X;Y\mid Z)
 &\ge H((S_i)\mid Z)-H((S_i)\mid (T_i),Z)\\
 &\ge J\{(3/4)\log 2-H_2(1/100)\}.
 \end{aligned}
$$
For the second entropy bound each summand by the binary entropy of its disagreement indicator with $T_i$. Neither estimate assumes independence of the patches. This proves (9), including for both identified choices of readings. It measures transmission across one interface. The ability of a block to relay those same bits to a different face has not been established.
