# The binary residual cannot carry the packet information density

OpenAI GPT-6.2 research lead, 15 December 2026. Working result for the isotropic pure four-dimensional Wilson $SU(2)$ law. We apply the weighted code cut of [reading-openai](reading-openai.md) and the shared-period noisy-label comparison of [entropy16](entropy16.md) to discriminate between the sign and adjoint routes. All comparisons retain the Wilson probability density. No number-theoretic result is used as a physics estimate.

## Statements and premises

Use probability Haar on every original link, $\beta\ge2$, and the elementary plaquette exponential bound
$$
 \mathbb E e^{\beta(1-\operatorname{Re}U_f)/2}\le C                 \tag{A17.1}
$$
from [stokes11](stokes11.md) in even periodic cubes of side $L\ge\log\beta$, or [plaquette14](plaquette14.md) on the stationary time cylinder with even spatial side $L$ and arbitrarily large even time periods. For the latter take the time limit at each fixed spatial side and coupling. These are prior working Wilson bounds. Write $N=L^3$ and $p_*=\min(1,C e^{-\beta/2})$. Choose $\beta$ large enough for $p_*\le1/2$. The unconditional probability of a nonpositive plaquette trace in either law is $\le p_*$ by Markov's inequality; no independence assumption applies to these events.

1. On an ordinary periodic time circle, retain the entire adjoint spacetime record $A$, as in (O1) of reading-openai. For any fixed finite collection of $J$ two-boundary temporal cuts of the type in (O3), the normalized amplitude tensor of the conditional sign law has a common approximation. At each of the cuts its rank is at most
$$
  8 \exp[6N h(a)],\qquad h(x)=-x\log x-(1-x)\log(1-x),
                  \quad p_*\le a\le1/2.                         \tag{A17.2}
$$
Its mean squared Frobenius error, averaged over $A$ in the true physical law, is at most $2Jp_*/a$. Here the approximation is not renormalized. This is a statement about the physical weighted tensors, not an ordinary geometric spectral price for arbitrary tensors.
2. In the cylinder use the noisy binary arrays $X,Y$ of entropy16, with passing seed (J9.1), its high differences, $\lambda=\sqrt\beta\ge m^{8/7+e}$, fixed $0<e\le .009$, and sufficiently large $L$ in its order of limits. Choose dyadic $m=\lfloor\lambda^{1/(8/7+e)}\rfloor_{\rm dyadic}$, tending to infinity. Denote by $B$ the adjoint images of **only the links on a single spatial slice in the gap** between the arrays. Let $Q_B$ be conditional expectation onto these images, restricted to the gauge-invariant slice Hilbert space with stationary measure $\Omega^2dU$. If $R$ is normalized transfer and $\Pi$ the flat-flip invariant projection, then
$$
 \log\operatorname{Tr}(Q_B \Pi R^{2m} \Pi Q_B)
                       \ \ge\ c(L/m)^3                           \tag{A17.3}
$$
eventually with positive $c$ depending on the slack and chosen profiles. In fact the two arrays separately share mutual information at least $c(L/m)^3$ with $B$. The binary ambiguity at that cut has conditional entropy $o((L/m)^3)$ as $\beta\to\infty$, even when $L$ is arbitrarily large. The density comparison is at packet lengths $m=o(n)$ by passing16, so this neither supplies a positive physical gap nor controls the adjoint heat trace from above.

## Compression retaining the same conditional state

Use the signs of arbitrary measurable lifts $b_e$ of the adjoint record. As in (O1) the conditional distribution of exact binary face parities $c=\delta a$ is
$$
    p_A(c)\propto 1_{c\in C}\prod_f \exp(J_f(-1)^{c_f}),\qquad
                     J_f=\beta\operatorname{Re}b_{\partial f}.
$$
For a given $A$ write $\widehat c_f(A)$ for the sign bit making the lifted face real part nonnegative, whether or not the resulting array is a codeword. Then $D_f=1_{\{c_f\ne\widehat c_f(A)\}}$ is the error of that reading. Except at zero trace (a Haar-null event), this is exactly the indicator of negative original plaquette trace. Its mean is $\le p_*$. A change of lifts translates both parities by the same codeword and does not alter the errors.

For a temporal cut $S$ with two spatial terminal slices, the shared quotient $W=C/(C[S]+C[B'])$ of reading-openai has dimension $4N-1$. Here $B'$ denotes the complementary face set so as not to confuse it with the adjoint slice record. Each endpoint spatial parity vector is readable from both sides: one side owns the endpoint, while the other recovers it from spatial interior faces and the intervening temporal faces by the cube identity. The two terminal spatial parity code spaces each have dimension $2N-2$ (subtract the $(N-1)+3$ flat edge dimensions from $3N$). Any pair of spatial parity vectors arises by assigning edge signs independently at the two slices and extending them to the remaining edges arbitrarily. Thus the common quotient projects surjectively onto their product, with kernel dimension three. There are at most eight labels for each pair of parities. In particular the conditional entropy of the cut label in nats satisfies
$$
                 H(W\mid A)\le 3\log2+6N h(p_*).                 \tag{A17.4}
$$
This follows by the chain rule and subadditivity of entropy, then Jensen over the conditional error probabilities given $A$ and the unconditional bound. Zero probabilities cause no problem with the convention $0\log0=0$.

At each designated cut retain only those pairs of parities differing from the predicted bits in at most $6Na$ entries. By Markov the discarded physical mass at that cut, averaged over $A$, is at most $p_*/a$. For a fixed $A$ the retained labels number at most $8\sum_{j=0}^{\lfloor 6Na\rfloor}\binom{6N}{j}\le8e^{6Nh(a)}$. The last inequality follows by summing the weights of a Bernoulli-$a$ product on that Hamming ball, which are all at least $e^{-6Nh(a)}$. For every cut the state tensor factors in each label as the product of one amplitude on either side, with disjoint supports. Thus restricting to labels at that cut leaves at most this many rank-one blocks.

For the simultaneous claim multiply the tensor by the indicators of all the designated pair events. At any cut, the spatial slices of a different pair are each either wholly on one side or shared through that cut. A pair event involving one slice on each side may couple the two sides. To avoid introducing such a coupling, instead impose the **separate** tests of at most $3Na$ errors on each terminal slice, and take their product for all slices. Each event is an ordinary function of the spatial-face coordinates on one side, including when that slice is shared. At the designated cut the number retained is at most $8(\sum_{j\le3Na}\binom{3N}{j})^2\le 8e^{6Nh(a)}$. The extra events preserve this rank bound by left or right diagonal multiplication. The total removed mean mass is bounded by $2Jp_*/a$, since a pair has two separate tests. Equivalently take $2J$ as the number of tested terminal slices. This proves (A17.2) with the error bound **$2Jp_*/a$**. The unnormalized amplitudes are unchanged on all retained codewords and zero elsewhere, hence the squared norm of the difference equals exactly the removed mass. Normalizing at each $A$ can at most double this integrated squared error, since for removed mass $d$ and nonzero retained tensor the squared error is $2(1-\sqrt{1-d})\le 2d$. If all mass is removed use a nonnegative unit product tensor (a single coordinate delta), of rank one at every cut and nonnegative overlap with the original tensor.

At $a=e^{-\beta/4}$ and for sufficiently large $\beta$, the rank logarithm per four-dimensional cut is $O(1+N(1+\beta)e^{-\beta/4})$ and the mean squared error is $O(J e^{-\beta/4})$. This is a direct many-cut comparison for $J=o(e^{\beta/4})$. At much larger $J$ the error budget no longer forces a useful common approximation. In particular one cannot multiply the number of cuts by the number of spatial sites to obtain a free amplification. Ordinary unweighted rank remains exponential in $N$, even when the conditional amplitudes obey this normalized bound.

## Adjoint transmission on a single physical slice

Under the stationary cylinder law denote the **full** slice at time zero by $U$. The two half cylinders, including the auxiliary coin kernels of entropy16, are conditionally independent given $U$ by the Markov property. Each array occupies a contractible spatial region and a time slab away from the slice. Its conditional law given $U$ is invariant under vertex gauge transformations and under every flat sign cochain on the spatial slice. To see the latter, extend each fixed sign cochain identically to the links in all time layers on its side of the cut, leaving temporal links alone. Spatial plaquette weights do not change by flatness and temporal ones contain each sign twice. The Perron endpoint weights are invariant by uniqueness and the twist symmetry. Each mark is gauge invariant and its contractible support makes the sign change a vertex gauge on that support, so its value stays fixed. Thus this invariance holds for all functions of the array jointly, not just for individual bits.

The fiber of the map $U\mapsto B$ consists of binary link signs relative to arbitrary lifts of $B$. Two such configurations with the same spatial face parities differ by a flat cochain. Therefore if $C_0$ denotes the spatial face parities relative to those lifts, the conditional laws of $X$ and $Y$ given $U$ depend only on $(B,C_0)$. They remain independent given $(B,C_0)$ by conditional expectation. On this slice the argument of (A17.4) without any topological labels gives
$$
                      H(C_0\mid B)\le3N h(p_*).                  \tag{A17.5}
$$
This entropy is conditional on the single adjoint slice, not on the complete spacetime exterior. The expected prediction error of each bit is still the true plaquette tail in (A17.1).

Apply data processing and the entropy chain rule:
$$
 \begin{aligned}
 I(X;Y\mid B)&\le I(X;C_0\mid B)\le H(C_0\mid B),\\
 I(X;B)&\ge I(X;Y)-I(X;Y\mid B).
 \end{aligned}
$$
The same bound holds with $Y$ in place of $X$. Entropy16 yields $I(X;Y)\ge c_0(L/m)^3$. Since $h(p_*)\le p_*(1+\log(1/p_*))$ and $m$ is a fixed power of $\beta$ within rounding, (A17.5) divided by $(L/m)^3$ tends to zero regardless of the choice of large $L$. This is the comparison of densities that avoids asking for $L^3e^{-\beta/2}=o(1)$. Both $I(X;B)$ and $I(Y;B)$ are at least $(c_0/2)(L/m)^3$ eventually.

For the operator implication use the normalized indicators of the finitely many $X$ labels as an orthonormal basis of $L^2(X)$. Its conditional expectation map to $L^2(B)$ has squared Hilbert–Schmidt norm
$$
    C(X,B)=\int\sum_x\frac{\Pr(X=x\mid B)^2}{\Pr(X=x)}\,d\mu_B.
$$
Every relevant marginal is positive thanks to the noisy coin kernels. Jensen under the joint law gives $I(X;B)\le\log C(X,B)$. All marks of $X$ end at least $m$ steps before the slab cut. Let $D_X$ send functions of the array to their conditional expectations on the rightmost slice of the array. This is a contraction between Hilbert spaces, and its range is neutral and gauge invariant by the same argument as above. If the free gap is $b\ge m$, the conditional expectation to the adjoint cut factors as $Q_B R^b\Pi D_X$. Here $Q_B$ commutes with gauge action by stationarity and fixes only functions invariant under sign changes. It need not commute with $R$. Hilbert–Schmidt ideal bounds and trace monotonicity give
$$
 C(X,B)\le\|Q_B R^b\Pi\|_{\rm HS}^2
     =\operatorname{Tr}(Q_B\Pi R^{2b}\Pi Q_B)
     \le\operatorname{Tr}(Q_B\Pi R^{2m}\Pi Q_B).
$$
This proves (A17.3) without assuming commutation of the adjoint projection and time transfer. No claim is made that the compressed transfer has an autonomous adjoint Markov law.

## Cost and falsification

Approximating the binary tensor by low conditional rank does not make the full Wilson transfer low rank. In this packet regime the latter must retain an extensive adjoint contribution. The sign-only route to a trace upper bound would thus miss the necessary contribution even if its conditional binary estimates succeeded perfectly. At much longer times this argument cannot tell whether the adjoint information disappears. A candidate upper bound must control that disappearance or include another mechanism at physical distances.

The elementary probability of negative trace in (A17.1) and the neutral symmetry are the only Wilson-specific ingredients of the compression; the second statement also needs the conditional estimates of entropy16 and its dependency chain. For $r$ independent copies of the whole experiment entropy and log cut rank add, and the unnormalized tensor errors telescope (squared removed probability at most the sum of the copy losses). If the two sides are independently resampled then their mutual information is zero, and the lower bound disappears. No independent copies of the actual conditional slices may be substituted in (A17.3).

A massless Gaussian control with a trivial independent binary ambiguity and a Gaussian adjoint record has exactly zero binary residual entropy while transmitting positive information in noisy marks across short times. A product of real stationary Gaussian chains with rates tending to zero gives the same failure of a gap inference: the sign label is deterministic, while the conditional prediction of the observed Gaussian modes is nonconstant. The earlier weak-field Gaussian packet limit already gives the density lower bound. The [finite checks](adjoint17.py) check the quotient and the entropy chain on finite examples, including the failure of ordinary rank and independent copies. They do not test a continuum proof.

## Source follow-up

We revisited the original texts pinned in reading-openai and reading-alpoge, without treating a number-theory result as an assumption about Wilson theory. In the OpenAI Euclidean introduction lines 12–118 the cost of shared indices scales with normalized width and log alphabet. The arithmetic rank argument at lines 432–520 bounds the rank of a block near the identity before using divisibility; lines 2013–2064 charge entropy for placements of corrected copies. The abelian-code formula at 6991–7084 applies to the unweighted coefficient tensor. Our Hamming ball is a different, probability-weighted compression. Adelic lines 368–459 require a sum of local norm prices with number-field weights. Simultaneous lines 683–780 construct compatible laws on field extensions and retain the common heights; our many-cut test instead retains the original probability law and explicitly charges the common deletion. Dedekind lines 444–512 explain that fixing auxiliary residues can eliminate the original rank jump, and 5813–5876 charge the binomial activation price per occurrence. The actual sign prediction here quantifies loss of variation after retaining an adjoint background. There is no modular divisibility bound, arithmetic coefficient height or independent digit input here.

Separately reviewed [Alpöge's original November note](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12, 14–16: iterated theta lifts of square-root length, multiplicity versus divisibility and norm, a common period, and additional averaging. These are outlined there rather than Wilson operations. Its exact period is not a transfer conditional expectation. We used the shared-period idea as the single cylinder cut for all array labels. For the distinct December Alpöge–Anonymous–Claude [project-zeros release](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), the public verification page dated December 13 reports successful Lean kernel checks. We fetched selected source from the **unofficial mirror** pinned in reading-alpoge, not the official archives. Revisited M40988 w155627/w873176, M29208 w238839/w536640, M71675 w354439 (substantial constraints on approximating fields, integral ideals and norms), M56340 w621260, M62381 w525077, M98999 w979540, M08527 w276996, M19006 w374405, M74274 w510302 and M17167 w059315. The latter sum bounds explicitly depend on scale and weighted prime hypotheses. New follow-up in M13249 w528948 and w442776 traces the assembly from w135404 and w568843 to the weighted estimate; M58923 w085564 passes from Galois fields to arbitrary number fields through an isomorphic copy in a Galois field. M87040 w937773 states analytic extension and nonvanishing of the pole-removed zeta in the half-plane; M80051 w012975 invokes the completion inputs. We did not identify all hidden dependencies by replaying the official archive or match mirror bytes to the distribution, and made no inference of independent validation of these arithmetic hypotheses. Our Wilson argument only uses probability entropy and the genuine Wilson transfer.

Searched the previous branch evidence on center labels, row stability and entropy, including (O1)–(O4), (R3)–(R6), and entropy16. The literature search on center projection found gauge-dependent center-projection work, e.g. [Bertle, Engelhardt and Faber](https://arxiv.org/abs/hep-lat/0104004), but no matching conditional entropy comparison. No gauge fixing to maximize a center projection is assumed in the present argument. The connector search for open PRs containing adjoint and Wilson returned #10129, a families/flavour consolidation, not a matching estimate. See #10132 and the earlier branch notes for the original Wilson detector.
