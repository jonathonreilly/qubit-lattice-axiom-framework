**Expert prompt I’d give in Tadeusz Bałaban’s voice, written for this run**

Build an exact, gauge-invariant multiscale comparison for the Wilson measure. Make the cost of a winding excitation the quantity that contracts. A bare strong-coupling expansion loses the physical cutoff trajectory, perturbation theory loses control at crossover, and trace identities alone can’t exclude a photon. Prove the first strict gain from SU(2) itself, charge every error to the same partition function, and follow the constants to a fixed physical side. If the gain fails, exhibit the obstruction and prove the strongest surviving bound.

# Wilson SU(2) in four dimensions · run 2485

**The mass gap remains open.** The strongest unconditional conclusion here concerns electric flux. It leaves the neutral states, which include the prospective glueballs, uncontrolled.

* **PROVED in the written argument, pending independent review.** At bare \(0<\beta\le19/20\) the charged fraction of the full Wilson trace on an even spatial cube decays exponentially in spatial side times time for large side. In particular \(\bar z>3/4\) at every even \(d\ge 2^{16}\), every \(h\ge3\). See (13), (32) and the electric contribution to the four folds in (33). Equation (27) gives a rectangular Wilson-loop area bound on the same interval. The integer comparisons are kernel checked.
* **PROVED at actual Sussman–Alpöge couplings.** The positive expansion (15) gives a controlled truncation of the full heat, including neutral states. For any prescribed inverse power of the physical box side in lattice units the truncation can be chosen with smaller additive error in \(\Phi_2\). See (22), (23) and (30). This is a bound on what is removed. The sum kept in (34) still needs an upper bound.
* **PROVED obstruction, K3.** At those physical sides the absolute winding sum (24) grows at least as \(\exp[(1/2-o(1))d^3\log\beta]\), even on the retained geometry. The actual marked count has only a polynomial upper bound. This separates the loss of that estimate from a counterexample to the mass gap.

**ARGUED** The opening is a proposed research instruction, not a quotation or an attribution of a result. No purchase, account or posting is needed for this attempt.

**CITED** The run brief, logistics footer, identifies the staged lane as 5938b3f25 and the separate December thread as 8e6059353ffaaeb06949ca680be50b8c7961bcbe. I use the staged copies. Paths below beginning with `library/` are relative to the lane.

## 1. A radial walk estimate

**CITED** The sphere to ball walk is in row 2138, `library/gap-consumer-fable-2138.md` lines 59–102. Row 2139, `library/gap-consumer2-astra62.md` lines 50–122, lifts the walk to a tree with the ratio of partition functions discarded. The normalized temporal convolution order is used in `library/gap-solve43-astra62.md` lines 58–63 and its check `library/gap-solve43-check-opus.md` lines 15–17. Here I use temporal links in a single layer for the spins, keep the full product of radial losses from the convolution comparison, and compare the *remaining* path sum to a tree with changing radii. The tree is solved by its exact ferromagnetic correlations. The two colour graph of row 2138 is unnecessary.

**PROVED · radial tree inequality.** On a finite simple graph \(G\), give the vertices squared radii \(0\le s_i\le 1\), and the edges strengths \(b_{ij}\ge0\). Define
\[
 H(c)=\int_{S^3}e^{c u_1}\,d\sigma(u),\qquad r(c)=H'(c)/H(c),
 \qquad W(s)=\prod_{ij} H(b_{ij}\sqrt{s_i s_j}),
\]
where \(\sigma\) is uniform probability. Write \(s^{i,u}\) for replacement of \(s_i\) by \(u\). Define nonnegative operators acting on a vector indexed by vertices, with entries functions of \(s\),
\[
 (K f)_i(s)=\sum_{j\sim i}\frac{b_{ij}}2\int_0^{s_i}
 \frac{u}{s_i}\frac{W(s^{i,u})}{W(s)} f_j(s^{i,u})\,du,\qquad
 A_i(s)=2\int_0^{s_i}\frac{u}{s_i}\frac{W(s^{i,u})}{W(s)}\,du.
\]
Use zero for an empty integral at \(s_i=0\). For any terminal set \(B\), let
\[
 F_i(s)=\sum_{\gamma:i\leadsto B\ {\rm nonbacktracking}}
 \sqrt{s_i s_{\mathrm{end}}}\prod_{xy\in\gamma} r(b_{xy}\sqrt{s_xs_y}).
\]
Walks may revisit a vertex, may pass through \(B\), and include a zero step path when eligible. Assume this sum finite at all ones. Then
\[
 A_i(s)1_{\{i\in B\}}+(KF)_i(s)\le F_i(s),\qquad
 \sum_{n\ge0}(K^n(A1_B))_i(s)\le F_i(s).                 \tag{1}
\]

*Proof.* The mean of \(u\) tilted toward a unit vector \(v\) with parameter \(c\) is \(r(c)v\) by rotation invariance. Moreover \(r(0)=0\) and \(r'\) is a variance. All terms in \(F\) increase weakly in every radius. For a finite tree take spins \(q_i=\sqrt{s_i}\,u_i\) with independent prior \(\sigma\) on their directions, and pair weights \(\exp(b_{ij}q_i\cdot q_j)\). Removing leaves gives partition function \(W\). Conditioning successively on the parent gives the product in \(F\) for the dot correlation with a terminal. In this case each terminal has a single simple path.

For \(s>0\), surface to volume integration in the four-ball gives
\[
 \int q_\alpha f(q)\,d\sigma_s(q)
   =\frac{1}{2s}\int_0^s u\int \partial_\alpha f(q)\,d\sigma_u(q)\,du,
\]
where \(\sigma_s\) has squared radius \(s\). Indeed the outward normal is \(q/\sqrt{s}\) and \(r^3dr=u\,du/2\) in polar coordinates. Apply this at \(i\), to the Boltzmann weight times the corresponding component of the sum of terminal spins. Summing over four coordinates gives \(A_i1_B\) when the derivative hits that sum, and \(KF\) when it hits the weight. This proves equality for finite trees.

Take the tree of all nonbacktracking words from \(i\), edges given by appending or deleting the last step. Lift the data and every terminal. Work first on finite balls of radius at least one. At the root the ratio \(W(s^{i,u})/W(s)\) depends only on incident edges. In the limit the sum from each child is over all nonbacktracking paths from that child on the tree, in bijection by lifting with those from its label on \(G\). The tree derivative reduced the radius only at the root. Reducing it also at every other occurrence of its label can only decrease the path sum, by the monotonicity just proved. That gives precisely \(KF\) on \(G\). Monotone convergence applies to the finite balls before this last reduction. The conclusion at zero follows directly. Iteration by positivity proves (1). \(\square\)

**PROVED · range of (1).** If the degree is at most six, \(b_{ij}\le\beta\) and \(5r(\beta)<1\), the hypothesis follows by counting at most \(6\cdot5^{k-1}\) words of length \(k\ge1\). There is no upper limit on the graph size. On trees (1) is an equality in its first assertion, including the immediate returns in \(K\).

**PROVED · terminal refinement.** One may keep the location on the word tree during the \(K\) walk. Allow a set \(B\) of tree vertices, with no invariance required. Use the tree vertex as state, let \(K\) lower the shared variable on the finite graph at the label of the current vertex, and use the same ratio of \(W\)'s on \(G\). In (1) take \(F\) to be the simple path sum from the current tree vertex to \(B\) with all data lifted. The proof by balls centred at that vertex is unchanged. In particular let \(G\) be a spatial three-torus of periods at least \(d\ge3\), with uniform strength \(\beta\), \(q=5r(\beta)<1\). Write \(K_\omega\) for the composition along a specified walk (the individual summands of \(K\) in chronological order, first operator on the left). A closed walk with nonzero winding lifted to the tree ends at distance at least \(d\) from the root, since deleting immediate reversals preserves its displacement on the lattice cover. Immediately before the last step it is at distance at least \(d-1\). From a neighbour of the original label the last step back to that label is unique and its operator on \(1\) is \(\beta A/4\). Thus for each starting vertex \(i\), uniformly in \(s\),
\[
 \sum_{\omega:i\to i,\ {\rm nonzero\ winding}} (K_\omega 1)(s)
 \le \frac{\beta}{4}\frac{6}{5}\frac{q^{d-1}}{1-q}.           \tag{2}
\]
On the right all tree terminals at distance at least \(d-1\) were used. Neither \(d\) nor a parity restriction appears in a prefactor exponential in volume.

## 2. Normalized comparison under the actual Wilson law

**PROVED.** Work on a periodic spatial graph as in (2), with \(V\) vertices and time period \(h\ge3\). The action uses each geometric plaquette once. Suppress the common scalar \(e^{-\beta}\) per plaquette in ratios. Let \(X,Y\) be spatial links on successive slices. The temporal links \(g_i\) between them are identified with unit quaternions. The electric part of the action on that layer in the exponent is
\[
 \sum_{ij}\beta\, g_i\cdot R_{ij}(X,Y)g_j,\qquad
 R_{ij}g_j=X_{ij}g_jY_{ij}^{-1},\quad R_{ji}=R_{ij}^t.
\]
This follows by taking the real part of \(\bar g_i X_{ij} g_jY_{ij}^{-1}\). Let \(J_R(s)\) be the corresponding spin integral with \(g_i\) replaced by \(\sqrt{s_i}g_i\). Different layers may use different vectors \(s\). For any choice of these vectors,
\[
 \frac{\int\prod_t J_{R_t}(s^t)\prod_t M(X_t)\,dX}
      {\int\prod_t J_{R_t}(\mathbf1)\prod_t M(X_t)\,dX}
 \ \le\ \prod_t\frac{W(s^t)}{W(\mathbf1)},              \tag{3}
\]
where \(M\) is the exponential of the spatial Wilson sum on a slice. Both integrals are positive.

*Proof.* For one spatial link the normalized convolution kernel is \(e^{c\operatorname{Re}(xy^{-1})}/H(c)\). Its eigenvalue on the representation of dimension \(m\ge1\) is \(I_m(c)/I_1(c)\), with the continuous limits at zero. Here
\( I_m(c)=\sum_{j\ge0}(c/2)^{m+2j}/(j!(j+m)!)\).
Indeed the character at angle \(\theta\) is \(\sin(m\theta)/\sin\theta\), Haar angle density is \(2\sin^2\theta/\pi\), and Fourier expansion of \(e^{c\cos\theta}\) by multiplying the two exponential series gives \(I_{m-1}-I_{m+1}=2mI_m/c\) for the character integral, including \(H=2I_1/c\) at \(m=1\). Central convolution acts by the character integral divided by dimension, by Schur orthogonality and Peter–Weyl. The ratio \(I_{k+1}/I_k\) is the mean of \(x\) under the density proportional to \(e^{cx}(1-x^2)^{k-1/2}\) on \([-1,1]\). To see this, termwise integration (or integration by parts on successive even moments) gives a normalizer proportional to \(c^{-k}I_k(c)\), whose log derivative is the ratio by the series. In detail the even moment of order \(2j\) divided by that of order \(2j-2\) at zero tilt is \((2j-1)/(2j+2k)\). The mean increases by its variance. Multiplying consecutive ratios proves that the convolution increases in positive operator order. In particular \(r=I_2/I_1\).

On \(L^2\) of the spatial links with Haar probability, tensor these convolutions with \(c_{ij}=\beta\sqrt{s_is_j}\), project by vertex gauge averaging and sandwich by \(M^{1/2}\). The convolution commutes with the projection by left and right invariance on each link. Integrating the gauge variables gives exactly \(J_R(s)/W(s)\) between the multipliers. Thus the layer operators satisfy \(0\le T_s\le T_{\mathbf1}=T\). They are trace class, for instance by the factorial series for the multipliers with multiplicity \(m^2\) per link, followed by bounded sandwiches. The periodic integral after division by its \(W\)'s is the trace of the product by kernel composition. Schatten Hölder and eigenvalue monotonicity give
\[
 |\operatorname{Tr}\prod_t T_{s^t}|\le\prod_t(\operatorname{Tr}T_{s^t}^{h})^{1/h}\le\operatorname{Tr}T^h.
\]
This proves (3). The choice of \(M\) can in fact be any common bounded nonnegative multiplier with positive denominator. No monotonicity of Wilson correlations under arbitrary changes of magnetic couplings was assumed. \(\square\)

## 3. Separating winding before taking absolute values

**PROVED · loop identity.** Let \(D_i f(s)=\int_0^{s_i} f(s^{i,u})\,du\), and \(L(s)=\prod_i s_i\). For a closed walk \(\omega=(i_0,\dots,i_n=i_0)\) set
\[
 D_\omega=\prod_{k=0}^{n-1}(b_{i_k i_{k+1}}/2)D_{i_k},
 \qquad R_\omega=\prod_{k=0}^{n-1} R_{i_k i_{k+1}} .
\]
The sums below are over rooted, directed words, with the trace of the adjacency matrix power convention (no extra multiplicity for rotations that give the identical word). For two orthogonal connections \(R,R'\) on the same graph,
\[
 L J_{R'}=\exp\left\{\sum_{n\ge1}\sum_{\omega:\,|\omega|=n}
 \frac{\operatorname{tr}_{\mathbb R^4}R'_\omega-
       \operatorname{tr}_{\mathbb R^4}R_\omega}{2n}D_\omega\right\}L J_R.           \tag{4}
\]
Here \(J\) uses strengths \(b_{ij}\). In particular if \(R'=\eta R\) for a flat sign field with period character \(v\), only walks pairing oddly with \(v\) occur. This cancellation precedes the estimate of the integral over spatial links.

*Proof.* On every fixed finite graph these are absolute operator series on continuous functions of the squared radii in the unit cube. For a word with local times \(a_i\), the repeated integration part has sup norm at most \(1/\prod_i a_i!\), at most \(V^n/n!\) by the multinomial formula. The number of words is at most \(V(\max\deg)^n\). One may therefore also prove identities coefficientwise in a common multiplier on the strengths. Take the Laplace transform in all \(s_i\) of \(LJ_R\) on the positive orthant, with dual variables \(p_i\). A coefficient is a polynomial since odd directional moments vanish. The radial Jacobian in four dimensions is proportional to \(s_i\,ds_i\), so this transform relative to that of \(L\) alone is
\[
 \det(I-P^{-1}B)^{-1/2},\qquad
 P_{ii}=p_i I_4,\quad B_{ij}=(b_{ij}/2)R_{ij}
\]
with zero blocks on nonedges. This is the ordinary real Gaussian integral with exponent \(-x^t(P-B)x\), convergent for sufficiently large \(p_i\). The logarithm is \(\sum_{n\ge1}\operatorname{Tr}((P^{-1}B)^n)/(2n)\), by diagonalizing the similar symmetric matrix. Each \(p_i^{-1}\) in this expansion is \(D_i\) on the original side. Taking the ratio of the two transforms, expanding and using injectivity on polynomials (\(s_i^k\mapsto k!p_i^{-k-1}\)) gives (4). The angular exponential series and the operator series converge at every finite strength. \(\square\)

**PROVED · comparison of a marked loop with an open walk.** Conjugation of \((b_{ij}/2)D_i\) by \(LW\), meaning \(f\mapsto (LW)^{-1}(b_{ij}/2)D_i(LW f)\), is the \(i\to j\) summand of \(K\). This also defines the continuous boundary values by integration. Consequently the absolute generator of (4) after this conjugation, for a flat sign twist, has sup norm at most
\[
 Q(\beta,G)=\frac{6\beta V}{5d}\frac{q^{d-1}}{1-q},\qquad q=5r(\beta)<1.          \tag{5}
\]
Indeed the trace difference is bounded by eight, the length is at least \(d\), and (2) applies at all starting points. This gives a norm bound \(e^Q-1\) for the absolute series with the identity term removed. The only expansion parameter restricted here is the walk rate \(q\). The determinant expansion itself was exact at finite volume.

## 4. Electric sector estimate

**PROVED.** Write \(C_v\) for multiplying the spatial links on the selected seams by \(-1\), and \(P_v^-=(1-C_v)/2\). These are actions on wavefunctions by pullback. For the isotropic Wilson transfer of §2, or with any common positive centre-invariant \(M\) there, on the full periodic torus,
\[
 0\le \frac{\operatorname{Tr}(P_v^- T^h)}{\operatorname{Tr}T^h}
     =\frac{1-Z^v/Z}{2}
 \le \left(\frac{e^Q-1}{2}\right)^h,\qquad
 1-\bar z \le \sum_{j=1}^3
    \left(\frac{e^Q-1}{2}\right)^h.                       \tag{6}
\]
The first inequality applies separately to each \(v\), including combinations of the three twists. These are bounds with all momenta, all energies and every multiplicity. The subtraction in a single layer is essential.

*Proof.* The \(C_v\)'s form commuting involutions, preserve \(M\) and commute with \(T\). Inserting \(C_v\) in the trace changes \(R\) by exactly the flat sign field in one layer since a spatial link entering one side of the kernel has been negated. As \(P_v^-\) is a projection, the numerator is \(\operatorname{Tr}((P_v^-T)^h)\). In the spatial integral this replaces *each* layer amplitude by \((J_R-J_{\eta R})/2\). At all radii one, apply (4) to each difference, keeping at least one marked loop in each layer. For a fixed list of such loops take absolute values of the coefficients, bounded by \(4/n\) per loop before the exponential factorials and the common \(1/2\) per layer. The remaining functions under the radial integrations are the positive \(LJ_R\)'s. Integrate over spatial links and use (3) at the resulting radii. Relative to the original untwisted integral the product that remains under the \(D\)'s is bounded by \(\prod_t (LW)(s^t)/(LW)(\mathbf1)\). Thus in each layer the resulting majorant is exactly bounded by the positive conjugated exponential minus its constant term on \(1\), divided by two. This proves the first bound by (5). The integral and absolute series can be interchanged by the finite-graph norm bound in §3, or by monotone convergence on the majorants. Finally \(P_0=\prod_{j=1}^3(1+C_{e_j})/2\) and \(1-P_0\le\sum_j P^-_{e_j}\) on the joint eigenspaces, giving the second bound. \(\square\)

**PROVED · energies.** For a spatial cube of side \(d\) tending to infinity at fixed \(0<\beta\) in (5), \(Q\to0\). For a fixed such cube first let \(h\to\infty\) through integers in (6). Trace class and positivity give the ratio of top eigenvalues upon taking \(h\)-th roots, with zero allowed on an absent sector. Every charged energy above the full vacuum in lattice units is at least
\[
 -\log((e^Q-1)/2) \ \ge\ (d-1)\log(1/q)-2\log d-O_\beta(1)
\]
for large \(d\), since \(e^Q-1\le Q e^Q\). The normalization of the full transfer by a scalar has no effect. This lower bound grows linearly in the spatial side.

## 5. Beyond the tree threshold

The remainder of the argument improves (6) on even spatial tori. The first gain concerns all visits of all marked loops in *one* time layer. It is important that the next lemma does not require \(5r(\beta)<1\).

**PROVED · multiple paths.** Assume \(0<\beta\le1\) on the spatial graph of degree six. Prescribe an ordered finite list of rooted paths \(\pi_1,\ldots,\pi_m\) on \(G\), each nonbacktracking. Include both end vertices of each, counting a zero-length path as one vertex. Let \(D\) be the number of these vertex occurrences minus the number of distinct labels in \(G\). Define \(U_\pi f\) by summing \(K_\omega(A_{\mathrm{end}}[f])\) with the stop operator (10) below over **all** walks starting at the specified root whose reduction by erasure of neighbouring inverse steps is \(\pi\). In particular this is a sum to one particular terminal on the word tree, not a first hitting sum. Write
\[
 F_\pi(s)=\sqrt{s_{\rm start}s_{\rm end}}\prod_{xy\in\pi}r(\beta\sqrt{s_xs_y}).
\]
Then
\[
 (U_{\pi_1}\cdots U_{\pi_m}1)(s)
 \ \le\ (3/4)^D\prod_{a=1}^m F_{\pi_a}(s).                 \tag{7}
\]
Repetitions within a path and between paths have the same charge.

*Proof.* We first bound the radial ratios when \(0\le t\le1,\ 0<x\le1\).
\[
 \sqrt t\le\frac{r(x\sqrt t)}{r(x)}
 \le\sqrt t\left(1+\frac{1-t}{24}\right),\qquad
 \frac{H(x\sqrt t)}{H(x)}\ge e^{-x^2(1-t)/8}.             \tag{8}
\]
Indeed the series identity \(I_{j-1}-I_{j+1}=2j I_j/x\) gives
\(r(x)=x/(4+B(x))\), \(B(x)=xI_3/I_2=x^2/(6+xI_4/I_3)\).
Thus \(B\) increases and \(0\le B(x)-B(x\sqrt t)\le x^2(1-t)/6\), by the ratio monotonicity of §2. Use the denominator at least four. Integrating \(r(x)\le x/4\) proves the last bound.

Fix one terminal on the word tree for the current path. At a tree vertex \(i\), use the tree equality in §1 for the single simple path from \(i\) to that terminal. A finite ball containing the path and all neighbours of \(i\) suffices. In this equality use distinct radius variables for distinct tree vertices, initially set according to their labels. Only the *current copy* has its squared radius \(s_i\) lowered to \(t s_i\) inside the integral. Divide the equality by the current simple path value \(F\), initially taking all radii positive. The sum of the neighbour terms and, when \(i\) is the terminal, the stop term, is a probability distribution on the choices and on \(t\). Its marginal distribution function is
\[
 \Pr(T_*\le t)=t\,\frac{W_{\rm tree}(s^{i,t s_i})}{W_{\rm tree}(s)}
                 \frac{F(s^{i,t s_i})}{F(s)}
      \ \ge\ t^2 e^{-3(1-t)/4}.                            \tag{9}
\]
For the equality, apply the same tree equation with upper radius \(t s_i\), multiplying it by \(t W_{\rm tree}(s^{i,t s_i})\). The integrands at a given remaining radius are the same. For the inequality use (8) on the six incident edges, and either \(F=s_i\) at the terminal or the endpoint square root and one ratio along the path. The distribution here is for the *sum* including steps going away from the target.

Whenever a label in a still untouched simple path is lowered from \(s_i\) to \(t s_i\), one occurrence reduces that path value by a factor at most
\[
 g(t)=t(1+(1-t)/24)^2.
\]
This holds for an interior visit, for an endpoint, or for a path consisting of one vertex, by (8). Further reductions can be dropped by monotonicity. Different copies are temporarily distinct, so even an edge with its other end already changed causes no problem. By (9),
\[
 \mathbb E[1-T_*]\ge\int_0^1 t^2\left(1-\tfrac34(1-t)+\tfrac13(\tfrac34)^2(1-t)^2\right)\,dt
 =\tfrac13-\tfrac{3}{4\cdot12}+\tfrac{(3/4)^2}{3\cdot30}.
\]
Here \(e^{-v}\ge1-v+v^2/3\) for \(0\le v\le3/4\) by the cubic Taylor lower bound. Also \(1-g(t)\ge (1-2/24-1/24^2)(1-t)\). Together these give \(\mathbb E g(T_*)\le3/4\).

At the current state form the list consisting of the simple path from \(i\) to the current terminal, then all future paths. Consider the proposed majorant on the right of (7) for this list. A step toward the terminal removes its first vertex. Stopping at the terminal likewise removes one vertex and starts the next path, or finishes. A step away prepends one vertex. Thus the excess \(D\) cannot drop by more than one. It can drop only if the current label occurs again in the rest of the list. If it does not, the tree equality, with any further radius reductions dropped, proves the supersolution inequality. If it does, the remaining occurrence is present in **every** alternative, including the away step, apart from the current tree copy itself. The shared lowering at that occurrence gives the additional factor \(g(t)\) relative to the tree equality times the unchanged future factors. Bound the new excess factor by \((3/4)^{D-1}\) in every alternative and use (9) and the bound on its expectation. This proves the same supersolution inequality. The stop term integrates over the lowered radius as well. More explicitly, for a continuation \(f\) the stop operator here is
\[
 (A_i[f])(s)=2\int_0^{s_i}\frac{u}{s_i}
       \frac{W(s^{i,u})}{W(s)} f(s^{i,u})\,du.             \tag{10}
\]
In the definition of \(U_\pi\) the notation \(A_{\rm end}[f]\) means this operator, with \(A_i[1]=A_i\). Iterating with a bound on the total number of transitions and then increasing the bound proves (7) by positivity. Boundary radii follow by continuity of each finite sum and passage to the monotone limit. \(\square\)

**PROVED · application to a list of winding loops.** Remove the final step of each rooted closed walk and reduce the prefix, keeping that final step for closure. If its reduced prefix has length \(k-1\), the whole new closed word has length \(k\ge d\) and the same holonomy and winding. It need not be cyclically reduced. There are at most \(6\cdot5^{k-2}\) such choices per root since the last edge is forced. The \(k\) vertex occurrences used in (7) are exactly the cyclic vertex occurrences of this word. In the conjugated integration the last step is precisely \((\beta/4) A_i[\,\cdot\,]\), including the changed radius on all later loops. Consequently for fixed reduced prefixes and closure edges, writing \(K_{\rm tot}=\sum_a k_a\), the sum over decorations by arbitrary erased steps, after the comparison (3), is at most
\[
 (\beta/4)^m r(\beta)^{K_{\rm tot}-m}(3/4)^D               \tag{11}
\]
at all ones. The factors from the connection traces and the \(1/n\)'s in (4) have been left out of (11). No bound on erased length is needed and no counting factor for choices of erasure is allowed. A walk lifts uniquely to the tree.

## 6. A spatial integral and a bound inside the band

**PROVED · spatial saving.** Suppose the three spatial periods are even and at least four. Insert the odd projections in a set of \(b=\lfloor h/2\rfloor\) layers with disjoint pairs of endpoint slices, and use the identity on the others. This leaves \(\operatorname{Tr}(P_v^-T^h)\) unchanged. In each marked layer let \(S\) count unoriented spatial edges occurring exactly once among all the reduced closed words in (11), with orientations forgotten for the count.

For fixed words, before applying (3), one may multiply the absolute bound on the product of traces by
\[
 \prod_{\text{marked layers}} r(6\beta)^{S/2}.               \tag{12}
\]
Here the measure is isotropic before the radial lowerings. This step uses the actual plaquette product, including the magnetic faces.

*Proof.* The four-colouring idea for links is also used in row 2138, `library/gap-consumer-fable-2138.md` lines 16–23, 75–82, with earlier credits there. The following choice suffices. Take three distinct vectors \(v_i\) in \(\mathbb F_2^2\), and a linear automorphism \(B\) cycling the three nonzero vectors. Colour the positive \(i\)-link at \(x\) by
\[
 Bv_i+\sum_j (x_j\bmod 2)(v_i+v_j).
\]
On an \(ij\) square the opposite colours differ by \(v_i+v_j\), and at their shared origin the two axis colours differ by \(B(v_i+v_j)\) plus a multiple of \(v_i+v_j\). Thus every square has four different colours. This descends on the stated tori.

Assign to every slice a colour, different from both neighbours, by applying a single uniform random permutation to a fixed proper four-colouring of the time circle. Such a colouring exists by alternating two colours on an even cycle and giving the last site a third colour on an odd cycle. In each marked pair select the singleton edges on each slice whose link colour agrees with that slice's assigned colour. Each of the two copies of each singleton has probability \(1/4\) of selection, so some assignment selects at least \(\sum S/2\) links. Each spatial face contains at most one. Temporal faces also see at most one since the opposite spatial edges have the same link colour but the slices have different assigned colours. This includes the gaps between marked pairs.

At fixed integration radii, undo the temporal spin integrals in the residual \(J_R\)'s. The weight is positive, with plaquette strengths in \([0,\beta]\). Condition on every link except the selections. Each selected link has a separate tilted sphere law with parameter at most \(6\beta\), since each of the six staples has norm at most one after the strength is factored out. Its mean has norm at most \(r(6\beta)\). The product of the real four-dimensional holonomy traces is linear separately in every selected quaternion, including for an inverse since inversion is conjugation on the sphere. This uses the reduced words, where immediate reversals have already cancelled identically. Thus conditional expectation substitutes each mean. Left or right quaternion multiplication has operator norm equal to the quaternion norm, so the absolute value is at most \(4^m\) times the product of the savings, across the corresponding lists. This gives (12) against the unmarked positive integral, to which (3) now applies. Taking absolute values inside the spatial integral *before* this step would lose the estimate. \(\square\)

For a list in one layer, with \(E_*\) distinct edges and \(V_*\) distinct vertices, every connected component contains a nonzero winding walk, hence a cycle. Thus \(E_*\ge V_*\), and
\[
 S\ge 2E_*-K_{\rm tot}\ge K_{\rm tot}-2D.
\]
Write \(a_*=\sqrt{\max(3/4,r(6\beta))}\). Then
\((3/4)^D r(6\beta)^{S/2}\le a_*^{K_{\rm tot}}\).
Combining (11) and (12) pays every vertex even for superposed loops.

**PROVED · band theorem.** With
\[
 q_*=5r(\beta)a_*<1,\quad 0<\beta\le1,\qquad
 Q_*=\frac{6\beta V a_*}{5d}\frac{q_*^{d-1}}{1-q_*},
 \quad p_*=(e^{Q_*}-1)/2 ,
\]
for the Wilson action on all tori just specified,
\[
 \boxed{\quad\frac{1-Z^v/Z}{2}\le p_*^{\lfloor h/2\rfloor},
       \qquad 1-\bar z\le 3p_*^{\lfloor h/2\rfloor}.\quad}                 \tag{13}
\]
In particular the charged energy bound for large cubes is now
\(\tfrac12[(d-1)\log(1/q_*)-2\log d-O_\beta(1)]\).

*Proof.* In each marked layer of §4 use the lists and the last-step convention of §5. Each trace difference divided by \(2n\) costs at most \(4/d\) apart from the saving (12). Hence after charging the repetitions the sum per loop is at most
\[
 \frac{4V}{d}\sum_{k\ge d}6\cdot5^{k-2}
       (\beta/4)r(\beta)^{k-1}a_*^k=Q_* .
\]
The list factorial is unchanged. Exclude the empty list on every marked layer, exponentiate, divide by two per such layer, and use the union of the three odd projections as in §4. The energy statement follows by taking roots just as in §4. \(\square\)

### Endpoint and arithmetic

**PROVED, with the discrete comparisons CHECKED by Lean 4.36.0.** The band theorem holds on the entire interval
\[
                  0<\beta\le 19/20,\qquad q_*<199/200.                    \tag{14}
\]
In fact the continued fraction \(I_{j+1}/I_j=x/(2(j+1)+x I_{j+2}/I_{j+1})\) from §5 has upper truncations at an odd number of denominators and lower truncations at an even number, since each step reverses order. Start with \(j=1\), putting the remaining ratio equal to zero. The five-denominator value at \(19/20\) is below \(2292/10000\) and the eleven-denominator one at \(114/20\) is below \(753/1000\). By monotonicity these bounds and the squared rate test suffice. The three-denominator upper test at \(411/500\) also verifies the simpler (6) up to that coupling without spatial parity restrictions. The two-denominator *lower* test at one gives \(5r(1)\sqrt{3/4}>1\). Thus the summation by \(q_*\) itself fails at \(\beta=1\) and beyond, regardless of the separate range in (7). This is K3 for that geometric price only. The numerator in the expectation lower bound used in (7), with denominator 480, is \(160-30+3\).

**CHECKED · kernel receipt.** The companion `ym4d-cmtey-crux-astra63/Band.lean` uses natural pairs for the continued fractions, plain `decide` and one axiom print after each theorem. The machine's sandbox denied creation of `(SSD)/lean-replay/ym4d-crux-2485` with “Operation not permitted”. I used the run's own permitted subfolder on this same Mini, with 68 percent free in the preceding `memory_pressure` check. The command and verbatim axiom output are recorded below (`lean1.log`).

```text
env ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Band.lean
'Band.visit' does not depend on any axioms
'Band.cutoff' does not depend on any axioms
'Band.r19' does not depend on any axioms
'Band.u19' does not depend on any axioms
'Band.rate19' does not depend on any axioms
'Band.tree' does not depend on any axioms
'Band.failsOne' does not depend on any axioms
```

The kernel checked arithmetic only. All analytic arguments are written proofs by the author, pending review. A preliminary scalar continued-fraction guide used one-thread Python in the run subfolder. The sandbox denied the requested nice adjustment and the tiny guide ran at inherited priority. None of its floating values is used.

## 7. What survives at the physical coupling

**PROVED · a positive one-layer law at every \(\beta>0\).** One can retain a probability law even for the *individual* rooted words in one chosen temporal layer. Let \(\mathcal L\) be an ordered list of \(m\) nonempty rooted directed closed walks of lengths \(n_a\), with immediate reversals allowed. Let \(k_i\) count all departures from \(i\) in the list and let \(\ell=\sum_a n_a\). Use unnormalized fundamental traces and write
\[
 f_\mathcal L(X)= M(X)^{1/2}\prod_{a=1}^m\operatorname{Tr}_{\mathbb C^2} X_{\omega_a},
 \qquad
 c_\mathcal L=\frac{(\beta/2)^\ell}
 {m!\ \prod_a(2n_a)\ \prod_i(k_i+1)!}.
\]
Here \(X_{\omega_a}\) is the ordered product of spatial links with inverses on reverse steps. Let \(\mathcal T=W(\mathbf1)T\), i.e. restore the electric constants of §2. Then
\[
 \mathcal T=\sum_{\mathcal L} c_\mathcal L |f_\mathcal L\rangle\langle f_\mathcal L|,
 \qquad
 \mathbb P_h(\mathcal L)=
 \frac{c_\mathcal L\langle f_\mathcal L,\mathcal T^{h-1}f_\mathcal L\rangle}
      {\operatorname{Tr}\mathcal T^h}.                          \tag{15}
\]
This measure has no sign problem for this one-layer statistic. It does not assert a joint positive law of the expanded lists at all times. The exact electric-sector readout is
\[
 1-\bar z=\mathbb P_h\!\left(\sum_a w(\omega_a)\ne0\ \text{in }\mathbb F_2^3\right),       \tag{16}
\]
where \(w\) is integer lattice winding reduced modulo two.

*Proof.* Expand the single determinant in the proof of (4) from zero coupling. Each \(D_i^{k_i}\) on \(s_i\), evaluated at one, gives \(1/(k_i+1)!\). For unit quaternions \(x,y\) the real trace of \(g\mapsto xgy^{-1}\) equals \(4\operatorname{Re}x\operatorname{Re}y\). Indeed conjugating separately on the left and right preserves that trace and can align both imaginary axes with the first quaternion unit. The two real rotation planes then have angles the difference and the sum of their angles. Thus \(\operatorname{tr}_{\mathbb R^4} R_\omega=(\operatorname{Tr}X_\omega)(\operatorname{Tr}Y_\omega)\). Restoring the two magnetic halves yields the rank-one sum. It converges in trace norm since the sum of \(c_\mathcal L\|f_\mathcal L\|^2\) is bounded by the scalar absolute series in §3 times \(\|M\|_\infty\). The empty list is included. Positivity and tracing prove the probability formula. On \(f_\mathcal L\), \(C_v\) acts by \((-1)^{v\cdot\sum w}\) exactly, giving (16) by finite character orthogonality. \(\square\)

**PROVED · factorial moments.** Put \(N(\omega)\) for the number of occurrences of the precise rooted word in (15). For any prescribed multiset of words with multiplicities \(a_\omega\),
\[
 \mathbb E_h\prod_\omega (N(\omega))_{\underline{a_\omega}}
 \ \le\ \left(\prod_\omega (2/|\omega|)^{a_\omega}\right)
 \left[\prod_{\omega} K_\omega^{a_\omega} 1\right](\mathbf1).                   \tag{17}
\]
Here the parenthesis on the left is a falling factorial. On the right take the operator product first, then apply to \(1\). For a given multiset one may additionally use the spatial saving (12) on even spatial periods, with just one marked layer.

Indeed marking ordered distinct occurrences in the exponential of §3 leaves its full original exponential. Equivalently, for \(m\) total entries and \(j\) marked positions, the number of injections \(m!/(m-j)!\) cancels the corresponding part of the factorial. Thus the marked term is the action of the indicated \(D_\omega\)'s on \(LJ_R\) times one connection trace divided by \(2|\omega|\) per mark. Integrate the remaining layers positively. Use the bound four per trace, (3) and conjugation by \(LW\). The same argument with (12) integrates the selected links before bounding the traces. This proves (17). For example at the couplings of (14), the probability of *any* winding list member, even when all parities cancel, is at most \(Q_*/2\) by (11)–(12) with one mark, the geometric sum in §6 and a union bound. This conclusion concerns an actual positive lift of the trace.

**PROVED · fast crossings and the upper length tail at all couplings.** On a spatial cube of side \(d\), write \(V=d^3\) and
\[
 B_\beta=\log H(\beta),\qquad \delta_\beta=\log(\beta/B_\beta)>0.
\]
Jensen with the nonconstant centred first coordinate gives \(H>1\), and \(H<e^\beta\). For any positive integer \(N\),
\[
 \mathbb P_h(\exists\text{ member with nonzero integer winding and length }\le N)
 \ \le\ 12 V(1+\log N)\exp\{\delta_\beta N-d^2/(2N)\}.          \tag{18}
\]
For \(R>0\) the total length satisfies
\[
 \mathbb P_h(\ell\ge R)\le\inf_{\lambda>0}
   \exp\{3\beta V(e^\lambda-1)-\lambda R\}.                    \tag{19}
\]

*Proof.* Convexity of \(\log H\) (the second derivative is a variance) and the arithmetic-geometric mean inequality give the pointwise bound
\[
 \frac{W(s)}{W(\mathbf1)}
 \le\exp[-B_\beta\sum_{ij}(1-\sqrt{s_i s_j})]
 \le \exp[-3B_\beta\sum_i(1-s_i)] .
\]
For a specified walk of length \(n\), conjugate back in (17). At each vertex with \(k\ge1\) departures the integration is bounded by
\[
 \int_0^1 \frac{(1-u)^{k-1}}{(k-1)!}u e^{-3B_\beta(1-u)}du
 \le (3B_\beta)^{-k}
\]
by extending the exponential integral after dropping \(u\). This accounts for all repetitions. Hence \((K_\omega1)(\mathbf1)\le(\beta/(6 B_\beta))^n\). A walk with integer winding has a coordinate displacement of magnitude at least \(d\) in the lattice lift. Among the \(6^n\) ordinary walks from each vertex that fraction is at most \(6 e^{-d^2/(2n)}\), since each signed coordinate has one-step exponential moment at most \(\cosh t\le e^{t^2/2}\) by the power series. Use \(t=d/n\) and a union bound. Sum (17) for one mark over lengths, bounding the harmonic sum by \(1+\log N\). For (19) the exponential moment of \(\ell\) by (15) is the ratio with the electric couplings in one layer raised to \(e^\lambda\beta\), all magnetic couplings unchanged. The pointwise exponent increase is at most \(3\beta V(e^\lambda-1)\). Apply Markov's inequality. \(\square\)

**PROVED · exact loss on the SA sides.** Take one common admissible \(L,M,g_0\) as in the brief, with its positive \(g_0<\delta\), fix an even integer \(r_{\rm phys}\ge2\), and use
\[
 d=r_{\rm phys} L^k,\quad \beta=\operatorname{betaAt}(L,M,k,g_0),\qquad
 h=\lfloor d/32\rfloor\ge3 .
\]
This is the order-one pair test with \(D=d/2,\ 16h\le D\). The bounds (15)–(19) hold on every such cutoff and are independent of the choice of \(h\ge3\). Put
\[
 N=\left\lfloor\frac{d}{2\sqrt{\delta_\beta}}\right\rfloor,
 \qquad R=6\beta d^3 .
\]
For \(N\ge1\), let \(B_{\rm mid}\) be the event that the sum of windings **only over** \(N<n_a<R\) is nonzero modulo two. Then
\[
 \left|(1-\bar z)-\mathbb P_h(B_{\rm mid})\right|
 \le 12d^3(1+\log N)e^{-d\sqrt{\delta_\beta}/2}
      + e^{-(6\log 2-3)\beta d^3}.                          \tag{20}
\]
The symmetric difference requires an omitted winding member. This proves the claim using (18)–(19) with \(\lambda=\log 2\). In particular the error is an *absolute probability*, with no unknown pressure prefactor.

**PROVED · scale of the loss.** The marginal density of the first coordinate on the sphere is \(2\sqrt{1-x^2}/\pi\) by the angle formula in §2. With \(y=1-x\), the integrand after removing \(e^\beta\) is proportional to \(e^{-\beta y}\sqrt{y(2-y)}\). Integrating over \(0\le y\le1/\beta\) for a lower bound and comparing to \(\sqrt{2y}\) over the half-line for an upper bound proves
\[
 B_\beta=\beta-\tfrac32\log\beta+O(1),\qquad
 \delta_\beta\sim \tfrac32(\log\beta)/\beta .
\]
Thus on the asymptotically free sides \(d=\exp((3\pi^2/11+o(1))\beta)\) the error in (20) tends to zero faster than any inverse power of \(d\). The omitted short lengths extend to
\(N\sim d\sqrt{\beta/(6\log\beta)}\).
The upper cut is \(R=6\beta d^3\). These are walk lengths. The *spatial* side itself is the prescribed physical one. There is no upper bound on \(d\) in (15)–(20) at a given \(\beta\).

**CITED · family used.** The geometric normalization is in `lean/gapchain/GapChain/Wilson.lean` lines 125–161, the bare coupling definition in `lean/gapchain/GapChain/Stage0.lean` line 151, the SA quantifiers in `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` lines 23–37. For the stated asymptotic substitution see `lean/gapchain/GapChain/PurIo.lean` lines 348–405, especially the selection inside any infinite set. The asymptotic statements here take that SA tuning as input. The finite inequalities need no construction input. I did not replay the construction or infer any theorem from the incomplete neighbouring statements in Stage0.

## 8. A truncation of the full transfer, including the neutral block

**PROVED · prefixes of arbitrarily long words.** For a path \(\gamma\) of length \(m\ge1\) from \(i\) to \(j\), count \(N_\gamma^{\rm seg}\), its occurrences at cyclic starting positions of list members of length at least \(m\). Read in their given direction, with no second circuit. Then
\[
 \mathbb E_h N_\gamma^{\rm seg}\le
  3B_\beta\left(\frac{\beta}{6B_\beta}\right)^m .            \tag{21}
\]
This applies even if the rest of that member is arbitrarily long, with no condition on winding. It holds also if in (15) the closing operator \(\mathcal T^{h-1}\) is replaced by \(|\psi\rangle\langle\psi|\) for any nonnegative real unit vector with nonzero denominator, normalizing by \(\langle\psi,\mathcal T\psi\rangle\).

*Proof.* In (4)'s determinant expansion mark one list member of length \(n\) and a starting index. Rotating to that index is a bijection on the sum for each choice of index, even for periodic words. The \(n\) choices cancel the denominator \(n\). In the Laplace variables of §3, relative to the full unmarked transform, the remaining factor after summing its continuations is
\[
 \frac12 (\beta/2)^m
 \left(\prod_{\ell=0}^{m-1}p_{\gamma_\ell}^{-1}\right)
 \operatorname{tr}_{\mathbb R^4}
   \left(R_\gamma [(I-P^{-1}B)^{-1}]_{ji}\right).
\]
Here the \(B\) without subscript is the block matrix of §3. Since the inverse is \((P-B)^{-1}P\), the factor \(p_i\) cancels the first departure. The Gaussian covariance with exponent \(-x^t(P-B)x\) is \((P-B)^{-1}/2\), by differentiation or completing a square. Thus before transforming, apply \((\beta/2)^m\prod_{\ell=1}^{m-1}D_{\gamma_\ell}\) to \(LJ_R\) with the insertion \(q_i\cdot R_\gamma q_j\) inside the directional integral. This coefficient argument is valid as in (4), since marking adds only a polynomial factor in each degree, and \(q_i=\sqrt{s_i}g_i\). Its absolute value inside the integral is at most one. Use (3), or its single-layer quadratic-form proof with the nonnegative closing vector, then the integral in (18) for the \(m-1\) remaining departures. This gives (21). \(\square\)

**PROVED · operator and heat error.** Fix a length \(b_0>0\) in lattice units, any positive integer \(N_0\) and \(R_0>0\). Call a list discarded if its total length is at least \(R_0\) or any of its cyclic segments of at most \(N_0\) steps as in (21) has absolute lifted displacement at least \(b_0\) in some coordinate. Let \(\mathcal A\) be the finite sum in (15) over all remaining lists, and put \(\mathcal B=\mathcal T-\mathcal A\). For each \(h\ge3\) write
\[
 \epsilon=18B_\beta V N_0\exp(\delta_\beta N_0-b_0^2/(2N_0))
             +\exp(3\beta V-\log(2)R_0).
\]
Then
\[
 \begin{split}
 &0\le\mathcal B\le\mathcal T,\qquad
   \|\mathcal B\|\le\epsilon\|\mathcal T\|,\qquad
  \operatorname{Tr}(\mathcal B\mathcal T^{h-1})\le\epsilon\operatorname{Tr}\mathcal T^h,\\
 &\left|\log\frac{\operatorname{Tr}\mathcal T^h}{\|\mathcal T\|^h}
       -\log\frac{\operatorname{Tr}\mathcal A^h}{\|\mathcal A\|^h}\right|
          \le h[-\log(1-\epsilon)]\qquad(\epsilon<1).
 \end{split}                                                   \tag{22}
\]
In particular this controls the error in the log of the full heat at the true top, without a bound on that heat as input.

*Proof.* The first order inequality is the rank-one expansion. The fraction in the first line is the probability of discarded lists. The coordinate tail argument of (18) applied to (21), summed over \(m\le N_0\) and \(V\) starts, gives the first term of \(\epsilon\). The second is (19) with \(\lambda=\log 2\). These same estimates apply to a nonnegative closing vector since (19) is pointwise before integration. To obtain the operator norm, the tested vector for \(\mathcal B\) may be signed or complex. Use the marked expansions of the **majorizing counts** in (21) and the exponential moment in (19), testing against that vector. Each list contributes a nonnegative squared matrix element, so the union and exponential bounds precede taking absolute values. In the marked integral take absolute values of the endpoint vector factors, then use the same proof with \(|\psi|\) in the unmarked denominator. Thus for an arbitrary unit vector,
\[
 \langle\psi,\mathcal B\psi\rangle
 \le\epsilon\,\langle |\psi|,\mathcal T|\psi|\rangle\le\epsilon\|\mathcal T\|.
\]
This step does not assume a positive kernel for the discarded lists. Next, by Schatten Hölder,
\[
 (1-\epsilon)\operatorname{Tr}\mathcal T^h
 \le\operatorname{Tr}(\mathcal A\mathcal T^{h-1})
 \le(\operatorname{Tr}\mathcal A^h)^{1/h}
       (\operatorname{Tr}\mathcal T^h)^{1-1/h}.
\]
The trace and top ratios for \(\mathcal A\) against \(\mathcal T\) thus lie in \([(1-\epsilon)^h,1]\) and \([1-\epsilon,1]\), respectively, using eigenvalue monotonicity for the upper ends. Taking logs yields (22). The empty list is retained. \(\square\)

**PROVED · explicit full seed comparison.** For each rectangular fold on side \(D\), take \(b_0=D,\ N_0=\lfloor D/(2\sqrt{\delta_\beta})\rfloor,\ R_0=6\beta V\), with the spatial volume \(V\) of that fold. Here and below require \(N_0\ge1\). The same argument works on rectangles since the count per vertex and the lifted displacement bound do not change. For all \(V\in[D^3,8D^3]\) a common error bound is
\[
 \epsilon_D=144 B_\beta D^3 N_0 e^{-D\sqrt{\delta_\beta}/2}
             +e^{-(6\log2-3)\beta D^3}.
\]
Define \(\Phi_{\mathcal A}\) to be the sum over \(j=0,1,2,3\) of \(2^{3-j}\) times
\[
  2\log\operatorname{Tr}\mathcal A_j^D-\log\operatorname{Tr}\mathcal A_j^{2D}
\]
where the spatial box is \((2D)^j D^{3-j}\). These matrices need not be transfers of one rotation-invariant model. Applying the trace part of (22) and using the signs of the two errors gives
\[
 \left|\Phi_2(D;\beta)-\Phi_{\mathcal A}\right|
       \le 30 D[-\log(1-\epsilon_D)],\qquad \epsilon_D<1 .       \tag{23}
\]
Indeed each of the two nonnegative losses after including the coefficient two is at most \(2D[-\log(1-\epsilon_D)]\). The exact fold telescoping for \(\mathcal T\) follows by doubling one axis at a time from \(D^4\), using permutation symmetry, so the scalar plaquette constants cancel. The weights sum to \(2^4-1\). The right side tends to zero faster than any inverse power on \(D=r_{\rm phys} L^k\) at the stated SA couplings. Thus even a fixed slack below \(1/100\) on these finite matrices suffices to enter the **original** seed on the same infinite set after dropping finitely many cutoffs. One may form the finite Gram matrices on the retained lists with entries \(\sqrt{c_\mathcal L c_{\mathcal L'}}\,\langle f_\mathcal L,f_{\mathcal L'}\rangle\), since the synthesis map and its adjoint give the same nonzero eigenvalues in either order. There is no claimed feasible numerical size. This is an upper bound on the error of a truncation, not a small bound on \(\Phi_{\mathcal A}\).

## 9. Failure of a particular absolute comparison in the physical regime

**PROVED · K3.** On the cubic family of §7, even the *single* odd-winding-word price
\[
 \sum_{\omega:\ w_1(\omega)\ {\rm odd}}
      \frac{2}{|\omega|}(K_\omega1)(\mathbf1)                         \tag{24}
\]
in (17) grows at least as \(\exp[(1/2-o(1))V\log\beta]\) as \(\beta\to\infty\). This remains true restricting to \(N<|\omega|<6\beta V\), imposing the no-fast-segment test of §8 with \(b_0=d,\ N_0=N\), and paying the singleton spatial saving on the reduced words. In contrast the true first moment of that count is at most \(3\beta V/d\) by (19)'s moment bound differentiated on the right at zero and the minimum length. This is a failure of an upper bound, not a lower bound on the electric fraction.

*Proof.* First build a closed walk in an open core cube \(\{1,\ldots,d-2\}^3\). Put \(m=\lfloor\beta/2\rfloor\) copies of each direction on each interior edge of the core (all edges with both ends in the core). Thus its departure numbers \(k_i=m\deg(i)\) equal \(6m=3\beta+O(1)\) away from \(O(d^2)\) boundary sites. At each vertex order its multiset of departures. Choose a root on the boundary and a spanning tree directed to the root. Require the final departure at every nonroot to point to its parent. This retains at least \(6^{-V}\) of all choices. Following unused departures in order from the root uses them all. Balance forces the first stop to be at the root. If some vertex has unused departures, the residual graph is balanced and its parent must also have unused departures by the prescribed last exit. This propagates to the exhausted root, a contradiction. Reading the whole rooted word recovers the orders. The resulting count is at least
\[
 6^{-V}\prod_{i\ {\rm in\ core}}\frac{k_i!}{(m!)^{\deg(i)}}.                 \tag{25}
\]

Here is a way to add one winding without relying on a typical trajectory or a local limit theorem. Use a boundary root \((1,1,1)\). Prepend the straight positive first-axis circuit of length \(d\) at that root. At \((d-1,1,1)\) just before crossing the seam and at \((0,1,1)\) just after, insert more than \(N\) steps of alternating travel on a second-axis edge starting there and returning there, choosing the smallest even number greater than \(N\). These visits stay outside the core. The first-axis seam from \(d-1\) to \(0\) is crossed only once and there are no other seam crossings. Any cyclic segment of length at most \(N\) containing that crossing stays within the two waits and the seam. All others have displacement strictly less than \(d\) in each coordinate. The full word has length \(n=3\beta V+O(V+\beta d^2+N)\), hence lies in the stated interval for large cutoffs. Its prescribed prefix preserves the count.

\(H\ge1\) gives the following elementary lower bound, with \(k'_i\) the final departure counts,
\[
 (K_\omega1)(\mathbf1)
 \ge H(\beta)^{-3V}(\beta/2)^n \prod_i \frac{1}{(k'_i+1)!}.             \tag{26}
\]
Indeed telescope \(LW\) and integrate \(D_i^{k'_i}s_i\). The prefix changes the sum of log factorials by at most \(O((N+d)\log(n+2))\), which is \(o(V)\) on this family. The same order suffices for its added strength powers. Using (25)–(26), the factors per bulk vertex apart from \(H^{-3}\) have log
\[
 6m\log(\beta/2)-6\log(m!)-\log(6m+1)
    =3\beta-4\log\beta+O(1).
\]
Here \(\log(m!)=(m+1/2)\log m-m+O(1)\), obtained also by trapezoidal integration of \(\log x\) with summable second derivative on the unit intervals from one. The \(O(d^2)\) boundary or unused sites cost at most \(O(d^2\beta\log(\beta+2))=o(V)\) in this comparison. From §7, \(-3\log H=-3\beta+(9/2)\log\beta+O(1)\). The root and \(2/n\) factors and the cost \(6^{-V}\) do not affect the claimed leading lower bound.

Finally the extra singleton charge is subleading. There are at most \(3V\) distinct unoriented spatial edges on the entire torus, regardless of erasures. By monotonicity, \(r(6\beta)^{S/2}\ge r(6)^{3V/2}\) for \(\beta\ge1\), costing only \(O(V)\) in the logarithm. This proves the stated estimate. \(\square\)

## 10. Checks and two further consequences

**PROVED · independent contraction calculation for the list law and the segment identity.** Here is a second derivation bypassing the determinant. For a uniform \(g\) on \(S^3\),
\[
 \mathbb E\prod_{l=1}^{2k}g_{a_l}
 =\frac{\sum_{\text{pairings}}\prod_{\{l,l'\}}\delta_{a_l a_{l'}}}
             {2^k(k+1)!}.
\]
To see this, the moment generating function of a standard real four-vector Gaussian is \(\exp(|t|^2/2)\), so differentiation gives the pairing numerator. Its radius has \(2k\)-th moment \(2^k(k+1)!\) by integrating \(r^{3+2k}e^{-r^2/2}\), independent of direction. Odd moments vanish.

In degree \(n\) expand the electric exponential as an ordered list of \(n\) labelled undirected bond occurrences with weight \(\beta^n/n!\). Each local pairing joins their ends into circuits. Traversal against a chosen edge orientation transposes its block, exactly \(R_{ji}\). The contraction on a circuit is the real trace. To count, order the \(m\) circuits and choose a starting edge occurrence and traversal direction on each. This gives \(m!\prod_a(2n_a)\) decorations because the *occurrences* are labelled. Conversely an ordered word list with its \(n\) positions bijectively labelled by the \(n\) expansion slots gives that decorated configuration uniquely, recovering even the pairings. This accounts for \(n!\), including powers and identical words. The local pairing denominators give \(2^n\prod_i(k_i+1)!\), exactly (15).

For a marked cyclic segment, rotate the marked circuit to its start, paying one factor \(1/2\) after cancelling the starting-index count. Removing its \(m\) edges leaves an open string between the endpoint indices, including the possible direct pairing of these indices at a common site. Contract with two external spins and \(R_\gamma\). The remaining local pairings have the original half-degrees reduced just by the numbers \(l_i\) of **interior** segment occurrences at each site, because the two endpoint slots are restored. More explicitly, in degree \(n-m\) the ordered remaining bond slots can be relabelled in their original order. The choice and ordering of removed slots gives \(n!/(n-m)!\), leaving \(1/(n-m)!\). Pairings with the two external slots recover the open string by following the first slot to the second, all other strings being closed. Reattaching the marked oriented segment is inverse to this removal. The factor from powers of two is \(2^{-(m-1)}\) before the \(1/2\) for the marked circuit. At a remaining half-degree \(j\), the factor \(s_i^{j+1}/(j+1)!\) becomes \(s_i^{j+1+l_i}/(j+1+l_i)!\) by \(D_i^{l_i}\). This recovers exactly the insertion and the \(m-1\) integrations in (21). Counting both orientations of each step in this construction is essential.

**PROVED · area bound on the same bare interval.** For \(0<\beta\le19/20\), take a fundamental Wilson rectangle of height \(H_0<h\), spatial separation \(R_1\) equal to the graph distance between the two temporal sides, on the even spatial boxes of §6. Then
\[
 \left|\mathbb E\,\tfrac12\operatorname{Tr}U_{\rm rect}\right|
 \le \min\left\{1,
 \left[\frac{6q_*^{R_1}}{5(1-q_*)}\right]^{\lfloor(H_0-1)/2\rfloor}\right\}
 \quad (1\le H_0<h,\ R_1\ge1).                             \tag{27}
\]
For large \(R_1,H_0\) this decays exponentially in \(R_1 H_0\) with rate bounded away from zero. This uses integrated layers. It asserts no estimate for a slab with arbitrary ends fixed. The height-one slab strategy goes back to Durhuus and Fröhlich, as discussed in [Cao, Nissim and Sheffield, introduction, p. 1](https://arxiv.org/pdf/2509.04688). Their decay hypothesis is not assumed here.

*Proof.* Select alternate internal layers so that none of their slices is at either horizontal side and their pairs of slices are disjoint. There are \(\lfloor(H_0-1)/2\rfloor\) such layers. In each, the two vertical sides insert \(q_i^\alpha q_j^\gamma\) in directional coordinates. By the Gaussian covariance computation before (21), **without** a distinguished initial segment, the corresponding integral times \(L\) is
\[
 \tfrac12\sum_{\omega:i\to j}(R_\omega)_{\alpha\gamma}
                  D_\omega D_j(LJ_R).
\]
This follows by expanding \((P-B)^{-1}=(I-P^{-1}B)^{-1}P^{-1}\). A reversal in the rectangle conjugates the second quaternion in the final contraction. After (3) the radial operators cost \(\tfrac14 K_\omega A_j\) because \(D_j\) gives half of (10).

Reduce each path by immediate reversals. Its holonomy stays unchanged. Apply the colour selection of §6 to the edges occurring once. The remaining factors in the Wilson rectangle are independent of the selected spatial links since the horizontal sides were avoided. Undo the residual temporal integrals before integrating these spatial links. Conditional means supply the cost (12). For the index contraction use the real quaternion basis \(e_\alpha\). In a rectangle the pair insertions are nested. One such contraction on the intervening quaternion \(Z\) is \(\sum_{\alpha,\gamma} e_\alpha Z\bar e_\gamma (R_\omega)_{\alpha\gamma}\). Its norm is at most \(4\|R_\omega\|\,|Z|\) by summing first over \(\alpha\) and bounding each of the four columns. Multiplying by the other unit links preserves norm. Thus each four cancels the radial \(1/4\), retaining every spatial mean saving. The absolute estimate now has the positive unmarked integral, so (3) applies across the layers.

For a reduced path of length \(k\), with \(k+1-D\) distinct vertices, its connected support has at least \(k-D\) edges, giving \(S\ge k-2D\). By (7) for this path together with (12) its cost is at most \((a_* r(\beta))^k\). Sum the at most \(6\cdot5^{k-1}\) paths for \(k\ge R_1\) in each selected layer to obtain (27). \(\square\)

## 11. Multiple marked segments improve the physical length cutoff

The \(\sqrt{\log\beta}\) loss in the short cutoff of (20) can be removed. This uses joint marks inside the same layer. No independence of slab crossing events is assumed.

**PROVED · joint marking rule.** Fix paths \(\gamma_a\) of lengths \(m_a\ge1\), each with distinct endpoints \(i_a,j_a\). The sets of vertex labels used by different paths are disjoint. Count occurrences **in either direction** in cyclic words, still at most one circuit per occurrence. Write \(C_a\) for this count. Set \(l_x\) equal to the number of interior occurrences of \(x\) in all prescribed paths. Then
\[
 \mathbb E_h\prod_a C_a
 \le \left(\prod_a\frac{\beta^{m_a}}{2^{m_a-1}}\right)
          \prod_x I(l_x),\qquad
 I(k)=\frac1{(k-1)!}\int_0^1 (1-u)^{k-1}u
       \left(\frac{H(\beta u)}{H(\beta)}\right)^3du,\quad I(0)=1.          \tag{28}
\]
Here \(I(k)\) denotes a radial integral, unrelated to the Bessel subscripts. The same bound times \(\langle|\psi|,\mathcal T|\psi|\rangle\) holds for the marked quadratic form without normalization.

*Proof.* Add one labelled auxiliary edge from \(i_a\) to \(j_a\) for each \(a\), with block \(R_{\gamma_a}\) and its transpose, and strength \(z_a\). In the single determinant expansion of §3 take the coefficient of \(\prod_a z_a\). On the spin side this inserts \(\prod_a(q_{i_a}\cdot R_{\gamma_a}q_{j_a})\), bounded by one in modulus. On the word side expand each auxiliary traversal into its prescribed path or its reverse. Multiply by \(\beta^{m_a}/2^{m_a-1}\) and apply one \(D_x\) per interior occurrence to restore precisely the weights. This counts the claimed products. In detail, the specified occurrences cannot overlap in slots. On a circuit carrying marks, rotate to the first slot of the occurrence with smallest marked index on that circuit. The original length factor cancels by summing the possible locations of that index. After contraction to auxiliary edges the shorter length factor cancels in exactly the same way. The chosen position is part of the marking, so even a periodic unmarked word has this cancellation. The orientation factor \(1/2\) per circuit and the ordering factorial of the list do not change. The distinct endpoints make the direction unambiguous. This procedure also accounts for several marks on one circuit. A rule imposing a prescribed relative orientation or a prescribed pairing of the residual pieces would not follow from this argument.

Now take absolute values *after* restoring the angular integral with its insertions. Apply (3), or its quadratic-form comparison after taking the absolute endpoint vector as in (22). Since
\(H(\beta\sqrt{uv})\le H(\beta(u+v)/2)\le \sqrt{H(\beta u)H(\beta v)}\)
by monotonicity and log convexity, the radial integral separates with power three at degree six. This gives (28). \(\square\)

**PROVED · local comparison.** For sufficiently large \(\beta\), with a numerical constant \(C\) independent of graph size,
\[
 I(k)\le(3B_\beta)^{-k}\quad(k\ge1),\qquad
 I(k)\le (3\beta)^{-k}\exp(C k/\beta)
       \quad(1\le k\le\lceil(\log\beta)^3\rceil).                \tag{29}
\]
The first assertion follows as in (18). For the second, \(1-r(x)\le C_1/x\) for \(x\ge1\) by the integral in §7 with one additional \(y\) in the numerator, bounding it by the half-line integral and the denominator from below as there. Consequently on \(u\ge1/2\) the cubed ratio is at most \(e^{-3(\beta-2C_1)(1-u)}\). This part contributes at most \([3(\beta-2C_1)]^{-k}\). On \(u<1/2\) the ratio cubed is at most \(e^{-3(\beta-2C_1)/2}\). Multiplication by \((3\beta)^k\) still gives at most \(e^{-\beta}\) there for the stated \(k\) and sufficiently large \(\beta\), since \((\log\beta)^4=o(\beta)\). Increasing \(C\) proves (29).

**PROVED · random walk limit of a typical piece.** Bias (15) by total length, then sample a uniform position among all steps. For \(m=o(\beta)\), \(1\le m<d\), the next \(m\) directions in that member converge in total variation to the law of \(m\) independent uniform cubic steps, uniformly in \(h\ge3\). Give a cemetery value if the member has length less than \(m\). This is a claim about the list representation, not a continuum dynamics claim.

Here are details including the walk tail estimate also used below. A simple cubic walk on the infinite lattice has return probability \(p<1\) after leaving its origin. To see that its expected number of visits is finite, integrate \(\phi(t)^n\) over the normalized Fourier torus, \(\phi=(\cos t_1+\cos t_2+\cos t_3)/3\), to get the return probability at step \(n\) by orthogonality of the exponentials. The sum of absolute integrands is bounded by \(1/(1-|\phi|)\), integrable since the only singularities are at all zero and all \(\pi\), with quadratic denominators there. Restarting after a return gives the claimed strict inequality and a geometric bound on the number of visits. Thus for \(m<d\), among equally likely step strings, the probability of a site visited more than \(K=\lceil(\log\beta)^3\rceil\) times is at most \((m+1)p^K\) by starting at a first visit. No distinct lifts can coincide modulo the periods in this length range.

By reducing every electric strength in one layer to \(b\le\beta\), (3) gives \(\mathbb E_h (b/\beta)^\ell\le (H(b)/H(\beta))^{3V}\). Both sides agree at \(\beta\). Differentiating from the left, and using (19)'s moment estimate in the other direction, gives
\[
                 3V\beta r(\beta)\le\mathbb E_h\ell\le3V\beta .
\]
Apply (21)'s oriented marking proof with the sharper integrals (29), giving for each origin and path with interior visits at most \(K\) the upper mass \(3\beta\,6^{-m} e^{C m/\beta}\). The exceptional strings cost at most \(3B_\beta\,6^{-m} e^{\delta_\beta m}\) each. Dividing by \(\mathbb E_h\ell\) and summing over starts gives a \(1+o(1)\) upper density on the ordinary strings, with exceptional mass \(o(1)\) by the geometric tail. For the cemetery mass count full words of length \(j<m\) with \(j\) possible positions. By (17) and (29) their total expected length per starting vertex, summed over \(j<m\), is at most
\[
 2\sum_{j<m}\left(e^{Cj/\beta}+e^{\delta_\beta j}(j+1)p^K\right)=O(m).
\]
Here one can drop closure in the majorant, and \(\delta_\beta m=O(\log\beta)\). After normalization this is \(o(1)\). Since total mass is one, the total variation assertion follows. \(\square\)

**PROVED · simultaneous bound over fast segments.** For any fixed \(A>0\), there are absolute constants \(c_A,C_A>0\) such that for all sufficiently large \(\beta\) on the SA cubes, the cost of discarding all lists with *any* cyclic segment, in any member, having some lifted coordinate displacement at least \(b\) in absolute value in at most \(c_A b\sqrt{\beta}\) steps is bounded by
\[
                    C_A V e^{-A b/\sqrt{\beta}}                         \tag{30}
\]
in both senses of the first line of (22) relative to the full trace and norm. Here \(4\lceil\sqrt{\beta}\log\beta\rceil+4\le b\le d\), with integer \(b\). The same statement holds on the fold rectangles with upper bound the shortest period. The minimum period need only exceed the short slab crossing times below. This result improves (18) for excluding short winding loops and strengthens the all-sector (22).

*Proof.* Put \(w=\lceil\sqrt{\beta}\log\beta\rceil\), \(H_c=\lfloor\alpha\beta\log\beta\rfloor\) for a small fixed \(\alpha>0\). For a fixed start, sum the path prices on the right of (28) for one path of length \(1\le m\le H_c\) advancing by \(w\) in a chosen signed coordinate. A path has price at most \(6\beta\,6^{-m} e^{Cm/\beta}\) when its interior visit counts are at most \(K\), by (29). Otherwise one may use \(6\beta\,6^{-m} e^{\delta_\beta m}\). By the coordinate deviation bound in (18) and the visit tail just proved, the sum is at most
\[
 P_\beta=6\beta H_c\left[
    \exp(CH_c/\beta-w^2/(2H_c))
    +\exp(\delta_\beta H_c)(H_c+1)p^K
                  \right].                                               \tag{31}
\]
For every fixed \(B>0\) one can choose \(\alpha>0\) so this is at most \(\beta^{-B}\) for all sufficiently large \(\beta\). Indeed the first exponential has power at most \(C\alpha-1/(2\alpha)\) in \(\beta\), and the exponent of the second term including \(p^K\) is \(O((\log\beta)^2)-|\log p|K\). This estimate concerns one specified start, before charging for the locations of the slabs.

Consider a fast segment and stop when it first reaches displacement \(b\) in the chosen direction from its starting point. Write \(J=\lfloor b/(w+1)\rfloor\). For \(0\le j<J\) take the portion between the last visit to level \(j(w+1)\) before first reaching level \(j(w+1)+w\), and that first arrival. These portions are in disjoint slabs, disjoint also on the torus, since all their levels lie in \([0,b-1]\) relative to the initial point. They occur in order. If the total time is at most \(JH_c/2\), at least \(\lceil J/2\rceil\) portions take at most \(H_c\) steps each. Choose that many of them. Each is a marked segment as in (28). Their label sets are disjoint even when the original segment winds around another axis. We may now forget the order and even whether the marks belong to the same member, because the product of counts still majorizes the event.

There are at most \(6V\) choices for the signed coordinate and initial vertex and \(2^J\) for the set of slabs. For the \(l=\lceil J/2\rceil\) chosen starts in order, lift their successive differences, including the first difference from the initial point. The sum of their \(\ell^1\) lengths is at most \(JH_c/2\). Thus there are at most
\[
 e^{J/2}\left(\sum_{z\in\mathbb Z^3} e^{-|z|_1/H_c}\right)^l
 \le e^{J/2}(1+2H_c)^{3l}
\]
possible sequences, by the geometric series and \(e^x\ge1+x\). This pays the entropy of start locations once, without raising \(V\) to the number of slabs. The remaining joint price factors on the distinct label sets by (28). After this inequality we can drop all restrictions except length and forward displacement in each path sum, using (31). The resulting total bound is
\[
               6V\,2^J e^{J/2}\left[(1+2H_c)^3 P_\beta\right]^l .
\]
The same union bound applies to the marked quadratic forms, since a list's squared matrix element is nonnegative, and (28) pays the resulting test by the absolute endpoint vector. For any fixed \(A\), choose \(B\) sufficiently large, then choose \(\alpha\) as above. The last display is at most \(6V e^{-4A J\log\beta}\) for large \(\beta\). In the stated range \(J\ge b/(4\sqrt{\beta}\log\beta)\), and \(H_c\ge\alpha\beta\log\beta/2\) eventually. For instance \(c_A=\alpha/16\) ensures that the specified segment length is at most \(JH_c/2\). This proves (30). \(\square\)

**PROVED · consequences for the physical tests.** In (20) one may replace \(N\) by \(\lfloor c_A d\sqrt{\beta}\rfloor\), replacing the first error term by \(C_A d^3 e^{-A d/\sqrt{\beta}}\). Integer winding forces such a displacement. In (22) choose \(N_0=\lfloor c_A b_0\sqrt{\beta}\rfloor\) and replace the first term of \(\epsilon\) by \(C_A V e^{-A b_0/\sqrt{\beta}}\). In particular all four retained transfers of (23) may reject *every* such fast segment even on the smaller distance
\[
 b_0=\lceil C_0\beta^{3/2}\rceil .
\]
For any fixed \(p>0\) choose \(A C_0>(p+4)3\pi^2/11\). Then \(D V e^{-A b_0/\sqrt{\beta}}=o(D^{-p})\) by the SA scaling, and the second error term with \(R_0=6\beta V\) is smaller still. Thus the log-fold error in (23) is \(o(D^{-p})\) at the actual coupling on the actual physical side. For the upper endpoint \(b_0=d\), the obstruction (24) persists with the improved \(N\), since the two forced waits still have total length \(O(d\sqrt\beta)\) and the proof uses only \(O((N+d)\log(n+2))=o(V)\) for the prefix. The smaller \(b_0\) requires a different construction, given next.

### The obstruction survives the smaller spatial cutoff too

**PROVED · strengthening of §9.** At \(b_0=\lceil C_0\beta^{3/2}\rceil\) with any fixed \(C_0>0\), (24) still has the same leading exponential lower bound after restricting its single word to obey the segment test of (30) and the total length cutoff of (22). Thus the obstruction survives the actual geometrical pruning used for (23). This concerns the price of a marked word without control of the surrounding list.

*Proof.* Set \(s=\lfloor b_0/10\rfloor\) and let \(p\) be the largest even integer with \(ps\le d\), eventually at least four. Use the \(p^3\) disjoint open cubes of \(s\) vertices per side starting at \((is,js,ks)\) for \(0\le i,j,k<p\). At each lower corner take one of the tours counted in (25) for that cube, with the identical \(m\) there. All tours have the same length \(6m(s-1)s^2\), which eventually exceeds \(c_A b_0\sqrt{\beta}\).

For each fixed \(i\), order the lower corners in its transverse plane by increasing third index, traversing the second indices forwards on even rows and backwards on odd rows. Start at \((is,0,0)\), perform each tour on arrival, and travel straight to the next corner. The last corner is \((is,0,(p-1)s)\). Close this planar circuit straight ahead through the third-axis seam to \((is,0,0)\), then advance to the next plane along the first axis. After the final plane advance through the first-axis seam to the initial root. These prescribed connectors give first-axis winding one. Every connector between consecutive tours uses at most two axes, with at most \(d-(p-1)s<3s\) steps in each. A short cyclic segment cannot contain a whole tour. It can therefore use at most one connector between tours, and pieces of at most two tours in open cubes. Its lifted displacement in each coordinate is at most \(5s<b_0\). The same argument applies across the root.

Tour choices can be recovered by the fixed lengths and fixed itinerary. There are \(O(V/s^2)\) connector steps, with log factorial cost at most \(O((V/s^2)\log(n+2))=o(V)\). The unused volume plus cube boundary volume is \(O(V(s/d+1/s))\). Even the crude \(O(\beta\log(\beta+2))\) cost per such site in §9 sums to \(o(V)\). The word length is \((3+o(1))\beta V\). The bulk calculation (25)–(26) and the final singleton estimate now apply unchanged. \(\square\)

## 12. Consumer, comparison theories and the precise stopping point

**PROVED · one numerical consequence.** With the *bare* action at \(0<\beta\le19/20\), take any even spatial cube side \(d\ge 2^{16}\) and any time \(u\ge3\). Then
\[
 Q_*\le240 d^2 e^{-(d-1)/200}\le1/8,\qquad
 1-\bar z\le 3(1/14)^{\lfloor u/2\rfloor}<1/4.                \tag{32}
\]
Indeed \(d^2 e^{-(d-1)/200}\) decreases above 400. At \(2^{16}\) the exponential factor is below \(2^{-64}\) since \(e>2\). Use \(e^x\le1/(1-x)\) for \(0\le x<1\) to obtain \(p_*\le1/14\). The largest side here is unbounded for every \(\beta\) in this interval. This gives the electric half of the pair test at a named point strictly inside the band. It does not raise the range of a full cluster expansion.

**PROVED · how the electric bound is consumed.** The Wilson kernel at the original coupling is continuous and everywhere strictly positive in the spatial variables. The top eigenvector can be taken positive by replacing a real maximizing vector by its absolute value. A sign-changing maximizing vector would strictly improve, since the kernel is positive on the product of its positive and negative sets. Applying the kernel to a nonnegative eigenvector shows strict positivity everywhere, so there cannot be a second real maximizing eigenvector orthogonal to it. Reality then gives simplicity over the complex numbers. The positive normalized vector is fixed by all centre flips, since they commute and preserve positivity.

Write \(a(u)=\theta^{\rm neu}(u)\) and \(c(u)=\operatorname{Tr}((1-P_0)(T/\|T\|)^u)\). Then
\(c=(1+a)(1/\bar z-1)\).
If \(a(u)\le1/2,\ \bar z(u)\ge3/4\), both \(a(u)\) and \(c(u)\) are at most \(1/2\). For \(D=d/2\ge16u\) the full excited trace at \(D\) is bounded by
\[
 a(u)^{16}+c(u)^{16}\le 2/2^{16}\le 1/200.
\]
Indeed the power of each nonnegative sum bounds the sum of the powered eigenvalues, and all normalized eigenvalues are at most one. This proves the needed numerical step of the pair consumer with all multiplicities. One can use (32) at fixed bare coupling, or (20) and (30) at physical coupling **if** the remaining parity probability plus the displayed error is at most \(1/4\). Neither supplies the neutral hypothesis.

**CITED · existing downstream implications, not replayed.** For the next step I use the team's stated interface, not a new gap criterion. The source for the one-cube passage is `library/cmtew-crux-fable-5-2.md` lines 51–97, 183–209 and `ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean` lines 69–81. It gives \(\Phi_2(2D)\le1/100\) at \(\beta>0\) from the last trace threshold. Alternatively (23) enters the definition of SeedSA directly at the **same** \(D\) as in (23), when its right side plus \(\Phi_{\mathcal A}\) is at most \(1/100\). The conditional SA output is `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean` lines 130–163. It concerns the selected fixed-observable witnesses of the centred scalar hierarchy, with the volume limit first. Neither this citation nor any estimate here establishes the full fields, a continuum phase, or a continuum mass gap. The target for all compact simple groups is that of [Jaffe and Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

**PROVED · scope of discrimination.**

* The radial integration, powers of \(s\), visit denominators, and the real four-dimensional trace factorization rely on the Haar three-sphere and the two commuting quaternion multiplications. In the circle calculation the one-bond multiplier is \(I_1/I_0\), by ordinary Fourier expansion. At \(19/20\) even transplanting the favourable multiplier \(\sqrt{3/4}\) would leave \(5(I_1/I_0)\sqrt{3/4}>1\) by the two-denominator lower fraction. The circle also has a different radial Jacobian. No assertion about weak compact \(U(1)\) or continuum Maxwell follows.
* For \(Q_8\), the fourth moment of the real coordinate is \(1/4\), against \(1/8\) by §10. For the binary tetrahedral group consisting of \(Q_8\) and the sixteen half-integer unit quaternions the sixth moment is \(3/32\), against \(5/64\). Thus even the local contraction used in (15) is different. The real trace factorization by itself would hold on both subgroups.
* In five space-time dimensions the spatial graph has degree eight. Even keeping the favourable \(\sqrt{3/4}\), \(7r(19/20)\sqrt{3/4}>1\) by the two-denominator lower bound. In (9) there are also more neighbours. Reducing to thin or inhomogeneous slabs in four dimensions changes the repeated transfer argument. Sections 2–4 do permit a common magnetic weight. The energy conclusion in §6 uses many layers with the specified temporal strength, the actual bounded staples and a homogeneous periodic trace. There is no large-\(\beta\) electric conclusion on a thin slab.
* The proof uses the **single exponential linear in the quaternion bond** for the Gaussian transform, and the Wilson spatial action for the conditional staple law. No bound for general reflection-positive mixtures or stiffness-controlled deformations follows. A mixture of exponential weights cannot simply be replaced by its mean strength in (4). I have not proved a uniform comparison with the coexistence examples. In particular the electric statement alone does not eliminate neutral coexistence.
* Tensoring with an independent neutral transfer multiplies numerator and denominator of the electric fractions by the same trace, while it multiplies the full normalized heat by its own normalized heat. A scalar factor per connected torus also cancels from a twist ratio, but contributes \(15\log c\) to \(\Phi_2\) if that factor is \(c\). The normalization in (23) requires the actual Wilson trace, with no such factor. Neither a neutral spectator nor a free massive or massless field is covered by the rank-one representation of the **whole** transfer. The probability and area results do not distinguish a neutral spectator added to the same gauge field.
* At a coupling growing like a positive power of the side the band theorem does not apply. The finite inequalities still have their stated parameters. For example, (30) used \(d>H_c\) and its physical interpretation used exponential growth of \(d\) in \(\beta\). No classification of power-tuned theories follows. The counting of odd sectors uses the SU(2) centre. There is no argument from this count for a centreless group, or for \(SU(N)\) with \(N>2\). In particular nothing here crosses a bulk transition.

**CHECKED · additional integer comparisons.** Same toolchain and run folder as in §6, 68 percent free before this call. The verbatim axiom output from `Consequences.lean` is saved in `lean2.log`.

```text
env ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Consequences.lean
'Consequences.cube' does not depend on any axioms
'Consequences.fraction' does not depend on any axioms
'Consequences.folded' does not depend on any axioms
'Consequences.dimension' does not depend on any axioms
'Consequences.haar' does not depend on any axioms
```

### The size of the missing terms

**PROVED · a bound on the electric contribution to the defect.** For even \(D\ge4\) define \(\Phi^0(D)\) using the four terms of (23) with \(\mathcal A_j\) replaced by the restriction of the *original* \(\mathcal T_j\) to its neutral subspace. It is a sum of neutral folds. Put
\[
 q_0=199/200,\quad
 U_D=\frac{6\cdot8}{5}D^2\frac{q_0^{D-1}}{1-q_0},\qquad
 x_D=3\left(\frac{e^{U_D}-1}{2}\right)^{D/2}.
\]
For \(0<\beta\le19/20\) and \(x_D<1\),
\[
 |\Phi_2(D;\beta)-\Phi^0(D)|\le 30[-\log(1-x_D)] .             \tag{33}
\]
Indeed \(d\ge D,\ V\le8D^3\) on every fold. Both times \(D,2D\) have charged fraction at most \(x_D\) by (13). In each fold the difference is \(2[-\log\bar z(D)]-[-\log\bar z(2D)]\), giving (33). For large even \(D\) the bound is \(\exp[-(\tfrac12\log(200/199)+o(1))D^2]\), since \(\log U_D=D\log q_0+O(\log D)\). This quantifies exactly which part of the full test the band result pays.

**PROVED · neutral truncation as well as full truncation.** At every positive coupling \(\bar z(h)\ge1/8\), since all eight twisted integrals are positive and one is untwisted. Each list vector has definite charge, so \(\mathcal A,\mathcal B\) commute with \(P_0\). In the restricted trace the discarded fraction is at most \(8\epsilon\) by (22), since the discarded neutral trace is at most the full discarded trace. The norm of the original restricted transfer equals the full top by positivity. Thus the argument of (22) applies to both the full and the neutral normalized heats, with \(8\epsilon\) for the latter when \(8\epsilon<1\). This remains true with the improvement (30). No truncation to one state in a charge sector has been made.

## 13. Record and open obligations

**CITED · attribution.** I make no priority claim. For comparison I used the staged record, including the external watch in `library/prior/external-watch-2026-12-12.md` lines 24–35, 45 and the pertinent sector comparisons in `library/prior/outside-port-2026-12-12.md` lines 178–219, 322, `library/prior/outside-port-2026-12-12-check.md` lines 87–101, 335 and `library/prior/outside-port-2026-12-12-check2.md` lines 136–144, 288. I did not audit all of those long documents or the external releases. Credit for the underlying doubling approach goes to the OpenAI sigma-model work and the crossing identity to Grover as recorded there. The four-dimensional propagation and sector comparisons include I. J. Sessford's work, the fold, sector and one-cube comparisons include the work of D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford and S. Singha Roy, and the paired twist and neutral test includes T. Rayn-McLean's work. The electric Fourier decomposition is 't Hooft's. The arithmetic \(0.816009490\) used for comparison is the endpoint reported in `library/gap-walk85c-repair-astra62.md` line 9, for a different conclusion, full rooted Kotecký–Preiss. I use no theorem of the December outside thread (staged `_astra-thread/research/mass-gap/ym4d-20261215/README.md` lines 3–5, 15 and `followup/sources42.md` lines 1–71). Its separate matching and heat assumptions are not used. The direct inputs and their proofs in this file are the Wilson action, the elementary radial and character integrals, the Gaussian expansion and the trace estimates. Basic linear algebra, standard compact-group spectral theory and standard integration facts are used throughout.

**PROVED · ledger of what the bounds reach.**

| Estimate | Source of the upper bound | Spatial side in lattice units |
|---|---|---|
| (1)–(6) | Exact radial loss, tree comparison and a convergent sum of winding words | Unbounded for \(5r(\beta)<1\), including \(411/500\), periods at least three |
| (7)–(14), (27), (32), (33) | Joint visit penalty, conditional spatial Haar means, nonbacktracking sum in \(q_*\) | Unbounded at every \(0<\beta\le19/20\), even spatial periods at least four. (32) uses \(d\ge 2^{16}\) |
| (15)–(23), (28) | Positive one-layer expansion, counting marked words, radial integral bounds and trace Hölder | No upper size limit at finite positive \(\beta\), including \(r_{\rm phys}L^k\) with the family's own \(\beta_k\) |
| (29)–(31) and improved (23) | Marginal local-time integrals, random walk tails, disjoint marked segments and a union bound | In particular \(d=\exp[(3\pi^2/11+o(1))\beta]\). The absolute error estimate has a volume factor, with the range and choices in §11 |
| (24)–(26) and the last proof of §11 | Lower count on the proposed absolute upper bound | Same exponential sides, including after the indicated segment and length restrictions |

There is no free seam replacement. The projections use commuting symmetries of the exact transfer. The noncontractible terms are charged to the same untwisted partition function, and the list truncation pays the error in (22)–(23). No effective action was assumed to be a Wilson weight at a renormalized coupling.

**ARGUED · first unproved step.** For one admissible common SA choice with the quantifiers of §7 and the fixed-observable witnesses in `lean/gapchain/GapChain/Stage0.lean` lines 298–326, take an even fixed \(r_{\rm phys}\ge2\), \(D=r_{\rm phys} L^k\) and the four retained matrices of §11. Exhibit such a choice and infinitely many \(k\) with
\[
 \Phi_{\mathcal A}(D;\beta_k)\ \le\
  \frac1{100}-30D[-\log(1-\epsilon_D)]                      \tag{34}
\]
using either explicit (23) or its improved error. This is the original full seed up to a proved vanishing additive loss, with a sufficient margin in the indicated direction. I have no bound forcing the retained quantity below this threshold. In the separate one-cube route, we still need both a bound on the middle-length odd parity in (20) and the neutral excited sum in §12. Neither the short-segment estimate nor the local random walk limit supplies the long-range sign information. In particular the loss of the absolute argument (24) cannot be used as evidence against the seed.

**ARGUED · checks to prioritize.** The most consequential places to rederive are the shared-radius lowering in (7), the order of spatial averaging and absolute values in (12), and the allowance for either direction of a marked segment in (28). The two derivations in §§3, 7–8 and §10 use different ways of counting contractions. They are by the same author. No second-provider check, full Lean proof of the analysis, continuity of a phase, continuum gap, or disproof of the requested estimate is reported.

RESULT: PROVED in the written argument, pending review, (13), (27), (32), (33) for bare Wilson SU(2) through β = 19/20 and the cutoff-dependent full trace truncation (22)–(23), (30) on SA. Lean checked only the reported arithmetic. K3 for the absolute winding price (24), even on retained words. First unproved step (34) is the full seed up to a vanishing additive loss. No physical mass gap or counterexample to the seed.
