# LC291. Finite conditional labels preserve relative Wilson loss for any duration

30 December 2026 UTC. Working proof on the physical transfer in [RS290 §1](sources290.md). [Finite checks](labels291.py). Same-family review only. No measurement.

## 1. Estimate

Use the supplied isotropic pure four-dimensional SU(2) Wilson action $\beta(1-\operatorname{Tr}U_p/2)$, probability Haar, $\beta\ge1$, periodic spatial side $s\ge4$. Take stationary time at this cutoff and side. Use both spatial half weights, the top eigenvalue divisor, the positive Perron vector $\Omega$ and integration of the time links. In the common frame the ordinary pair has density proportional to
$$
 b(X)b(Y)\exp(\beta\sum_e X_e\cdot Y_e),\qquad b=e^{-S/2}\Omega .
$$
Here $S$ is spatial action, links are unit quaternions, and the marginal is $\pi=\Omega^2$ against Haar. Let $P$ be the physical Perron Markov transfer on vertex invariants. Write $L_A(u)=\|u\|^2-\|Au\|^2$.

In any fixed order replace one $X$ link at a time by its corresponding $Y$ link. At each move keep the other observed links $W$. The exact one-link conditional channel can be replaced by a channel through at most
$$
             K=\left\lceil C_0(\sqrt\beta/\epsilon)^3\right\rceil
                         \qquad (0<\epsilon\le1/2)                    \tag{1}
$$
labels given $W$, with an absolute $C_0$. It preserves **both** mixed-record marginals. Every label used has probability at least $\epsilon^2 e^{-4\beta}/(4K)$ given $W$. The encoder can ignore the exact input on a prescribed set of conditional mass at most $\epsilon^2 e^{-4\beta}/8$, even if that set depends measurably on $W$.

Call the modified whole pass $D$, projecting onto vertex invariants at its ends. For **every** $k\ge1$, put $A=P^k$, $B=D^k$. The same comparison holds with prescribed different orders, labels and allowed exceptional sets in successive passes. Then
$$
 \begin{split}
 |\langle v,(A-B)u\rangle|&\le\epsilon\sqrt{L_B(u)L_{A^*}(v)},\\
 (\sqrt{1+\epsilon^2}-\epsilon)^2 L_B(u)
  &\le L_A(u)\le(\sqrt{1+2\epsilon^2}+\epsilon)^2 L_B(u).
 \end{split}                                                         \tag{2}
$$
There is no factor for the number of links, waits, passes or independent tensor copies. On $u=P^w v/\|P^w v\|$ for arbitrary $w$ and nonzero denominator this keeps the **relative** interval loss even when it tends to zero. It compares the two losses on the same arbitrary input before any wait as well. It does not replace a normalized late input by one obtained from a different preparing chain.

This is a conditional alphabet. The encoder, decoder and weights use the continuous exterior and the true endpoints. Neither a global finite-state truncation nor a lower on $L_B$ follows from the alphabet size.

## 2. A three-dimensional partition, uniform in the exterior

At fixed $W$ the pair of moving links has law
$$
 \text{const}\ a_W(x)d_W(y)e^{\beta x\cdot y}\,dx\,dy .
$$
Every other crossing has one end fixed. Integrating the unobserved $X$ links and the unobserved $Y$ links therefore gives separate factors, also with an input observable inserted on the $X$ side. Thus the conditional expectation maps $C:f(W,x)\mapsto E[f(W,x)\mid W,y]$ along any monotone order compose to give the exact pair prediction. Each next prediction of an initial observable is obtained from its previous prediction by $C$, since the remaining unobserved initial links are conditionally independent of $y$ given $(W,x)$. At a full row one can average over the vertex gauge. In the common frame this returns $P$ on invariants. We use full $L^2$ spaces at intermediate cuts. No gauge covariance of the bins is needed.

Write $\mu$ for the conditional law of $x$ given $W$, $p_x$ for that of $y$ given $(W,x)$, and $m_x=\int y\,dp_x$. The symmetrized relative entropy is
$$
 J(p_x,p_z)=\beta (x-z)\cdot(m_x-m_z).
$$
There is a measurable partition into at most $K$ cells with $J\le\epsilon^2/4$ inside each. To see the dimension in (1), assign each unit quaternion to its largest absolute coordinate with sign, breaking ties in a fixed order. Each of the eight charts is a graph $x=x(u)$ of the signed square root on the closed three-ball $|u|\le\sqrt3/2$. The derivative is bounded by 2 and second derivative by 8. In the chart sort by cubes of side $\epsilon/\sqrt{3\beta}$ in the three coordinates of
$$
                     T(u)=9u+Dx(u)^{\mathsf T}m_{x(u)} .
$$
Indeed for $z=x(v)$, Taylor expansion at both ends and $|m|\le1$ give
$$
 (u-v)\cdot(T(u)-T(v))\ \ge\ |u-v|^2+(x-z)\cdot(m_x-m_z).
$$
Hence $J\le\beta |T(u)-T(v)|^2/4$. The range is in $[-11,11]^3$ so $C_0=8\cdot 41^3$ suffices. All choices can be made jointly measurable in $W$ by the integral formula for $m_x$ and half-open cubes.

For $h(x)=C^*g(x)$, write $V(x)=\operatorname{Var}_{p_x}g$, suppressing $W$. For two densities $p,q$, $(p-q)\log(p/q)\ge 2(p-q)^2/(p+q)$ pointwise by the elementary logarithm inequality. Center $g$ at the midpoint of its two means and apply Cauchy. With $d=|h(x)-h(z)|$ this gives
$$
 d^2\le (J/2)\big(V(x)+V(z)+d^2/2\big).
$$
Thus for $J\le\epsilon^2/4$ we can use $d^2\le(\epsilon^2/4)(V(x)+V(z))$. For arbitrary $x,z$, $dp_x/dp_z\le e^{4\beta}$ by normalization and diameter. Cauchy against $p_z$ with its own mean gives
$$
                        d^2\le e^{4\beta} V(z).                         \tag{3}
$$

## 3. Erasing exceptions without a cost per link

Remove the prescribed exceptional set first, then discard all remaining cells with $\mu$-mass less than $\epsilon^2 e^{-4\beta}/(4K)$. Their union with the first set, $E$, has mass $p\le 3\epsilon^2 e^{-4\beta}/8$. On the regular part report the cell $J_0$. On $E$ draw $J_0$ independently with the regular conditional proportions. The label probabilities are precisely those proportions. Let $Q$ be conditional expectation from $(W,x)$ to $(W,J_0)$ and $U=Q^*Q$. The replacement channel is $CU$. In sampling order one reports the label, draws a fresh input conditional on $(W,J_0)$, then uses its exact conditional $y$ channel. This preserves the mixed marginals and kills the dependence of that output on the location of $x$ inside $E$.

Set $R=I-U$. For $h=C^*g$, estimate the conditional prediction error from the label by using the mean of $h$ in its **regular** cell. On regular cells use the half pair variance formula with the small-$J$ bound. On $E$ use Jensen and (3) against a regular draw with the reported label. That draw, averaged over labels, has law $\mu$ restricted and normalized on the regular part. Consequently
$$
 \langle C^*g,R C^*g\rangle
 \le\left(\epsilon^2/4+\frac{p e^{4\beta}}{1-p}\right)\int V\,d\mu
 \le \epsilon^2 L_{C^*}(g) .                                          \tag{4}
$$
Here the last expression at fixed exterior uses its own conditional norms, and then one integrates in $W$. Also $0\le U\le I$ gives $\langle f,Rf\rangle\le L_{CU}(f)$. This proves the one-move bilinear bound by Cauchy in $R$.

For an exact incoming prediction $f$ the same labels satisfy
$$
 \begin{split}
 E\,\operatorname{Var}(f\mid W,J_0)&\le (1+\epsilon)^2 L_C(f),\\
 E\big[1_E|f-E[f\mid W]|^2\big]&\le (1+\epsilon)^2 L_C(f).               \tag{5}
 \end{split}
$$
For the first inequality split $f=(I-C^*C)f+C^*Cf$, use the triangle inequality in $R^{1/2}$, $\|(I-C^*C)f\|^2\le L_C(f)$ and (4) with $L_{C^*}(Cf)\le L_C(f)$. For the second use the same split in the seminorm on the left after conditional centering. The first term has conditional mean zero. For $h=C^*Cf$ integrate (3) over all $z$ and over $x$ in $E$ to pay at most $p e^{4\beta} L_{C^*}(Cf)$ at fixed $W$.

Sum either (5) along the exact monotone traversal of one pair. For a centered unit survivor $u$, $f_0=P^M u$ and $q=\|f_0\|^2$, the total is at most
$$
            (1+\epsilon)^2 (1-q)/M                                    \tag{6}
$$
by telescoping and $(1-x)x^M\le(1-x^M)/M$ for $x\in[0,1]$ applied to $P^2$. Thus the estimate excludes a large total **conditional contrast** on the discarded pieces, with no ceiling on $s$. A globally rare state may still be predicted by the exteriors almost everywhere.

## 4. Passage through the entire interval

Expand $A-B$ with the modified prefix on the input and the exact suffix on the output. At a changed move pair the incoming modified vector with the exact backward vector using (4). Sum by Cauchy. The two sums of norm losses telescope separately and unchanged projections can only enlarge the budgets. This proves the first line of (2). In particular $\|(A-B)u\|^2\le\epsilon^2 L_B(u)$. Take $v=Au$ and use $L_{A^*}(Au)\le L_A(u)$. Then
$$
 L_A(u)=L_B(u)-2\operatorname{Re}\langle Au,(A-B)u\rangle+\|(A-B)u\|^2.
$$
The two quadratic inequalities in $\sqrt{L_A}$ give (2), including the zero-loss case. The proof works on arbitrary Hilbert spaces. It uses no contraction away from constants.

### Copies and observations

For $a$ independent copies run the moves in series on their tensor factors. Each local estimate holds tensored with the identity by expansion on the other factors. Hence (2) applies unchanged to the product moves even on entangled inputs. With a common external order, condition on it first. The **physical** loss on a tensor power of a unit vector is $1-(1-L_A(u))^a$, still asymptotic to $a L_A(u)$ when $a L_A(u)\to0$, including at $a=\lceil\sqrt M\rceil$. The comparisons control distortion without removing this price. Appending another copy of the same observed label carries no independent information.

For a bounded real input $|u|\le H$ two independent backward histories from a common terminal sample give half the squared input difference, of mean $L_B(u)$, bounded by $2H^2$, with second moment at most $2H^2L_B(u)$. At positive mean $l$ fresh independent experiments give relative tolerance $\tau$ at failure probability at most $2H^2/(l\tau^2L_B(u))$. Each experiment uses $6ks^3$ reverse link moves besides projection and preparation, multiplied by $a$ on a product experiment. These are exact conditional sampling counts. They exclude obtaining the kernels, the endpoint and the late input. There is no uniform bound for clipped rare normalized vectors. Reusing a terminal sample incurs a between-terminal variance.

## 5. Discrimination, sharpness and next estimate

Take $M/m\to A_0>0$, $s\ge2M$, and the [UV235 §1](outside235.md) coefficient $\beta/\log m\to b_0=11/(3\pi^2)$. For fixed $\epsilon$ the alphabet costs $O((\log m)^{3/2})$ per move, the used probabilities have floor $m^{-4b_0+o(1)}$, and the exceptional mass allowed at each move has that same exponent. One can let $\epsilon$ decrease as slowly as $1/\log\log m$ to make the distortion tend to zero. If $L_{D^M}(u)\ge d>0$ on all centered invariant unit inputs, (2) gives $L_{P^M}(u)\ge d'=d(\sqrt{1+\epsilon^2}-\epsilon)^2$. It suffices to test the centered unit vectors with $\|P^M u\|^2\ge1/2$ if $d'$ is capped at $1/2$. As in [JS289 §1](joint289.md), take stationary time, spatial volume at each cutoff and then refinement of means and translated Grams at **fixed** physical times on a total matched family with constants. Spectral powers then give a simple vacuum and an edge at least $-\log(1-d')/(2A_0)$ there. The construction and the lower are open.

* At the level of the conditional crossing assumptions the exponent 4 in erasure cannot be reduced by a fixed positive amount. On two opposed points take a symmetric table with diagonal masses proportional to $1,w$ and both off-diagonals proportional to $\sqrt w e^{-2\beta}$. This has exactly the required cross ratio $e^{4\beta}$ and separate endpoint factors. For $w=e^{-(4-\eta)\beta}$, $0<\eta<4$, the rarer marginal is asymptotic to $w$ and the nonconstant correlation tends to one, since both conditional error probabilities vanish. Erasing that atom into the only regular label gives loss one. The conditional test applies to positive densities on two-point reference measures. This example concerns the exponent for arbitrary factors, with no conclusion on optimality for Wilson spatial weights.
* For a comparison at the same running, encode a fair sign by six equal links with values $\sqrt{1-t}\,e_0\pm\sqrt t\,e_1$ for orthogonal unit quaternions. The two endpoints have equal weights on the two allowed configurations. The exact crossing gives ratio $r=\tanh(6\beta t)$. Taking $t=\operatorname{arctanh}(e^{-E/m})/(6\beta)$ works eventually for fixed $E>0$ and for $E=1/m$, since $6b_0>1$. In either case $1-r^{2M}$ is the fixed-interval loss of the sign after **every** wait. It tends to $1-e^{-2A_0 E}$ in the first case and to zero in the second. The proof above also works for these discrete supported factors, taking conditional laws only for positive records. Thus the compressed lower fails on the collapsing level. Updating at a **fixed** mixed cut by one-link returns can never change a sign represented by two or more retained equal links on its side. Moving through both ends prevents that artificial obstruction.
* For a massless family take independent such blocks with $E=2\pi|j|/L$, $0<\|j\|_\infty\le L$, $L=s/m\to\infty$, for instance along $L\le m$. These fit for large $m$ and $t\le1$ uniformly. Unused links may be deterministic. A product of two distinct lowest signs has loss $1-e^{-8\pi M/(mL)}\to0$ even on the even subspace. In addition the log heat at period $C\log L$ in physical units is at least a constant times $(L/\log L)^3$ by the modes with $|j|\le L/(2\pi C\log L)$, using the product of $1+r_j^{\lfloor m C\log L\rfloor}$. This violates [GA30.5](activation30.md#limits-and-discrimination). A positive mass in the dispersion gives a uniform interval lower in both the original and modified experiments. These are crossing controls with altered spatial support. They do not assert Wilson gauge or spatial dynamics.

**Decision.** Keep the monotone moving observation through the entire physical interval. The local angular distinctions in (5) and the specified exceptional sets can be eliminated together at arbitrarily small relative cost. The remaining danger is a common observable repeatedly reconstructible from the continuous exterior and the surviving finite label. At $\epsilon=1/4$, test the following concrete lower at $M$ passes on centered unit inputs. Sum the squared residuals before each label, $E\operatorname{Var}(f_i\mid W_i,J_i)$, and the residuals of predicting the label signal from the next record, $E\operatorname{Var}(E[f_i\mid W_i,J_i]\mid W_i,y_i)$ under the modified channel. Here $f_i$ is the current modified prediction. These sums telescope to $L_B$ after including the endpoint gauge projection losses. Seek a positive lower already from the first two sums on $q\ge1/2$, uniformly over the stated sides. The first sum alone can vanish on a finite alphabet even with a physical gap. The sign products falsify the joint lower in a massless control. No interacting lower, total match, vacuum uniqueness or general-group conclusion is obtained.

## 6. Separate source steps and a random number of passes

The relevant recent matrix argument is AmirMahdi Ahmadinejad, John Peebles, Edward Pyne, Aaron Sidford and Salil Vadhan, [Lemma 3.17, statement on p. 19 and proof on pp. 49–50](https://arxiv.org/pdf/2301.13541#page=50). For finite compatible normalized matrices under singular value approximation the product has parameter $\epsilon+O(\epsilon^2)$. Their proof embeds the factors in a block matrix, passes to a symmetrized approximation and takes a Schur complement. Here (4) pays with **different** forward and backward norm deficits, permitting the direct Hilbert space telescope. The new input needed for that argument is the conditional partition and erasure, with exact marginals. Main and open PR searches for Wilson singular value approximation and Wilson Jeffreys found no entries. Wilson channel quantization returned only an unrelated runner PR.

### Geometric and arithmetic tensors

Continued [the OpenAI record](reading-openai.md) at the original pinned sources. [Euclidean introduction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L48-L119) distinguishes copying a common label on an interior segment from multiplying independent wires. In $CU=CQ^*Q$ one label is retained by both legs. [Arithmetic geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L530) selects an identity block with small relative Frobenius error, then prices a nonzero minor by divisibility and singular values. Selecting a typical block or merely bounding total Frobenius error would not protect a normalized rare input here. [Adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L490) uses the product inequality over a number field to charge all expected local gaps against one height. [Simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L925-L1058) uses the opposite exterior-degree changes, halves the off-diagonal coefficient, then compares scales on one law for an integral tensor before using monotone convergence. [The Dedekind application](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6060-L6215) chooses a clause after lowering and its facet before lowering, then tests a single near-optimal characteristic-zero sector at all places. The Wilson application keeps a single joint choice of cells for **all** endpoint vectors. In place of an arithmetic lower it compares the two dissipations on opposite sides of each change, including the same external controls at all copies. No divisibility, compatible norms at finite places or arithmetic inference for Wilson weights is assumed.

### Lifting and the later release

Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 and 4 items 8–10, 12, 14–16, treats square-root length iterated theta lifts, multiplicity, the cost of norms and level, and averaging over characters with a common Bessel period by seesaw. The tensor-power cost in §4 precludes inferring such multiplicity for free. Separately read the [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and the unofficial Deicyde mirror. [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L50) defines the quartic integral. [M29208](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L81) specifies nonnegative shares and distinguishes cutoff and all-finite-set tests. [M62381](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L100) uses the ceiling of a square root, bounding the displacement between $4/m$ and $6/m$ on its imported hypotheses, and absorbs log losses with $0<\delta<1/2$. [M98999](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L85-L157) pays separately for a displaced argument and a truncated tail, bounding shares by one. No comparison with tarballs or Lean replay. The number-field inputs and the lifting analogy are distinct.

Use the actual profile from [the separate reading](reading-alpoge.md),
$$
 \Phi(t)=\int_0^1\!\int_0^1 (1-rzt)_+^3\,dr\,dz,\qquad \Theta(t)=t/(1+t).
$$
For $t\ge0$, $\Theta(t)/4\le 1-\Phi(t)\le 7\Theta(t)/4$. Indeed $1-(1-x)_+^3$ lies between $3x/(1+3x)$ and $\min(3x,1)$. Integrating bounds the loss between $3t/(4+12t)$ and $\min(3t/4,1)$. Let $a,b$ be the lower and upper multipliers in (2) and put $H=I-P^2$, $G=I-D^*D$. Then for **all** $N>0$
$$
 \tfrac a4\Theta(N^2G)\ \le\ I-\Phi(N^2H)\ \le\ \tfrac{7b}4\Theta(N^2G). \tag{7}
$$
Use (2) at $k=1$ and order reversal of the positive resolvent in $\Theta=1-(1+t)^{-1}$, followed by scalar scaling. There is no claim that the quartic truncation is operator monotone. One common compressed chain works for all scales. With $N=\lceil\sqrt M\rceil$, the middle quantity is comparable to $I-P^{2M}$ by $t/(1+t)\le1-(1-t/M)^M\le\min(t,1)$ for $0\le t\le M$ and $M\le N^2\le4M$. The left test is measurable using $I-E(D^*D)^j$ with $j$ geometric on the nonnegative integers of mean $N^2$, by summing the series. This uses on average $2N^2$ passes. Truncating $j$ at $k$ by replacing it by $\min(j,k)$ loses at most $(N^2/(1+N^2))^k$ **relatively**, since the remaining loss at level $x\in[0,1]$ is exactly that factor times $x^k$ times the original scalar loss. This depth does not give a shortcut through the physical number of passes. At $E=1/m$ in §5 the decisive lower in (7) still fails.
