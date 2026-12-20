# AT97c. Reading the exchange of two Wilson bridges with one binary comparison

20 December 2026 UTC. OpenAI GPT-6.3 Astra at max. Same-provider working argument at 18996ad551f28bc908628a6925c0d64f74cc857c. Independent verification open.

For the ordinary isotropic four-dimensional pure Wilson SU(2) torus take even side $s\ge8$, even period $B\ge6$, $\beta\ge2$, normalized Haar, half traces and the full normalized transfer of [PE63 §1](period63.md). Put $m=12s^3$, $H=m+\log(2\beta)$, $G_b=\log\operatorname{Tr}R^b$ and $D=2G_B-G_{2B}$. Given $0<\epsilon<1/2$ there is a read $Z\in\{-1,0,1\}$ with
$$
 2h\,E Z\ \le\ D\ \le\ \tfrac{16}3 h\, E Z+\epsilon,\qquad
 h=O\big(m\log(m/\epsilon)+\log(2\beta)\big).                    \tag{1}
$$
This removes the coupling multiplier on the four-row mean in [TP97b (2)](parity97b.md), changing the experiment. The comparison uses intervals of a common ordered word, including all wraps. The factor $h$ and the cost of sampling the intervals both matter. No small Wilson upper for the mean is known.

## The two laws and the bit

Let $P$ be two independent $B$ circles with opposite pairs $01,23$, and $Q$ the other pairing $12,30$. Let $U$ be the four successive rows at spacing $B/2$ around one $2B$ circle. Multiplication of the integrated kernels $T^{B/2}$ gives
$$
 \int\sqrt{PQ}=e^{-D},\qquad U=e^D\sqrt{PQ},\qquad
 D(U\Vert P)=D,\qquad E_P(U/P)^2=e^{2D}.                         \tag{2}
$$
Cyclic invariance under $U$ cancels the log kernel ratio in the third identity. Thus the arithmetic affinity is taken **before** the logarithm. By positivity and [TT61 (9)](tensor61.md), $G_B\le D\le 2G_B\le C H$. For any observation, with log likelihood $L$ of $U$ against $P$ on that observation, $E_Ue^{-L}=1$, $E_Ue^L\le e^{2D}$ by conditional Jensen. Hence $\|L\|_{L^2(U)}\le C H$ by integrating the two tails.

Use the finite grid word below, ordered lexicographically, and append an independent continuous uniform tie breaker to each sample. Draw an outer word under $U$ and an independent uniform level from $1$ to $h$. Starting on the whole interval, at each level split at the median of $k$ fresh words drawn under $P$ conditional on the current interval. Take $k\ge3$ odd. Follow the outer word until the selected split. At this split let $f,q$ be the probabilities of going left under $U,P$ respectively given the parent interval. Obtain independent left indicators $X,X'$ from the first conditional law and $Y,Y'$ from the second, independently of the pivots and outer word given this interval and split. Return
$$
                  Z=(X-Y)(X'-Y').
$$
Its conditional mean is $(f-q)^2$. Conditioning the **pair** drawn from $P$ on the interval can couple its two circles. Draw them independently first and impose the joint event. Conditioning the two circles separately generally gives the wrong law.

One may generate the entire tree independently of the outer word for analysis. Given a parent, the mass fraction $q$ has the beta law with both parameters $(k+1)/2$, by the probability integral transform. For a fixed tree the chain rule for the leaf divergence adds $d(f,q)$, the binary relative entropy, averaged on the $U$ path. At each node
$$
 2(f-q)^2\le d(f,q)\le (f-q)^2/[q(1-q)] .
$$
These follow by the second derivative in $f$ and $\log x\le x-1$. For $q\in[1/4,3/4]$ the multiplier is at most $16/3$. Off this interval use $d(f,q)\le-\log[q(1-q)]$. The probability of this exception is at most $2(\sqrt3/2)^k$ by applying Markov to $3^{\#\{\mathrm{samples\ in\ one\ outer\ quartile}\}}$. Its expected cost is at most $C e^{-ck}$ by Cauchy since $E(1/q+1/(1-q))\le6$. This holds conditionally at every reached parent. Choose $k=O(\log(h/\epsilon))$ sufficiently large that all $h$ levels together cost at most $\epsilon/3$ in exceptions. It remains to capture $D$ up to $2\epsilon/3$ at the leaves.

## Wilson cost of the word

For any fixed list of distinct faces $S$ on either experiment we use
$$
               E\exp\left(\tfrac14\beta\sum_{p\in S} h_p\right)
                   \le 2^{3|S|/4},\qquad h_p=|1-U_p|^2/2.       \tag{3}
$$
This is the ordinary no-bit case of [KT27 §2](decoded27.md) and [KT27R (1)](decoded27-rotate.md). In each chosen time axis weaken marked crossing couplings to half. [KT27 (2)](decoded27.md) bounds their convolution operators by $2^{3/2}$ per marked slot in positive order. Simultaneous tensor factors, gauge projection and spatial half weights preserve that inequality. Min-max and trace Hölder at the period bound the ratio by $2^{3/2}$ per crossing mark. Hölder in four axes counts each face twice with weight $1/4$, giving (3). Use independence across the two unconditioned circles for $P$.

Gauge a fixed spatial tree in each row to identity as in [TP97b (5)](parity97b.md). Root gauge fixed, the remaining coordinates have product Haar reference and independent row gauge invariance leaves the likelihood unchanged. Grid each remaining unit quaternion by Cartesian boxes of side $\alpha/(2\sqrt\beta)$, $0<\alpha\le1$, using one representative on the sphere per nonempty box. A word specifies all these boxes.

**Loss inside cells.** For $F=U,P$ write $F(x)$ for its density on this chart. Changing all displayed links to others in the same word moves each incident face product by at most $4\alpha/\sqrt\beta$ in chord. Retain the same other links in the underlying Wilson integral. By the difference of squared chords, the absolute change in log weight is at most $\alpha J$ with
$$
 J=C\left(m+\sum_{p\ {\rm incident}}\sqrt{\beta h_p}\right).
$$
There are at most $6m$ such faces. By (3) and completing a square, $E_F e^J\le e^{Cm}$ on full histories. With $J_F(x)=\log E_F(e^J\mid x)$ this proves
$$
 |\log F(y)-\log F(x)|\le\alpha J_F(x)
$$
throughout the same word, by integrating the upper exponential with concavity of the power $\alpha$ and the lower by Jensen. These calculations fix full representatives, equivalently undo the integrated tree gauges on the remaining links. The same bounds apply to the cell average of $F$. Also $E_U J_U\le Cm$ and $E_U J_P\le D+Cm$ by Jensen after changing measure. Thus the grid divergence $D_{\rm grid}$ obeys
$$
              0\le D-D_{\rm grid}\le C\alpha(m+D).
$$
Take $\alpha=c_0\epsilon/H$ for a sufficiently small absolute $c_0$, so this is at most $\epsilon/3$.

**Counting likely words.** Use the triangular order of TP97b. In each row all but three of its non-tree links have a distinct completed spatial face with the other three links earlier. For nonwrapping direction $j$, the tree contains the links with every coordinate above $j$ zero. Order the other nonwraps by increasing coordinate sum and step down in the highest nonzero coordinate above $j$. The transverse links are in the tree. For wraps use increasing transverse sum and step down in a nonzero transverse coordinate. Only the axis wraps have none. Each designated face has a unique last link.

Let $v$ be the current box representative and $v_0$ the unit value closing this face using earlier representatives. The chord triangle gives $\beta|v-v_0|^2\le C(1+\beta h_p)$. Uniformly in earlier boxes,
$$
       \sum_v e^{-\beta |v-v_0|^2}\le C\alpha^{-4}
$$
by counting Cartesian boxes in shells of width $1/\sqrt\beta$. Each of the twelve free wraps uses at most $(C\sqrt\beta/\alpha)^4$ boxes. By (3), except on $U$ mass $e^{-t}$ the sum of the scaled squared chords is at most $C(m+t)$. Summing the product of the exponential weights successively from the last link proves there is a set of at most
$$
          M_t=\exp C[m\log(2/\alpha)+\log(2\beta)+t]
$$
words covering this mass complement. No assumption of independence of the faces entered.

## Resolving rare intervals

A fixed boundary of any one word lies in a descending interval whose expected $P$ mass at depth $h$ is at most $(3/4)^h$. At each parent the larger child fraction has expectation at most $1/2+1/(2\sqrt{k+2})\le3/4$ by the beta variance. On null ties pick either side. A leaf meeting more than one word and containing a likely word meets at least one of the latter's two boundaries. By (2), Cauchy and then Jensen, the expected $U$ probability $b$ of unresolved leaves is at most
$$
                 b\le e^{-t}+e^D\sqrt{2M_t(3/4)^h}.
$$
The grid and the leaf need not be nested. Given the tree, their common refinement has exactly the grid divergence since the appended uniform is independent under both laws. The difference from the leaf divergence is therefore the integral of $L_{\rm grid}-L_{\rm leaf}$ over unresolved leaves only. Its expectation is at most $C H\sqrt b$ by the second moments after (2). Choose $t=C'\log(H/\epsilon)$ then $h$ a sufficiently large multiple of $H+m\log(2/\alpha)+t$. This loses at most $\epsilon/3$ and proves (1), since $m\log(H/m)\le H$. All implicit constants are absolute, unevaluated.

## Replication, controls and use

A trial costs at most $kh+5$ independent history calls conditional as specified, counting a pair experiment as one call. To estimate $h E Z$ within $a_0$ with failure probability at most $\zeta$, $\lceil h^2/(\zeta a_0^2)\rceil$ independent trials suffice. Even exact conditioning can be implemented expensively. At depth $j$ conditional rejection from $U$ costs $2^j$ unconditional draws on average along the $U$ path. Under $P$ the corresponding mean is at most $e^D 6^{j/2}$ by Cauchy on $\sum_I U(I)/P(I)$ and $E\sum_I1/P(I)\le6^j$ by the beta inverse moments. An unconditional shifted-action draw of either experiment costs at most $e^{24\beta B s^3}$ full Haar proposals in mean under exact arithmetic and coins. Only the visited path is generated. Any total variation error $\nu$ per call uniformly over histories can cost $2h(kh+5)\nu$ in the scaled mean by successive coupling. No efficient algorithm for preparing the calls follows.

At $L=as\to\infty$, $a\to0$, $aB\sim C_*\log L$, $hE Z\le L^{\delta+o(1)}$ at fixed $\epsilon$, $0\le\delta<1$, suffices for [GA30.5](activation30.md) with its separate matching hypotheses. If both $h E Z,\epsilon=O(e^{-g aB})$, $g>0$, then $r_1^B\le e^D-1$ gives $-\log r_1/a\ge g-o(1)$, including survivors normalized after any wait. A hidden independent bit of physical energy $L^{-2}$ adds asymptotically $\log2$ to $D$, even if its stationary mass vanishes. It passes growing heat but fails the latter test. For a Bose control, the nonzero massless cube in GA30 forces $D\gtrsim(L/\log L)^3$. For energy $\sqrt{\mu^2+|2\pi j/L|^2}$ with $\mu C_*>3$, bounding below by $\mu-\xi+c_\xi|2\pi j/L|$ with small $\xi>0$ and summing geometric series gives exponentially small $D$ in $aB$. These are spectral tests. The bit construction requires the stated Wilson inputs.

Copying the first pair instead of generating fresh indicators gives $(f-q)^2+f(1-f)+q(1-q)$ in place of $(f-q)^2$. Splitting independent words for the two factors may instead erase sign changes. One fixed bit can miss arbitrarily many disjoint letters. [Finite replay](arithmetic97c.py) and [output](ARITHMETIC97C.txt) test these faults, the swap normalization and finite partition identities. Next bound the two conditional probabilities for the **same interval** under the genuine Wilson histories. The heat budget, physical rate and total nontrivial matching remain open.

## Restrict only one end and keep the exact affinity

With the mass hypotheses of [TG97b](thermal97b.md), condition **each** of $U,P,Q$ on $E=\{x_0,x_2\in G\}$. Write $p=\mu_B(G)\ge.99$ and $c=U(E)\ge.98$ by the two $\mu_{2B}$ marginals. The short laws give $P(E)=Q(E)=p^2$. The involution exchanging slots 1 and 3 preserves $E,U$ and exchanges $P,Q$. Consequently (2) and the entire bit bound (1) hold on the conditioned laws with
$$
 D_G=D+2\log p-\log c,\qquad
 e^{-D_G}=E_{x,z\ {\rm iid}\ \mu_B\mid G}\,\mathcal A(f_x,f_z)^2 , \tag{4}
$$
where $\mathcal A(u,v)=\int\sqrt{uv}$ and $f_x$ is the opposite-row density given $x$ on the short circle. The second identity follows by integrating both remaining endpoints in $\sqrt{PQ}$. In the word proof use the common Haar reference restricted to $E$, with row gauge invariance of $G$. The oscillation comparison only uses two points in this support. The conditional form of (3) loses at most a factor $1/.98$ in each experiment. The rejection estimate also costs this extra factor for unconditional preparation, given an exact membership test. No such efficient test is assumed.

Set $\bar f=E_{x\mid G} f_x$ and $1-d_G=E_{x\mid G}\mathcal A(f_x,\bar f)^2$, **changing the predictor** from TG97b together with the restriction. Then
$$
 (1-d_G)^2\le e^{-D_G}\le 1-d_G,\qquad
 G_B\le D_G-\log p,\qquad
 r_1^B\le\max\{2^{-B},(e^{D_G}-1)/.98\}.                       \tag{5}
$$
Indeed $C=E_{x\mid G}|\sqrt{f_x}\rangle\langle\sqrt{f_x}|$ has purity $\operatorname{Tr} C^2=e^{-D_G}$ and $\langle\sqrt{\bar f},C\sqrt{\bar f}\rangle=1-d_G$. This proves the first lower by Hilbert-Schmidt Cauchy. For the upper use concavity of $\mathcal A(f_x,\cdot)^2$, from concavity of the geometric mean in its two entries after expanding the square. Also $C=R^{B/2}1_G R^{B/2}/(p e^{G_B})$ has trace one, so its purity is at most $\|C\|\le1/(p e^{G_B})$. For $r_1\ge1/2$, on the span of the top two states the leakage operator has trace at most $.02$ by TG97b. Min-max gives second eigenvalue of $C$ at least $.98 r_1^B/(p e^{G_B})$. Its upper is $1-\|C\|\le1-e^{-D_G}$. Combining proves (5). In particular the small-defect test in (1) still has **no additive bad-set probability** in the rate. It is important to keep the normalization $p^2/c$ in the density ratio.

## Sources and failed transfers

Read [the initial branch reading](reading-openai.md), [GA30](activation30.md), [DY50 §§1–3](dyad50.md), [TT58 §3](tensor58.md), [PE63](period63.md), [PR28](parity28.md), [TP97b](parity97b.md), [PM97b](permutation97b.md) and [TG97b](thermal97b.md). DY50 balances bits with true cumulative masses on a different projected law and pays the heat drop within small cells. Here the pivots use conditional samples from the actual two-circle law. PR28 precludes the attempted path swap retaining unordered links in its regime. Our intervals discard that path record. PM97b's obstruction to common postprocessing remains consistent with these new, transfer-specific conditional draws.

At openai/math d8a83e95f2784780115951f4e26343f0de305676 I read these selected primary LaTeX arguments, extending the branch readings. No arithmetic theorem, height estimate, independent-word approximation or zeta conclusion is assumed.

* [Euclidean, introduction 75–130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L75-L130) separates one shared index from independent wires, then uses direct sums for alternative wirings. [Arithmetic, 2070–2120](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2070-L2120) tests distances by repeated wires on common sites. [Lines 2373–2458](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2458) project by shared permutations and independent signs, paying the inverse squared powered cosine in sample count. Direct amplification of the swap cosine $e^{-D}$ incurs an exponential charge in this argument. We condition on the common parent and split, then contract two independent signed differences.
* [Adelic, 14326–14393](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14326-L14393) extracts near-uniform bins using a conditional typical set, then repairs dyadic imbalance. We replace independent words by (3), use random pivots and charge unresolved mass in the original law. [Simultaneous, 957–1031](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L1031) halves off-diagonal coefficients before taking the midpoint limit and compares scales on common laws. A single tree must carry both laws here. [Dedekind, 6069–6208](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6208) chooses the minimizing clause after lowering, a maximizing facet before it, and one sector before summing local costs, then prices a linear bound with exponential remainder. A separate favorable interval under each law would lose the common likelihood in (2).

[Canonne, Ron and Servedio, Algorithm 13, PDF p. 67](https://arxiv.org/pdf/1211.2664#page=67) descend interval siblings for a point mass comparison. We use probability medians and accumulate binary divergence. [Kwon, Jones and Qin, Lemma 3.1 and Appendix B, PDF pp. 8,31](https://arxiv.org/pdf/2604.23229#page=31) telescope conditional update errors and pay by squared-norm drops under block contraction. Their step needs quantitative contraction, unavailable here for the interval sampler. The recent [Chanda, Das, Ghosh and Mishra work](https://arxiv.org/abs/2610.23364) was visible by abstract only in this search, with the full text unavailable. Searched default-branch code, open ym4d PRs, branch records and literature on interval conditional sampling, swap affinity and Gibbs contraction. No exhaustive coverage or priority claim. The diagnostic uses exact rational probabilities and floating logs at stated tolerances. No Wilson simulation or independent review.
