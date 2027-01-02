> **Expert prompt · David Brydges** (my proposed prompt in his style, no attribution of words or endorsement)  
> Prove a coefficientwise identity by cutting each labelled Wick graph at its last shell contraction. Derive the inverse map, stabilizers, and Grassmann sign from the actual program. Flow uniqueness alone can hide normalization, symmetry-factor tables can hide cancellations, and bubble checks miss repeated components. Keep the external slots and line scales visible. If the inverse fails, exhibit a surviving coefficient under identical conventions. Stop the theorem at the first analytic operation it cannot justify.

# November bulk and one marked vertex · row 2506

**CHECKED (Codex).** The staged inputs, with revisions as supplied by the owner, are NOV `_releases/OpenAI-YM-20261104` (c1bb5a5566b2bad9d593980d470439f815895317) and LANE `.claude/science/physics-loops/ym4d-hard-route-20261030` (6fb75b7de). Equations (1)–(2) give the labelled identity, (5) locates the bare terms, and (14) gives a further result for the stated continuation. Status labels apply to the paragraphs and displays that follow them until the next label.

## 1. Statement and comparison conventions

**PROVED below.** For SU(2) use the fundamental representation with the release's orthonormal skew-Hermitian colors, inner product \(-\operatorname{Re}\operatorname{tr}(XY)/2\). At every finite power of the coupling the answer for the **connected amputated kernels** is equality. The bulk is the connected interaction part, including connected vacuum diagrams if the empty word is requested. In the other case exactly one specified local operator is present. It can have its own coupling expansion. There is no integration over that vertex. No large-order estimate, infinite series summability or gauge identity is required. The same counting works for every NOV `Gauge`, indeed for finite graded alphabets with the parity, symmetry, conservation and rank conditions below.

**CITED.** Public sources are OpenAI, *Wilson Yang–Mills comparators*, November release (README.md:1–24, source locations below), Pavel Etingof, [*Mathematical Ideas and Notions of Quantum Field Theory*](https://arxiv.org/pdf/2409.03117), §§3.1, 3.3–3.5, especially (3.4) and Theorem 3.11, and §10.1 (matchings, symmetry factors, connected logarithm and graded tensors), and Andrey Grozin, [*Quantum Chromodynamics*](https://arxiv.org/pdf/1205.1815), §3.1, in particular (56)–(60) for the Faddeev–Popov construction. I fix Euclidean phases below. The argument derives the comparison, including the signs, without importing a graph identification from those sources. LANE/library/check-graph-evaluator-carbon.md:30–73,179–208 identifies the question. Its reported amplitude checks play no role in the proof.

**CITED.** Hereafter bare Lean paths are relative to NOV/lean/YM/MS, with `G/` abbreviating `Graphical/`, and `@/` relative to NOV/lean. Line numbers are inclusive. The chain of definitions is

- `@/YangMills/PerturbativeMatching/GraphCoefficients.lean:19–33,43–49` embeds the fields in a common sector, uses `portDeck`, `OpenAxis.Plot`, and basis labels, and calls `fullGraph` at the specified log scale. `Menus/Glyph.lean:8–13` and `Rake/Sequence.lean:11–13` distinguish the height of each label from the common bound and its internal grade.
- `G/Panels.lean:15–29` installs `bulkSchedule` and `singleSchedule` in `allScale`. `G/ManyRoot.lean:12–37` uses `single` for a singleton, `bulk` in `groupedTree` for larger sets. `regularPart` and `irRemoved` occur downstream (`G/PricePin.lean:11–13` and `G/Panels.lean:27–29`).
- `G/Leading.lean:10–13` uses `allPages` on `ambient n` in mode true and `insertions h n` in mode false. `G/Ladder.lean:14–22` sums the multiset of evaluated pages. `G/Diagram.lean:17–42` gives the actual recursion. `G/Block.lean:13–36` specifies where the pole terms enter.

**PROVED (definitions of the two sides and theorem).** Use \(b=B\) for true mode with \(\mathcal E_{B,n}=\texttt{ambient}\ n\), and \(b=M\) for false mode with \(\mathcal E_{M,n}=\texttt{insertions}\ h\ n\). Set \(h_B=4,\ h_M=h\). Fix an ordered word \(w\) of \(r\) individually labelled remaining fields with incoming momenta. Write \(|x|\) for parity, \(|u|\) for total parity of a word, \(d(u)\) for sum of engineering dimensions, and \(\Sigma u\) for momentum sum. Test bulk at \(\Sigma w=0\), the mark at arbitrary \(\Sigma w\) (spur \(-\Sigma w\), at the origin). Strip the overall momentum delta in bulk. Use real momentum coordinates in \(4+2m\) dimensions, initially \(m=0\), or the common integer test space indicated at a tensor evaluation. All nonzero pairings have equal parity at the two ends. The full shell \(C_s\) obeys
\[
 C_s^{ij}(q)=(-1)^{|i||j|} C_s^{ji}(-q).
\]
The variable is \(s=\log(\text{length})\). Kernels are graded symmetric **derivatives**, in list order, on their tested words. For the combinatorial statement only their values on the tested words are needed. The bulk vertices \(B_d\), \(d>0\), are even. The mark \(A_a\), \(a\ge0\), is even in NOV. The purely combinatorial result also works with one homogeneous odd mark kept last. The rank conditions sufficient at the leaves are \(r_B(d)\le 2d+2,\ r_M(a)\le 2a+h\). NOV satisfies sharper ones. No assertion for arbitrary raw `Mob` inputs is implicit.

Define the ordinary labelled Wick side as follows. Write \(B(g)=\sum_{d>0}g^d B_d,\ A(g)=\sum_{a\ge0}g^a A_a\). Use \(p\) distinct numbered bulk vertices and, in mode \(M\), one final vertex \(*\), with \(p\ge1\) in bulk, \(p\ge0\) with the mark. Sum over their orders of total \(n\) and ranks \(r_v\). Each vertex has numbered slots \(1,\ldots,r_v\). Assign the labels of \(w\) injectively to slots. Pair all remaining slots into **unordered** pairs \(E\), with the resulting graph on the vertices connected. Self-pairs and parallel pairs are allowed. For a single vertex \(E\) can be empty. Define
\[
 \mathcal W_{b,n}(w)=
 \sum_{p,\mathbf d,\mathbf r}
 \frac{1}{p!\prod_v r_v!}
 \sum_{\substack{\iota,\,E\\ \mathrm{connected}}}
 \epsilon(\iota,E)
 \prod_v V_v(\text{slots in number order})
 \prod_{e\in E} C_{s_e}^{i_ej_e}(q_e).
 \tag{1}
\]
Here \(V_v=B_{d_v}\) or \(A_a\). The sign goes **inside** sums over internal field indices. It is the sign on odd slots of the permutation from concatenated vertex lists to a list of oriented pairs followed by the external labels in order. Each pair has momenta \(q_e,-q_e\) in its chosen orientation. Impose conservation at every bulk vertex. Internal indices are contracted, or retained as matched dummy labels. Use a fresh log variable \(s_e\le T\) for each actual pair with density \(ds_e\). Formula (1) denotes a sum of densities on those edge sets. There is no \(1/|E|!\) in this convention. If common auxiliary edge names are wanted, average uniformly over bijective namings, on both sides.

Define \(\mathcal H_{b,n}\) by **opening the actual histories** at their lines, before analytic evaluation. At each evaluated history keep its no-counterterm contribution as specified in §3. Expose the largest-shell integration variable of each nonliteral node. Keep the `scatter`, endpoint sums, prepended words, component fees and half-shell coefficients of `G/Lines.lean`. At a close the ordinary Wick comparison uses the ordered tensor trace before loop integration, with a free opposite momentum pair, or, equivalently, both oriented routings with their half weights. Section 3 specifies the exact split trace in the code, including the extra polarizations. Keep each node below its parent in log length, with common upper bound \(T\). At a leaf polarize back to labelled slots with its Taylor factorial. Average over bijective bulk leaf names with factor \(1/p!\). Both insertions of a normalized sum preserve every occurrence, including at coincident field values.

The identity is
\[
 \boxed{\quad\mathcal H_{b,n}(w)=\mathcal W_{b,n}(w)\quad}
 \tag{2}
\]
on every strict chamber of the edge scales, as densities on the same routed momentum constraints. To compare individual terms, transport line orientations, names and loop coordinates with the pairing. Equivalently keep both orientations explicitly before identifying opposite loop routings. The coefficient in each fibre over a labelled assignment in (1) is exactly \(\epsilon/(p!\prod_v r_v!)\) times its contracted tensors and shells. An unoriented close need not give twice one summand at the same **numerical** value of its oriented \(q\). There is no averaging over distinct chambers of a specified set of line scales. Equal-scale diagonals are immaterial for Lebesgue shell integrals. A fixed secondary order on the labelled edges extends the partition to ties if desired. No atomic measure on such ties is assumed.

For precision, (2) uses a single common integer space for all unsummed momenta. It is the underlying contraction formula. It does not identify a raw positive-radius summand with an unsplit integral. There is also an identity for the actual continued tensors at fixed shells, given in §6.2. In particular it includes the dummy direction used inside a close.


## 2. The actual letters, vertices and lines

**CITED.** `@/YangMills/MatrixGauge.lean:10` takes the same matrix representation. See `@/YM/Gauge/Colors.lean:41–76,136–154` for normalization and the matrix commutator, `Wilson/Space.lean:9–17` and `Wilson/LieWords.lean:11–17` for `baseC` and `letterLie`. `Arts/Par.lean:9–21`, `Arts/Range.lean:11–22`, `SineMomentum.lean:17–22`, `Plane.lean:5–10,17–32` and `CostVertex.lean:20–31` give the test spaces, net and `Course`. `Landau.lean:17–31` and `Properties.lean:28–33` give the following table, with a color on each letter.

| field | NOV atom | parity | dimension | ghost number |
|---|---|---|---|---|
| \(A_\mu\) | `gauge μ` | even | 1 | 0 |
| \(c\) | `ghost` | odd | 1 | 1 |
| \(K_\mu\) | `anti μ` | odd | 2 | −1 |
| \(c^*\) | `gaugeC` | even | 2 | −2 |

**PROVED.** Take the bracket \([X,Y]^a=\sum_{bc} f^{bc}{}_a X^bY^c\) in that order, with \(f^{bc}{}_a\) the above commutator coordinates. Use \(+\mathrm i p_\mu\) for a derivative. In the log of the Euclidean weight, put \(Q_{\mu\nu}=[A_\mu,A_\nu]\), \(F^0_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\). Suppressing the integrals and summing repeated indices, NOV uses precisely
\[
 B_1=-\tfrac12 F^0_{\mu\nu}\cdot Q_{\mu\nu}
      +K_\mu\cdot[A_\mu,c]+\tfrac12 c^*\cdot[c,c],
 \qquad B_2=-\tfrac14 Q_{\mu\nu}\cdot Q_{\mu\nu},\qquad
 B(g)=gB_1+g^2B_2 .
 \tag{3}
\]
Indeed `Motif/Shift.lean:10–13,26–30` reads the ordinary power coefficient, and `Motif/Receipt.lean:13–22` uses just the two singles. The two cubic curvature products commute, as both are even. `Motif/Channel.lean:10–13` and `Motif/Beat.lean:18–20` place the starred field **first**, with phase \(+1\) for the vector and \(-1\) for the scalar. The latter multiplies `Sc 1`, already \(-[c,c]/2\). The operations are exactly the displayed bracket and differentiation by `Motif/Matrix.lean:16,22–25`, `Motif/Vary.lean:12–16,26–30`, `Motif/Plateau.lean:27–31` and `Motif/Pulp.lean:10–24`. The linear field is supported on a singleton by `KoszulSyms.lean:21`. Thus the bulk leaves have ranks \(3,4\), respectively, ghost number zero and momentum degrees \(4-d(w)\) on each nonzero word (here \(d(w)\) counts field dimensions). There is no quadratic interaction in this comparison.

**PROVED.** For a label of height \(h\), internal grade \(k\) and item \(v\), take exactly
\[
 A_a=\big[(\texttt{OpenAxis.Plot}\ (\texttt{portDeck}\ G)).\texttt{optics}\ h\ v\big](a).
\]
In ordinary polynomial language this is \([g^a]\) of `OpenAxis.seed` of the `Theater.Resume` basis representative specified in `@/YM/FVA2/Position/Table.lean:50–63`, by `priceR`. `@/YM/FVA2/Position/Browse.lean:25–34,49–62` describes the evaluation by `Ramp` and products. The following direct use of the defining law avoids needing any identification of representatives modulo equations of motion.

By `Mach/Land.lean:10–15` and `Mach/Pick.lean:11–13` the polynomial evaluated at **every** coupling lies, as a function of the coupling, in the real linear span of `saint` functions of grade \(k\) and wage \(h\). By `Mach/Mark.lean:12–19,27` and `Lifting/Brand.lean:11–18` these are fixed color linear combinations of products of \(k\) factors with total \(\sum(2+\#\mathrm{jets})=h\), empty product `coin 1`. Each factor is an ordered string of \(\partial+g[A,\cdot]\) on \(F^0+gQ\), in the first four axes (`Mach/Plate.lean:18–21`, `Halo/Air.lean:21`, `Motif/Pulp.lean:16–18`). The rank starts at one for \(F^0\), increases by one for its commutator replacement, and increases by one exactly for each commutator replacing a derivative. Every occurrence of \(g\) therefore adds one gauge leg and costs one momentum power. Products add ranks since they split the input word. By coefficient uniqueness for polynomials over \(\mathbb C\) on each word, a nonzero \(A_a\) has
\[
      r_*=k+a\le h,\qquad \deg_{\rm mom}=h-r_* .
\]
It uses only \(A\), is even, and has ghost number zero. The same argument covers any `Booked` mark via its law, and finite linear combinations at a fixed height by linearity. A sum over different heights uses the individual heights. These degrees concern simultaneous rescaling of all momenta. The proof needs no choice of basis for invariant tensors beyond the one used on both sides.

**PROVED.** The field product here really is multiplication in derivative normalization. `Koszul.lean:9–16,27–41,48–59,88–90,115–123` and `KoszulProduct.lean:9–17,64` give \(D_iF(u)=F(iu)\), the left Leibniz recursion and the unit. Expanding from the head, a head going to the right differentiates after crossing the remaining left word. This gives the sign and exactly the allocations of `KoszulAllocate.lean:23–27,48–52`. Inducting from one-letter monomials, the derivative on a word of full rank is the signed sum of bijections of its positions to factors, with their field values and momentum factors. In particular interchange of adjacent arguments multiplies it by the Koszul exchange sign. Multiplication by a total momentum commutes with this exchange. This proves graded symmetry of both leaf families, and explains why their existing vertex factors in (3) must be retained when using Taylor denominators in (1).

**PROVED.** The full shell in these coordinates, with \(\rho=e^s\), \(P=q^2=\sum q_\mu^2\), and a color delta suppressed, is
\[
 \begin{aligned}
 C_s^{A_\mu A_\nu}(q)&=2\rho^4 e^{-\rho^2P}(P\delta_{\mu\nu}-q_\mu q_\nu),\\
 C_s^{cK_\mu}(q)=C_s^{K_\mu c}(q)&=2\rho^4 e^{-\rho^2P}\,\mathrm i Pq_\mu .
 \end{aligned}\tag{4}
\]
All others vanish. This follows directly from `G/Lines.lean:17–27`, `City/Lines.lean:11–17` and `LandauCost.lean:13–14`. In particular the called function is `City.L0`. The two ghost entries are equal at the **same first momentum**, odd under its reversal. This gives exactly the graded transpose law in §1. At \(q=0\) use the shell formula, which vanishes. For \(P>0\) the integral to \(T\) gives \(1-(1+e^{2T}P)e^{-e^{2T}P}\) times the transverse propagator \((P\delta-qq)/P^2\) or \(\mathrm i q_\mu/P\), by differentiating that filter.

**PROVED (precise Faddeev–Popov restriction).** \(K\) is a vector antifield slot. On contracted legs its rule is the pullback \(K_\mu(p)=-\mathrm i p_\mu\bar c(p)\), with
\[
 \langle c(q)\bar c(-q)\rangle_s=2\rho^4 P e^{-\rho^2P}
 =-\langle\bar c(q)c(-q)\rangle_s .
\]
The first order of the fields puts \(+\mathrm i q_\mu\) on the second leg and the other puts \(-\mathrm i q_\mu\) on the first, cancelling the contraction minus. This gives (4). With \(c^*=0\), the ghost interaction in (3) becomes \(-\partial_\mu\bar c\cdot[A_\mu,c]\), the interaction in \(-\int\bar c(-\partial_\mu D_\mu)c\) after integration by parts, with \(D_\mu=\partial_\mu+g[A_\mu,\cdot]\). External \(K\) legs require the same linear substitution for a comparison to scalar antighosts. General open BV kernels compare to the extended Wick rules (3)–(4). A \(c^*\) leg has no internal line, so a vertex containing it disappears on the source-free restriction. Nothing here replaces an arbitrary vector by an invertible scalar coordinate.


## 3. Where the bare contribution sits, history by history

**CITED.** `Pearl/Flats.lean:11–15` makes pages a finitely supported function \(\ell\mapsto(\mathbb C\to\mathrm{Mob})\). `G/Diagram.lean:26–38` makes a literal a single on page 0. `bridgeForce` in `G/Lines.lean:29–35` convolves page numbers and uses `bridging 0`. `closeForce` in lines 37–45 increments by one and uses `radialClose (halfD 0) z 0`. The arguments of both are the **pages of the evaluated children**. For each nonliteral history separately, `G/Block.lean:16–36` first applies `scaleIntegral` to each page, then adds a single on page 0 with `selectCT` computed on that history's integrated pages together. The outer multiset sum comes later.

**PROVED (page extraction lemma).** Write \(L(D)\) for the number of `close` nodes, \(P_D(\ell)\) for `(evaluate G a h D b).pages ℓ`, and \(U_D=P_D(L(D))\). This index is an upper bound, even when its entry is zero. There is no support above it. Put \(I_{\ell,H}^z F=\texttt{scaleIntegral}\ \ell\ H\ 0\ z\ F\), \(H=h_b\). With the modes on children exactly as in the code,
\[
\begin{array}{ll}
 U_{\mathrm{lit}(j)}(z)&=B_j\text{ or } A_j,\\
 U_{\mathrm{merge}(D_1,D_2)}(z)&=
 I_{L,H}^z\big(f_b\,\texttt{bridging}\ 0\ (U_{D_1}(z))\ (U_{D_2}(z))\big),
 \qquad f_B=1/2,\quad f_M=1,\\
 U_{\mathrm{close}(D_1)}(z)&=
 I_{L,H}^z\big(\texttt{radialClose}\ (\texttt{halfD}\ 0)\ z\ 0\ (U_{D_1}(z))\big).
\end{array}\tag{5}
\]
Here \(L\) on the right is the parent's count. In particular (5) contains no child pole insertion. This is an identity of entries of NOV's actual evaluation.

Proof. The support bound follows by induction since the only extra page is 0. At a merge the only possible pair of indices adding to the upper bound is the pair of upper bounds. At a close the predecessor is forced. Missing indices can be filled with zero since each operation used here sends zero input to zero (in a bridge, zero in either input). For `scaleIntegral` this follows from zero Taylor jets, integrals and limit of the zero function. No additivity of an improper integral on arbitrary functions is needed. For \(L>0\) the new page-0 term cannot contribute.

For \(L=0\) the history is a tree. Inductively its inputs are constant in \(z\). On page 0, `vamp z H 0` equals \(-H\), and `cutIntegral` has no tail, so the integrated page is still constant, say \(F\). At `Parade X H 0 0` this gives exactly \(F\), by `Pearl/Broach.lean:15–18`, `Alps/Easy.lean:11–14`, `Hem/Choose.lean:4–5`. For **any** chosen pole bound \(p\), the subtracted terms use only indices \(i<p\) of `ruby` on \(z^p F\). If this input is not `Live` they are zero by definition. If live, each `Lift` reads the unique pointwise limit at 0 on a punctured disc, because its extending function is pointwise differentiable there including at 0. The first \(p\) such values are zero by iterating `slip`, which divides by \(z\) after subtracting that value. If \(p=0\) the sum is empty. Thus the tree counterterm vanishes. See `Shine/Mud.lean:10–11`, `Shine/Heart.lean:11–14`, `Shine/Perch.lean:7–8`, `Shine/Later.lean:12`, `Rock/Claim.lean:13–16`, `Arc/Estate.lean:11` and `Shine/Pick.lean:12–17`. This finishes the induction.

Consequently the precise bare part of a multiset sum is \(\sum_D \mathrm{single}_{L(D)}U_D\), with multiset multiplicities, and its scheduled version is \(\sum_D\texttt{hikeP}\ z\ h_b\ L(D)\ y\ T\ (U_D(z))\). Page extraction is **before** `allPages`. A lower page of one history can occupy the same index as another history's bare page. This argument gives no permission to delete child pole terms when computing the renormalized answer.

### Which endpoint trace is exposed

**CITED and PROVED by expansion.** At a merge `G/Lines.lean:22–30` uses, for the ordered split \(u,v\),
\[
 q=-\Sigma u,\qquad
 \sum_{ij} C^{ij}_s(q)\,(-1)^{|j||u|}\,
 F((i,q),u)H((j,-q),v).
 \tag{6}
\]
`scatter` adds the split sign. At a close `Plane.lean:53–58` and `KoszulEdges.lean:16–17,43` give the ordinary trace at a specified \(q\)
\[
 \tfrac12\sum_{ij} C^{ij}_s(q)F((i,q),(j,-q),w).
 \tag{7}
\]
The factor \(1/2\) is in `halfD`. In (5), \(s=0\) in normalized coordinates. In particular there is **no** separate `fee` at a close. Equation (7) describes the tensor contraction inside `radialClose`.

To state the distinction exactly, write \(d_m=4+2m\) and let \(J_m(q,w)\) be (7) with axes in that space, using the corresponding member of the family \(F\). Let \(J^\perp_m\) be (7) with both ends constrained to vector slots in the same first fresh direction, \(q,w\) zero-extended, \(F\) evaluated one level higher. Only \(AA\) survives in this latter part. The local rule `Wtr` at level \(m\) is
\[
              J_m+2(z-m)J^\perp_m .
 \tag{8}
\]
But `wing` for an **output** at level \(m\) uses (8) at **\(m+1\)**, with \(q=(x,t,0)\), \(x\in\mathbb R^{d_m}\), and the old word lifted, its momenta multiplied by the ray parameter \(\lambda\). In particular the coefficient there is \(2(z-m-1)\). The extra diagonal uses \(F\) at \(m+2\). See `Arts/Tall.lean:12–14`, `Arts/Meter.lean:14–15`, `Arts/Rare.lean:10`, `Arts/Step.lean:11–12`, `Arts/Cabs.lean:12`, `Rock/Stone.lean:13–15` and `Charted.lean:24–29,50–52`. Thus (8) is a linear combination of **the same ordered contractions** with different index sets. It need not be an ordinary finite-index trace in the output space.

Let \(R(t,\lambda)\) denote this `wing` integrated over \(x\) with volume measure. With \(\mathcal D R(t,\lambda)=\int_0^1\partial_1^2R(ut,\lambda)\,du\), the close in (5) applies
\[
 \frac{\pi^z}{(2\pi)^{4+2z}\Gamma(z+1)}\,
 \pi^{-m}\,2(-1/2)^{m+1}
 \int_0^\infty t^{2z+1}\mathcal D^{m+1}R(t,1)\,dt .
 \tag{9}
\]
See `Arc/Leaves.lean:11–13`, `Arc/Pumps.lean:11–13`, `Arc/R1.lean:9`, `Train/MeasureD.lean:11–13` and `G/Lines.lean:37–45`. These factors are part of the integration rule. In particular the sign in `gage` is unrelated to a ghost sign. An attempt to compare a single positive radial ray with an unoriented unrestricted loop by just cancelling the ordered half would miss this distinction.


## 4. Recovering the labelled exponential and its connected part

**PROVED.** It suffices first to work on formal field generators in a finite collection of modes, or with every momentum routing left as a constraint. A graded symmetric derivative kernel \(V\) of rank \(r\) represents
\[
       \frac1{r!}\sum_{x_1,\ldots,x_r}
       V(x_1,\ldots,x_r)\,\phi_{x_1}\cdots\phi_{x_r}.
\]
For continuous momenta this denotes the slot formula, without point evaluation of deltas. Applying successive left derivatives in a prescribed list gives a sum over all bijections to slots. Permuting the tensor contributes the same Koszul sign as permuting the differentiated fields, so every summand returns the same kernel. This proves the formula, also at repeated even labels. For repeated identical odd generators the signed derivative is zero, as is the tensor by exchange. Positions stay distinct until their signs have been summed.

Let \(\mathbb W\) pair a fluctuation field and leave the background unpaired. One definition on finite generators is the exponential of \(\tfrac12\sum C^{ij}D_jD_i\), pairing compatible momentum modes, with the sum of shells as covariance. No positive Gaussian measure is needed. To see the Wick formula, take a monomial and apply the Leibniz rule. One derivative extracts one occurrence with the sign for moving it past preceding odd occurrences. Two derivatives extract an ordered pair to the front, with their product sign. All surviving pair blocks are even. At order \(e\) of this exponential each specified set of \(e\) pairs occurs with all \(e!\) block orders and \(2^e\) orientations. Swapping a block orientation changes the derivative sign and the covariance by the same factor. This cancels \(2^e e!\) exactly. The last derivatives attach the unpaired slots to \(w\) in order. This is the permutation sign of (1). The argument also proves the formula by multilinearity for formal momentum kernels after putting back the delta constraints.

The relevant generating functions for \(B,M\) are
\[
 \log\mathbb W(e^{B(g)}),\qquad
 \frac{\mathbb W(A(g)e^{B(g)})}{\mathbb W(e^{B(g)})}.
 \tag{10}
\]
Equivalently take the constant and linear terms in a marking variable in a connected logarithm for the even physical mark. To verify connectedness with the signs, order the components of a pairing, grouping whole vertices within each. These moves interchange even vertices or move an even vertex across the unique mark, with sign \(+1\). Move each component's even pair blocks ahead of all remaining fields. The only remaining sign between components is the shuffle of their external positions, exactly differentiation of the product. Decomposition into a set of connected bulk components has inverse disjoint union. For a list of component sizes \(p_i\) there are \(p!/\prod p_i!\) ways to distribute the bulk names, with an extra division by the number of list orders for ordinary components, since on distinct names their order can be chosen freely. Hence the sum over all pairings is the exponential of the connected bulk sum. With a mark, first select the component containing it and then the set of ordinary ones. Dividing out their exponential leaves just the marked component. This proves (1) from (10), including the denominators and the empty-word convention. At fixed \(n\), positivity of bulk orders bounds \(p\le n\) and the ranks bound the number of pairs. The mark at \(a=0\) can be used only once.

## 5. Bijection and signed weight in a fixed chamber

### 5.1 The multiset and its padding

**CITED and PROVED.** `Dock/Recipes.lean:6–7` filters the natural antidiagonal. `G/Enumeration.lean:12–24` binds its underlying multiset, with one copy of each ordered split. In `ambient n` for \(n>0\) the pairs are \(i+j=n,\ i,j>0\). At 0 the multiset is empty. In `insertions h n` the pairs are \(i+j=n,\ i>0,\ j\ge0\), bulk on the left. In each case `truncateD` returns the recursive values on those arguments. In particular a bulk child of order \(n\) is legal beside a mark of order zero. A bulk child in true mode has no dependence on the mark or height by structural induction in `G/Diagram.lean:26–38`. Thus the order is the sum of the literal orders, and a false history has one and only one marked leaf on its rightward chain. No extra ordering of siblings is imposed by their coupling orders.

At each such split or literal, `tower` binds the ladder from `G/Ladder.lean:12–17`. It includes each possible number \(c=0,\ldots,\texttt{rankRoom}\) of consecutive top closes exactly once, by induction in its second argument. Removing the maximal unary prefix of a syntax tree leaves either a literal or a particular ordered split. Hence no choice of where to interrupt such a run introduces another copy. A multiset Cartesian product retains both choices if distinct entries are exchanged. An ordered pair of the very same entry with itself occurs once for a single copy. The proof below uses label assignments to handle this last case.

A close requires two slots and lowers rank by two. A bridge requires one from each side and has rank \(r_l+r_r-2\). Indeed the corresponding word lengths in (6) sum to \(r+2\), and the lifted words in (7)–(8) have length \(r+2\). Starting from the leaf bounds, the largest possible rank **before** the top closes is bounded at a bulk join by \((2i+2)+(2j+2)-2=2n+2\), at a marked join by \((2i+2)+(2j+h)-2=2n+h\). This is precisely `rankRoom` (`G/Diagram.lean:40–42`). Thus even half the budget rounded down would suffice for the run. The padded terms cannot contribute. Scales, Taylor rays and cut limits in the bare page never change the number of slots, so an identically absent rank stays absent. For the actual leaves one obtains the sharper identity, with \(\ell=|E|-|V|+1\),
\[
 r=n+2-2\ell\quad(B),\qquad r=n+k-2\ell\quad(M).
 \tag{11}
\]
Indeed a bulk leaf has \(d_v+2\) slots for coupling order \(d_v\), and the mark \(k+a\). Subtract twice the number of edges. Each join reduces component count by one, whence \(\ell=L(D)\). These identities apply when the leaf coefficients are nonzero. A negative rank gives no term.

### 5.2 Two sign identities

**PROVED.** For a word of positions \(w_1,\ldots,w_r\), `scatter` equals the sum over subsets \(S\) going left, with \(u=w_S,v=w_{\bar S}\) in induced order and sign
\[
 \sigma(S)=(-1)^{\sum_{\alpha<\beta,\,\alpha\notin S,\,\beta\in S}|w_\alpha||w_\beta|}.
 \tag{12}
\]
Induct on the input list using `KoszulAllocate.lean:23–27`. A head going left introduces no new inversion. A head going right contributes `cross` with the degree of the entire later left subword. These are exactly the two branches of (12). The recursion is over positions. Counting witnesses of the proposition `Split`, or deduplicating equal subwords, would be wrong.

Suppose the previously contracted pair blocks have been moved to the front in each child. In combining the children their pair blocks move freely through all words, since they are even. The remaining lists are
\[
                (i,u)\ (j,v) \longmapsto (i,j)\ (u,v)
                         \longmapsto (i,j)\ w .
\]
The first move costs \((-1)^{|j||u|}\) and the second costs (12). This is exactly (6) with `scatter`. In one child the close already requested the word \((i,j,w)\), so nothing further crosses. At a leaf, permuting from numbered slots to requested arguments gives exactly the derivative sign of §4. Composition proves that the full history sign is the single Wick permutation sign, for arbitrary external parity arrangements including later bridge and close legs temporarily exposed as external positions. The order used for concatenating subtrees can be changed to the numerical order of the bulk names with the mark last, since whole bulk vertices are even. This proof uses no planar ordering of the finished graph.

There are two distinct reversals to check.

1. Reversing an oriented edge transposes its pair block and negates its first momentum. The factor \((-1)^{|i||j|}\) in the permutation cancels the identical factor in (4). For instance, in the second orientation in `Plane.attaches` (`Plane.lean:60–65`), relabel \(i\leftrightarrow j\). Its coefficient becomes \(K^{ji}(-q)(-1)^{|j|(|i|+|u|)}=K^{ij}(q)(-1)^{|j||u|}\), exactly the first one. This checks the use of the full shell for one bridge orientation. At a close reverse the oriented dummy momentum as well. At a fixed routing this means comparing the term at the transported coordinate, or retaining the half-weighted symmetrization.
2. Exchanging the two **components** of a bulk bridge also complements \(S\). Now \(q'=-q\) by conservation. The shuffle changes by \((-1)^{|u||v|}\), the crossing by \((-1)^{|i||v|+|j||u|}\), and the shell by \((-1)^{|i||j|}\). The product is \((-1)^{(|i|+|u|)(|j|+|v|)}=1\) on even children. This is a separate symmetry. In marked mode the bulk component must stay left to fix \(q\) from a conserved component even if the mark absorbs nonzero momentum.

### 5.3 Inverse with labels

**PROVED.** Temporarily give the bulk leaves of each multiset occurrence distinct names in all possible ways, each with weight \(1/p!\). If a leaf receives a word of \(r_v\) distinguishable input positions, expand its value by all bijections of the positions to numbered slots. Give each the Koszul sign for reordering its arguments and weight \(1/r_v!\). Graded symmetry makes this an identity, including when the slots agree in value. This is a lift of the exact history sum. The name and slot choices occur even when forgetting them will give the same expression. Each slot is now unambiguously an original external label or an endpoint of a node. The nodes pair these endpoints. A merge joins two connected components and a close stays in one, so forgetting the construction yields a connected matching.

Conversely, take one named matching in (1) and distinct line scales. Delete the largest edge, leaving its two slot positions exposed.

- If still connected, take a `close`. Choose which exposed slot is first and prepend those two positions, in that order, to the current external list. Recurse on that connected child.
- If disconnected, there are precisely two components, each containing one exposed endpoint. In bulk choose either component first. In marked mode choose the unmarked one first. Restrict the old external list by membership, preserving order, prepend the respective endpoints, and recurse on the two children. This specifies the unique allocation of **positions** at that node. The component order totals specify exactly the split of §5.1.
- With no edges, connectedness leaves one vertex. The requested list now specifies its slot bijection. Its order is that of its literal.

The inverse takes the largest edge **in each resulting component**. Its validity for runs of closes follows from the rank proof. By induction the two constructions undo each other with exactly the indicated choices. Each close has two endpoint orders, each bulk–bulk join two component orders, each join on the marked chain one. In particular a pair of equal unlabelled subtrees has two placements of disjoint, nonempty sets of bulk names. Those placements are already in the lift of the single ordered product occurrence. Creating another syntactic copy of the split would double-count it.

Let \(j_B\) be the number of joins whose output mode is true, including those inside a marked history. The resulting fibre has \(2^{L+j_B}\) elements. Every element carries \(2^{-L-j_B}\) from the half in (7) and `fee true`, in addition to the name and slot factorials. The signs and tensor arguments agree by §5.2 after transport. Thus the fibre weight is exactly (1). This argument works before any cancellation between unrelated contractions. In particular at fixed counts \(p_j\) of identical bulk orders, summing the possible order assignments to names changes \(1/p!\) to \(1/\prod p_j!\). If one also forgets slot and vertex names, the group permuting like vertices and their slots acts on matchings with external labels fixed. Its order is the corresponding product of vertex multiplicity factorials and slot factorials. The fibre of a given image of a matching under this action is a coset of its stabilizer. Hence the conventional reciprocal automorphism factor follows, including tadpole flips and parallel line permutations when allowed by the decorations. Decorations, signs and edge variables must be transported together. This is not a further divisor in (1).


### 5.4 Momentum coordinates, partial orders and the logarithmic measures

**PROVED.** At (6) the left net is \(q+\Sigma u=0\), the right net is \(\Sigma w\). At (7) the net is unchanged. This proves by descent that no off-conservation bulk values enter the comparison. The edges classed as joins form a spanning tree, since they join distinct components, and the closes give its chords. Give each chord its chosen first momentum freely. The joins then have the unique momenta solving conservation, by the same descent. Equivalently choose a root (the mark if present) and eliminate tree edges from leaves to root using one equation with coefficient \(\pm1\) per edge. The root equation is redundant in conserving bulk and replaced by the spur at a mark. The changes between any two such routings are affine with integral linear parts and integral inverses, by repeated addition and negation. They preserve volume in the loop coordinates, including in the presence of self-pairs. This also proves that evaluating a bulk kernel on a word of nonzero net and exchanging its children there would be an invalid test.

Fix a matching with the line names transported. Its histories impose the inequalities \(s_{\rm descendant}<s_{\rm ancestor}\), plus the common upper bound. Distinct branches below a merge are unconstrained relative to one another. Indeed, any point satisfying those inequalities gives back exactly that recursive deletion by taking component maxima. After the binary and orientation choices are accounted for, the indicator functions of these partial-order regions sum to one on the strict chambers. Each such region is the disjoint union, up to ties, of the simplexes for its linear extensions. In particular if the two child subtrees contain \(a,b\) edges, their extension orders interleave in \(\binom{a+b}{a}\) ways by choice of the left positions. That multiplicity is already in the **product domain**. There is neither a new binomial prefactor nor a universal simplex-volume replacement for a variable integrand. With no edges the empty product has unit weight.

Here is the exact relation to the relative scale variables. `G/Sector.lean:13–28`, `Alps/Easy.lean:11–14`, `Hem/Choose.lean:4–5` and `Pearl/Broach.lean:17–18` put an ordinary factor
\[
   e^{\tau(d(w)-H-2zL)} F(e^\tau w)\,d\tau
   \tag{13}
\]
at the node, writing \(e^\tau w\) for scaling momenta only. In (5) the upper bound for this integral is 0. First leave the analytic tail and limit aside. Set \(s_{\rm parent}=T\) for the root and \(\tau_e=s_e-s_{\rm parent}\) at every edge. This triangular change has diagonal 1. It sends the independent \(\tau_e<0\) to just the partial order above. A common lower bound on the **absolute** \(s_e\) imposes corresponding parent-dependent lower bounds, not independent equal lower cutoffs in \(\tau_e\).

The factor (13) has the required homogeneity. From (4),
\[
 C_{s+t}^{ij}(q)=e^{(4-d_i-d_j)t}C_s^{ij}(e^t q).
\]
In shifting all shells by \(t\) and using scaled external momenta in the unshifted kernel, a vertex contributes \(d(w_v)-H_v\) in the exponent, a line \(4-d_i-d_j\), and a loop momentum measure \(-(4+2z)\). Their sum is
\[
 d(w)-\sum_v H_v+4|E|-(4+2z)L=d(w)-H-2zL,
\]
since \(\sum H_v=4(|V|-1)+H\). This proves (13) in integer dimension and as a scaling rule for the Gaussian continuation below. The placement of actual shells follows inductively by applying this shift to each subtree. The final `hikeP` additionally supplies \(e^{-2zLy}\), one scale weight per loop, common to both sides. For general kernels without homogeneous leaves, (2) only compares incidence, factorials and signs at the exposed lines. Identifying the rescaled tensor **values** by (13) uses the stated homogeneity.

### 5.5 Closed ghosts and exceptional sectors

**PROVED.** In the source-free sector a ghost cycle of length \(a\) can be grouped into consecutive vertices in cyclic order by permuting whole even vertex blocks. Suppress the even \(A\)'s. In (3) the resulting odd list is \(K_1,c_1,\ldots,K_a,c_a\). Orient all its contractions \(c_j\) to \(K_{j+1}\), cyclically. The target list \(c_1,K_2,c_2,\ldots,K_a,c_a,K_1\) moves \(K_1\) across \(2a-1\) odd entries. This gives **one minus per closed ghost loop**. Disjoint cycles can be grouped independently. This is the Wick permutation sign relative to the indicated \(c\)-first propagators, with the vertex signs in (3) kept separately. One must not append another loop minus to (6)–(7). For open ghost chains or general source words the full permutation formula applies.

At zero bulk order the answer is empty. A Gaussian free line between two external sources belongs to the free generating functional and is absent here (`G/Diagram.lean:13–16`). Unamputated external propagators are also absent. At zero marked order the literal and all its possible self-pairings occur. A constant mark contributes its literal only on the empty word and cannot be joined. Normal ordering the insertion would change the question. The numerator/denominator in (10) cancels unmarked vacuum components attached to nothing in the marked problem. A connected vacuum term of the bulk logarithm can be discarded separately if vacuum normalization is desired. A kernel with no available slot cannot be attached by a later bridge.

A wrong total ghost number, an unsupported rank, a forbidden line type or an absent literal order gives zero by the leaf and line formulas. In particular an internal contraction of two legs of a single cubic bulk vertex vanishes after color contraction, since the invariant trace form makes \(f^{bc}{}_a\) alternating in all three indices (cycle the trace of the commutator) and the line identifies two colors. A bridge carrying forced zero momentum vanishes by (4). The proof discards no general self-contractions on grounds of scalelessness. In particular it does not set a finite-length gauge tadpole to zero by hand.

This completes the combinatorial proof of (2).


## 6. A further identification for the bare polynomial inputs

**PROVED below, with a specified continuation.** The following strengthens the formal result. It is useful because a symmetry factor attached to a proposed replacement for `radialClose` would on its own leave a question about the implemented terms. Keep \(T,y\) finite. For (3), a `Booked` mark as above, and (4), take the ordinary Wick integrals of (1) in the following precise sense.

1. At each fixed set of strictly positive lengths, use Gaussian dimensional integration with internal momenta and vector traces both in \(D=4+2z\), loop measure \(e^{-2zy}\,d^Dq/(2\pi)^D\). External momenta and free indices are tested in \(d_m\) axes and the prescribed mark uses its fixed first four. Dimension-dependent identities between different possible lifts are not imposed. Do the tensor algebra before specializing \(z\).
2. Integrate the resulting functions of the log lengths with upper bound \(T\), initially where the **parameter** integrals converge on the UV side, and take their meromorphic continuation to a punctured neighborhood of zero. No pole part has been removed.

Call this value \(\mathcal W^{\rm par}_{b,n}(z;y,T;w)\). Then as germs, for this choice of the same insertion and regulator,
\[
 \boxed{\quad\sum_{D'\in\mathcal E_{b,n}}
 \big[\texttt{hikeP}\ z\ h_b\ L(D')\ y\ T\ (P_{D'}(L(D'))(z))\big]_m(w)
 =\mathcal W^{\rm par}_{b,n}(z;y,T;w).\quad}
 \tag{14}
\]
Here \(\mathcal E\) is the actual multiset of §1, summed with multiplicity. In this section \(D\) denotes dimension and \(D'\) a history. This claim does **not** take \(z=0\), discard poles, identify any pole-inserted quotient graph, or pass to \(T=\infty\). The argument will use the explicit heat polynomial, beyond the general hypotheses for (2).

**CITED (comparison convention).** See Stefan Weinzierl, [*Feynman Integrals*](https://arxiv.org/pdf/2201.03593), (2.77)–(2.79), §2.5.2 and the tensor reduction after (4.99), for Gaussian normalization, dimension splitting and the Schwinger quadratic form. Here the parameter weight and Euclidean \((2\pi)^{-D}\) are those in (4) and (9). Compare NOV `ScaleForest/Glue.lean:54–101,143–153` for the local bridge, continued trace and integer-dimensional check. That integer check alone would not give a noninteger identity.

### 6.1 The fixed-length integral and the bridge

**PROVED.** Work on one connected labelled pairing and keep its external test word fixed. One may group terms with fixed species \(A,c,K,c^*\) at slots, summing vector indices within each contraction. At positive lengths the momentum dependence is a polynomial times
\(\exp(-\sum_e e^{2s_e}q_e^2)\). This follows from (3)–(4) and the mark construction. In chord coordinates the quadratic part in the \(L\) loop variables is positive definite because it contains the positive diagonal terms of the chords. Denote its scalar matrix by \(M\). Complete the square, denoting the residual nonnegative external form by \(Q\). Suppress \(y\) until the final rescaling. The prescription for this integral is
\[
   (4\pi)^{-LD/2}(\det M)^{-D/2}\exp(-Q)
      \ \times\ \text{Gaussian moment of the numerator}.
 \tag{15}
\]
The moment replaces each loop vector by its shifted mean plus a centered variable with covariance \((M^{-1})_{ij}\delta_{\mu\nu}/2\). Pair centered occurrences in all ways, and give each unrestricted closed index trace value \(D\). To derive this for an integer number of axes, orthogonally diagonalize \(M\) and use the one-dimensional Gaussian integral. With a linear source \(J\) in the exponent the centered integral acquires \(\exp(J^t M^{-1}J/4)\), with the vector dot products understood. Differentiation at zero, justified by Gaussian decay, proves the moment rule. With fixed test components all numerator contractions use Kronecker tensors, momentum components, color data and fixed-axis arrays. Consequently after removing the common scalar in (15) the dependence on \(D\) is polynomial. The prescription continues just this polynomial and the displayed positive-base powers. Translations and unimodular changes from §5.4 preserve (15), by square completion and transformation of the covariance. Scaling a loop variable multiplies its volume by the corresponding \(D\)-th power by the determinant formula. This verifies the measure step in (13) at complex \(z\).

First expose all relative scales without integrating any of them. Induct on nodes, allowing any finite test level at each node. The leaf kernels at a lower level are precisely restrictions of the higher-dimensional ones. For example in \(F^0_{\mu\nu}Q_{\mu\nu}\) both summed directions are tied to vector slots in \(Q\), and the ghost coupling has the \(K,A\) directions tied together. There is no free dimension trace hidden in a leaf. The mark acts in fixed axes. All these tensors are equivariant under orthogonal transformations fixing the first four axes. This property persists under ordinary internal contractions and Gaussian integration by change of variables.

One subtlety is that (6) sums only **test-space** indices. In a larger integer dimension take \(q\) and the other external data in the test space. A gluon line going outside it must be diagonal there, since \(q\) has no such component. A child with exactly one such vector slot is zero by reflecting that axis, the still lower loops having been integrated at fixed lengths. A ghost line with vector direction outside vanishes from \(q_\mu\). Thus there is no missing transverse trace at a bridge. This argument would not justify deleting terms from a raw integrand with fixed extra components of unintegrated child loop momenta. For the continued moments the same conclusion follows because, after the common factors in (15) are removed, it is a polynomial identity valid for every sufficiently large even dimension \(4+2N\). A bridge introduces no new loop, and its two child quadratic forms are independent at the forced momentum, giving exactly their product.

### 6.2 The close, including its normalization

**PROVED.** At a last close consider the integral of the child with its two additional slots, at fixed relative scales, times the unit shell. In a sufficiently large integer dimension split \(q=(x,u)\) with \(x\) in the test space and rotate \(u\) to the first fresh axis with length \(t\). All old data are fixed by this rotation. The trace within \(d_{m+1}\) axes is the first term of (8) there. Outside these axes the shell is diagonal on vectors and has no other nonzero entries. Each outside diagonal has the same value by permutation of the unused axes. Their number is \(D-d_{m+1}=2(z-m-1)\) at \(z=N\). Sampling just one of them is exactly `fleck`. This proves the split trace for the already integrated child. In particular both slots in the sampled diagonal have to be evaluated on the lifted data.

For fixed scales and routing the child's determinant power is common to all these polarizations. After removing it, the split equality holds for polynomials in \(D\) by (15), hence for all complex \(D\). More explicitly, the residual exponent is a quadratic form made of dot products of the external momenta and \(q\), independent of the polarization labels. At the sampled \(q\) it has no cross term in \(t\) since the old momenta lie in the test space. The new unit Gaussian supplies \(e^{-t^2}\), and the child's residual quadratic form is nonnegative. The numerator is even in \(t\) by reflection of that axis, again a polynomial identity. Thus the dependence is a finite sum of
\[
                  t^{2j}e^{-a t^2},\qquad a\ge1,
\]
times coefficients independent of \(t\), including an integrable Gaussian times a polynomial in \(x\). The argument applies for all real external ray parameters \(\lambda\). Different tensor terms may be handled separately after the indicated index contractions. This is why sampling one positive radial direction is legitimate here.

For a smooth even function \(R\), \(\mathcal D R=R'(t)/t\) for \(t\ne0\) by the fundamental theorem of calculus and \(R'(0)=0\), with the smooth extension at 0. Applying (9) to \(e^{-a t^2}\), the derivatives give \((-2a)^{m+1}\). The remaining integral is \(\Gamma(z+1)/(2a^{z+1})\) by substitution for \(\operatorname{Re} z>-1\). In a neighborhood of 0 the gamma denominator is nonzero. Including all prefactors the result is
\[
 \frac{\pi^z}{(2\pi)^D\Gamma(z+1)}
 \pi^{-m}\,2(-1/2)^{m+1}(-2a)^{m+1}
 \frac{\Gamma(z+1)}{2a^{z+1}}
 = (2\pi)^{-D}(\pi/a)^{z-m}.
 \tag{16}
\]
Apply \((-\partial_a)^j\) on both sides to cover every monomial above. This is valid by exponential domination at infinity and local integrability at 0. Equation (16) is exactly the Gaussian integral in the \(D-d_m\) complementary directions, with the **whole** loop's Fourier normalization. The \(x\)-integral is ordinary \(d_m\)-dimensional Lebesgue integration (`Px` is volume on the finite product of real axes). Consecutive Gaussian integrations give (15) since completing a square replaces the remaining matrix by its Schur complement and factors the determinant by the eliminated pivot. Equivalently, apply the same completions with a source before differentiating. This proves the fixed-scale claim at a close. There was no continuation by guessing an analytic function from its integer values. Only the numerator identities used polynomial uniqueness. The remaining powers and the radial functional have been calculated.

Here is an explicit fixed-shell form of the conclusion. For an edge name set \(I\) use distinct \(s_i<T\). For each history \(D'\in\mathcal E_{b,n}\) with \(|I|\) nonliteral nodes, assign them these names bijectively by \(\nu\). Retain only assignments satisfying the ancestor inequalities. Let \(V_{D',\nu}\) be (5) with **only** the \(I_{L,H}^z\)'s replaced, at each node by the integrand (13) at \(\tau_e=s_{\nu(e)}-s_{\nu(\mathrm{parent})}\), using \(T\) at the upper boundary and omitting \(d\tau_e\). Keep (9), (8) and every other operation in (5), then apply the outer \(\texttt{hikeP}\) as in (14). On the same labelled external word,
\[
 \sum_{D',\nu\ \mathrm{retained}} V_{D',\nu}
 =
 \sum_{p,\mathbf d,\mathbf r}\frac{1}{p!\prod_v r_v!}
 \sum_{\substack{\iota,E\ \mathrm{connected}\\ \nu':E\simeq I}}
  \operatorname{Gauss}_{D,y}\!
   \left[\epsilon\,\prod_v V_v\prod_{e\in E}C_{s_{\nu'(e)}}^{i_ej_e}(q_e)\right].
 \tag{14a}
\]
The operator on the right is (15) including \(e^{-2zyL}\) and the specified index sums. Both sides here **sum** edge namings. With a common integration over named shell variables divide both sides by \(|I|!\). Equivalently at one particular named matching use the fibre calculation of §5.3. The equality follows by the fixed-length induction above and §§5.2–5.4, with genuine convergent radial integrals for \(z\) near 0. This includes \(I=\varnothing\), when the outer rescaling of the homogeneous literal returns that literal. The same holds over compact ranges of positive lengths bounded away from 0 by ordinary absolute convergence. For (14) we still have to handle noncompact UV ranges and the order of operations in (5).


### 6.3 Compactifying all relative lengths and continuing the parameter integral

**PROVED.** Normalize the upper length to one. In one partial-order region put \(u_e=e^{\tau_e}\in(0,1)\) for every nonliteral node \(e\). Its absolute length is the product of the ratios on its path from the root. Denote by \(D_e\) its rooted subhistory, \(H_e\) its target height, \(L_e\) its close count and \(w_e\) the word left at its output. Fix species and position allocations, retaining full vector contractions. Then \(d_e=d(w_e)\) is constant along all index sums of those species. The scaling in (13) contributes
\[
       u_e^{d_e-H_e-2zL_e}\,\frac{du_e}{u_e}
 \tag{17}
\]
and multiplies the incident output momenta by \(u_e\) when entering the unit-scale operation. This follows by shifting the whole subtree, so each descendant is evaluated relative to the edge above it. The powers for all nodes multiply. There is no factor for literals, which have no node variable.

The following control at **all** faces of the cube will also justify the order of operations. First group maximal subtrees having no closes. For such a tree there are no loop integrations. At the parent scale its line momenta are fixed linear combinations of the incoming momenta independent of its own lengths, by the cut equations. By (4) every tree line carries its length to the fourth power times a polynomial in momenta and a heat Gaussian. Thus each ratio in this tree occurs with a factor \(u_e^{4|E(D_e)|}\) in the product, since it scales precisely those edges. The remaining expression extends smoothly to the closed cube with derivatives of polynomial growth in the incoming momenta. This is the product with the tree's factors (17) already included, obtained by the exact rescaling (13). Hence the tree variables are integrable with \(du_e/u_e\). This argument covers a high-derivative marked tree even if \(d_e-H_e<0\).

For the nodes \(S=\{e:L_e>0\}\) remove their scalar powers (17), leaving the scaled arguments in place. For each close use its independent momentum \(Q_e\) at **that node's unit scale**. Before Gaussian integration, each such line supplies \(e^{-|Q_e|^2}\). Each remaining line has a forced momentum linear in the external data \(p\) and these \(Q_e\), with coefficients polynomial in the ratios. Indeed descent multiplies by \(u_e\), adds opposite free momenta at a close, and uses sums and negatives at a bridge. For grouped tree subgraphs the length is absorbed in the Gaussian argument and the explicit fourth powers have already been factored out. The resulting Gaussian is therefore
\[
 \exp\left(-\sum_{\text{closes}} |Q_e|^2-\sum_{\text{bridges}}
                 |B_e(\mathbf u)Q+b_e(\mathbf u)p|^2\right).
 \tag{18}
\]
The matrices in (18) act in line space, with identity on vector components. The numerator left over is polynomial in these variables and components. One can derive (18) at positive ratios by changing variables in (15), one rescaling per subtree, so it holds also for the continued moments. It gives \(M=I+B^t B\ge I\), uniformly up to every face. The inverse, determinant powers and shifted means are smooth there and holomorphic in \(z\) where applicable, with locally uniform derivative bounds. The Schur complement gives a nonnegative external form, by minimization of the exponent's quadratic cost. Differentiating its exponential only adds polynomial bounds in \(p\). Thus, after the tree powers and (17) for \(S\) have been stripped, the moment \(f(\mathbf u,z,p)\) is smooth on the closed cube, entire in \(z\), with every fixed finite set of ratio and external derivatives bounded by a polynomial in real \(p\), locally uniformly in \(z\). This estimate is for each fixed finite graph and test space. It needs no common bound as order grows.

We can now work with the globally defined parameter prescription (15). For \(\operatorname{Re} z\) sufficiently negative all \(d_e-H_e-2L_e\operatorname{Re} z\), \(e\in S\), are positive. The parameter integral converges absolutely there. This is a half-plane for the **already calculated Gaussian moments**, not a proposed common domain for the original radial integrals (9). The ordering regions partition the ordinary labelled parameter domain there, with measure-zero ties. The upper log-length shift and the loop weights are entire factors as in §5.4.

For \(e\in S\) absorb \(u_e^{d_e}\) into the smooth function. Write \(\beta_e=-H_e-2zL_e\). In variable \(u_e\) use the following functional on smooth functions, leaving every other variable fixed, and writing \(f_j=\partial_u^j f(0)/j!\).
\[
 \mathcal M_e f=
   \int_0^1 u^{\beta_e}
    \left(f(u)-\sum_{j=0}^{H_e} f_j u^j\right)\frac{du}{u}
       +\sum_{j=0}^{H_e}\frac{f_j}{\beta_e+j}.
 \tag{19}
\]
This equals the ordinary integral for sufficiently negative real part. Taylor's integral remainder bounds the subtracted term by \(C u^{H_e+1}\). At several faces the Taylor projections in different coordinates commute. Applying the integral remainder in each remaining variable gives the **product** of these powers times a bound for a mixed derivative on the closed cube. Evaluation of any other Taylor coefficients just takes further derivatives. Therefore the tensor product of (19) and the integrable tree weights is meromorphic on \(\operatorname{Re}z<1/(2L_{\max})\) if there are loops, \(L_{\max}=\max L_e\). On compact subsets away from the displayed poles the bounds also permit differentiation in external variables and in \(z\) (log powers are integrable inside the strict bounds). This supplies the continuation by equality on the initial half-plane. The tree prescription suffices when \(S\) is empty. In a sufficiently small punctured disc only the possible pole at 0 matters.

### 6.4 Verification of the nested operations

**PROVED.** It remains to show this continuation is what the **particular** limit and integrals in (5) read. For an input \(F\) to the largest scale functional set \(f(u)=u^{d(w)}F(u w)\) at fixed \(z\), suppressing the level. By `Hem/Aryl.lean:11`, `RayRules.lean:83–87` and `RayLimit.lean:38–42`, \(f_j\) is exactly `Tad F j` on this word. It is zero for \(j<d(w)\), and otherwise the ray Taylor coefficient of order \(j-d(w)\). Put \(\delta=e^{\mathrm{cut}}\). The integral from \(\delta\) to 1 of each Taylor term is \(f_j(1-\delta^{\beta+j})/(\beta+j)\). The **plus** tail in `G/Sector.lean:20–28` supplies \(f_j\delta^{\beta+j}/(\beta+j)\) for \(j=0,\ldots,H\). This proves the limit equals (19) away from the resonances. For \(L=0\) the tree argument proves convergence without a tail. In either case a genuine limit determines `limUnder`. No value is inferred from a division at resonance.

For clarity, the following interchange argument is needed since (5) processes children first. Fix a small punctured disc as above with \(\operatorname{Re}z>-1\). Induct on a subtree, retaining the assertion with arbitrary test level and smooth dependence on the real incoming data on the permitted linear momentum locus. For a literal it is immediate. The already continued child is a finite sum of integrals of Taylor remainders and Taylor evaluations just described, with bounds for any needed derivatives polynomial in its input momenta. In a bridge the two child variable sets are disjoint. Evaluation on their linear arguments and multiplication with the new shell commute with the child functionals by these bounds and absolute convergence of the separate remainder integrals. For a close, use (8) on the smooth child integrands before taking their functionals. The shell at unit length gives \(e^{-|x|^2-t^2}\). For each fixed derivative order in the ratios, ray parameter, \(x,t\) and old external data, the product is bounded on compact ray intervals by this Gaussian times a polynomial in \(x,t,p\), after removing the explicit ratio weights. The same bound holds with the product remainder factors from §6.3 after applying the Taylor remainders. Taylor coefficients in the child ratios have identical bounds without the corresponding integrated variables. This uses only the uniform closed-cube estimates on the child and the linear substitutions of §3. If a child is a tree, use its already factored integrable powers.

These estimates allow the \(x\)-integration and the real derivatives on the ray to pass through the child functionals. After the index sums the sampled expression is even in \(t\) by the reflection argument in §6.2, which is preserved by ratio differentiation and evaluation. Near \(t=0\) each `chop` is bounded by the supremum of two more derivatives on \([-1,1]\), also after any fixed number of differentiations by the integral formula for \(\mathcal D\). For \(t\ge1\) iterate \(t^{-1}\partial_t\) on the even functions. The coefficients are bounded there and the Gaussian decay survives. Thus (9) too can be interchanged with the child functionals, since the remaining small-\(t\) weight is \(t^{2\operatorname{Re}z+1}\). The full ray, including variation of \(\lambda\) near 1, stays on the allowed locus, as does the ray in `Tad`. These arguments justify the linear expansions of these integrals on this domain irrespective of totalized integral conventions elsewhere.

We have now reduced each forced node to the fixed-length calculation with the child parameter functionals outside. The root operation is exactly (19) or the convergent tree integral. The mixed estimates let it commute with the child functionals. Alternatively apply it last, differentiating \(u^{d(w)}F(u w)\) under the child functionals. The relative variables of the children are independent of this \(u\). This completes the induction. Since each order has finitely many histories, a common sufficiently small punctured disc suffices. The estimates for a prescribed test level use only finitely many lifted levels in one history. Applying the external `hikeP`, then the finite incidence calculation of §5 and the partition of the convergent parameter integral followed by continuation, proves (14).

The scope of (14) is important. It compares a particular bare Gaussian tensor prescription with the same first-four-axis insertion and finite upper length. For unrelated kernel families, a declaration of their values on integer spaces would not imply this continuation. Even for NOV, interpreting (14) as a result about every page of `evaluate` would be unjustified.


## 7. A second derivation of the component factors

**PROVED (independent algebraic check).** One can test the calculation without using the edge deletion bijection. Work in a free supercommutative algebra on finitely many field generators, completed in \(g\), with momenta, if desired, in a finite abelian group with Kronecker conservation. Assign an even square-zero variable \(\eta_j\) to each of finitely many ordered shell samples. Use any even graded-transpose covariance at each sample, with
\(\Delta_j=\tfrac12\sum C_j^{ab}D_bD_a\), where the labels include momenta. Define \(Z,Y\) initially by \(e^B,e^BA\), and at each step apply \(1+\eta_j\Delta_j\) to both. Since exchanging two pair operators costs the product of four graded transposition signs, equal to one for even pairs, the answer on the full list is the Wick exponential with covariance \(\sum_j\eta_j C_j\). Square-free coefficients distinguish individual shells without a limiting argument.

Set \(F=\log Z\), \(H=Y/Z\). They exist because \(Z=1\bmod g\). For one step write \(\Delta=\Delta_j\) and
\[
 \mathcal B(P,Q)=\Delta(PQ)-(\Delta P)Q-P\Delta Q .
\]
The update is
\[
 \begin{aligned}
 F'&=F+\eta_j\left(\Delta F+\tfrac12\mathcal B(F,F)\right),\\
 H'&=H+\eta_j\left(\Delta H+\mathcal B(F,H)\right).
 \end{aligned}
 \tag{20}
\]
Indeed \(D_a e^F=e^F D_a F\) since \(F\) is even. The second derivative gives the second derivative of \(F\) plus \((-1)^{|a||b|}(D_a F)(D_b F)\) after division by \(e^F\). On two factors with the first even the two mixed terms are
\[
 \tfrac12\sum_{ab} C^{ab}\big[
 (-1)^{|a||b|}(D_a P)(D_b Q)+(D_b P)(D_a Q)\big].
\]
They agree after swapping the complete mode labels. This yields the first equation by the square-zero logarithm. In the quotient the term with both derivatives on \(e^F\) cancels exactly, giving the second. On the coefficient with allocation \(u,v\), nonzero \(D_a P(u)\) requires \(|u|=|a|\), so the displayed sign equals the crossing in (6). The first conserved component fixes the opposite momenta in that equation. Differentiating the remaining product gives (12). The same-factor term is (7).

Consequently the bulk quadratic convolution has one half even on its diagonal, and the marked convolution has one copy with the bulk on the left. At the level of \(g^n\), \(F\) has zero constant term, so its product uses just `shortB` and the product with \(H\) just `shortM`. Starting at the literals, iteration of (20) forces the history expansion sample by sample. A monomial can use a sample at most once, and products take disjoint subsets of earlier samples. Runs of same-factor terms end by rank. This recovers the same normalization by logarithmic differentiation. This argument checks the combinatorics only. Equations (5) and (14) supply the separate connection to the actual evaluation.


## 8. Boundary of the result

**PROVED.** At this interface the equalities are (2) for the coefficient on a labelled pairing, (14a) for fixed labelled shells with NOV's actual bare loop operation on the polynomial inputs, and (14) for the corresponding bare germs with finite upper length. These statements distinguish pointwise integrands with matched routing, tensor moments after the index sums and loop integrations, and continued integrals. They require neither positivity of a ghost measure nor a nonzero test amplitude. They hold also when the common contraction vanishes.

**ARGUED (next obligation, equality unproved).** At common reference log scales \(T=y=0\) one can state the first remaining comparison particularly simply. Form the same connected labelled Wick sum with ordinary recursive minimal subtraction, using the same tensor lift and heat regulator. Let \(\mathcal R^{\rm Wick}\) be that result, including the counterterms for divergent subgraphs containing the distinguished vertex when present. The first missing equality is
\[
 \underbrace{\sum_{D'\in\mathcal E_{b,n}}
        \sum_{\ell<L(D')} [P_{D'}(\ell)(z)]_m(w)}
       _{\text{NOV terms with at least one pole insertion}}
 \quad\stackrel{?}{=}\quad
 \underbrace{\mathcal R^{\rm Wick}_{b,n}(z;0,0;w)-
             \mathcal W^{\rm par}_{b,n}(z;0,0;w)}
       _{\text{nonempty conventional subtraction forests}} .
 \tag{21}
\]
Here the comparison is of full germs. At these scales the outer rescaling in (14) is the identity, so the left side of (21) is exactly the remainder after removing (14) from the scheduled sum. In (21) the conventional preparation sums proper disjoint or nested divergent one-particle-irreducible subgraphs with their counterterms, taking minus the principal part of each prepared subgraph, including the overall subtraction when required. The problem includes showing how the insertion of those local tensors into the remaining integrals agrees with the history rule. Overlapping subgraphs need an argument after summing the relevant regions. The set of ancestors of one edge in one ordering does not enumerate the subtraction forests of a graph. Nor does the number of surviving explicit loops remember the loops already used to compute a pole. This is why (5) cannot determine (21). Even an equality at unit scales needs the corresponding scale and regulator comparison for use in `Panels`.

**CHECKED (Codex, limits of this work).** I have not identified the continued integrals of general child pole kernels, proved (21), removed the infrared cutoff in the comparison, matched evanescent, BRST-exact or equation-of-motion mixing with another operator lift, or established finite field and coupling calibration, the multi-insertion recursion or OPE conversion. The fixed-axis lift and \(D\)-dimensional internal traces are explicit choices shared by the two sides here. A different choice by itself supplies no surviving discrepancy under identical conventions. No discrepancy was found in the stated comparison. This is a contribution to the short-distance question only. It supplies no spectral input and gives no judgment concerning the full Clay problem.

## 9. Verification record

**CHECKED (Codex).** I read the staged definitions. `ym4d-S-2506/verify_sources.py` checked the cited NOV Lean file bytes and line bounds against the staged inputs. `ym4d-S-2506/sources.log` records 74 Lean sources plus README.md and `lean/lean-toolchain`, all matching `SOURCES.sha256`. These are consistency checks against the local manifest. The supplied commit and lane tip were not separately authenticated. Only the staged materials were needed for the release analysis. The separate physics-loop project manuals were absent from this staging, so the report uses the owner's record format. For public references I used the named texts in §§1 and 6. An additional lecture page I tried to open was inaccessible and was not used.

**CHECKED (Codex, Lean 4.36.0).** `ym4d-S-2506/Signs.lean` is a standalone file importing `Std`. It specializes the three local sign and allocation equations to integers, compares the resulting sum to the odd inversion formula for arbitrary lists and test functions, and checks the complementary count, two Boolean sign identities and cyclic rotation parity. The two finite Boolean identities use plain `decide`. The written arguments above work symbolically and use no finite graph test as a proof step. The kernel check is supplementary. It neither imports NOV nor formalizes the all-order analytic or graph proof. I did not replay the release, whose staged `lean/lean-toolchain` specifies 4.32.0. I ran `sh run-check.sh` inside `ym4d-S-2506`, selecting 4.36.0 and calling `~/.elan/bin/lean -j1 -M 4000 Signs.lean` with 70% free memory reported by `memory_pressure`. The run succeeded. The `#print axioms` output from `ym4d-S-2506/check-1.log` follows verbatim.

```text
'Row2506.sign_add' depends on axioms: [propext]
'Row2506.sign_count' depends on axioms: [propext]
'Row2506.head_step' depends on axioms: [propext]
'Row2506.sums_add' depends on axioms: [propext, Quot.sound]
'Row2506.scatter_as_inversions' depends on axioms: [propext, Quot.sound]
'Row2506.exchange_left' depends on axioms: [propext]
'Row2506.complement_count' depends on axioms: [propext, Quot.sound]
'Row2506.reverse_ordered_ends' does not depend on any axioms
'Row2506.reverse_components' does not depend on any axioms
'Row2506.ghost_cycle' depends on axioms: [propext, Quot.sound]
```

RESULT: PROVED equal labelled weights and graded signs at every finite order for November bulk and one distinguished insertion, including the bare page and its finite-length Gaussian continuation under the same lift. No surviving discrepancy was found. The renormalized identification remains open. The first unproved equality is (21), the sum of lower pages with pole insertions against the conventional nonempty subtraction forests.
