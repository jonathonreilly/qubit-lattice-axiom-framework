# A shrinking exceptional interval and detection of limiting vacua (VM36)

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, match36. Working derivation on the isotropic four-dimensional Wilson SU(2) measure. Same-family exploration only. Sections 1–2 use the finite inequalities of [GA30](activation30.md) and [MC35](matching35.md). The physical heat input and the separate zero-space tests below are open.

## 1. Two directions on the same cylinder

Use the infinite-time Perron law P at spatial side n and spacing a, the physical generator $H=-a^{-1}\log R$ and ordinary $Z_j=\operatorname{Tr}R^j$ of MC35. Write $V$ for the vacuum map of future marks. Let F be a real gauge-invariant future mark bounded by one and fitting widths $w,w,w,d_0$ in links, with $w\ge1$. For an integer $h\ge1$ put
$$
 G=(1-U_0^h)^2F/4,\qquad d=d_0+2h,\qquad v=V(F).
$$
Thus $V(G)=(1-R^h)^2v/4$. Fix an integer $u\ge1$, set $\ell=u+w$, and write
$$
 M=\lfloor n/(100d)\rfloor,\quad N=\lfloor n/(10(w+2\ell))\rfloor,
 \qquad D=4^{-3}\prod_{i=1}^3(1-U_i^\ell)^2 .
$$
Assume $n\ge400d$, $N\ge2$, $2\le r\le M$ even and $1\le t\le u$. There is an absolute $C_0$ such that
$$
 \frac{(3/8)^3}{16}\|(1-R^h)^2R^{t/2}v\|^2
 \le
 \left[\frac{C_0(2+\log Z_{2u})}{N}\right]^{3t/(2u)}
   +\left(\frac{C_0r}{M}\right)^{1/4} Z_{2u}^{1/r}.
 \tag{1}
$$
The first term uses (GA30.2) on G, which permits the long time support. The other term controls **each** off-diagonal pairing in the expansion of $\langle V(DG),R^t V(DG)\rangle$. The diagonal coefficient is $(6/16)^3$ and the sum of the absolute coefficients is at most one.

Here are details of the latter bound. In an axis i where two shifts differ, order their width-w slabs left to right. Their empty gap $s$ is either $\ell-w$ or $2\ell-w$, so $s\ge u$ and $n-2s\ge2u$. The other arc is long enough for both slabs. Reflected Cauchy in this axis gives the geometric mean of the two reflected self-pairings at gap s. For odd s reflect through the link midpoint, equivalently split each transfer power in half in the trace. This is first on an ordinary long time circle and then in P. Each mark after spatial reversal if needed is a temporal second difference with the same d. A time reflection reverses its step, equivalent to translating a positive-step second difference. Arbitrary tangent translations, including the shift by t, do not affect the self-pairings.

For $s\ge u$, the proof of (MC35.1) gives
$$
 |c_s|^{2r}\le Z_{n-2s}(C_0r/M)^{r/2} Z_{2u}.
 \tag{2}
$$
Indeed use exactly the vector with right padding $R^{(n-2w-2s)/2}$ there, and keep the shorter period $n-2s$ in its Gram estimate. For the positive operator B of that proof,
$\operatorname{Tr}(B Q^s)\le\operatorname{Tr}(B Q^u)$ by $0\le Q\le1$. Hilbert–Schmidt Cauchy costs $Z_{2u}$ because $QK=RKR$ has two legs. The paid original-time diagonal in (MC35.2) costs $Z_n$ once, canceling the denominator of $Z_{n-2s}/Z_n$. The original-time placements and their mirrors still have the separations of (MC35.3). This proves (2) without extrapolating the Jensen exponent past one. Monotonicity $Z_{n-2s}\le Z_{2u}$ proves the off-diagonal term of (1). This calculation needs no interchange of the Perron limit with a transverse thermodynamic limit.

## 2. A rate down to inverse powers of physical size

Take $a\downarrow0$, $L=na\to\infty$, and assume along this same sequence
$$
  2au\sim C_*\log L,\quad \log Z_{2u}\le L^{\delta+o(1)},
  \qquad 0\le\delta<1,\quad B_*=1-\delta,\quad m_*=3B_*/C_* .
 \tag{3}
$$
Flat-neutral heat also suffices in (3) by the factor eight of [J9](joint9.md). Fix a physical support bound on F. Uniformly over such bounded marks, for every $0<\gamma<B_*$ and $0<e<m_*$,
$$
 \left\|\mathbf1_{[L^{-\gamma},e]}(H)v\right\|^2
 \le L^{-\kappa+o(1)},\qquad
 \kappa=\frac{B_*-\gamma}{4}\left(1-\frac e{m_*}\right).
 \tag{4}
$$
Take $h=\lceil L^\gamma/a\rceil$, $r=2\lceil 1+\log Z_{2u}\rceil$ and $t/u\to\lambda=(B_*-\gamma)/(6B_*)$. Then $M\gtrsim L^{1-\gamma}$, $N\gtrsim L/\log L$, $Z_{2u}^{1/r}\le\exp(1)$, and (1) costs $L^{-(B_*-\gamma)/4+o(1)}$. On the specified interval $(1-\exp(-ahH))^4\ge(1-\exp(-1))^4$ and the waiting cost to undo $R^t$ is at most $L^{\lambda C_* e/2+o(1)}$. This proves (4). Complex marks follow by the real and imaginary parts. No lower bound on overlaps is used.

Let $\mathcal P=\mathbf1_{[0,L^{-\gamma})}(H)$. In any matched buffered time representation from such marks, for **every** $b=b(a)$ with $ab\to\infty$, $ab=o(L^\gamma)$,
$$
 \langle v,R^b v\rangle=\|\mathcal P v\|^2
       +O(abL^{-\gamma}+L^{-\kappa+o(1)}+\exp(-abe))
       \ \longrightarrow\ \|\mathbf1_{\{0\}}(H_\infty)v_\infty\|^2 .
 \tag{5}
$$
Indeed the error follows by splitting at $L^{-\gamma},e$. For convergence use the same splitting first at each **fixed** positive physical wait and use matching there. Then send that fixed wait to infinity. This also proves exclusion of $(0,m_*)$ by fixed subintervals and positive spectral measures, as in MC35. Equivalently, at each fixed time the remainder above $\mathcal P$ is at most $\exp(-Te)+o(1)$, and $e$ can approach $m_*$. Polarization gives the zero-projection Gram matrix for any finite list. Rounding a positive physical time by $o(1)$ does not affect the fixed-time limit by the contraction buffer argument in [P17](phase17.md). Uniformly integrable raw squares permit clipping in the convergence assertions by contractivity. Equation (4) with its rate uses the stated supremum bound.

## 3. Counting the zero space and preparing one common phase

Fix $0<p<B_*$, choose $\gamma\in(p,B_*)$ and $ab\sim L^p$. On a matched subsequence,
$$
  \dim\ker H_\infty\ \le\ \liminf Z_b .
 \tag{6}
$$
The dimension here is in the entire completion of the generated buffered words. If k independent projections exist, density supplies k local words whose projected Gram matrix is positive definite. By (5) their $\mathcal P$ images are independent eventually. Each direction in this band costs at least $\exp(-abL^{-\gamma})=1-o(1)$ in heat. This proves (6) for each finite k, including the case of unbounded rank. For local words in contractible boxes the right side can use **flat-neutral** heat without the factor eight. One may move each flat seam away from that box by a gauge transformation, and the Perron vector is invariant. Thus all those images and their spectral projections are neutral. No other sector is counted by that version.

Consequently long-period heat with liminf strictly below two gives a simple vacuum in the original unconditioned matched law. For existence it suffices to choose the subsequence realizing the liminf before matching. With the diverging-coupling tuning and explicit D15 and BL27 hypotheses of MC35 §4, include W and its translates. The centered D of (MC35.9) has norm squared q in this limit, so the complement is nonempty. If the long heat remains bounded by $K+o(1)$ for a finite integer K one can instead prepare a nontrivial simple-vacuum phase by conditioning on **one past event of probability bounded away from zero**. A single such preparation works for all further countable extensions of the bounded local readings, as follows.

* Among all further subsequences and convergent countable local families extending these readings, with rational operations as in P17, choose a maximal number k of invariant atoms. This maximum exists in $\{1,\ldots,K\}$. Indeed by MC35 §§2–3 the raw invariant algebra embeds isometrically as the whole zero space, so it has exactly as many atoms as that dimension, with no diffuse part. In any further convergent extension these atoms pull back with unchanged probabilities, and none can split by maximality. Choose an atom A on which the conditional norm in (MC35.9) is positive. Its conditional mean is zero by temporal stationarity.
* In the original raw limit approximate $\mathbf1_A$ in $L^2$ by events $A_j$ on finite cylinders. Take bounded continuous cylinder approximants and threshold between $1/3$ and $2/3$ avoiding all atoms of each scalar law. Translate each approximating cylinder wholly before time $-j$ and place a second copy $A_j^-$ still earlier, separated from the first by an empty time interval of physical length at least two. Both sequences converge to $\mathbf1_A$ in $L^2$ by invariance. For fixed indices their pairwise products converge in the chosen cutoff sequence by the zero boundary probabilities.
* Choose $j=j(a)\to\infty$ so slowly that the probabilities and all pairwise intersections up through this index differ from their limits by at most $1/j$. For $B_a=A_{j(a)}$ on the lattice, $P_a(B_a)\to P(A)>0$ and for every fixed i,
$\lim P_a(B_a\triangle A_i)=P(A\triangle A_i)$. In **any** further convergent joint extension, this comparison first at fixed i, then $i\to\infty$, shows that conditioning on $B_a$ converges on all bounded continuous cylinder tests to conditioning on the same atom. The latter has a simple vacuum and the edge $m_*$ by MC35. A new list lacking joint convergence can always be treated on a further joint subsequence. The choice of the index can also enforce that both placements remain before $-j/2$ with a separating slice at each cutoff.
* In fact the event may use **just the separating slice** X. Write $B_a^-=A_{j(a)}^-$ and $g_a=P_a(B_a\mid X)$. By conditional independence across X, $g_a$ remains the conditional expectation given X and $B_a^-$. Thus
$\mathbb E_a|\mathbf1_{B_a}-g_a|^2\le P_a(B_a\triangle B_a^-)\to0$.
Thresholding $g_a$ at $1/2$ changes the event on a vanishing probability. This gives a common sequence of Wilson preparations from a positive-probability set of remote slice configurations. No common deterministic slice is asserted. The interior Wilson specification is unchanged.

## 4. An alternative that pays no global rank

Use the stationary slice probability $\pi$ and its genuine lag-s pair $J_s(dx\,dy)=\pi(dx)R^s(x,dy)$. For any positive integer s with $as\le L^p$, $0<p<B_*$, let $Y=R^u v$ in the Markov representation. Then $|Y|\le1$. In (1) take $h=s$, $t=u$, the same choice of r, and $M\gtrsim L^{1-p}$. With $\sigma=(B_*-p)/16$,
$$
 {\mathbb E}_{J_s}|Y(x)-Y(y)|^2
 =2\langle Y,(1-R^s)Y\rangle \le L^{-\sigma+o(1)} .
 \tag{7}
$$
Indeed $(1-R^s)^4$ costs at most $L^{-(B_*-p)/4+o(1)}$ in this vector by (1) and $R^{2u}\le R^u$. Use the fourth-root bound for its first moment. For $U=\pi\otimes\pi$, randomize a binary read with success probability $|Y(x)-Y(y)|^2/4$. Under U success has probability $\operatorname{Var}_\pi(Y)/2$. Under $J_s$ it is at most $L^{-\sigma+o(1)}$. Binary relative entropy, or Jensen on the two outcomes, gives
$$
 \frac{\operatorname{Var}_\pi(Y)}2\,(\sigma-o(1))\log L
       \le D(U\|J_s)+\log 2 .
 \tag{8}
$$
Only the relative entropy of this binary outcome is needed on the right in place of the full divergence. Thus $o(\log L)$ for the reverse divergence at one such lag, or just for the indicated tests on each generating word, forces a simple unconditioned vacuum by (5) at $b=2u$. Here a generating list must span densely after the vacuum map, including the products needed for density. Even a very small fixed positive zero weight violates that test. These are stationary endpoints. The squared-kernel thermal law in [LP25](lift25-phase.md) and [L29](lift29.md) has different marginals and is not substituted in (8).

There is also an actual local record with no conditional predictor to evaluate. Fix $0<p<\gamma<B_*$ and average F over $J=\lfloor L^p\rfloor$ times separated by a fixed physical stride longer than its time width. Compare this average A with its forward copy A' shifted by $2J$ strides on **the same field**. Then
$$
 \mathbb E|A-A'|^2\ \lesssim\
     L^{-p}+L^{p-\gamma}+L^{-\kappa+o(1)} .
 \tag{9}
$$
For two copies of F at lag j strides, $j\ge1$, the correlation is $\langle v_{\rm rev},R^{jS-d_0}v_{\rm fwd}\rangle$ for integer stride S, translating F to start at zero and reversing within its slab. By (4) it equals the same constant $\langle v_{\rm rev},\mathcal P v_{\rm fwd}\rangle$ for all $1\le j\le3J$, up to $O(L^{p-\gamma}+L^{-\kappa+o(1)}+\exp[-ae(jS-d_0)])$. Both endpoint words obey (4). The weights of A minus A' sum to zero, so constants cancel. Diagonal terms and the summable remainder cost $O(1/J)$. The same expansion for $\operatorname{Var} A$ gives the limiting centered zero weight, since the constant above tends to the norm squared of the zero projection. Indeed first keep j fixed, take the cutoff limit of the correlation, then let j tend to infinity. The two slab endpoints have the same invariant projection by time reversal acting trivially on the invariant algebra. One can insert fixed small time buffers into the positive gap to apply MC35 to both words. Therefore (8) works also on the pair of scalar averages with exponent $\min(p,\gamma-p,\kappa)$, using two independent copies only for the product of marginals.

## 5. Scope, stress tests and sources

In a simple-vacuum limit obtained above, the spectral theorem gives
$$
 \langle f,e^{-(T+D)H_\infty}f\rangle
 \le e^{-m_*D}\langle f,e^{-TH_\infty}f\rangle
 \quad (f\perp\Omega,\ T\ge0,\ D>0).
$$
This applies throughout the generated completion. At finite cutoff a vanishing absolute error in (4) does **not** give a uniform relative bound at arbitrarily late waits. For example give a visible fast vector squared overlap $L^{-10}$ with an extra mode of energy $L^{-p/2}$. Its extra heat at $L^p$ vanishes, but at sufficiently late waits the ratio approaches $\exp(-DL^{-p/2})$. A completely invisible appended factor tests the independent coverage obligation. A visible static fair sign, approximated by correlation $\exp(-a/L^2)$ per step, contributes one further unit in (6) and reverse cost of order $\log L$ at lag $L^p$. A massless three-dimensional Bose gas without its constant oscillator violates (3) by the mode count in GA30. A visible massless energy density proportional to $E^2$ on $[0,1]$ fails (4) for any fixed positive e and has fixed-increment ratios tending to one. A reverse test for phase persistence alone need not exclude that continuum.

The [finite diagnostic](matching36.py) and [output](MATCHING36.txt) test both transfer orientations, the exact diagonal coefficient, the long-period rank charge, reverse binary read, and controls. No formal or independent verification. The next estimate is (3) on the very same MC35 tuning, together with either long-period neutral heat below two, or sublogarithmic reverse cost for the separated local averages in (9). One must still identify the physical continuum local family and show coverage. None of these tests asserts the full Yang–Mills construction.

Search and interfaces at b5ecd6cef7ef2721b656dc8a714bee13078e74f1 included the goal, part, research record, P17, GA30, MC35, J9, MP29, LP25, L29, LI35 and sources35. Main and open-PR searches for vacuum ultraproduct, mutual information phase selection, cluster decomposition Wilson, translation invariant Gibbs states and diagonal reflection positivity returned no matching Wilson estimate in the inspected results. For comparison, Henning Bostelmann, Claudio D'Antoni and Gerardo Morsella, [On dilation symmetries arising from scaling limits](https://arxiv.org/pdf/0812.4762), equations (2.4)–(2.8) and Corollary 2.4, identify invariant vectors through a central algebra in a relativistic scaling framework. Detlev Buchholz, [Phase Space Properties of Local Observables and Structure of Scaling Limits](https://arxiv.org/pdf/hep-th/9505130), Lemma 4.1, transfers finite packing tests for damped local observables to scaling limits. No relativistic cluster or compactness theorem is imported here. The two-direction calculation uses one Wilson cylinder before any scaling limit.
