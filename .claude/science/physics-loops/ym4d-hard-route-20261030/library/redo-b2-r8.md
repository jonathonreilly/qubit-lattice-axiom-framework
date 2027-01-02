Provenance (lead): gpt-6.2-astra max, laptop codex exec, 2026-12-09, FINISH row 2376; copied unchanged from ~/ym4d-lead/redo-b2/report.md (home paths masked); not an audit.

OpenAI Codex · gpt-6.2-astra · max (FINISH row 2376) · source commit `79eb6f2afbec0d7cbca15a787a07064e39ad7884` · 2026-12-09 · not an audit.

## Fixed-box (KER), rule 14(d) redo

**PROVED by written argument — a cheaper encoding exists on the same box.** At $\beta=23/10$, time periods $10,20$, spatial side $20$, and $t=1/10082$, a rational polynomial of degree at most **1,640,000** suffices with row 1501's margin. Row 1501's construction required degree at least **22,079,998**. Using actual lattice links for the two boxes makes their interior plaquettes cancel before approximation. The first missing mathematical input is a bound on the signed expectation. A second construction gives an explicit Ward identity and reduces its certificate to one rational scalar comparison. The physical sign remains open.

**CITED — scope of the redo.** R8 asks for finite, fixed-precision loop expectations in an infinite-volume state at `library/gap-k2-direction-checkpoint-fable.md:153–165`. The rejection was “no at fixed precision” at `library/gap-r8-loop-consumer-fable.md:329–353`. Check 1501 gives an exact sign identity for exponentials and a finite polynomial test with a stated margin at `library/gap-r8-loop-consumer-check-astra62.md:119–137`. The bounded literature search identifies its own scope at `library/prior/gap-r8-lit-criterion-luna.md:15–19,45–47`. B2 requests this redo at `library/test-registry-check.md:35`. These paths and `FINISH.md:71,1589,1592–1593,2468` are relative to the assigned read-only lane. This standalone proof uses the Wilson specification below and the proof standard at `GOAL.md:10–24`. Nothing in this file was checked by another model.

### The two finite integrals in one Wilson state

**PROVED.** Let $a\ge3$ be an integer, $b=2a$, and $\beta>0$ rational. Use normalized product Haar measure and $W_C=\tfrac12\operatorname{tr}U_C$. Write $Z_a$ for the integral of $\exp(\beta\sum_p W_{\partial p})$ on the ordinary periodic $a\times b^3$ torus, and $Z_{2a}$ for the long torus with the same spatial side. Shifting the action to $\sum_p(1-W_{\partial p})$ leaves $R=Z_a^2/Z_{2a}$ unchanged because the total plaquette counts agree. Fixed-box (KER) here is $\log R\le\log(1+t)$. Fix any infinite-volume Wilson DLR state $\mu$ at that coupling. The coefficients use only the geometry and rational parameters.

**PROVED.** Use two physical boxes with spatial coordinates $0,\ldots,b-1$ and time coordinates $0,\ldots,a-1$ and $a+2,\ldots,2a+1$. Denote their union by $\Lambda$. Take $D$ to be *all* positively oriented links with tail in $\Lambda$, including those that step out. There are $8ab^3$ such links. On these vertices form two abstract periodic graphs. In graph 1 the last time slice of each box wraps to its own first slice. In graph 2 it wraps to the other box's first slice. The spatial wraps stay in their own box. These graphs are respectively two disjoint short tori and one long torus.

**PROVED.** Realize the link with tail $x$ and direction $j$ by the physical link $e=(x,x+e_j)$ if it stays in its box. For a wrap whose abstract destination is $y$, first traverse $e$, then a path outside $\Lambda$ from $x+e_j$ to $y-e_j$, then the edge from $y-e_j$ to $y$. The final edge has exterior tail. All factors after $e$ are exterior to $D$. Route via $o=(-1,-1,-1,-1)$. To go from either exterior endpoint to $o$, hold the first exterior spatial coordinate fixed and move the first different spatial coordinate to $-1$. If only time is exterior, move the first spatial coordinate to $-1$ while holding time fixed. With that spatial coordinate now at $-1$, lower all remaining coordinates in index order to $-1$. Reverse the second leg to reach $y-e_j$. These paths stay outside, decrease coordinatewise toward $o$, and have length at most $H=2a+3b+6$ per leg. All choices are made before observing the field.

**PROVED.** Given every exterior link, the abstract link variables in either graph have the form $U_e h_e$, one distinct $e\in D$ per variable, with fixed $h_e$ (the identity on an internal link). By right invariance they have independent normalized Haar law when the variables on $D$ are integrated against product Haar. The two graphs can use different $h_e$ on the *same* variables. Independence between the graphs is unnecessary. Concatenating the assigned paths around an abstract plaquette gives an ordinary closed lattice path, including at a corner with two wraps.

**PROVED.** Let $S_i$ be the sum of these abstract plaquette traces on graph $i$, $S_D$ the sum of all physical plaquette traces meeting $D$, $Z_D(\tau)=\int e^{\beta S_D}\,dH_D$ the conditional normalizer, and $Y_i=\beta(S_i-S_D)$. In each conditional integral the factor $e^{-\beta S_D}$ cancels the Wilson weight. The two Haar changes of variables give, for every exterior $\tau$,

$$
\gamma_D(e^{Y_1}\mid\tau)=Z_a^2/Z_D(\tau),\qquad
\gamma_D(e^{Y_2}\mid\tau)=Z_{2a}/Z_D(\tau).
$$

**PROVED.** Both sides are bounded on this finite support and $Z_D>0$. Averaging shows that $\mu(e^{Y_1})/\mu(e^{Y_2})=R$. Thus the expectation $\mu(e^{Y_1}-(1+t)e^{Y_2})$ has exactly the sign of $R-(1+t)$ in every such DLR state. The DLR formula used here is `~/ym4d-lead/sa/YM4_sketch_500.tex:427–447`.

### How much action survives the cancellation

**PROVED.** Put $n=(a,b,b,b)$, $V=ab^3$ for one box, and $P=12V$ for the number of abstract plaquettes on either graph. With orientation $i<j$, the anchors of physical plaquettes meeting the outgoing links of one box $B$ are exactly $B\cup(B-e_i)\cup(B-e_j)$. The two extra negative faces outside $B$ are disjoint, contributing $V/n_i$ and $V/n_j$. The boxes' anchor sets are disjoint. The fully internal plaquettes are identical on both graphs and in $S_D$. Consequently the physical count $D_p$, the common internal count $I$, and the bound $L$ on the number of surviving signed terms are

$$
D_p=P+6\sum_i V/n_i,\qquad
I=2\sum_{i<j}(n_i-1)(n_j-1)\prod_{k\ne i,j}n_k,\qquad
L=(P-I)+(D_p-I).
$$

**PROVED.** At $(a,b)=(10,20)$, $P=960000$, $D_p=P+6(20^3+3\cdot10\cdot20^2)=1080000$, and $I=6(9\cdot19\cdot20^2+10\cdot19^2\cdot20)=843600$. Thus $L=116400+236400=352800$ and $|Y_i|\le C=\beta L=811440$. These are rectangular face counts. All $640000$ independent integration variables are still present. Each realized abstract link has length at most $2H+2$. Basing a plaquette at $o$ costs at most $2H$ more links by a shortest lattice path and its inverse, whose traces cancel under conjugation. A based factor in $Y_i$ therefore has length at most $10H+8=868$, also covering physical plaquettes meeting $D$.

**PROVED.** In general $b=2a$ gives $P=96a^4$, $D_p=P+120a^3$ and $I=P-120a^3+36a^2$ by expanding the face products. Thus $L=360a^3-72a^2$. Row 1501 used $6(8ab^3)+12ab^3=480a^4$ in the corresponding bound. At the stated coupling and box its $C_{\rm old}=11040000$ and its condition $d+2\ge2C_{\rm old}$ already forces $d\ge22079998$. That is a lower bound for the stipulated remainder rule. The improvement from volume to boundary size follows from the symbolic count.

### The finite sign test and its precision

**PROVED.** Take $d=1640000$, $\delta=2^{-20}$, $u_i=C+Y_i$, and $p_d(u)=\sum_{k=0}^d u^k/k!$. Then $0\le u_i\le 2C$. For $r=129/128$ and $u\ge0$, positivity of the series gives

$$
0\le1-e^{-u}p_d(u)\le r^{-(d+1)}e^{(r-1)u}
\le \exp\bigl(u/128-(d+1)/129\bigr).
$$

**PROVED.** The first bound follows by multiplying each omitted term by $r^{k-d-1}\ge1$ and summing the full exponential series. The second uses $\log(1+1/128)\ge1/129$, by integrating $1/x$ on $[1,129/128]$. Here $2C<128\cdot12680$ and $d+1>129(12680+20)$, so the error is less than $e^{-20}<2^{-20}$. In particular $(1-\delta)e^{u_i}\le p_d(u_i)\le e^{u_i}$. This is a relative error and requires no estimate of the conditional normalizer.

**PROVED.** With $p_i=p_d(u_i)$ the two rational observables

$$
Q^+=p_1-(1+t)(1-\delta)p_2,\qquad
Q^-=(1-\delta)p_1-(1+t)p_2
$$

satisfy $Q^-\le(1-\delta)[e^{u_1}-(1+t)e^{u_2}]\le Q^+$ pointwise. Thus a strictly negative upper bound on $\mu(Q^+)$ proves $R<1+t$. A strictly positive lower bound on $\mu(Q^-)$ proves $R>1+t$. The finite tests allow an inconclusive interval around equality. A test at a single preassigned degree with exact discrimination at the threshold was never proved in row 1501.

**PROVED.** The same safety margin as row 1501 suffices. Since $\delta<t/32$ and $0<t<1$, if $R\le1+t/2$ then

$$
\mu(Q^+)\le[R-(1+t)(1-\delta)^2]\mu(e^{u_2})
<(-t/2+4\delta)\mu(e^{u_2})<-t/4 .
$$

Here $\mu(e^{u_1})=R\mu(e^{u_2})$ and $e^{u_2}\ge1$. In the other direction $R\ge1+3t/2$ gives $\mu(Q^-)\ge[(1-\delta)^2R-(1+t)]\mu(e^{u_2})>(t/2-5\delta)\mu(e^{u_2})>t/4$. The same reasoning works conditionally on each exterior. For a smaller strict gap, take $\delta\downarrow0$, increase the truncation degree accordingly, and decrease both the window error and the acceptance slack to zero. Each strict sign is then covered at some finite stage. Equality has no such guarantee.

**PROVED.** In $SU(2)$, Cayley–Hamilton gives $U+U^{-1}=(\operatorname{tr}U)I$. Consequently $W_AW_B=(W_{AB}+W_{AB^{-1}})/2$ for paths based at $o$. Expand each $Q^\pm$ with this identity. The coefficient absolute sum does not increase at a merge. Before merges the coefficient norm of $u_i$ is at most $C+\beta L=2C$. Either final objective has coefficient absolute sum at most

$$
B=(2+t)\sum_{k=0}^d(2C)^k/k!\ \le\ 3\cdot4^{\,1622880}=:B_0.
$$

The last bound uses $2C=1622880$, $t<1$ and $e<4$, which follows by bounding $1/k!\le2^{1-k}$ for $k\ge1$. Each resulting word has length at most $868d=1423520000$. The degree $d$ counts factors of the signed plaquette sums before the trace reduction, the same convention as check 1501. The number of words and the time to certify them are different costs.

**PROVED.** Request absolute half-width $\varepsilon=t/(16B_0)$ on this fixed finite list. The rational center sum differs from the corresponding Wilson expectation by at most $t/16$. Accept when the center sum for $Q^+$ is $<-t/8$. Reject this *box inequality* when the center sum for $Q^-$ is $>t/8$. Every valid set of windows passes the respective test under the two margins above. A joint dual can use $\mu(Q^+)\le-t/8$ directly. The coefficients, word prescription and tolerances are fixed independently of all Wilson moments. Writing those moments as inputs supplies no values for them.

### An exact Ward identity with one rational sign left to check

**PROVED — second encoding.** One can construct the equality part of a Kazakov–Zheng-style dual without an SDP search. This uses a different observable from $Q^\pm$. Define $v_i=\beta(P+S_i)$, $0\le v_i\le 2\beta P=4416000$, and $d_H=4500000$. Form $f^+,f^-$ by the formulas for $Q^+,Q^-$ with $p_{d_H}(v_i)$ in place of $p_i$. The preceding series bound applies because $4416000/128=34500$ and $d_H+1>129(34500+20)$. Integrating against product Haar on $D$ gives two rationals $A_+,A_-$. They are independent of the exterior by the wrap-link change of variables. The exact exponentials now have Haar integrals $e^{\beta P}Z_a^2,e^{\beta P}Z_{2a}$. Therefore $A_+<0$ proves the upper box inequality and $A_->0$ proves its strict opposite. The preceding $t/4$ margins apply verbatim to these Haar integrals. This paragraph alone is finite torus quadrature. The following identity turns it into an unconditional Wilson loop observable and gives the rational Ward multipliers.

**PROVED.** For each $e\in D$ let $X_{e,s}$ differentiate $U_e\mapsto\exp(\theta s)U_e$ at zero, where $s$ is one of the three imaginary quaternion units. Write $\Delta_e=\sum_s X_{e,s}^2$ and $\Gamma_e(F,G)=\sum_s(X_{e,s}F)(X_{e,s}G)$. For a polynomial of degree at most $h$ in the four real coordinates of this link, define

$$
B_h(z)=\prod_{k=1}^h\left(1+\frac{z}{k(k+2)}\right),\qquad
G_h(z)=\frac{1-B_h(z)}{z}\in\mathbb Q[z].
$$

Then $B_h(\Delta_e)$ is precisely integration in this one link against Haar. To see this, write $q=U_e$ on the unit three-sphere. The three vectors $s q$ are orthonormal and perpendicular to $q$, and $s^2q=-q$. Hence $\Delta_e$ on a homogeneous polynomial $p$ of degree $k$ restricts to $(\Delta_{\mathbb R^4}p)-k(k+2)p$ on the sphere. Indeed the Hessian coefficient is $I-qq^\top$, the first-derivative term is $-3q\cdot\nabla p$, and the two radial derivatives contribute $k(k-1)p$ and $3kp$. The factor with index $k$ removes the degree-$k$ part and preserves the space of lower degrees. Applying the factors from $h$ down to $1$ leaves a constant in $q$. Each factor preserves the Haar integral by invariance under left multiplication. That constant is the Haar integral, for every choice of the other links.

**PROVED.** Take either $f=f^\pm$. Each original torus plaquette uses a given $D$ link at most once, even when wrapped, since its sides are at least three and its connecting factors are exterior. Thus $h=d_H$ suffices separately for every link. Order $D$ lexicographically, put $f_0=f$, and for $j=1,\ldots,|D|$ set

$$
u_j=G_h(\Delta_{e_j})f_{j-1},\qquad
f_j=B_h(\Delta_{e_j})f_{j-1}.
$$

These are finite rational prescriptions. Operations in earlier links preserve the degree in the next one. They give $f_{j-1}-f_j=\Delta_{e_j}u_j$ exactly. The terminal $f_{|D|}=A_\pm$ is constant in all variables. To compute it one can set exterior links to the identity and integrate quaternion monomials one link at a time. Explicitly, for a nonconstant monomial $q^\alpha$ of total degree $k$, its Haar moment is $\sum_{i:\alpha_i\ge2}\alpha_i(\alpha_i-1)\int q^{\alpha-2e_i}\,dH/[k(k+2)]$, with constant moment one. This follows by integrating the preceding Laplacian formula. Neither the recursion nor $u_j$ takes an unknown torus mass as input.

**PROVED.** The Wilson Ward row for $u_j$ is $\mu(\mathcal W_j)=0$ with

$$
\mathcal W_j=\Delta_{e_j}u_j+\beta\,\Gamma_{e_j}(S_D,u_j).
$$

Indeed integrate $X_{e_j,s}(e^{\beta S_D}X_{e_j,s}u_j)$ against Haar with exterior fixed. There is no boundary term. Sum over $s$, divide by $Z_D$, and use DLR. Thus the alternative Wilson objective

$$
F^\pm=f^\pm+\beta\sum_j\Gamma_{e_j}(S_D,u_j)
\quad\text{satisfies}\quad F^\pm-A_\pm=\sum_j\mathcal W_j,\qquad \mu(F^\pm)=A_\pm .
$$

At degree one, for a loop $W$ traversing $e$ once, the calculation gives $\Delta_e W=-3W$, $G_1=-1/3$, and $30\mu(W)=23\mu(\Gamma_e(S_D,W))$ at this coupling. This illustrates the action dependence of the moment premise.

**PROVED.** All rows above reduce to ordinary single-loop moments. A forward derivative inserts $s$ at the tail of the marked link and a reverse derivative inserts $-s$ on the inverse's right. Two insertions at the same tail are contracted with $\sum_s sBs=B-4W_B I$ inside a word, or $\sum_s W_{sA}W_{sB}=W_AW_B-W_{AB}$ in two words. Both identities follow by writing a quaternion as its scalar and vector parts. The cut pieces meet at the marked vertex, so the contractions give closed paths. Trace products then reduce by Cayley–Hamilton. Each $\Delta_e$ preserves the bound on total degree in $D$ coordinates. The extra $\Gamma_e(S_D,u_j)$ raises the bound $4d_H$ by at most four. Here $d_H$ is a Taylor degree. The first encoding gives the smaller Taylor degree and the explicit word and window bounds.

**PROVED — exact dual form.** For example, the upper-sign certificate for $F^+$ would be the identity

$$
-t/8-F^+=(-t/8-A_+)-\sum_j\mathcal W_j.
$$

All Ward polynomials and their multipliers are specified above. The only positivity block is the scalar $[-t/8-A_+]$. For a failure certificate use $F^--t/8=(A_--t/8)+\sum_j\mathcal W_j$. At this point the first unproved comparison is concretely $A_+\le-t/8$ or $A_-\ge t/8$. If $A_\pm=N_\pm/D_\pm$ with $D_\pm>0$, these tests read $-80656N_+\ge D_+$ and $80656N_-\ge D_-$ respectively. The integers must come from the displayed Haar contraction, including its normalization. Its cost in time and memory has not been established. An indecisive pair admits refinement as above. A floating-point SDP solution, or the mere existence of a real dual, supplies none of these signed comparisons.

### A dual attempt and its scope

**PROVED.** An ordinary path-Gram bound alone cannot supply the negative upper certificate for $Q^+$. Set all exterior and temporal links to $I$, all spatial $D$ links in the first box to $I$, and all spatial $D$ links in the second to $-I$. Both short tori are flat. On the long torus each of the two temporal joins has three spatial orientations and $b^3$ plaquettes per orientation with trace $-1$. All others have trace $1$, so $S_1-S_2=12b^3$. Here $e^{u_1}/e^{u_2}=e^{12\beta b^3}>1+t$, whence $Q^+>0$. On the all-identity field $u_1=u_2$ and $Q^+<0$. Point evaluations satisfy trace identities and ordinary Gram positivity.

**PROVED.** The positive example also tests a restricted Ward build. With exterior fixed, let $E$ be the $D$ links used by the temporal plaquettes crossing the joins in either graph. All other plaquettes cancel in $S_1-S_2$. Changing one $D$ link changes at most six terms of each torus action by at most two each, so can lower this difference by at most $24$. Let $J\subset D$ contain at most $3999$ members of $E$. Freeze all links outside $J$ at the example, and put the genuine finite Wilson conditional law on $J$. Then $S_1-S_2\ge12\cdot20^3-24\cdot3999=24$ throughout its support. In particular $\mu_J(Q^+)>0$. Haar integration by parts gives every Wilson Ward row **marked in $J$**, even with insertions involving other links, and ordinary Gram positivity holds. This proves failure of that restricted dual class. The example has pins. It is not a translation-invariant Wilson DLR state and supplies no verdict on certificates using translated identities, other marked links, or reflection positivity.

**CHECKED by Codex, implementation guide only.** A second calculation enumerated physical plaquettes by their vertices, examined every redirected edge, and multiplied the four centre signs per torus plaquette. Before running it, I specified that a mismatch would require revising the geometry and that agreement would check indexing only. It found $1080000$ incident and $843600$ common plaquettes, $40000$ wraps per graph, and respectively $0$ and $48000$ negative plaquettes. The longest realized edges had lengths $157$ and $147$, within the hand bound $174$. This run used inherited nice $10$, one thread, and $23691264$ bytes peak RSS. The first launch stopped before enumeration at a resource-limit error. The rerun used a bounded cache and an RSS guard. The written proof uses neither run. [Guide script](tmp: geometry.py, not kept) · [Completed log](tmp: geometry-verified.log, not kept) · [First launch](tmp: geometry.log, not kept)

### What a certified sign would buy

**PROVED, given the ordinary positive transfer trace.** At this fixed spatial box let $\lambda_0$ be the top transfer eigenvalue and $S(v)=\sum_{j>0}(\lambda_j/\lambda_0)^v$ the full excited sum. The trace gives $R=(1+S(a))^2/(1+S(2a))\ge1+S(a)$ since each eigenvalue ratio lies in $[0,1]$. Fixed-box (KER) gives $S(10)\le t=1/(2\cdot5041)$, with strict inequality for the negative certificates here. The ordinary torus trace and the action convention are identified in **CITED** sources, `library/gap-shrink-box-check-astra.md:21–23` and `~/ym4d-lead/sa/YM4_sketch_500.tex:2313–2335`.

**CITED — fixed-coupling consequence.** Row 700, Theorem L, gives exponential decay of bounded neutral local correlations separated in a coordinate direction in the covered periodic-limit states at this same $\beta$. It covers dyadic cubes with the stated growing temporal extent. Check 703 also covers limits of symmetric four-tori of arbitrary increasing integer side. The present margin gives lattice rate at least $\log(2)/10$. The vacuum is unique within each such reconstructed lattice Hilbert space. The theorem and Claude Opus's check are `library/gap-seed-limit.md:246–266` and `library/gap-seed-limit-check.md:102–104,183–190`. This is a thermodynamic limit at one cutoff. A continuum rate from the corresponding family theorem requires a common $s_*<1/5041$ and a common physical upper bound on the seed period at the different cutoffs. Row 700 states these hypotheses at line 264.

**CITED — missing carry for (PUR-io).** Fix one admissible physical side $\ell$ and one calibration level $g_0$. At infinitely many original depths $K$, take the calibrated coupling $\beta_K(g_0)$, spatial side $n=\ell b_{\rm RG}^K$, and the prescribed period $u$ ($n/512$ on the unrounded grid). The required test is

$$
P_K=\frac{Z_+(2u;\beta_K)}{Z_+(u;\beta_K)^2}\ \ge\ \frac{457}{625},\qquad
Z_+(v;\beta)=\tfrac18\sum_{\zeta\in\mathbb Z_2^3}Z^\zeta(v;\beta).
$$

These are sixteen masses with the neutral projector and the temporal twists, on growing boxes. The fixed-box proof controls two ordinary periodic masses at one bare coupling. No step transports that estimate to these matched masses on an unbounded calibrated sequence. Fact PUR then would give the neutral excited sum at most $4/21$. The exact quantifiers, the rounded convention, and the distinction between the reference torus and the seed torus are in `library/gap-k2-tool-design-fable.md:99–119` and `library/gap-crux-direction-astra62.md:103–112`.

**PROVED — fixed-width check.** Let $\bar x_{v,+}(s)$ be the signed plaquette mean, averaged over all orientations and over twists with weights proportional to their masses. With Boltzmann exponent $s\sum_p\sigma_p W_{\partial p}$, one has $d\log Z_+(v;s)/ds=6vn^3\bar x_{v,+}(s)$. Using $-s\sum_p(1-\sigma_pW_{\partial p})$ subtracts $6vn^3$ from this derivative. Both conventions give $(\log P_K)'=12un^3(\bar x_{2u,+}-\bar x_{u,+})$. At zero coupling all masses are one. If the two means lie in a common interval of full width $w(s)$ at every intermediate $s$, integration bounds $|\log P_K(\beta_K)|$ by $12un^3\beta_K\langle w\rangle_{[0,\beta_K]}$. For this separate-window estimate to guarantee the purity threshold its mean width must be at most $\log(625/457)/(12un^3\beta_K)$. Since $u$ grows proportionally to $n$, a fixed positive width loses the guarantee. The calibrated $\beta_K$ grows with $K$. A joint bound on the signed difference could control the error directly. The new boundary polynomial also has growing $L$ and box-specific precision. The fixed-width conclusion applies to these error budgets. **CITED** calibration: `library/gap-crux-direction-astra62.md:63–77`.

**CITED — alternative carry in Theorem T.** To use this as that theorem's base, its infrared hypothesis A2 must start at this coupling and seed size with a common margin (here $q_0=1/2$ suffices). A2 transports the margin to all higher couplings with a bound on the required seed size. A1 compares the two full torus free energies between successive first-passage cutoffs with one bulk counterterm and a summable error. The account's flow premise A0 and the rate compatibility A3 are also required. A one-box success supplies only the base inequality. See `library/gap-shrink-box-fable.md:152–177` and `library/gap-shrink-box-check-astra.md:11–23`.

**CITED — related tests.** The side-four condition (W) at $23/10$ remains open in check 1501. Its boundary supremum alone cannot disprove an implication supplemented by the specification. At first-order coexistence, the separate comparison in corrected Proposition V(b) gives $S(a)\ge1/5041$ under its transition and transfer hypotheses. The corresponding box cannot pass there. The proof here uses the actual Wilson weight, including its coupling in every Ward row. See `library/gap-r8-loop-consumer-check-astra62.md:28–45,135` and `library/gap-crux-fp-check.md:88–92`.

### Kernel replay record

**CHECKED by Codex, execution status.** SSH to the assigned Mini returned `Operation not permitted` on repeated attempts before `memory_pressure` could report. No remote directory was created and no Lean job started. There is no `#print axioms` output to quote. The degree and sign implications above are written proofs. The closed arithmetic below, the physical moment premises, and any signed comparison have no kernel replay from this row. The existing `ym4d-bootstrap/Bootstrap.lean:7–20,49–72` checks different observables.

**ARGUED — replay input, unexecuted.** This Lean 4.36.0 input specifies the closed budgets and the quadratic single-link projection used to test the Ward recurrence. The intended invocation after the 40-percent memory gate is `~/.elan/bin/lean -j1 -M 4000 R2376.lean` in the assigned replay directory. The full sign replay would additionally need the actual rational contraction or signed loop windows, the Ward soundness proof for those words, and the objective identity above.

```lean
import Init

namespace R2376

private def plaquettes : Nat := 12 * 10 * 20^3
private def incident : Nat := plaquettes + 6 * (20^3 + 3 * 10 * 20^2)
private def interior : Nat := 6 * (9 * 19 * 20^2 + 10 * 19^2 * 20)
private def surviving : Nat := (plaquettes - interior) + (incident - interior)

theorem faceCounts :
    plaquettes = 960000 ∧ incident = 1080000 ∧ interior = 843600 ∧
    surviving = 352800 ∧ 23 * surviving = 10 * 811440 := by decide
#print axioms R2376.faceCounts

theorem certificateBudgets :
    2 * 811440 < 128 * 12680 ∧ 129 * (12680 + 20) < 1640000 + 1 ∧
    23 * 2 * plaquettes = 10 * (128 * 34500) ∧
    129 * (34500 + 20) < 4500000 + 1 ∧
    32 * 10082 < 2^20 ∧ 868 * 1640000 = 1423520000 ∧
    1640000 < 22079998 ∧ 4500000 < 22079998 := by decide
#print axioms R2376.certificateBudgets

-- Coefficients in the basis 1, q₀, q₀². This is k times I plus Δ.
private def lapStep (k : Int) (p : Int × Int × Int) : Int × Int × Int :=
  (k * p.1 + 2 * p.2.2, (k - 3) * p.2.1, (k - 8) * p.2.2)

theorem quadraticHaarProjection :
    lapStep 3 (lapStep 8 (1, 0, 0)) = (24, 0, 0) ∧
    lapStep 3 (lapStep 8 (0, 1, 0)) = (0, 0, 0) ∧
    lapStep 3 (lapStep 8 (0, 0, 1)) = (6, 0, 0) := by decide
#print axioms R2376.quadraticHaarProjection

end R2376
```

**CITED — method credits.** Vladimir Kazakov and Zechuan Zheng use the finite-$N$ trace identities, loop equations and positivity on single-trace observables. Peter D. Anderson and Martin Kruczenski developed the path-positivity bootstrap. Row 1331 already gives finite Taylor–Haar quadrature for a torus, while check 1501 identifies the exact-dual and moment-premise requirements. Ethan Sussman and Levent Alpoge, with Claude and Codex, supply the Wilson specification and transfer conventions used above. Tadeusz Bałaban's multiscale work is background to the ultraviolet carry. See `library/gap-loop-eq-opus.md:35–49`, `library/gap-verified-compute-sizing-check-astra.md:52,93–94`, and `library/gap-r8-loop-consumer-check-astra62.md:20–24,139–143`. [Kazakov–Zheng, §§2–4](https://arxiv.org/html/2404.16925v2) · [Anderson–Kruczenski](https://arxiv.org/abs/1612.08140)

RESULT: PROVED by hand — degree 1,640,000 suffices on the original box, and a second encoding has an explicit Ward dual identity with a single rational positivity block. The restricted Ward/Gram attempt fails. The first unproved step is a signed Wilson bound or the sign of the specified Haar contraction. Mini replay was blocked. A pass would give fixed-coupling periodic-limit decay at lattice rate at least log(2)/10. Transport to the neutral purity threshold on infinitely many calibrated cutoffs remains open.
