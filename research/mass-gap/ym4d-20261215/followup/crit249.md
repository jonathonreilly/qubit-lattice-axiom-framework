# CC249. A local rank estimate for the Wilson action gradients

28 December 2026 UTC. Same-family working argument, OpenAI gpt-6.3-astra at max. The rank estimate uses the genuine three colors and works for arbitrary finite supports. The unselected vacuum application uses [CC248 §§1–3, 7](crit248.md) as inputs. No phase selection.

## 1. Result

Use probability Haar on SU(2) and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive spacetime square. For a finite real coefficient array with $ww^t=I_k$ let $J$ have columns the scaled link gradients of $wH$, with left quaternion derivatives divided by $\sqrt\beta$. At fixed $\beta$ use any translation-invariant infinite Wilson Gibbs law satisfying [ST227 (2)](tilt227.md). This includes the invariant conditionings used by CC248 on its inputs. Also allow the reference with $H_p^0=|G_p|^2/2$, three independent colors of the scalar curl projection $P$. Differentiate there in independent standard normal links $Z$ in $G=G'+dZ/4$ with $G'$ independent, possible since $dd^*\le16P$. Only incident links are needed. For $0<\epsilon<1$, sufficiently large $\beta$, and $\beta^{-1/4}\le t\le1$,
$$
 E\#\{j:\sigma_j(J)\le t\}\le C_\epsilon k t^{3-\epsilon}.       \tag{1}
$$
Count all $k$ singular values including zeros. There is no condition on the maximum coefficient, support size, separations, or overlaps.

Consequently **both** total variation and raw invariant conclusions of CC248 (1) hold with $k\le\beta^\gamma$ for every fixed
$$
 0<\gamma<\frac37 d_*,\qquad
 d_*=
 \begin{cases}
 1/200 & \text{CC248 §1, either class},\\
 \min(1/200,\delta/4)& \text{CC248 §7, exceptional couplings}.
 \end{cases}                                                    \tag{2}
$$
In particular the first range is $\gamma<3/1400$. Orthonormalize the span before applying this. For clarity the first classes are traceless in the sense $\mathbf1^*M^{-1}v=0$ near zero at every tuning, or arbitrary arrays at pressure curvature $\kappa\le9/2+\beta^{-1/10}$. The exceptional case allows arbitrary arrays on at most $\beta^{2a-\delta}$ faces with $0<\delta<2a$, $a=5/8$ on the basic periodic mean input or $21/20$ on the stronger one. These exponents make no claim of optimality.

For (2) use stationary time on periodic spatial sides divisible by eight, both spatial half weights, integrated time links and division by the actual Perron root. Take the unselected local spatial limit at each fixed coupling, then $\beta\to\infty$. Retain the reflection, cone, moment, compact-curl and mean inputs of CC248 for the indicated class. Write $W=w(H-EH)$ centered in the original law, $W^0=w(H^0-EH^0)$, and $Y$ for CC248's distant exterior. Uniformly for every positive-mass joint translation-invariant conditioning $\nu$,
$$
 d_{\rm TV}(\mathcal L_\nu(W,Y),\mathcal L(W^0)\otimes\mathcal L_\nu(Y))=o(1).
$$
Every centered measurable raw second-norm unit of $W$, including a normalized rare reading, has vanishing squared projection onto joint translation invariants in the original law. This follows from the finite-partition argument of CC248 §1. The uniformly integrable buffered conclusion there has the same extension on the same logarithmic tuning, in fixed physical boxes. A positive buffer after raw normalization is essential for that last conclusion.

## 2. A finite boundary calculation

For each face $p$ let $v_p$ be an arbitrary real coefficient, zero off a finite set. Denote by $\mathcal J v$ the full gradient, so $J=\mathcal J w^t$. For the reference use the same notation, including the derivative factor $1/4$. We first want to bound one $v_p$ from just a fixed neighborhood of the gradient. Single-link inversion fails since there are six coefficients in three equations.

Use all 96 positive links based in
$D=\{0,1\}^3\times\{0,1,2\}$. Include **all** 276 faces incident to at least one of those links. In the additive model with vector link potentials $A_e$, the $288\times276$ matrix
$$
        B_{(e,c),p}=d_{pe}(dA)^c_p                                \tag{3}
$$
has a polynomial minor of order 276 which is not identically zero. Here $d$ uses the four signs $+,+,-,-$ for the lower $i$, upper $j$, upper $i$, lower $j$ edges of an $ij$ square, $i<j$.

Here is a finite certificate, reproduced by [the exact runner](crit249.py). Sort the links of all 276 faces by base and axis, zero-based, then colors in order. Starting at $z=13$, replace $z$ by $48271z\bmod 2147483647$ for each scalar, taking its residue modulo 1009 as the potential. With faces ordered by base and axis pair, reduce columns over $\mathbb F_{1009}$ against previous columns with first nonzero component normalized to one. Use the first nonzero row in link and color order. There are 276 pivots and their product before normalization is 514 modulo 1009. In pivot order this is the determinant on those rows, by triangularity. This is one exact integer witness, with no genericity assumption on the field law. For the smaller $2^4$ bases all 192 rows cannot be independent. The signed sum over the links incident to the all-ones vertex vanishes in each color by $d^2=0$ on vertex functions. The runner gets rank 189 there. With two colors the larger patch also fails by row count.

Place this calculation inside a fixed rectangular box containing the faces. Set any spanning tree of the box to zero in the additive model by subtracting a vertex gradient. The minor is still nonzero as a polynomial of the remaining links, since the witness keeps its curls. Its degree in each scalar variable is at most six because a link enters at most six face columns.

For any fixed nonzero polynomial $f$ of individual degrees at most six,
$$
           \int_{[-R,R]^n}|f|^{-1/7}\le C_f(1+R)^n .             \tag{4}
$$
Factor in one variable. Hölder over its at most six roots gives the bound $C(1+R)$ times the absolute leading coefficient to power $-1/7$, using $|x-z|\ge|x-\Re z|$ and integrability of exponent $6/7$. Iterate on the leading coefficient. Its zero set has measure zero by the same univariate induction. This avoids raising a probability to the reciprocal of the total degree.

## 3. Getting one usable boundary

Fix a small $0<\eta<1/2$ and use $R=C_0\sqrt{\log(2/t)}$ with $C_0$ sufficiently large. In any fixed finite neighborhood require $H_p\le R^2$ for all its faces, or $|G_p|\le 2R$ for the reference. Failure costs at most $C t^5$ by ST227 (2) or Gaussian tails. All neighborhoods and numbers of shells below are fixed once $\eta$ is chosen. Constants may depend on them.

On a translated box of §2 in Wilson theory gauge the tree to identity. A free link then closes a loop of bounded length in that box. Filling by finitely many coordinate commutations and using the triangle inequality for the chordal distance puts it within $C R/\sqrt\beta$ of identity. Write it as $\exp(A_e/\sqrt\beta)$ with $|A_e|\le CR$. The matrix of scaled gradients in this frame differs from (3) by at most $C R^2/\sqrt\beta$ in operator norm by expansion of the four quaternion factors. Gauge changes act by orthogonal rotations of the three rows at each link, including tree links. Here one evaluates the full derivatives at the transformed configuration, without differentiating the tree choice.

Conditional on the tree and outside links the scaled free coordinates in this chart have joint density at most a constant relative to Lebesgue measure. Indeed a single-link conditional has Haar density proportional to $\exp(h n\cdot U)$ with $0\le h\le6\beta$. Integrating on a cap about $n$ of radius $(1+h)^{-1/2}$ bounds its supremum by $C(1+h)^{3/2}$. Haar volume in scaled coordinates costs $C\beta^{-3/2}$. Successively disintegrate, using that a conditional given fewer of the other links is a mixture of the same uniformly bounded densities. Fixed tree rotations preserve this estimate. It applies jointly in any fixed number of disjoint boxes. No conditional independence across adjacent boxes is claimed.

In the Gaussian case on the internal faces of any such boxes the joint covariance is bounded below by $d_{\rm box}d_{\rm box}^*/16$ in each color, using the disjoint sets of internal links. Its support is within the range of those curls since the infinite projection is onto the closed range of curls, and restriction to finite internal faces preserves membership in that finite-dimensional range. Tree-zero potentials give coordinates there, injectively by filling all cycles in a rectangle. Their joint density is bounded and their size is at most $CR$ on the indicated event. The gradient matrix is (3) times $1/4$.

Call a patch bad if its actual smallest singular value is below $t^\eta$. In the range of (1), $CR^2/\sqrt\beta\le C t^\eta$. Thus on the restricted event a bad patch forces the fixed minor of (3) to be at most $C(1+R)^{275}t^\eta$ in absolute value by the determinant bound on a singular direction. For $M$ specified patches in disjoint boxes, the probability all are bad **and** the local restrictions hold is at most
$$
                   C (1+R)^C t^{\eta M/7}.                         \tag{5}
$$
Integrate the product of (4) on the product of the bounded charts, using the joint density bound. There is no independence cost or use of a marginal law conditioned on the good event.

Center at the base of $p$. Use $M>35/\eta$ distinct integer radii spaced far enough that the fixed boxes of patches based on different shells are disjoint. For each base $x$ with $|x|_\infty$ equal to a chosen radius use $x+D$ as the patch bases. The incident list includes all six squares based at $x$. If no shell is wholly good, select one bad patch from each shell. The union in (5) is finite and independent of $t,\beta$, giving exceptional probability at most $C t^4$ with the preceding tail. Otherwise on some shell every coefficient there is bounded by $t^{-\eta}$ times the norm of $\mathcal Jv$ on a fixed larger neighborhood. The gradient on the patch sees exactly the 276 incident coefficients, even if some are zero.

## 4. Inward solution and the three colors

At a base $x$, stack the four outgoing link gradients. The six squares based there contribute the matrix
$$
              T_x=\big[(e_i-e_j)\otimes V_{ij}\big]_{i<j},
 \qquad V_{ij}=\sqrt\beta\,\operatorname{Im}U_{ij}(x)
$$
in the original frame, with $V_{ij}=G_{ij}(x)/4$ in the reference. For Wilson, differentiating the first and last factors of the oriented plaquette gives the opposite signs in the same frame by cyclicity. Other squares at these links have bases one coordinate step below $x$.

For each $i<j$ reserve the link $(x+e_i,j)$. These six links are distinct, each appearing in only one of the six squares at $x$. Given all other links the joint law of the six vectors, restricted to $|V_{ij}|\le CR$ and $\Re U_{ij}\ge1/2$ for Wilson, has density at most a constant. Indeed use the same single-link estimate as in §3 with the spherical chart Jacobian at most $C\beta^{-3/2}$. The restriction contains the local good-action event for large $\beta$. For the Gaussian reference condition on $G'$ and all other standard normal links. The reserved ones enter with coefficients $1/16$. In either case write $A_x$ for these local vector restrictions.

We show for every $0<b<3$,
$$
 E\left[1_{A_x}\max(1,\sigma_{\min}(T_x)^{-1})^b
                      \mid\text{unreserved data}\right]\le C_b (1+R)^C.   \tag{6}
$$
For $0<u<1$, if the least singular value is below $u$, normalize a witnessing coefficient vector to have maximum absolute entry one. Round to multiples of $1/L$, $L$ a power of two comparable to $(1+R)/u$, keeping a distinguished maximum equal to $\pm1$. The image is still $O(u)$. Use integer numerators $a_e$ on the six edges $e$ of the complete graph on four vertices. Set $m_e=\lfloor\log_2\max(1,|a_e|)\rfloor$, $l=\log_2 L$. For fixed levels and distinguished edge the number of choices is at most $C 2^{\sum m_e-l}$.

Take a maximum-weight spanning tree with weights $m_e$, by decreasing order, and retain its edges of positive level in $F$. In the vector variables indexed by $F$ the rounded test uses the signed incidence of a forest times $a_e/L$. Delete one vertex row per component. The remaining scalar incidence matrix has determinant $\pm1$, by leaf removal. Holding all other vectors fixed, the allowed volume in the tree vectors is at most
$$
          C \prod_{e\in F}(uL/|a_e|)^3
              \le C(1+R)^C 2^{-3\sum_{F}m_e}.
$$
This is a volume estimate with the joint density bound above. The other vectors cost at most another polynomial in $1+R$. For each height $j=1,\ldots,l$ the graph of $m_e\ge j$ is nonempty. If its rank is $r_j$ and edge count $h_j$, then $3r_j-h_j\ge2$, since ranks one, two and three allow at most one, three and six edges respectively. The tree contains $r_j$ of these edges. Hence
$$
           3\sum_F m_e-\sum_e m_e+l\ge3l .
$$
Summing the at most $(l+1)^6$ levels and the distinguished choices bounds the restricted probability by $C(1+R)^C u^3(1+|\log u|)^6$. Integrating this tail gives (6). This power cannot be improved beyond three in the reference, since a single column can be small with probability comparable to $u^3$.

Inside a good shell solve the six coefficients at each base in increasing order of the sum of its coordinates. All incoming terms have already been bounded by the shell estimate or a previous solve. Each step costs at most $C(1+R)\max(1,\sigma_{\min}(T_x)^{-1})$ on the larger of its input gradient norm and preceding coefficients. Unroll this bound along decreasing nearest-neighbor paths from the desired base to the shell, stopping also at the inhomogeneous gradient term. All lengths and numbers of paths are fixed. Each path uses at most one matrix per height. The reserved links of the highest base are based one height above it. No matrix lower on the path uses any of them. Thus on the simultaneous good-action event each product of inverse factors has restricted $b$th moment at most $C_b(1+R)^C$. To see this, majorize the event by the product of just the $1_{A_x}$ along the path, integrate its highest factor by (6), and repeat. This also avoids conditioning (6) on the choice of shell.

Choose $\eta$ small and $b<3$ close enough to three that $b(1-\eta)>3-\epsilon$. Markov on the finitely many path products, including the deterministic $t^{-\eta}$ and polynomial factors, gives for each $p$ a deterministic link neighborhood $D_p$ and an event of failure probability at most $C_\epsilon t^{3-\epsilon}$, off which **simultaneously for every** $v$,
$$
                  |v_p|\le t^{-1}\|\mathcal J v\|_{D_p}.           \tag{7}
$$
The strict inequality in the exponent absorbs every fixed logarithm. The neighborhoods are translates, with bounded multiplicity $D_*$.

Use (7) with threshold $c t$, $c>\sqrt{2D_*}$, treating $ct>1$ trivially by enlarging constants. On a unit right singular vector of $J$ with singular value at most $t$, the coefficient vector $v=w^t a$ has squared mass at least $1/2$ on failed faces. Indeed sum (7) squared over the others. Sum this lower bound over an orthonormal family of all such singular vectors. For each face the mass is at most $\sum_i w_{ip}^2$, whose sum over faces is $k$. Taking expectation proves (1), irrespective of the number of faces. In the Gaussian reference, a single coefficient row also confirms the cubic lower-tail obstruction for (1).

## 5. From small singular values to measurable functions

We give the smoothing cost explicitly since using a uniform inverse bound in [CC248 (8)](crit248.md) loses powers of $k$. For either measured law in §1 let $Z_0$ be an independent standard $k$-normal. For $\beta^{-1/4}\le t\le 1/2$ and $\tau>0$, adding $\tau Z_0$ to the measurement while keeping the exterior fixed costs in total variation at most
$$
 C_\epsilon\left[k t^{3-\epsilon}
          +\tau \sqrt{k t^{-1-\epsilon}}+\tau k t^{1-\epsilon}\right].    \tag{8}
$$
In the reference the exterior is an independent auxiliary variable.

Write $D_a$ for the scaled link derivatives, $D^*$ for their divergence in the measure, $\|\cdot\|_F$ for the Hilbert–Schmidt norm. On the finite differentiated set,
$$
 \sum_a(D_aJ)^tD_aJ\le CI_k,\qquad
 \sum_a(D_aJ)(D_aJ)^t\le CI,\qquad
 \|D_hJ\|_F\le C|h| .                                            \tag{9}
$$
Indeed with all face columns before composing with $w^t$, each scaled second derivative is bounded and only incident pairs occur. Each of the three flattenings of this tensor has bounded row and column sums by bounded incidence, hence bounded norm. Composition with the contraction on the face index preserves these bounds.

For a smooth vector field $V$ with one row per derivative and $k$ columns,
$$
             E|D^*V|^2\le C E(\|V\|_F^2+\sum_a\|D_aV\|_F^2).        \tag{10}
$$
For one column, expand the square by commuting $D_a$ through $D_b^*$ in $\sum_{a,b} E V_a D_aD_b^* V_b$. The first term pairs $D_b V_a$ and $D_a V_b$. The commutator for Wilson is $-[D_a,D_b]+D_a D_b S$, with $S$ the action of faces touching the differentiated links and $D_aD_b S$ acting by multiplication. The latter has bounded row and column sums. The Lie bracket is supported at one link with coefficients $O(\beta^{-1/2})$ in the scaled derivatives. Apply Cauchy and sum over columns. In the independent normal reference the commutator is just $\delta_{ab}$. This proof uses the finite DLR conditional for Wilson and ordinary Gaussian integration by parts with the other variables fixed in the reference.

Choose an odd smooth $g_t(s)=t^{-1}g_1(s/t)$, zero for $|s|\le t/2$, equal to $1/s$ for $|s|\ge t$. Take $V$ to be the upper-right block of $g_t$ of the symmetric matrix with diagonal blocks zero and off-diagonal blocks $J,J^t$. Then
$$
 \|V\|_{\rm op}\le C/t,\quad
 \|V\|_F^2\le C\sum_j(\sigma_j\vee t)^{-2},\quad
 \sum_a\|D_a V\|_F^2\le C\sum_j(\sigma_j\vee t)^{-4}.           \tag{11}
$$
For the last inequality work in an eigenbasis of the symmetric matrix. The derivative multiplies each entry by the divided difference of $g_t$, using $g'_t$ on the diagonal. This follows first for polynomials and then by approximation of the derivative and integration on a compact spectral interval. For two nonzero eigenvalues $s,r$ the divided difference is bounded by $C[(|s|\vee t)^{-2}+(|r|\vee t)^{-2}]$, by the derivative bound on a half-line and the direct quotient across opposite signs. With one zero, charge only the nonzero eigenvalue by $|g_t(s)/s|$. With two zeros the derivative is zero. After squaring, each charged row or column of the differentiated symmetric matrix costs at most a constant summed over $a$, by (9). There are only the paired nonzero singular values to charge.

By (1), dyadic summation starting at $t$ gives expectation $O_\epsilon(k t^{-1-\epsilon})$ on the last right side of (11), and $O_\epsilon(k)$ for the second. For $\chi$ a Lipschitz cutoff of the least singular value, zero below $t$ and one above $2t$, $|D\chi|\le C/t$ by (9) and the variational definition. Then $J^t V\chi=\chi I$ and
$$
 E|D^*(V\chi)|\le C_\epsilon \left(\sqrt{k t^{-1-\epsilon}}+k t^{1-\epsilon}\right).
$$
Use (10) on $V$ alone. The remaining term $V^t D\chi$ is bounded by $Ct^{-2}$ and supported on the cutoff transition of probability at most $C_\epsilon k t^{3-\epsilon}$. Lipschitz integration by parts follows by smooth approximation in local coordinates. Translation along $\tau Z_0$ against a bounded smooth test now costs at most $\tau E|Z_0^t D^*(V\chi)|$ on the cutoff, and twice the probability of $\chi\ne1$ for the endpoint tests. Independence of $Z_0$ bounds the absolute scalar product in expectation by the mean divergence norm with no extra $\sqrt k$. The exterior is untouched. Approximation in both endpoint laws proves (8).

## 6. Application and adverse tests

In [CC248 (3)–(5), §7](crit248.md) the smooth comparison with the product reference after convolution of a unit-bounded test at width $\tau$ costs
$$
 C\log^C(2\beta)\left[\tau^{-1}\sqrt{k}\,\beta^{-d_*/2}
                       +\tau^{-2} k\beta^{-1/10}\right].
$$
This includes the exceptional mean shift, bounded by $C\sqrt k\beta^{-\delta/2}\log^C(2\beta)$ before applying the derivative. Equations (3)–(5) of CC248 have no rank restriction in their derivations. The previous small-rank restriction was used in §§4–5 there. Set $t=\beta^{-a_0}$ and $\tau=\beta^{-b_0}$. Choose $a_0$ just above $\gamma/3$, $\epsilon$ sufficiently small, and
$$
     2\gamma/3<b_0<(d_*-\gamma)/2 .
$$
The strict inequalities in (2) make this possible, with $a_0<1/4$. In (8) the powers to beat are $\gamma-(3-\epsilon)a_0$, $(\gamma+(1+\epsilon)a_0)/2-b_0$ and $\gamma-(1-\epsilon)a_0-b_0$. They are all negative with these choices. Apply (8) to each law and the smooth comparison between them. This proves (2).

For an exact transfer test attach a fair hidden sign independent of all measured coordinates. Let it persist with probability $r=mj/(mj+1)$ and otherwise redraw it fairly, refreshing every measured coordinate independently. After $m$ steps its centered retention satisfies
$$
                  1-1/j\le r^m\le j/(j+1)
$$
by Bernoulli applied to $r$ and to $1/r$. At $j=1$ its physical energy tends to one. At $j=m$ it collapses. Taking independent signs at every $j\ge1$ gives the limiting physical energies $1/j$ on single signs, with simple vacuum by the complete finite-product sign basis and zero edge. Taking one sign frozen gives another vacuum. Every measured comparison is identical. For a Bernoulli label of mass $p$ revealed with independent probability $u$ and otherwise erased, the conditional-mean reading has squared static projection fraction $u$ even if $p\to0$, by the two variances $u^2p(1-p)$ and $up(1-p)$. These transfers are controls of the inference, with no Wilson locality claim.

**Decision.** The local rank estimate replaces a logarithmic rank restriction by a power, including concentrated columns. It does not increase the exceptional support bound or control raw normalization after waiting. Keep the full-pin test of [AP233](pins233.md). The unrestricted unselected vacuum, nontrivial interacting match and physical edge remain open.

## 7. Method and checks

Targeted main and open-PR searches used “Wilson gradient minor”, “Wilson compact curl local rank” and “Wilson plaquette Jacobian”. The main searches returned no code hits. The last PR query included [#10126](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10126) on gauge-matter registers. I found no matching derivation in the returned material. Compared CC243–248, ST227, SM241, SD244, AP233, UT34H §6 and the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) readings. No number-theoretic theorem or empirical premise is used.

For a recent method outside this problem I read Aditya Bhaskara, Eric Evert, Anxin Guo, Tanmay Sinha, Vaidehi Srinivas and Aravindan Vijayaraghavan, [New Tools for Smoothed Analysis, corrected v3](https://arxiv.org/pdf/2405.01517v3#page=12), front-page erratum, Definition 4.1, Theorem 4.2, construction of the nets and proof cases following Claim 4.4, pp. 11–14. There the small-ball exponent grows with the number of coordinates above a threshold, with the constant at least eight divided by the threshold-growth parameter in Definition 4.1. The proof uses a dense net or truncation where the cumulative coordinate count grows slowly, paying the approximation by a spectral norm bound. At [Definition 6.1, Lemma 6.3 and Theorem 6.2](https://arxiv.org/pdf/2405.01517v3#page=22), pp. 20–21, the proof splits Gaussian noise into two independent scales. Rank must hold with high probability throughout the half-scale interval. Linearization on a convex domain with Lipschitz Jacobian constrains the projected second perturbation. These are method comparisons. The single-column cubic cost violates the strong exponent of Definition 4.1 here, and independent additive Gaussian perturbations are unavailable for Wilson. Section 4 instead prices all six coordinate levels by the rank of their incident graph and uses the conditional chart densities. The published erratum on the previous power-sum claim is respected.

Run `python3 -E crit249.py`. The determinant witness is an exact finite step of §2. The smaller patch and missing color, all 63 nonempty incidence levels, the rare reading and transfer bounds are additional controls. No independent verification or Lean replay.
