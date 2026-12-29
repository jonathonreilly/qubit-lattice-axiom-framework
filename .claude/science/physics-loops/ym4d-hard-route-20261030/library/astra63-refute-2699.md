# Expert prompt · Barry Simon (my reconstruction, not a quotation)

> Start with the transfer operator and put the ordinary spectrum and the normalized replica seam in the same calculation. Build a gapped control in which they can select different states.
> Whole-shell contraction charges information the gap may never see. General mixing can lose the transverse area, and sampling can miss the decisive rare phase.
> Test the actual bit in both geometries. Find a sufficient estimate sensitive only to its overlap with the ordinary closure. State exactly where it still needs Yang–Mills input.

## Current summary

**ARGUED · Decision for job 2705.** Keep the Jaffe–Witten goal, including nontriviality and the quantifier over groups. I find no defect in that formulation that this test resolves. Change the immediate question. How much of the prediction of the moving end overlaps the prediction of a distant **full** exchange? A cold ordinary box can remember the moving end almost perfectly in the normalized experiment. No owner action, account or expenditure is needed for these results.

**PROVED · Both estimates can hold. Neither follows from a gap, even with a cold box.** Here are the scopes of the written proofs.

| Model | Ordinary box | Actual swap predictions |
|---|---|---|
| §1, pure Wilson SU(2), \(0<\beta\le1/512\) | Strong coupling | (I) and (9) on all required steps for large \(J\), retaining the caps |
| §3, pure SU(2) links, periodic spatial interaction | Simple vacuum, lattice gap at least \(\log(3/2)\), \(p_0\to0\) | Both fail on the reflection-compatible mesh. The first O move fails for every allowed mesh. |
| §4, homogeneous six-factor gauge theory | Positive physical gap, many excited levels, hot trace | Both fail for every mesh |
| §6.3, **one SU(2) gauge field with neutral site fields**, all lattice symmetries, positive transfer in every direction | Simple vacuum, absolute lattice gap, exponentially cold, ordinary gauge law exponentially close to strong Wilson | Both fail for **every** mesh. Mean \(T_*\to1\) in the middle, all first-move O quotients diverge. |

These negative examples are cutoff families on the proposed boxes. None refutes the estimates for the pure large-\(\beta\) Wilson action. The pure-link cold control breaks some lattice symmetries. The fully symmetric cold control uses extra fields and the corresponding local heat. In that example a phase suppressed by \(e^{-c_J N}\) in the ordinary ensemble beats a diagonal seam cost \(e^{-c N^2}\). Its signs record exactly which transverse planes have been exchanged. The ordinary transfer gap can stay open throughout.

**PROVED · Two useful discriminators.** In §2 a reversible four-state chain beats the required contraction even in full odd norm while failing the \(1/8\) test on every step. Stop requiring (I) if the actual products can be controlled directly. In §8, for pure Wilson SU(2) at sufficiently large \(\beta\), the matched diagonal of **every** intermediate prefix relative to the ordinary one is at most \(((1+e^{-\beta/48})/2)^{N^2-1}\). This gives no small normalized prediction.

**CITED input, PROVED conditionally · §9.** On the S3 clock, the all-pins comparison excludes \(g\to0\) with cutoff at fixed \(J\) in pure Wilson. Its bound deteriorates with \(J\). With S3 for the active field the symmetric extension can reproduce the ordinary Wilson gauge marginal and each fixed normalized transfer level up to vanishing errors even at growing coupling, while failing both tests. It fails S3 on the extended field. A uniform physical Wilson gap in this last comparison is a hypothesis only.

**FAILED and proposed redirect.** The separate row normalization of §5 passes §3 and fails §6.3. Use (40)–(42) in §7. Keep the original reflected normalization, propagate the ordinary full-exchange difference backward, and charge the integral of the absolute product with the moving-end prediction. Two budgets totalling \(2/47\) on one box suffice. This passes both cold controls, and its signed version with the exact threshold is equivalent to the entrance. The first open Wilson step is to bound that product without assuming small ordinary heat. Neither large-\(\beta\) estimate nor the Yang–Mills gap is proved.

**Verification.** Written proofs with 65 kernel-checked finite results in seven Lean files, detailed at the end. No claim of a formal proof of the analytic or continuum steps.

## Work log

Working from the local copies of plan-2699 and the push index. No earlier attack file was present.

**CITED · Checkpoint.** SHA-256 prefixes of `drafts/push/plan-2699.md` 30cecefaa32c, `drafts/push/README.md` 987f095380df (35 entries in this copy), `record/FINISH.md` d1da082d1e4b. I take the sweep and implications (1)–(4), (7)–(12) and (15) as inputs from plan-2699, lines 48–157, 207–244, 294–370. The finite reduction and the continuum interface are outside this check. In particular the estimates tested here are (I) for the **normalized** predictions under a single symmetrization and (9) for the actual smoothed average. A demonstration with some odd function, a large worst pin, or a small ordinary vacuum overlap alone would fail the test.

Additional source prefixes are 5cb3a903f02d for the earlier front sweep, 00d9a1f07c32 for 2686-check and aa8c09e7dd47 for the 2615 snapshot linked below. The current summary records the decision, failed routes and open obligations.

## 1. A positive test in the original measure

**PROVED · Wilson SU(2), \(0<\beta\le 1/512\).** Both tests hold with the actual caps, uniformly as \(J\) grows, for all even \(m\ge 64(J+1)^2\). The same proof works for even \(m\ge\max(64,(J+1)^2)\). In fact \(T_*\) is uniformly small on **every** I step for all sufficiently large \(J\), and (9) holds on **every** O step with a constant independent of the move, \(m,J,\beta\) for those \(J\). This is a strong-coupling test. It gives no large-\(\beta\) assertion.

### The buffer argument

Fix both bits for now. Use raw link variables and two Haar site variables per replica at each special layer. This avoids choosing a gauge and leaves a common reference space for all four choices. Each variable is in at most six faces, each of at most six variables and diameter at most two in the projected max metric. In particular a special site acts on six incident spatial links, and a spatial link has four spatial and two temporal faces. For half weights use their sum. Write \(m_{ij}\) for the number of common factors of distinct variables. Row and column sums are at most 30. These counts also hold on an open subregion with arbitrary pins.

Changing coordinate \(j\) changes a single-site conditional log density at \(i\) by at most \(4\beta m_{ij}\), including normalization. Total variation is bounded by \(C_{ij}=8\beta m_{ij}\), using \(e^x-1\le 2x\) here. Thus both sums for \(C\) are at most \(1/2\). In the union of the two supports when a face itself changes, simply mark every affected coordinate as a source of disagreement. This needs no bound on the source rows.

Here are details of the comparison used below. Run random single-site conditional resampling on two copies with the two laws as stationary marginals, picking the same site, coupling by the common part of the densities. Treat fixed distinct pins and sources as permanently bad. At an unmarked site the probability of disagreement just after a refresh is bounded by the sum of \(C_{ij}\) times the current disagreement probabilities, by changing coordinates one at a time. Time-average the probability vectors and take a converging subsequence. The refresh rate cancels by telescoping the change at each site. The limit satisfies the same inequality, with one at marked sites as an upper bound. At graph distance at least \(l\) from the marks it is at most \(2^{-l}\), by \(l\) iterations. This proves the corresponding bound on differences of expectations by summing single-coordinate oscillations against this vector. Identical added pins can only cut paths.

For use on rare values, take any set \(D\) at projected distance \(b\ge 8\) from the marks. The log ratio of its two marginal densities is bounded in absolute value by
\[
                      100 |D|\, 2^{-\lfloor (b-2)/2\rfloor}.       \tag{18}
\]
Expose its sites in any order, adding identical earlier pins. The next density at a prescribed value equals the expectation of the full single-site conditional density, by integration. That density is between \(e^{-12\beta}\) and \(e^{12\beta}\), depends on at most 30 neighbours, and has the same formula for the two laws. Apply the preceding comparison to those neighbours, each oscillation bounded by \(e^{12\beta}\), and divide by the lower density bound to pass to logs. This proves (18) by the product rule. Positivity and continuity remove exceptional pin issues.

On I apply (18) in the bare annulus with one collar pinned at two different values and the other collar free. Include the interactions internal to the free collar. The log cross ratio of the resulting two-boundary density is at most twice (18), since normalizing at a fixed pin cancels. Multiplication by **any** strictly positive one-end factors, including the cap mixture in (4), preserves the cross ratio. The joint density relative to its product marginals thus lies between \(e^{-\eta}\) and \(e^\eta\) when the log cross ratio is bounded by \(\eta\). Integrate the cross-multiplied inequality in the other two arguments to see this directly. Here and below one can take
\[
                    \eta=C_0 N^4 2^{-\lfloor r/4\rfloor},
            \qquad N=64\,2^Jm,\quad r\ge 2m,                      \tag{19}
\]
with an absolute constant, by the collar margins. For the signed decisions in (11), both means vanish by oddness. Their joint expectation has absolute value bounded by \((e^\eta-1)\sqrt{\Pr(A_t)\Pr(B_t)}\). Integrate and use Cauchy–Schwarz and the two unit norms to get \(|T_*|\le e^\eta-1\). Equation (19) tends uniformly to zero since \(J+\log m=o(m)\) in this range. This proves (I), for example with \(\epsilon=1/16\) and no bad scales for large \(J\). It also bounds the full centered operator by the same small number.

### The smoothed ordinary statistic

The law with fixed choices satisfies
\[
               \operatorname{Var}F\le \pi^2 e^{24\beta}
                         E\sum_i|\nabla_i F|^2 .                 \tag{20}
\]
For completeness, let \(P\) average the single-site conditional expectation projections, with \(a\) sites. A function with maximum single-site oscillation \(b_0\) has maximum oscillation after \(P\) at most \(\rho b_0\), \(\rho=1-1/(2a)\). Indeed the differing site refreshes to agreement, and refreshing any other site costs its old bound plus the influence of the difference. Use the column sum. Iterating, for bounded centered \(F\), \(\|P^l F\|_2\le a b_0\rho^l\). For unit \(F\), Cauchy–Schwarz and self-adjointness give \(\langle F,PF\rangle^{2^k}\le \langle F,P^{2^k}F\rangle\), so the first scalar is at most \(\rho\). Hence variance is bounded by twice the sum of the expected one-site conditional variances. On Haar SU(2) write two independent points as \(U,UV\) with \(U,V\) independent Haar. Integrate the derivative on the translate by \(U\) of a geodesic from 1 to \(V\), of length at most \(\pi\). Haar invariance and Cauchy–Schwarz bound half the expected squared difference by \(\pi^2/2\) times the gradient energy. Comparing densities in both the variance minimum and the gradient integral costs \(e^{24\beta}\). This proves (20).

On O, \(H_r\), including the neighbours used by its heat, is a single function supported at distance at least \(r/2+2\) from any changed factor of either bit. The functions used in its definition are computed in the balanced law and then held fixed. The bit at the far layer changes factors only at time distance \(N/4\) from the near seam. At the near layer the changed links are within \(m/2+2\) of the centre. All local charts on this support can be chosen independently of the choices. Formula (18) shows that the four restrictions to this support have pairwise density ratios at most \(e^\eta\), increasing the absolute constant in (19) if needed. The variance of their mixture is at most \(e^\eta\) times the variance in **each** component, by testing its minimizing constant. Apply (20) and average the energies back in the mixture. A fused seam variable costs a factor at most two in raw gradient energy, by the two isometries in its product. Thus
\[
              \operatorname{Var}H_r\le
               2\pi^2 e^{\eta+24\beta}\mathcal D(H_r).
\]
This proves (9), since \(n\ge1\) and \(18\beta\le1\). The proof retains the actual distribution of the other bit and never bounds the weights used to balance the two choices.

**FAILED · Extension.** At growing \(\beta\) the first failed inequality is the single-site influence sum below one. Even a bound with a short-distance constant that depends on the cutoff must pay for the \(N^4\) in (19) before it is useful. A gap in the time transfer does not supply (18) on these two covers.


## 2. How to falsify the two precise tests

**PROVED · A sufficient witness.** Use \(g\) for the normalized reflected overlap of just one move, and \(u\) for the norm of its balanced prediction at the distant time sections. As in plan (1), \(u^2\ge (1-g)/(1+g)\). The following tests use the same inputs as the plan and need no estimates on unrelated singular functions.

* For a move with all \(J\) shells I it suffices that \(g\) stay bounded away from one. Indeed \(z\ge u/2\) by (4) and \(z\le\prod_{i<J}v_i\) for the actual normalized readings in that one law. Thus \(\sum(1-v_i)\le-\log z\). By (11),
\[
                 \sum_{i<J}T_{*,i}\ge J/2+\tfrac34\log z.        \tag{21}
\]
Every prediction here is nonzero. The order-\(J\) excess defeats (I), the slack correction and the direct product target. It is enough even to have \(-\log u=o(J)\).

  There is a sharper independent check using the decisions directly. Their integrated value is \(E[\operatorname{sgn}(fg)\min(f^2,g^2)]\) in the notation of (11). Its difference from \(v=Efg\) in absolute value is at most \(E[\min(|f|,|g|)\,||f|-|g||]\le\sqrt{2(1-v)}\) by Cauchy–Schwarz. Consequently for \(L=-\log z\) the true sum is at least \(J-L-\sqrt{2JL}\). In particular the mean tends to **one** in the examples. The \(J/2\) in (21) is the weaker bound coming solely from (11).

  **PROVED · The reverse implication fails for entire posterior chains.** On four states take a fair sign \(s\) and independently \(r=1,-3\) with probabilities \(3/4,1/4\). Each transition keeps the state with probability \(a\), resamples only \(r\) with probability \(c\), and resamples both otherwise, \(a,c>0,\ a+c<1\). It is strictly positive, stationary, reversible and positive semidefinite, being a mixture of three nested orthogonal projections. The reflection negates \(s\). Start a bit with mean \(s r/3\) given the initial state and then run the chain. The posterior after step \(i\) is \(a^i s r/3\) by reversibility and \(E r=0\). Hence every normalized reading is \(s r/\sqrt 3\), every \(v=a\), and \(T_*=a+c/4\). Indeed keeping only the sign gives \((9-6+9)/(16\cdot 3)=1/4\) from the signed minimum and a full refresh gives zero. With \(a=1/10,\ c=1/4\) **even the full odd norm** is \(7/20<1/2\) while \(T_*=13/80>1/8\) at every step. With \(c=3/4,\ a\downarrow0\) the actual rate can be arbitrarily small and still fail (I). Thus a proof of contraction should not have to pay for the signed-set test. This is a scalar chain, with no assertion of Wilson realizability.

* For an all-O move, \(v_i\ge u\) for every step by conditional expectation and \(\|f_0\|\le1\). In a Wilson chart (8) gives the lower bound \(u^2/(1-u^2)\) for the quotient \(18\beta\operatorname{Var}H_r/(n^2\mathcal D(H_r))\). Zero energy with positive variance means infinite quotient.
* To use exactly the heat time of (7) in a different smooth action, let \(B\) bound the mixed Hessian norm between an intermediate collar and its complement. The very same energy integration in plan (7), with \(t=1/(18\beta)\), gives energy at most \((1/t+B^2t)d_i/2\) before averaging. No derivative of the global posterior enters this bound. For range at most two the disjointness and exterior prediction argument of (8) are unchanged. Thus in that action the lower bound for the quotient is
\[
    \frac{2}{1+(B/(18\beta))^2}\frac{u^2}{1-u^2}
       \ \ge\ \frac{1-g}{g[1+(B/(18\beta))^2]}.                 \tag{22}
\]
The heat is the conditional heat of the tested action, with the stated quaternion metric. A counterexample below pays even this Hessian cost. With a rescaled clock that bounds the Hessian directly the obstruction is simpler.

## 3. A cold SU(2) gauge counterexample

**PROVED · Scope.** There is a family of strictly positive smooth finite-range, time-reflection-positive pure SU(2) link actions with an absolute lattice transfer gap, simple vacuum and \(p_0\to0\) on the boxes of the test, in which **both** (I) and (O) fail. The usual time convolutions are independent central positive operators, with gauge projections exactly as in the plan. The action is periodic in space, anisotropic, and depends on the cutoff. Its large derivatives are quantified below. This is a counterexample to sufficiency of a box gap, even with unusually good ordinary thermal traces. It is not a Wilson action or a continuum Yang–Mills construction.

### Geometry and couplings

Take an integer scale \(d\to\infty\) measured in lattice links, e.g. divisible by four. Use \(m=(J+1)^2d\) for large \(d\), or any permitted multiple of four, \(N=64\,2^Jm\), \(s=N/2=2h\). The only limit used first is \(d\to\infty\) for fixed \(J\). Equivalently round the plan's \(d_\beta\) down to an integer for defining the action parameters only, and round its lower mesh bound up to a multiple of four. All that is needed is \(N\asymp_J d\), with the parameter \(\beta\ge1\) in the heat. The family does not depend on \(J\) or the volume. Here \(d\) specifies the test sizes and need not be a correlation length.

Select disjoint \(2\times1\) spatial rectangles in \((x,u)\) with centre \(x=c=0\bmod 4\), endpoints \(x=c\pm1\), lower \(u=0\bmod 2\), at every \(v\). Use the six ordinary links on each perimeter. At every time give a rectangle the spatial weight \(w(U)\) on its holonomy. The temporal plaquettes on its six edges have weight \(k(U)\) on the face holonomy. All other weights are one. This is a gauge action on ordinary links, invariant under the flat centre cuts. Each rectangle has its own vertices. Unused variables integrate out, including after a partial swap, and the physical transfer factors over rectangles. Time reflection positivity follows by the positive convolution shown below for a link-plane cut and by conditioning for a site-plane cut. More explicitly a temporal reflection gluing integrates a half function against its reflected partner with the positive product kernel projected at the sites, or their absolute square for a fixed slice. Spatial period four in \(x\) ensures the exact reflection \(x\mapsto(2k+1)m-x\) of every I move for this mesh. For O at the first move every allowed even \(m\) works, since it cuts \(c=0\). No assertion of one-site spatial translation invariance is used.

Write \(q(U)=\mathrm{tr}(U)/2\). For integers \(l\ge1\), put
\[
       p_l(U)=\frac{[(1+q(U))/2]^l}
                         {\int[(1+q(V))/2]^l\,dV}.
\]
Use
\[
     L=\lceil e^{d^2}\rceil,\quad \alpha=L^{-1/12},\quad
     k=1-\alpha+\alpha (p_L*p_L),\qquad w=1+\tau p_{L^8}.       \tag{23}
\]
Here \(*\) is convolution. The positive square root has strictly positive kernel \(1-\sqrt{\alpha}+\sqrt{\alpha}p_L\), convenient for §5. We specify \(\tau>0\) below. All normalizations are by probability Haar. The choice of very narrow peaks is intentional. No smallness of their logarithmic derivatives will be assumed.

### One rectangle

Here are the elementary group facts needed for the calculation. In the class angle \(\theta\in[0,\pi]\), \(q=\cos\theta\), Haar on classes is \((2/\pi)\sin^2\theta\,d\theta\) by spherical coordinates on the unit three-sphere. The character \(\chi_j\) of the \(j\)-th symmetric power of the defining doublet has weights \(j,j-2,\ldots,-j\) and dimension \(D_j=j+1\). It is irreducible since torus projection separates the monomials and the two infinitesimal raising and lowering operations connect successive ones. The characters equal \(\sin((j+1)\theta)/\sin\theta\), so are orthonormal. Haar averaging a map between two such representations gives an intertwiner, zero for distinct labels and the trace divided by dimension times identity for equal labels (its eigenspaces are invariant). This gives orthogonality of matrix entries with squared norm \(1/D_j\). The recursion \(2q\chi_j=\chi_{j+1}+\chi_{j-1}\), with \(\chi_{-1}=0\), shows that \(p_l\) has nonnegative character coefficients with labels at most \(l\). Thus convolution is positive, by expansion of \(\chi_j(UV^{-1})\) in matrix entries. Its eigenvalue there is \(b_{l,j}=\int p_l\chi_j/D_j\) in \([0,1]\). The finite polynomial expansion suffices also for the range assertion.

The normalizer of \(p_l\) is comparable to \(l^{-3/2}\), and \(E_{p_l}\theta^2\le C/l\). Indeed \(\cos^{2l}(\theta/2)\le e^{-l\theta^2/4}\) by integrating the tangent bound, and on \([0,l^{-1/2}]\) the integrand before Haar is bounded below by \((1-1/(8l))^{2l}\). Use \(\sin\theta\asymp\theta\) there and \(\sin\theta\le\theta\) everywhere in the two integrals. Since \(|\chi_j-D_j|\le D_j j^2\theta^2/2\), \(b_{L,j}\ge1/2\) for \(j\le c\sqrt L\) with a fixed small \(c>0\).

Split the six-link convolution at its positive square root and keep the slice between the halves. The single-copy transfer there is
\[
    A=K^{1/2}P_G\, w\, P_G K^{1/2}.
\]
Its nonzero spectrum is the usual transfer spectrum by interchanging the two factors in a product and its adjoint. In the midpoint formula an insertion is just the swap on the indicated links, since the tensor product square root commutes with all such swaps. The physical range is spanned by the normalized class vectors \(|j\rangle=\chi_j(U_{\rm loop})\), \(0\le j\le L\). Indeed site invariance reduces a loop to its holonomy up to conjugation by fixing a spanning path. Integrating every intermediate vertex contracts the two adjacent matrix entries as above, enforcing equal labels. Convolving on any one edge acts by the single-link eigenvalue. Thus on this range
\[
 A_{ij}=\sqrt{\lambda_i\lambda_j}
       \big(\delta_{ij}+\tau E_{p_{L^8}}\chi_i\chi_j\big),
 \quad\lambda_0=1,\quad\lambda_j=\alpha^6 b_{L,j}^{12}\ (j>0).
\]
Put \(v_j=\sqrt{\lambda_j}D_j\), \(D=\sum_{j>0}v_j^2\), \(\tau=2/D\), and let \(a\) be the unit vector with \(a_0=0,\ a_j=v_j/\sqrt D\) otherwise. The low-label bound just proved gives \(D\ge c' L\), since \(\alpha^6=L^{-1/2}\) and \(\sum_{1\le j\le c\sqrt L}D_j^2\) has order \(L^{3/2}\).

Write \(o=|0\rangle\) and \(A_* = |o\rangle\langle o|+2|a\rangle\langle a|\). Then
\[
                         \|A-A_*\|\le C L^{-1/2}=:\delta.      \tag{24}
\]
Indeed replacing the character product average by \(D_iD_j\) costs at most \(C L^{-6}D_iD_j\) entrywise before multiplication, by the second moment and the character bound. The resulting operator error is at most \(C L^{-6}\tau(1+D)\) by Cauchy–Schwarz. The retained rank-one term is \(\tau|o+\sqrt D a\rangle\langle o+\sqrt D a|\). Its unwanted parts cost at most \(2/D+4/\sqrt D\), and the nonconstant diagonal costs at most \(L^{-1/2}\). This proves (24).

By the variational principle the top two eigenvalues are within \(\delta\) of 2 and 1, all others between zero and \(\delta\). For example the bounds follow by comparing quadratic forms on the spans and orthogonal complements of the first one and two ideal eigenvectors. Thus the top is simple and the log gap is at least \(\log(3/2)\) for large \(d\). There are \(N^3/8\) rectangles, so the product has the same lower gap. Relative to the leading eigenvalue to power \(s\), the one-rectangle trace has excess at most
\[
        ((1+\delta)/(2-\delta))^s + L(\delta/(2-\delta))^s.
\]
Even multiplied by \(N^3\) this vanishes, giving \(p_0\to0\) by the product formula and \(\log(1+x)\le x\). These bounds are uniform over permitted sizes at fixed \(J\).

### Why the matched seam selects a different state

Let \(F\) be the full two-replica exchange on one rectangle and \(I_0\) the identity. The compression of a swap of one proper nonempty arc of the perimeter to its two physical ranges is
\[
                 R=\sum_{j=0}^L D_j^{-2}|jj\rangle\langle jj|.   \tag{25}
\]
In fact splitting the loop into its two paths expresses \(\chi_j(UV)\) as a sum over \(D_j^2\) matrix-entry pairs with coefficient \(1/D_j\) in normalized bases. Each path product is Haar and different labels on either path are orthogonal. Exchanging one path forces all four labels equal, and the contraction gives \(D_j^2/D_j^4\). Equivalently the reduced density on a path is uniform of rank \(D_j^2\). This proves (25) also for the complementary arc.

Write \(B_h=A^h\otimes A^h\) and \(G(P,Q)=\operatorname{Tr}(P B_h Q B_h)\) for \(P,Q=I_0,F,R\). This is precisely the reflected integral on this component by the midpoint splitting. In particular no comparison to a prescribed pin is involved. One may replace \(A\) by \(A_*\) here at **additive** cost \(o(1)\), despite the huge range dimension. To see this, discard the eigenvalues after the top two at trace-norm cost at most \(L\delta^h\) in \(A^h\). The difference of the retained operator from \(A_*^h\) has rank at most four and operator norm at most \(h3^{h-1}\delta+\delta^h\), by telescoping the powers. Its trace norm is at most four times this bound. Replacing each of the four factors in the trace using the tensor trace norm and \(\|P\|,\|Q\|\le1\) therefore costs at most
\[
                C\,3^{3h}(h3^h\delta+(L+4)\delta^h)=o(1).
\]
Here \(h\asymp_J d\) and \(\log L\sim d^2\). This use of the order of limits is essential.

In the ideal range \(oo,oa,ao,aa\), \(B_h\) is diagonal with entries \(1,2^h,2^h,4^h\). The compressed \(R\) is diagonal with entries \(1,0,0,\gamma\), where
\[
           0\le\gamma=\sum_{j>0} a_j^4/D_j^2
                        \le \max_{j>0}\lambda_j/D\le C L^{-3/2}.
\]
Consequently, with \(X=4^h\), the three relevant integrals are
\[
 \begin{split}
 G(I_0,I_0)=G(F,F)&=(1+X)^2+o(1),\\
 G(I_0,R)=G(F,R)&=1+X^2\gamma+o(1)=1+o(1),\\
 G(R,R)&=1+X^2\gamma^2+o(1)=1+o(1).                          \tag{26}
 \end{split}
\]
Equality for \(F\) follows also from \(FR=R\) and commutation with \(B_h\). The rare component \(oo\) survives the mixed seam, while the ordinary dominant \(aa\) contribution there tends to zero. Thus one changed rectangle from a straight or fully exchanged step to a partial one has \(g\le 3\,4^{-h}\) for large \(d\).

### The actual two tests

For threshold \(z_k=km+(-1)^k/4\) the rectangle centred at \(km\) has three edges on either side, forming the two arcs, with none at the threshold. A middle move changes a full transverse array at its new end from straight to partial. The fixed end is far away. The very first move changes the array at \(0\) from straight to partial as well. Normalized overlaps multiply over all rectangles, and every remaining factor is at most one by the Gram inequality. There are \(N^2/2\) rectangles in each array. Hence on those moves
\[
                  g\le (3\,4^{-h})^{N^2/2}\le e^{-c_1 N^3}.    \tag{27}
\]
The middle move, for instance \(k=M_0/2\), is all I. The reflection acts within the given action and preserves all ordinary terms on this run. Equation (21) contradicts (I) as \(J\to\infty\), after the cutoff limit. The first move is all O. Its conditional heat has \(B\le C L^{C'}\). Indeed the first two derivatives of the normalized polynomials \(p_l\) are bounded by \(C(l+1)^{7/2}\) on the group by the normalization bound and the product rule. The weights have lower bounds \(1-\alpha,1\) and bounded prefactors. Logarithmic differentiation and bounded incidence give the indicated operator bound by row and column sums. The rectangle has range two and the seam variables on O can be fused as in the plan. Thus \(\log(1+(B/(18\beta))^2)=O(d^2)\), beaten by (27) in (22). **Every** O quotient of that move diverges. This part is independent of rounding \(m\) to a multiple of four. For this example one cannot rescue the pair by allowing the common choice of mesh in the plan.

**ARGUED · Interpretation.** There is no coexistence of ordinary low levels in this example. The entire thermal tail tends to zero. An ordinary estimate of the absolute cost of a rare state can be much too weak once the two diagonal seam probabilities have been divided out. The example uses very narrow peaks, free links off the rectangles and a periodic spatial interaction. In particular it does not defeat an argument using Wilson's exact action, an appropriate uniform bound on its derivatives together with other properties, or full spatial homogeneity.


## 4. All lattice directions equivalent · gap without a cold trace

**PROVED · A separate control.** The following model preserves one-step translations, coordinate permutations and reflections, centre cuts, gauge symmetry and reflection positivity in every coordinate direction. Rotations permute six internal factors. It has only independent Wilson plaquette convolutions on its active components. It fails both tests for **every** mesh in the question. It has a uniform positive transfer gap in physical units on the boxes in question and a unique vacuum, but no cutoff-uniform thermal trace bound. The gauge group is a product. A single SU(2) factor already gives the failure if axis equivalence is dropped.

Take \(G=\prod_{a<b} {\rm SU}(2)_{ab}\) at every site in four dimensions, with \(G\)-links. On each \(ab\) face use \(\exp(\kappa q(U^{ab}_{\square}))\), reading just that factor, \(\kappa=d^2\). Other components on that face have weight one. This is a homogeneous rule on the oriented lattice with factors indexed by **unoriented** planes. It has the listed symmetries by inspection, including the ordinary flat centre transformations for each factor. For each fixed choice of time, active temporal plaquettes have positive character coefficients by the exponential series and the recursion in §3. All other temporal convolutions are Haar averages. The reflection argument of §3 thus applies in every direction, including the planes between sites. No interchange of factors is needed for reflection of a single coordinate. There is no matter field. This statement of the symmetries does not identify the internal group with a simple group, or give four-dimensional propagation.

In time direction \(t\) the \(tu\) field consists of independent two-dimensional cylinders closed in time, one for every \((x,v)\). Other temporal factors give the corresponding cylinders. Spatial-only factors have rank-one time transfer. A cylinder has just one spatial loop of \(N\) links. Its transfer relative to the vacuum has one eigenvalue \(b_j^N\) per \(j\ge0\), where
\[
      b_j=E_\kappa[\chi_j/D_j],\qquad
      dP_\kappa\propto e^{\kappa\cos\theta}\sin^2\theta\,d\theta .
\]
This follows by the same path integrations as in §3, with the absolutely converging kernel series (the exponential power series has nonnegative character coefficients whose dimension-weighted sum is its value at the identity). In particular the traces used here are finite. We have \(b_0=1,\ b_j\ge0\), and for large \(d\)
\[
          b_1\ge1-C/d^2,\qquad \sup_{j\ge1} b_j\le1-c/d^2.    \tag{28}
\]
For the first bound, \(1-\cos\theta\) is between \(2\theta^2/\pi^2\) and \(\theta^2/2\) on the angle interval. The same integral bounds as in §3 give the second moment \(O(d^{-2})\) and a probability bounded below on \([1/d,2/d]\). There, if \(j\theta\le4\), average \(1-\cos(l\theta)\ge c_0 l^2\theta^2\) over the weights \(l=j,j-2,\ldots,-j\). The constant is positive by continuity on \([-4,4]\), and the mean squared weight is at least one (it is \(j(j+2)/3\)). If \(j\theta>4\), then \(|\chi_j|/D_j\le1/(D_j\sin\theta)\le1/2\) for large \(d\). Outside this interval the deficit is nonnegative. This proves (28).

Consequently \(-d\log(\lambda_1/\lambda_0)\ge cN/d\ge c\) on the specified boxes, with simple vacuum. Here \(\lambda_1\) is the next transfer eigenvalue of the entire product. Yet the first excited contribution **per cylinder** at time \(s\) is \(b_1^{Ns}\ge e^{-2C Ns/d^2}\ge c_J>0\) for each fixed \(J\), uniformly in the mesh range. For a cylinder wholly switched in a move,
\[
 g_{\rm cyl}=\frac{\sum_j b_j^{2Ns}}{(\sum_j b_j^{Ns})^2}
                     \le \frac{1}{1+c_J}.
\]
Indeed every term before squaring is at most one. Each move switches entire \(tu\) loops at at least \(m-1\) distinct \(x\) and all \(N\) values of \(v\), since these links have integer \(x\). Thus \(g\le (1+c_J)^{-(m-1)N}\to0\), independently of every other factor. In particular the middle and first moves give (21) and (22), respectively. Here \(B\le18\kappa\), so even if the heat uses the plan's \(\beta\ge1\) instead of \(\kappa\), its possible polynomial loss is harmless. With the natural choice \(\beta=\kappa\) this is precisely the Wilson heat argument, component by component.

The order of limits cannot be reversed in this test. The constant \(c_J\) may be very small. There are, nevertheless, unboundedly many readings at that fixed \(J\) as the cutoff is removed. The same cylinder bound makes the ordinary total purity tend to zero. This example isolates the thermal multiplicity issue, while §3 removes it. Neither calculation uses a massless propagating mode or assumes a second vacuum.


## 5. A replacement that passes the cold counterexample

**CITED · Starting point.** The complementary-purity telescope is already in [the front sweep, line 186](record/library/gap-band-direction5-fable.md#L186), with its limitation. A telescope alone supplies no estimate. Below I use two different bits, a common positive score at a separating cut, and a bound **before** integration over its fields. I give a comparison to (15) and a test on §3 to distinguish the bound from the old one.

### Two bits and an exact budget

**PROVED.** Let \(A_k\) be the prefixes, \(A_0=\varnothing,\ A_M=E\), \(M=M_0\). Use the same \(G\) as in the plan. In row \(k\) let the first seam be \(A_k\), and give the reflected seam choices \(0,E\) the **same coefficient**. Define
\[
      Z_k=G_{A_k,0}+G_{A_k,E},\qquad
      D_k=\frac{G_{A_k,0}-G_{A_k,E}}{Z_k}.
\]
For one move choose row \(k\) or \(k+1\) fairly, i.e. coefficients \(1/Z_k,1/Z_{k+1}\) before normalizing, with those same opposite seam coefficients. Let \(\sigma\) be the row bit, plus for \(k\), and \(\tau\) the opposite bit, plus for empty. Only the row is required to be fair. Then
\[
 E_k\sigma\tau=(D_k-D_{k+1})/2,\qquad
 \sum_k E_k\sigma\tau=(1-b)/(1+b)=\tanh(p_0/2).                 \tag{29}
\]
On **any** separator \(X\) between the two choices in this law, put \(f=E_k(\sigma\mid X)\), \(s_X=E_k(\tau\mid X)\). The scalar weights are separate, so conditional independence gives \(E_k\sigma\tau=E_k f s_X\). One can replace \(s_X\) in this expectation by \(s_X-c\) for any constant, since \(E_k f=0\).

Use the following two tests if separate assignments are wanted. Put the moves with \(d_{\rm end}>R_J+10\) (the distance \(d\) in the plan) in one list, all others in the other. In each list bound
\[
                \sum_{k\ \rm in\ list}\inf_{X,c}
                         E_k |f(s_X-c)|\ \le\ a_{\rm list}.     \tag{30}
\]
One may use just one cut and zero constant. Require the two numbers together at most \(1/93\), on one common allowed box sequence. This gives \(b\ge46/47\), hence \(p_0\le\log(1+1/46)\le1/46\). The **weakest exact signed budget** at that entrance replaces the two upper bounds by the sum in (29) at most \(\tanh(1/92)\). It is equivalent to the entrance and makes no independent progress. An analogous exact budget uses any other accepted entrance. The point of (30) is that it is a test on the fields with no cancellations between moves or even between pins on the chosen cut. It requires no decay rate per doubling. The split into two lists is optional.

A useful exact form of the absolute test uses a pair of time cuts \(Y\) halfway between the seams. They can be taken in ordinary bonds also for even \(h\). A positive factorization in the Wilson case is
\[
       e^{\beta U\cdot V}
         =e^{-\beta}\int_{\mathbb R^4}
             e^{\sqrt\beta\,z\cdot U}e^{\sqrt\beta\,z\cdot V}
                        d\gamma_4(z),
\]
where \(\gamma_4\) is standard Gaussian, by completing the square. Keep the middle auxiliary variables and integrate the site averages on their respective sides. For §3 take instead the positive square-root kernel in (23). Thus \(G_{AB}=\int V_A V_B\,dY\) for positive half integrals \(V_A\). Normalize them to unit \(L^2\) vectors \(v_k\), and write \(S=v_0+v_M,\ T=v_0-v_M\). The two endpoints have equal original norm. With \(w_k=v_k/\langle v_k,S\rangle\), the row density on \(Y\) is \(w_k S\), and the score \(s_Y=T/S\) is **the same function for every move**. Therefore
\[
             C_k= E_k |f\,s_Y|
                       =\frac12\int |w_k-w_{k+1}|\,|T|\,dY .    \tag{31}
\]
The area cost in a common multiplicative factor of a half integral cancels. A signal in the first bit where the two ordinary closures are indistinguishable costs nothing. There is also a direct shell implementation. On an earlier collar \(X\), \(s_X=E_k(s_Y\mid X)\) by separation, and the row prediction is computed in the other direction. Thus (30) can pair a forward prediction with a backward one at any intermediate radius.

**PROVED · Comparison.** If the plan succeeds with total nearby angle \(\ell=\sum\angle(v_k,v_{k+1})\to0\), then \(\sum C_k\to0\). In fact, for \(\ell<\pi/2\), put \(e=S/\|S\|\). On the piecewise shortest arc between the vectors, inner product with \(e\) is at least \(\cos\ell\), since both endpoint distances are at most \(\ell\) and \(\|S\|\le2\). The map \(v\mapsto v/\langle v,e\rangle\) has speed at most \((1/\cos\ell+1/\cos^2\ell)\) times the incoming speed by differentiation. Apply Cauchy–Schwarz to (31) and use \(\|T\|/\|S\|\le\tan(\ell/2)\). This gives
\[
       \sum C_k\le\tfrac12\ell\tan(\ell/2)
                    (\sec\ell+\sec^2\ell).                      \tag{32}
\]
This comparison is asymptotic. To preserve the sharp one-box threshold without any loss one can keep the signed expression (29). A hot ordinary box automatically defeats (30). In particular the multiplicity example cannot pass it.

### An absolute test on the rare-state example

**PROVED.** Even the particular choice (31) gives \(\sum C_k\to0\) on §3, for any fixed \(J\), as \(d\to\infty\). This is stronger than evaluating the signed telescope. The following estimates are for a single rectangle on the midpoint cut in (23), with probability Haar base measures and ordinary kernel variables on the two arms. Write \(V_P=B_{h/2} P B_{h/2}\) as an integral kernel for \(P=I_0,F,R\), so \(V_{I_0}=B_h\), \(V_F=B_h F\). They are nonnegative by their original half integrals. These formulas follow by splitting the time bonds and placing the swap between their halves, using the square root's commutation with the individual exchanges. This is the same splitting as in §3. Write \(\|\cdot\|_p\) here for kernel norms on the two boundary arrays. Superscript \(*\) means use \(A_*\). For **every fixed** \(K>0\) the errors \(\|V_P-V_P^*\|_2\) are \(o(e^{-KN})\), by the trace-norm bound of §3 applied at exponent \(h/2\) to four factors, since \(\log L\sim d^2\). Also
\[
       \|V_R-1\|_2=o(e^{-KN}),
       \qquad \|V_{I_0}-V_F\|_2=2\,2^h+o(1).                  \tag{33}
\]
The first uses the ideal surviving \(aa\) entry \(4^h\gamma\), the second the two-dimensional block on \(oa,ao\) where \(I_0-F\) has a single eigenvalue 2.

There is an extra gain specific to the **absolute** test. The normalized high-label vector as a function of the loop is
\[
              a(U)=\alpha^3(p_L^{*6}(U)-1)/\sqrt D,\qquad
              \|a\|_1\le 2\alpha^3/\sqrt D .
\]
Here \(p_L^{*6}\) is the six-fold convolution, a probability density with coefficients \(D_j b_{L,j}^6\). The formula follows directly from the definition of \(a_j\). It is valid for the six-link Haar integral as well. The ideal ordinary difference is the rank-one kernel \(2^h |oa-ao\rangle\langle oa-ao|\). Hence
\[
        \|V_{I_0}-V_F\|_1
        \le 4\,2^h\|a\|_1^2 + o(e^{-KN})=o(e^{-KN})             \tag{34}
\]
for every fixed \(K\). A large \(L^2\) norm of the ordinary difference would have lost this estimate against the almost constant rare-state cap.

Let \(l_P=\int V_P V_{I_0}\) and \(r_P=\int V_P V_F\). By (26) and \(G(I_0,F)=1+X^2+o(1)\), both masses are comparable to \(16^h\) for \(P=I_0,F\), and to 1 for \(P=R\). Thus
\[
  \frac{\int V_P|V_{I_0}-V_F|}{\min(l_P,r_P)}\le C 2^{-h}
                       \quad\text{for every }P.                \tag{35}
\]
For the first two cases use (33) and \(\|V_P\|_2=O(4^h)\). For \(R\) use (34) for the constant and (33) for the error. No cancellation in the integrals of (35) has been used.

For a whole row, write its two unnormalized densities as products of these local densities \(V_P V_{I_0}\) and \(V_P V_F\). With \(a_0=C2^{-h}\), (35) bounds each mass ratio from above by \(1+a_0\) in either direction. Expand the difference of products by changing one factor at a time. Its \(L^1\) norm divided by the sum of the two total masses is at most
\(n_0 a_0(1+a_0)^{n_0}\), \(n_0=N^3/8\), since each changed factor costs \(a_0\) times its first mass and the other factors cost at most \(1+a_0\) times theirs. This is the row expectation of \(|s_Y|\) as an upper bound. It tends to zero uniformly and still does so after multiplication by \(M=64\,2^J\) at fixed \(J\). Since \(|f|\le1\), averaging two adjacent rows proves the assertion about (31).

**ARGUED · Decision.** On the evidence here the rate in (I) and the variance requirement in (O) can both be far more than the ordinary problem needs. Keep the geometry if useful. Test the overlap with a remote full exchange before pursuing a universal relaxation estimate. In a Wilson application one needs a bound on the integral in (31) or on its two conditional predictions in (30), uniform as the cutoff comes off. At a fixed physical size a finite bound without smallness does not suffice.


## 6. A Wilson area estimate and an isotropic cold counterexample to (O)

**PROVED · Stronger symmetry test.** There is also an example with **one** SU(2) gauge field, a neutral compact site field, all translations and hypercubic symmetries, reflection positivity in all coordinate planes, smooth strictly positive local weights and a simple vacuum with an absolute transfer gap on the boxes. Its ordinary gauge law is exponentially close in total variation to fixed strong-coupling Wilson on those tori. Every O step of the first move fails. This example adds a field, and uses its local conditional heat along with the links. It is useful precisely because of what can be proved in the unmodified gauge action first.

### 6.1. Exponentially small matched diagonal in pure Wilson

**PROVED.** At a fixed sufficiently small **positive** Wilson coupling \(b_*\) the first mixed prefix \(B\) obeys, for large boxes,
\[
                        G_{BB}/G_{00}\le e^{-c N^2}.             \tag{36}
\]
The constants may depend on \(b_*\). This explains why an ordinary gap or an absolute probability error need not survive division by the matched diagonal. It coexists with the **positive** conclusion of §1.

First consider a single-copy Wilson torus. Change the sign of one temporal plaquette at each of a subset of well separated positions in one layer, orientation \(tx\). There exist a fixed separation \(D_0\) and \(\rho_*<1\) such that for every subset \(S\) the changed partition divided by the unchanged one is at most \(\rho_*^{|S|}\). Here is a local proof of this claim.

Work first in a fixed large open cube of links symmetric about the time bond of the plaquette. Take the distance from that face to the free boundary at least 50, and retain all faces internal to the cube. Divide the spatial slice integral in halves at the middle temporal layer. The open partition and its one-sign change are
\[
                 \langle H,K H\rangle,\qquad
                 \langle H,K Z_e H\rangle ,
\]
where \(H\) is the positive half integral as a function of the adjacent spatial section, including the full spatial weight there. It is site gauge invariant by change of variables. Thus the middle temporal links can be removed by a gauge change on one half, leaving the product Wilson convolution \(K\). The operator \(Z_e\) negates the spatial \(x\)-link of the selected temporal face. It commutes with \(K\). The difference is a nonnegative sum, twice the contribution odd under \(Z_e\). Test that contribution on the normalized character \(\chi_1\) of a single elementary spatial square containing \(e\) on the section. The character is odd, and is an eigenvector of \(K\) with eigenvalue
\[
     \left(\int e^{b_*q}\chi_1/2\right)^4
       \left(\int e^{b_*q}\right)^{E_s-4}
               =(b_*/4+O(b_*^2))^4(1+O(b_*^2))^{E_s-4},
\]
where \(E_s\) is the fixed number of section links. Moreover
\(\langle H,\chi_1\rangle=b_*/2+O(b_*^2)\). At first order the square itself gives \(1/2\) by character orthogonality. Every different face leaves an unpaired edge in the Haar integral. All remainders here are at a **fixed finite size**, by Taylor's formula with bounded exponent. Since the partition tends to one, the one-flip ratio is at most \(1-c_0 b_*^6\) for sufficiently small \(b_*>0\).

To pass to the torus with earlier flips, compute the next ratio as the expectation of the local factor \(e^{-2b_*q(U_p)}\) in the law before the flip. Take \(D_0\) larger than twice the cube diameter. Condition off the cube and mark its boundary variables where any removed interaction touches. Inside there is no earlier flip. Compare to the free cube by the argument for (18), retaining the actual row sum \(240b_*\) in place of \(1/2\). The expectation differs by at most \(C(240b_*)^{10}\), since the four tested links are more than ten interaction steps from the marks and the oscillations are bounded. This is smaller than \(c_0 b_*^6/2\) after decreasing \(b_*\) once. Multiplying the sequential ratios proves the claim, with no dependence on the number of earlier flips.

Now use the midpoint operator of §3 on the full gauge slice, writing \(A=K^{1/2}P_G M^2 P_G K^{1/2}\), \(D=A^h\otimes A^h\), and \(R=P_G^{\otimes2} S_B P_G^{\otimes2}\). The midpoint is used as a Hilbert space here and needs no pointwise positivity of the square root. At a vertex \(x=0\), the only swapped edge of its star in \(B\) is the outgoing \(x\)-edge, by the quarter-step convention. Choose \(l\ge c_2N^2\) such vertices separated by \(D_0\), for example on a grid of step \(D_0\) within a transverse half-square. Write \(Z_e^{(i)}\) for the central negation in replica \(i\). On the physical subspace
\[
   R=R\Pi=\Pi R,\qquad
       \Pi=\prod_e (1+Z_e^{(1)}Z_e^{(2)})/2 .                  \tag{37}
\]
Indeed a whole star negation on copy one is a gauge. Conjugating it by the partial swap multiplies it by the pair of edge negations, which commute with gauge averages. Sandwich with gauge projections and use self-adjointness for the other side. The factors in \(\Pi\) are commuting orthogonal projections. Since \(R\) is a contraction supported there,
\[
 \frac{G_{BB}}{G_{00}}
   =\frac{\operatorname{Tr}(RDRD)}{\operatorname{Tr}D^2}
   \le\frac{\operatorname{Tr}(R^2D^2)}{\operatorname{Tr}D^2}
   \le\frac{\operatorname{Tr}(\Pi D^2)}{\operatorname{Tr}D^2}
   \le \left(\frac{1+\rho_*^2}{2}\right)^l .
\]
The first bound is Hilbert–Schmidt Cauchy–Schwarz applied to \(RD,DR\). Expand (37) for the last bound. Each subset gives the square of the normalized one-copy trace with precisely the corresponding sign changes, since the negations commute with the convolution halves and gauge projection. The preceding one-layer estimate applies. This proves (36) using only ordinary Wilson calculations. It gives an **upper** bound on a diagonal, not an upper bound on a prediction.

### 6.2. A homogeneous local perturbation with a neutral field

**PROVED.** Write \(V=tN^3\) for a one-copy torus with \(t=N/4,N/2\) or \(N\). The pure Wilson partition at \(b_*\) satisfies
\[
               \log Z_W(t,N)=f V+O(V e^{-c_3 N}) .            \tag{38}
\]
Indeed the derivative per site in the coupling is the sum over the six orientations of their mean normalized traces at one site. Cut out a free cube of radius \(\lfloor N/16\rfloor\) about each such face and use the comparison of §1. On all larger tori these expectations agree up to \(C e^{-c_3N}\) with the same free cube, uniformly from zero to \(b_*\). This is the Cauchy criterion with the stated error. Integrate from zero, where normalized log partition vanishes, to define \(f\). In particular the calibration is independent of the volume and \(J\).

At each vertex add one gauge-neutral unit quaternion \(z\), with probability Haar and unit spherical metric. Choose smooth \(a(z)\in[0,1]\) equal to 1 and 0 on two disjoint open caps, respectively. Let \(\phi_1,\phi_0\) be nonnegative smooth probability densities supported within the corresponding caps. For an integer cutoff scale \(d\) put \(K_0=d^5,\ \delta_0=d^{-3}\). Use the following local factors in **all** directions:
\[
 \begin{array}{ll}
 \text{vertex}&\phi_1(z)+e^{f-\delta_0}\phi_0(z)+e^{-K_0},\\
 \text{bond}&\exp[-K_0(a(z)-a(z'))^2],\\
 \text{face}&\exp[b_*q(U_p)\prod_{v\in p}a(z_v)] .
 \end{array}                                                   \tag{39}
\]
No couplings depend on the tested box. These are smooth strictly positive gauge-invariant and centre-invariant weights. They are reflection positive in every coordinate. At a time cut the scalar bond kernel is positive by factoring off \(e^{-K_0 a^2}\) at each end and expanding \(e^{2K_0 a a'}\). On a crossing face use the positive kernel \(e^{b_* X\cdot X'}\) on four-vectors \(X=a(z_i)a(z_j)U_{ij}\), with the temporal gauges handled by the site projection. This follows by expanding in tensor powers. Products are positive by tensoring feature maps. Spatial and on-site factors split by positive square roots. This gives a positive symmetric transfer and link-plane reflection positivity. Site reflection follows by conditioning. The same proof works for any axis. The kernel is continuous and strictly positive, and the squared transfer is trace class.

Use the plan's partial swap on the upper arguments of these crossing-face kernels (including the endpoint multipliers in \(X'\)), and on the scalar bond kernels at the sites of the band. A face and its endpoint bonds need not switch together at the cut edge. This prescription is self-adjoint by symmetry of the two-replica kernels, has both correct endpoints, range at most two, and the same upper relabelling on the two charts away from the edge. It also follows by separately factoring each positive kernel before exchanging its middle variables. For the scalar-extended test the collars retain the scalar as well as the ordinary links and heat all local variables. This specifies the change to the pure-link experiment exactly.

Expand the three summands of each vertex factor. Terms with a background summand \(e^{-K_0}\) have total weight at most \(\exp(C V-K_0)\), also with two replicas and either seam assignment. Indeed the edge weights are at most one, face factors are bounded, and the integrated positive vertex weights and number of choices are bounded exponentially in volume. Without a background term, each site is labelled 0 or 1. Any disagreeing bond in the glued scalar graph costs \(e^{-K_0}\) and has the same total error bound. At fixed \(J\), \(V=O_J(d^4)\), so all such errors remain negligible even after division by \(e^{-C' V}\).

On an ordinary torus there are two remaining terms,
\[
                  Z_W(t,N)\quad\hbox{and}\quad e^{(f-\delta_0)V}.
\]
The inactive fraction is \(O(e^{-c_4N})\), since \(\delta_0 V=(t/N)(N/d)^3 N\) and \(N/d\) is bounded below. This also bounds the total variation error of the ordinary gauge marginal from pure Wilson. Equations (38)–(39) imply \(2\log Z(t,N)-\log Z(2t,N)=O(e^{-c_5N})\) at \(t=N/4,N/2\), absorbing polynomial prefactors. For clarity on the gap, set \(x_i=\lambda_i^t/\operatorname{Tr}T^t\) in decreasing order. Then \(\sum x_i^2\le x_0\) and the left side is minus log of that sum of squares. Thus \(x_1/x_0=O(e^{-c_5N})\), proving simplicity and a strictly positive lower bound on the lattice log gap for large \(d\). This is an ordinary spectral statement at the requested sizes. It does not assert a nontrivial continuum limit of (39).

At \(00\) the two replicas are independent. With probability \(1-O(e^{-c_4 N})\) both have label 1 throughout, up to the negligible errors. At \(BB\) the scalar graph is connected. Each ordinary arm in each replica is connected, and one mixed layer has both exchanged and straight bonds connecting all four arms. The two remaining contributions are therefore exactly
\[
                  G_{BB}^{W}\quad\hbox{and}\quad
                  e^{2(f-\delta_0)V},\qquad t=N/2 .
\]
Here the superscript denotes the unmodified pure Wilson sweep. By (36)–(38), the ratio of the first to the second is at most \(\exp(-cN^2+2\delta_0 V+O(V e^{-c_3N}))\to0\), exponentially in area at fixed \(J\). Thus label 0 dominates. In the mixed \(0B\) integral the inactive term is the same and the active term is at most \((G_{00}^W G_{BB}^W)^{1/2}\) by the Gram inequality. Dividing by the actual diagonal geometric mean gives \(g\le C_J e^{-c_6 N}\) for large \(d\) (use \(G_{00}\ge Z_W^2\), \(G_{BB}\ge e^{2(f-\delta_0)V}\)). This argument uses no invented prior odds for either label.

On the O collars the mixed Hessian bound in (22) is \(O(1+K_0)\), since the vertex potential has **no mixed derivative**, and bond and face functions have bounded derivatives before their displayed coefficients. The conditional heat calculation works on this product of spheres just as in §2. Hence all \(J\) ordinary quotients diverge even with the plan's time \(1/(18\beta)\), \(\beta\ge1\). This failure is caused by the choice of seam. The rare ordinary phase has a strictly positive transfer energy cost at these sizes. There is no nearly degenerate pair of ordinary eigenvalues.

**Scope.** This construction uses an extra **local** degree of freedom and a modified step. It rules out a deduction based on the stated symmetries, thermal gap, and even exponential accuracy in total variation for the ordinary gauge field. A proof that exploits the absence of such fields, or the exact pure Wilson conditional laws, remains possible. Section 3 separately treats the pure SU(2) link space with a different symmetry limitation.


### 6.3. Make the same isotropic cold test fail (I) as well

**PROVED.** There is a strengthening of §6.2 with four additional neutral fields, still on sites. In the rare phase they store one independent sign per coordinate hyperplane. In the ordinary phase all the signs are fixed. This also supplies a negative test of (30).

Use four more independent unit quaternions \(y_\mu\) per site, indexed by the four **unoriented** coordinate axes. Let \(b(y)\) be smooth, taking values in \([-1,1]\) and identically \(+1,-1\) on two disjoint caps supporting smooth probability densities \(\psi_+,\psi_-\). Write \(b_\mu=b(y_\mu)\). Replace the vertex factor in (39) by
\[
    \phi_1(z)\prod_\mu\psi_+(y_\mu)
      + e^{f-\delta_0}\phi_0(z)\prod_\mu(\psi_+(y_\mu)+\psi_-(y_\mu))
      + e^{-K_0}.
\]
On a bond in direction \(\alpha\), multiply its previous weight by
\(\exp[-K_0\sum_{\mu\ne\alpha}(b_\mu-b_\mu')^2]\).
Exchange all site arguments of the crossing bond together at the band. The gauge faces are unchanged. The symmetries and reflection positivity follow by exactly the factorization of (39) with four further scalar kernels, one constant along its own axis. Axis permutations permute the four fields. A reflection in one coordinate fixes the species. The site fields are gauge singlets, with no change in the group of local gauge transformations.

Errors from background summands or any disagreement on a constrained bond are again at most \(e^{CV-K_0}\), since each added choice costs at most a fixed factor in the sum over labels. For the ordinary active term there is still precisely the Wilson integral. Inactive, each sign \(\mu\) is constant on each entire connected hyperplane of fixed \(\mu\). Its allowed assignments therefore multiply the inactive weight by \(2^{3N+t}\). This does not change exponential rarity in the ordinary measure since
\[
                 \delta_0 V=(t/N)(N/d)^3 N,\qquad
                    N/d\ge64,\quad N/4\le t\le N.
\]
Thus (38) with an exponentially small error in log partition, the gap, and the ordinary gauge-marginal accuracy apply unchanged.

The following count is for \(t=s=N/2\). Let \(A\) be a prefix of the seam, let \(L_A\) be the set of integer \(x\)-coordinates in its site part, and use \(A'\) for the reflected seam. Assume at least one of the site parts is mixed. The labels \(z\) still agree throughout. In the inactive term the numbers of independent signs are as follows.

| Sign index | Number | Reason |
|---|---:|---|
| \(t\) | \(2s\) | No temporal bond for that sign. Each replica slice is connected. |
| \(u,v\), each | \(N\) | Every fixed-coordinate plane contains \(x,t\), and a mixed layer joins its four arms. |
| \(x\) | \(2N-|L_A\triangle L_{A'}|\) | At fixed \(x\) the two bonds are whole switches or straight. Following the time cycle closes separately exactly when their parity is even. |

In particular, writing \(Q=e^{2(f-\delta_0)V}2^{2s+4N}\), the inactive integral is exactly \(Q\,2^{-|L_A\triangle L_{A'}|}\). At every nonempty proper prefix the outgoing \(x\)-link is the only exchanged incident edge at the \(x=0\) vertex used in (37). Hence **every** mixed diagonal obeys (36) in the active term. Its active contribution is at most \(Q e^{-c' N^2}\) for large \(d\) at fixed \(J\). The same bound, with a smaller \(c'\), applies to any off-diagonal involving a mixed prefix by Cauchy–Schwarz, since the other active diagonal is at most the ordinary one by contraction. The uniform \(O_J(N)\) in \(\delta_0 V\) cannot pay an area exponent. These bounds are still negligible relative to \(Q2^{-N}\).

For a middle move both diagonals are \(Q(1+o(1))\), while the cross term has the extra factor \(2^{-|L_A\triangle L_{A'}|}\le 2^{-(m-1)}\) up to a negligible error. Thus \(g\to0\). Reflection of the central band and upper exchange preserve the full local action exactly. The sign record is an actual observation of the bit in this law. Equation (21) defeats (I). At the first move \(G_{00}\ge Z_W^2\), \(G_{BB}\ge Q\), and \(G_{0B}\le Q(1+o(1))\). Thus \(g\le(1+o(1))\sqrt Q/Z_W\le C_J e^{-c_7 N}\). Equation (22) defeats (9) on every O step, since the extra mixed Hessians are \(O(K_0)\). Both conclusions hold for **every** mesh in the allowed range.

**FAILED · The separate row normalization in (30).** For any mixed prefix with \(w=|L_A|\), the opposite empty and full masses are \(Q\,2^{-w}(1+o(1))\) and \(Q\,2^{-(N-w)}(1+o(1))\), respectively. In particular \(D_1\to1\) and \(D_{M-1}\to-1\), whereas \(D_0,D_M\to0\). The first move alone has \(|E_0\sigma\tau|\to1/2\). No choice of separators or constants in (30) repairs that. The first replacement (31) strictly improves on the original tests in §3 and still overcharges a very rare state in §6.3. The signed telescope does exactly cancel this excursion. It gives no inequality in the difficult regime.

**ARGUED · Scope of the negative answer.** The enhanced example has a fixed number of degrees of freedom per site, a connected compact simple gauge group, all the usual space-time and centre symmetries, and finite-range, strictly positive smooth weights. The time spectrum at the tested volumes separates the vacuum even from the whole rare phase. The extra fields and cutoff-dependent couplings are essential qualifications. Moving the bit and applying conditional heat in the extended system is the natural extension of the tests, not a calculation of the pure Wilson posterior with those fields deleted. Section 3 needs no such extension.


## 7. Retain the original normalization and test the other bit as a signed insertion

**PROVED · Recommended sufficient pair.** Keep the plan's two-reflected-choice law. Use the opposite full exchange to measure relevance, without dividing by the mass that attaches it to the mixed seam. In the notation of §5 with the same common cut \(Y\), put
\[
 U_k=v_k-v_{k+1},\qquad T=v_0-v_M,\qquad
                 L_k(Y)=\int |U_k|\,|T|\,dY .
\]
Then
\[
 2(1-b)=\sum_k\int U_k T\,dY
    \le\sum_k L_k(Y)
    \le\sqrt{2(1-b)}\sum_k\sqrt{2(1-g_k)} .                    \tag{40}
\]
These statements follow from telescoping, Cauchy–Schwarz per move and the unit norms. There is **no row normalizer** \(\langle v_k,S\rangle\) here. Rare-state caps with very little overlap with either ordinary closure stay cheap.

Here is a version for the actual square collars, implementable in separate radial calculations. For a separator \(X\) of the two layers in a given move, include the changing band on the inside, leaving the opposite seam outside. Factor the positive integrals as
\[
         \int a_i(x)c_j(x)\,dx=\frac{G_{ij}}{\sqrt{G_{ii}G_{jj}}},
      \quad i=A_k,A_{k+1},\quad j=A_k,A_{k+1},0,E .
\]
Each end includes its own diagonal normalizer. All factors involving the changing band are inside and all the others at its layer agree outside. Common single-collar weights may be split arbitrarily. Write \(A,B\) for the two neighboring prefixes. Define
\[
 L_k(X)=\int |a_A-a_B|\,|c_0-c_E|\,dx
       =(2+2g_k)\ E_{\text{plan},k}
          \left[ |f_X|\left|\frac{c_0-c_E}{c_A+c_B}\right|\right].    \tag{41}
\]
Indeed the density in the original balanced experiment is \((a_A+a_B)(c_A+c_B)/(2+2g_k)\) and \(f_X=(a_A-a_B)/(a_A+a_B)\). Dropping the two absolute values gives exactly the \(k\)-th signed summand in (40). The second factor in (41) is a signed response, possibly larger than one, and can be propagated from \(Y\) by **backward conditional expectation in the original law**. To see this write \(c_j(x)=\int K(x,y)v_j(y)\,dy\) for the common intervening positive kernel. Given \(X\), the \(Y\)-density is proportional to \(K(x,y)(v_k+v_{k+1})(y)\). Thus the response is the conditional expectation of \(T/(v_k+v_{k+1})\). Its squared norm at \(Y\) is \(2(1-b)/(2+2g_k)\) by the reflected density there. This norm is itself a global unknown. Using just that norm and Cauchy–Schwarz loses the possible gain on the pins of interest.

For the two assignments let \(\mathcal I\) be the moves with all I shells, and \(\mathcal B\) the remaining moves. Seek, on **one** admissible common sequence,
\[
   \sum_{k\in\mathcal I}\inf_X L_k(X)\le a,\qquad
   \sum_{k\in\mathcal B}\inf_X L_k(X)\le a',
                \qquad a+a'\le 2/47 .                           \tag{42}
\]
Include \(Y\) among the permitted separators. Even two arbitrary fixed budgets with that sum suffice. A version using the exact entrance can replace \(2/47\) by \(2(1-e^{-1/46})\). The exact signed sum with that bound is equivalent to the desired box and is the weakest scalar consequence in this calculation. The absolute pair (42) may be stronger. There is no intrinsic weakest non-equivalent sufficient hypothesis without specifying a class of allowed tests.

**PROVED · Tests and limits.** Equation (40) gives (42) eventually whenever the total angular length tends to zero, since a chord is at most the angle and \(\|T\|\) is at most the sum of the chords. At fixed \(J\), \(\sum L_k(Y)\le 2 M\sqrt{1-b}\) since \(g_k\ge0\). Thus this pair passes both cold counterexamples, even §6.3, without assumptions about the number of labels at a mixed seam. The positive middle kernel needed for the latter can be taken by the Gaussian formula of §5 on the \(X\) vectors of (39), with endpoint factors \(e^{-b_*|X|^2/2}\). Use the same formula for the scalar bonds with their positive endpoint factors. At a middle bond, the individual feature arguments are kept on the cut. A hot box necessarily fails (42). The bound using \(M\) explains the scope of this sanity check. Knowing the ordinary heat is already small enough proves the new test in these examples. It is not an independent estimate of Wilson heat.

**ARGUED · First unproved step.** Estimate the **overlap** (41) at one common physical size for the actual pure Wilson caps without first bounding \(1-b\). A proof of smallness by bounding its two factors separately in \(L^2\) would return to the original difficulty. A state can make the first prediction almost certain on many scales and carry very little of the second response. The product is the place to exploit that distinction. The time gap by itself does not control the multiplicity example of §4.


## 8. The normalization problem persists at large Wilson \(\beta\)

**PROVED · Pure Wilson, with the actual target's growing couplings.** The centre projection in (37) also gives a weak-coupling bound for **every nonempty proper prefix** \(A\) on the even tori of the plan. In particular for all sufficiently large \(\beta\), with \(n=N^2\),
\[
           \frac{G_{AA}}{G_{00}}\le
                    \left(\frac{1+e^{-\beta/48}}2\right)^{n-1}. \tag{43}
\]
This is an upper bound on the matched diagonal, not a bound on \(g\). Its exponent per unit transverse area tends at least to \(\log 2\) in the sense of the lower bound on the negative log cost. It illustrates the price of errors made **before** normalization in the actual action. The conclusion of §1 at the other end of the coupling range shows why the small diagonal alone is not a refutation.

**CITED · Method.** The hypercube reflection argument is in [2686-check, lines 134–136](drafts/push/2686-check.md#L134). The sign penalty and the application to the swap are derived here. For clarity the following is a direct argument on the torus. Denote by \(Z(\xi)\) the Wilson integral with arbitrary sign \(\xi_p\in\{1,-1\}\) multiplying each plaquette trace. Call a closed unit four-cell bad if it contains a three-cube on whose six faces the product of signs is negative. Let \(b_4(\xi)\) count bad four-cells and \(V\) count all four-cells. I claim
\[
        Z(\xi)/Z(1)\le e^{-\beta b_4(\xi)/24}                  \tag{44}
\]
for all sufficiently large \(\beta\), uniformly in the even periods.

For a negative three-cube the sum of the six face deficits \(1-\xi_p q(U_p)\) is at least \(1/3\). Transport face holonomies to a common base vertex and multiply with the orientations and order cancelling all edges. This can be done by starting with the bottom face, attaching the four sides successively around it and finally closing the top. At each attachment replace a contiguous boundary path by the complementary path, conjugating the face by the path to the attachment. The unsigned product is 1 and the signed product is \(-1\). The quaternion distance from 1 to \(-1\) is 2, so \(4\le6\sum_p 2(1-\xi_p q(U_p))\) by the product triangle inequality and Cauchy–Schwarz. A face belongs to four four-cells. Thus if every cell is bad the total deficit is at least \(V/12\). This gives \(Z(\xi)\le e^{6\beta V-\beta V/12}\). For the denominator restrict every link to chord distance \(\beta^{-1/2}\) from 1. Its Haar fraction is at least \(c\beta^{-3/2}\) by the class-angle integral. The plaquette distance is at most \(4\beta^{-1/2}\), so
\[
      Z(1)\ge e^{6\beta V-48V}(c\beta^{-3/2})^{4V}.
\]
For sufficiently large \(\beta\) this proves (44) with room to spare on all-bad patterns.

Maximize \(\log(Z(\xi)/Z(1))+\beta b_4(\xi)/24\) over all sign assignments. Bisect through two opposite coordinate site planes. With the plane faces split equally, Haar conditioning on the plane links and Cauchy–Schwarz bound twice the log partition by the sum of the logs for the two mirrored half patterns. Signs on shared faces agree after reflection and reversal preserves the trace. Bad-cell count has the exact same relation with equality, since each four-cell belongs to one half. Thus from a maximizer **either** reflected copy is a maximizer. If the maximum were positive there would be a bad cell. Spread it by reflection across the end of a run of bad cells in one direction, retaining the half containing the run until it fills at least half a period. Then mirror a filled half. Continue in each direction with the resulting filled rectangular block, preserving already filled extents. This works for all even sizes. It gives an all-bad maximizer, contradicting the previous estimate. This proves (44).

Use (37) now at **all** \(n=N^2\) vertices of the \(x=0\) transverse torus. A subset \(S\) in the projection expansion negates the \(tx\) plaquettes with those transverse coordinates on a single time layer. Every nearest-neighbour edge of the transverse torus separating \(S\) from its complement gives a distinct negative three-cube. It lies in two four-cells and a four-cell has eight three-faces, so \(b_4(\xi)\ge|\partial S|/4\).

Equation (44) gives \((Z(\xi)/Z(1))^2\le e^{-\beta|\partial S|/48}\). Fix a spanning tree of the transverse torus. The root membership and the bits telling which tree edges differ specify the whole subset bijectively, by propagating along the tree. Dropping the other edges increases the bound. Therefore
\[
  2^{-n}\sum_S (Z(\xi_S)/Z(1))^2
     \le 2^{-n}2(1+e^{-\beta/48})^{n-1}.
\]
This proves (43) with no purported area cost on a closed, unfrustrated twist. In particular the subset of all vertices has zero boundary and was allowed at cost one.

**FAILED · What this leaves.** The term for a thin seam in (43) is dominated by ultraviolet effects. A lower bound on the two diagonal masses of comparable exponential accuracy, or an upper bound on a mixed mass alone, would still not distinguish an overlap near 1 from one near 0. The normalized estimates involve a difference after dividing out the common cost. No control of its sign-sensitive remainder at physical radii follows here.


## 9. Can the counterexamples survive the known Wilson inputs?

**CITED · Conditional input only.** In [row 2615, §4, Corollary S3, lines 725–731](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L725), the log cross ratio of \(T^t\) on **all** pins is bounded by \(K=C(\varepsilon,A,\tau,r_0)(L_+/a_0)^{3+\varepsilon}\) for \(t=\lceil\tau a_0\rceil\), aspect at most \(A\) and \(L_-\ge r_0a_0\). This is subject to that note's inputs including its calendar. I use the statement conditionally, without verifying those inputs or identifying \(a_0\) with a different calendar. In this section use \(d=\lfloor a_0\rfloor\to\infty\) and \(N/d\) in the stated range at each fixed \(J\). The finite statements apply verbatim on any other clock with those same cross-ratio bounds.

### 9.1. Which failures S3 excludes directly

**PROVED given the input.** A bound \(K\) persists on composing at either side with nonnegative kernels. Multiply the cross-multiplied inequality by the new kernel factors and integrate the two intermediate variables. Cross ratios add in log on products. Thus it suffices to use one fixed positive physical delay shorter than an ordinary half arm. Between a pair of seams there are four ordinary arms counting replicas. Integrating their ends against the positive seam kernels yields
\[
                G_{AA}G_{BB}\le e^{4K}G_{AB}G_{BA},
           \qquad g_{AB}\ge e^{-2K}.                            \tag{45}
\]
Indeed the two copies of each arm in the product of the two diagonal integrals can have their far endpoints interchanged by the pointwise bound. This also gives a pointwise result at \(Y\) in §5. The cross ratio between \(V_A(y), V_B(y)\) at two different \(y\)'s is at most \(e^{4K}\) by the half-arm version. After normalization to unit length their ratio therefore lies in \([e^{-4K},e^{4K}]\), since its range straddles one. At this cut \(|E(\sigma\mid Y)|\le\tanh(2K)\) uniformly. In particular no cutoff sequence at a **fixed** such \(J\) can have \(g\to0\) in pure Wilson under S3. The examples with that conclusion fail the all-pins hypothesis on their full variables. This includes §3 despite its very cold ordinary spectrum.

This is compatible with arbitrarily small diagonals in (43). The relative comparison has a constant depending on physical size, whereas those diagonals vanish with the fine area. Equation (45) deteriorates as \(J\) grows. In particular it does not require \(g\to1\), let alone give the rates in (I) and (O).

### 9.2. An extension indistinguishable by ordinary gauge readings in the cutoff limit

**PROVED given the input · No Wilson gap assumed.** One can replace the strong-coupling active term of §6.3 by **the actual Wilson theory at the growing coupling**, with the same sequence of boxes. The ordinary gauge marginals then differ by \(O_J(e^{-c_J N})\) in total variation. At each fixed \(J\) the normalized transfer levels, read at the time \(s\) in the plan, agree up to an error tending to zero for each fixed level. Both precise tests nevertheless fail in the extension. This is a statement about sensitivity to the microscopic theory and its cut, including the order of limits. It does not make the extension a pure-link theory.

Here is the calibration proof. For an ordinary Wilson rectangular torus of bounded aspect write
\(F(\mathbf n)=\log Z_W(\mathbf n)/|\mathbf n|\), where \(|\mathbf n|\) denotes the number of sites. It is nonincreasing in each side by reading that side as time and using the monotonicity of \((\sum \lambda_i^n)^{1/n}\) for nonnegative eigenvalues. This latter fact follows by scaling the shorter-power sum to one, so all scaled entries are at most one. Thus \(f_\beta=\inf_{\min n_i\ge4}F(\mathbf n)\) is the limit along joint doublings, independent of the starting rectangle. It is between \(-6\beta\) and \(6\beta\).

In one side of length \(t\), the cost \(2\log Z_W(t)-\log Z_W(2t)\) is between 0 and \(K\) whenever \(T^t\) has log cross ratio at most \(K\). Indeed \(T^t(x,x)T^t(y,y)\le e^K T^t(x,y)^2\), so integrate. At level \(j\) of doubling the starting rectangle, use S3 with fixed \(\tau\) smaller than the shortest starting side in physical units, and any \(0<\varepsilon<1\). This bounds the four successive costs by \(C_{\rm shape}2^{(3+\varepsilon)j}\) each. The loss in \(F\) in one such step equals the cost divided by the **new** volume, at least \(2^{4j}|\mathbf n|\). Summing the geometric series proves
\[
              0\le\log Z_W(\mathbf n)-|\mathbf n| f_\beta
                          \le C'_{\rm shape}.                   \tag{46}
\]
Here the constants allow dependence on bounds on physical sides and aspect, and are independent of cutoff. This works also for \(t=l s\) for each fixed positive integer \(l\), allowing dependence on \(l\).

Use exactly (39) and its four-sign version with \(b_*=\beta\), \(f=f_\beta\), \(K_0=(1+\beta)d^5\), \(\delta_0=d^{-3}\). The discarded terms are at most \(\exp(C(1+\beta)V-K_0)\) before normalization, negligible even relative to the smaller pure weights. In (22), \(B/\beta=O(d^5)\). For \(t=l s\) the ordinary inactive-to-active ratio is at most
\[
                   \exp[(3N+t)\log 2-\delta_0 tN^3],
\]
exponentially small even for \(l=1\). This proves the marginal assertion and gives \(Z_{\rm ext}(ls,N)/Z_W(ls,N)=1+O_{J,l}(e^{-c_{J,l}N})\). On the mixed diagonal the active term has the penalty (43) of order \(N^2\) in negative log, whereas by (46) the loss for the inactive term is at most \(2\delta_0 V+O_J(1)=O_J(N)\) relative to the active ordinary pair. Thus **all the sign counts and predictions in §6.3 apply**, including its failure of (30). This comparison does not presume that \(p_0\) for Wilson has any particular small value.

For the spectral assertion put \(x_i=\lambda_i^s/\operatorname{Tr}T^s\), in decreasing order for each theory, including multiplicities and padding by zeros. The sums of \(l\)-th powers differ by \(o(1)\) for every fixed \(l\ge2\) from the partition comparison just proved. On an arbitrary subsequence extract componentwise limits for both lists by successive subsequences and the diagonal procedure. All powers \(l\ge2\) pass to the limits, since the tail after the first \(n\) entries is at most \(n^{1-l}\). Equal power sums identify the ordered lists: the largest term is the limit of the \(l\)-th roots of the sums, by the bounds \(x_0^l\) and \(x_0^{l-1}\); subtract one copy and repeat. A zero largest term leaves only zeros. Consequently each difference tends to zero along the full sequence. The leading entry stays bounded below by the purity, at least \(e^{-K}\) by S3 in Wilson, so the ratios \(x_i/x_0\) also agree up to \(o(1)\).

**CITED and conditional.** S3 gives a strictly positive lower gap in physical units at each fixed physical size, as in [the same source, (F4) and Corollary S4](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L733). For the upper bound on the next ratio alone one can see it directly. Divide the transfer power by its leading eigenvalue and transform by its strictly positive leading eigenfunction to a stochastic kernel. The cross ratio is unchanged. Relative to its invariant probability the density is at least \(e^{-K}\) by integrating the cross-ratio inequality, so its restriction to centered functions has norm at most \(1-e^{-K}\) by subtracting that constant kernel and Jensen. This proves a fixed-size gap also for the extension by the ratio comparison. **If** Wilson had a uniform physical gap \(m_*>0\) on these boxes, the extension would inherit a gap at least \(m_*/2\) for each \(J\) and all sufficiently large cutoffs depending on \(J\), since the ratio bound \(e^{-m_*s/d}\) has a fixed positive margin from \(e^{-m_*s/(2d)}\) at that \(J\). The latter conditional statement is no proof of a uniform Wilson gap.

**ARGUED · What separates the examples.** The S3 comparison for the **full local field** on ordinary arms is stronger than convergence of the entire ordinary gauge marginal or of each low energy. Any argument using it should keep that distinction. A candidate objection that requires \(g\to0\) with cutoff at fixed physical size must explain how it avoids (45). A counterexample with \(g\) merely bounded below one along large \(J\) is still compatible with (45) and suffices on I.


## 10. Kernel checks, limitations and handoff

**PROVED · Kernel scope.** The final serial run [work/suite.log](work/suite.log) records 65 declarations in seven files accepted by Lean 4.36.0. The runner [work/verify.py](work/verify.py) used the supplied launcher, one process at a time, a 660 MB Lean limit and one thread for numerical libraries. Peak child RSS reported by the runner was 431112192 bytes. Each theorem has its own axiom print. The successful reports contain no axioms beyond propext, Classical.choice and Quot.sound. These checks establish the indicated discrete and algebraic parts. Integrals, representation theory, heat evolution, spectral and limiting arguments and the passage from lattice geometry to the encoded algebra are written mathematics. They have not been formalized as a complete Lean development.

| Source and final kernel report | Coverage |
|---|---|
| [Shell](work/Shell.lean) · [log](work/Shell-final.log) | Incidence arithmetic, a logarithm-free product-to-sum witness, cleared heat obstruction. For product at least 1/4 it gives the sum of \(2-4T_*\) at most 9. |
| [Chain](work/Chain.lean) · [log](work/Chain-final.log) | All four-state transition and threshold counts, signed-minimum error algebra |
| [Loop](work/Loop.lean) · [log](work/Loop-final.log) | Orthogonal basis count for arbitrary arc ranks, mesh, four-state Gram traces, rank-one difference |
| [Score](work/Score.lean) · [log](work/Score-final.log) | Cylinder power sums, common-cut formula, telescope and 1/93 budget, product error recursion |
| [Parity](work/Parity.lean) · [log](work/Parity-final.log) | Centre conjugation, four-arm connectivity and plane counts, volume tilt, subset expansion, response and 2/47 budget |
| [Area](work/Area.lean) · [log](work/Area-final.log) | Tree encoding in both directions, spread of a reflected run, six-face and incidence inequalities |
| [Comparison](work/Comparison.lean) · [log](work/Comparison-final.log) | Cross-ratio products, normalized lower bound, geometric doubling and power-tail algebra |

**FAILED · Development record.** The first kernel attempt with a lower memory limit and the larger import failed. Its arithmetic goal also exposed an erroneous factor of two in the draft of (21). The corrected leading term from (11) is \(J/2\). The direct signed-minimum argument in §2 separately gives the stronger asymptotic. The timing utility on the second attempt could not read a system clock parameter. The final runner uses child resource accounting. Intermediate Lean syntax and proof failures are retained in the numbered logs under [work](work/). Only the final reports establish acceptance. No Monte Carlo, floating-point proof steps, audits of the supplied finite reduction, or checks of the release construction were performed.

**ARGUED · Stop decision.** The requested feasibility question has a positive Wilson regime and negative gap controls including the actual bit, cold trace and symmetry tests. More variants of a gapped control would not decide the next question. The remaining calculation requires new information about pure Wilson propagation at physical radii, for which §7 states a separate target.

RESULT: Proved both tests at strong Wilson coupling and counterexamples to their necessity on gapped cold boxes. The separately normalized replacement failed. The first unproved step is the absolute overlap budget (42) for pure Wilson at a common bounded physical size along the growing-coupling sequence. Neither (I) nor (O) there, nor the Yang–Mills mass gap, is decided.
