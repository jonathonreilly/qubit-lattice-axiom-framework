# PT118. A pinned Wilson row sampled at double period

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensors118, with the round lead's inverse-moment observation in §1. Same-family working arguments. No empirical or framework input, independent or formal verification. The required physical Wilson bound remains open.

## 1. One pinned row and the early log heat

Use [AP118](packing118.md)'s isotropic pure four-dimensional SU(2) Wilson theory, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, all temporal integrations and the full transfer $R$ divided by its actual Perron value. Write $K_j=R^j$, $Z_j=\operatorname{Tr}K_j$, $G_j=\log Z_j$, $\eta_j(x)=K_j(x,x)/Z_j$. Keep the same coupling, $s=m^{12}$, $S=s/m$, $L=2d\sim Cm\log S$ and the separate late test $Z_T\le 2-c$ at $T=4\lfloor m^{3/2}/4\rfloor$. In the finite calculations any even $L\ge4$ works. Choose $n\ge2$ of order $S^{\delta+o(1)}$ with $0\le\delta<281/462$, or $\delta<73/110$ on [RC118](rare118.md).

Take $x$ from the ordinary **$2L$** circle, keep this one spatial row and integrate everything else. Define
$$
 U(x)=\frac{K_{2L}(x,x)}{K_L(x,x) Z_L},
 \qquad
 J_b=E_{\eta_{2L}}\frac{e^b U(x)}{1+e^b U(x)} .
$$
For any $b\in\mathbb R$,
$$
 \boxed{\quad
 \frac{1}{1+\exp(2G_L-G_{2L}-b)}
 \le J_b\le\frac{1}{1+\exp(G_L-b)} .\quad}                   \tag{1}
$$
In particular $G_L=O(n)$ iff some fixed $A>0$ gives $\liminf J_{An}>0$. If $G_L\le Bn$ then $J_{2Bn}\ge1/2$. Conversely $J_{An}\ge c_0>0$ implies $G_L\le An+\log((1-c_0)/c_0)$. At a fixed exponent in AP118 one may absorb a subpower multiplier into the chosen $n$. There is no shift of the tested $L$. The late input and the other AP118 hypotheses remain necessary for its stated use here.

Indeed $0<K_{2L}(x,x)\le K_L(x,x)$ since the eigenvalues of $R$ lie in $[0,1]$. At integer times this follows also from contraction applied to $K_{L/2}(x,\cdot)$. Thus $U\le e^{-G_L}$. The other inequality follows from convexity of $v\mapsto (1+e^{-b}v)^{-1}$ and
$$
 E_{\eta_{2L}}U^{-1}=\frac{Z_L^2}{Z_{2L}} .
$$
More precisely, except on $\eta_{2L}$ probability at most $e^{-u}$, $u>0$,
$$
 G_L\le-\log U(x)\le 2G_L-G_{2L}+u,\qquad
 E_{\eta_{2L}}[-\log U]=2G_L-G_{2L}-D(\eta_{2L}\Vert\eta_L).
                                                               \tag{2}
$$
Use Markov and the identity $U=e^{G_{2L}-2G_L}\eta_{2L}/\eta_L$. In particular a fixed positive fraction of pins with $-\log U\le An$ is enough, and is necessary with some $A$ if $G_L=O(n)$. This remains a statement about the weights of the Wilson paths. No assignment is exposed at a microscopic junction as in [GP117 (4)](tensor117plus.md).

**Sampling.** Given the pin, normalize jointly over a choice with prior odds $e^b$ of one $2L$ path from $x$ to $x$ versus the product of a pinned $L$ path from $x$ to $x$ and a free $L$ circle. Use the unnormalized Wilson densities throughout. The total numbers of transfer steps are equal, so the unknown Perron factors cancel exactly. The first choice's indicator has expectation $J_b$ after averaging over the pin. Integrating the middle row of the long choice gives $K_{2L}(x,x)=\int K_L(x,y)^2\,dy$. Only the second choice has an independent free circle. The law on choices would be wrong if the two field ensembles were normalized separately before the choice. Compare [BS113 (1)](swaps113.md), where the entire free wiring is switched.

The mean of $N$ independent such indicators has variance at most $1/(4N)$. At fixed margin, accuracy $\epsilon$ and failure probability $\alpha$ one can use $\lceil1/(4\alpha\epsilon^2)\rceil$ trials. This counts exact outer and inner draws. A crude rejection implementation uses the prior choice and independent product Haar on the unpinned links, accepting with the Boltzmann weight. There are $12Ls^3$ plaquettes counting the two branches separately within the split choice, each costing at most $2\beta$. The expected proposals per exact draw, including the outer draw when sampled separately, are bounded by $e^{24\beta Ls^3}$ **per draw**. This offers no efficient simulation claim. At $k$ independent repetitions the all-success probability is $J_b^k$, giving relative second moment $J_b^{-k}$ for its indicator. Reusing the pin with independent posterior draws instead gives the $k$th moment of the conditional success probability. Copying the bit gives $J_b$.

## 2. Tilt bounds on the original period

Use $p(x,y)=K_{L/2}(x,y)^2/Z_L$, $q=\eta_L\otimes\eta_L$, $r=p/q$, $A_t=E_p r^{-t}$ and $t=1/n$. Thus $A_t=1-W_n/n$ from [TP117](tensor117.md) at zero precision. This is an **opposite** pair, with both arcs of length $L/2$. For $k$ a positive proper divisor of $L$, $J=L/k$, put
$$
 V_k(x)=\frac{1}{Z_L}\left(\frac{K_L(x,x)}{K_{L-k}(x,x)}\right)^J .
$$
For $k\le h\le L-2$,
$$
\begin{split}
 e^{-tG_L}&\ge A_t
 \ge \frac{Z_{(1+t)L}}{Z_L^{1+t}}
 \ge E_{\eta_L} V_k^t,\\
 G_L\ \le\ -n\log A_t
 &\le E_{\eta_L}[-\log V_k]\\
 &\le G_L+\frac{L}{h}
       [G_{L-h}-G_L-D(\eta_L\Vert\eta_{L-h})].
\end{split}                                                     \tag{3}
$$
Indeed $A_{1/2}=\langle\sqrt{\eta_L},K_{L/2}\sqrt{\eta_L}\rangle/\sqrt{Z_L}\le Z_L^{-1/2}$ and $\log A_t$ is convex with $A_0=1$. The second bound is [TB117 (7)](tensor117bridge.md), using the genuine positive transfer. For the third, at each $x$ compare the forward secant of $\log K_j(x,x)$ from $L$ to $(1+t)L$ with the backward secant from $L-k$ to $L$. These are log sums of nonnegative spectral weights times powers of eigenvalues, hence convex. For real $j\ge2$ define the diagonal as $\langle K_1(x,\cdot),R^{j-2}K_1(x,\cdot)\rangle$. It integrates to $Z_j$. The same argument between the two backward secants and Jensen give the last line, using $E_{\eta_L}\log[K_{L-h}(x,x)/K_L(x,x)]=G_{L-h}-G_L-D(\eta_L\Vert\eta_{L-h})$. The forward secant needs no physical fractional-step path.

One has $E_{\eta_L}V_k^t\ge e^{-At}\Pr_{\eta_L}(-\log V_k\le A)$. In particular
$$
 A_t\ \ge\ e^{-b/n} E_{\eta_L}
                     \frac{e^b V_k}{1+e^b V_k} ,                 \tag{4}
$$
since $v/(1+v)\le v^t$ for $v>0$. The assignment compares $J$ pinned $L$ circles to $J$ pinned $(L-k)$ circles and one free $L$ circle. Every pinned path uses the same $x$, with mutually independent interiors conditional on the choice and pin. The free circle has no pin. There are $JL=J(L-k)+L$ steps. Replace $2L$ by $JL$ in the rejection count. The choice $k=1$ works even if $n\gg L$. Taking $k=L/2$ uses just two pinned arcs per choice, at the cost of a shorter comparator. Shells on the two arcs cannot be sampled as independent ordinary circles.

For the **same** $L$, a fixed lower margin in (4) at $b=O(n)$ suffices for (1)'s heat target. In the other direction, let $L'$ be the first even integer at least $L(1+1/\log S)$. If $G_L\le Bn$, then (3) at $L'$, $h=L'-L$, $k=1$ gives $E[-\log V_1]\le O(Bn\log S)$. Increasing $n$ by $\log S$ costs only a subpower. By Markov or Jensen the backward-pin vote or the affinity has a constant margin at this new scale, with the same limiting $C$. At the original $L$ there need be no such implication.

## 3. A failed change of pin law and the slow sector

Take $n\to\infty$, $M=n^2$, $N=\lceil e^{M+n}\rceil$ and a normalized reversible transfer on $N+1$ points. Let $\pi_0=1-e^{-2M}$ and $\pi_i=e^{-2M}/N$ elsewhere, $\psi_i=\sqrt{\pi_i}$, and
$$
 R=\lambda I+(1-\lambda)|\psi\rangle\langle\psi|,\qquad
                 \lambda=e^{-M/L}.
$$
It is strictly positive entrywise, with spectrum $1,\lambda$ of multiplicities $1,N$. The diagonal of $R^j$ is $\pi_i+(1-\pi_i)\lambda^j$. Thus $G_L=n+o(1)$, $Z_{2L}\to1$, and the late heat tends to one for $T/L\to\infty$. On $\eta_L$ the $N$ extra labels have mass tending to one and $U(x)\sim e^{-M-n}$ there. The forward vote at $b=An$ tends to zero for **every** fixed $A$ under this wrong pin law. Under $\eta_{2L}$ it passes for $A>1$. The true opposite pair has probability tending to one on the equal extra labels, with $r(i,i)\sim e^{M+n}$. Thus $A_{1/n}\to0$ as well, by Hölder on the complementary event. This example tests normalized positive transfers outside Wilson theory. A large number of rapidly decaying modes can change the appropriate tilt even in a gapped system.

On an independent stationary two-state reset transfer the mass of the rare state can be arbitrarily small. At physical rate $E$ its factor in $Z_L$ is $1+e^{-LE/m}$ regardless of that mass. A fixed positive rate gives vanishing excess. A collapsing rate $S^{-2}$ gives a factor tending to two even at the late period, defeating the strict late test. For independent free massive oscillators with mass $>3/C$ the momentum sum in [BD117 §3](band117.md) gives $G_L=o(1)$ and likewise at $T$. For a massless Bose gas with the zero mode removed the nonzero shell $0<\|j\|_\infty\le S/(12C\log S)$ has order $(S/\log S)^3$ modes of bounded exponent. Hence (1) and (3) force $J_{An}, A_t\to0$ for the proposed powers. Subject to AP118's other hypotheses, (1)'s positive margin would give the full rate $(3-\delta)/C$ for every fixed physical increment after any wait, with matching first, including hidden local modes of bounded raw second norm. No such margin or interacting continuum identification has been established.

## 4. A separate, weaker shell test on the old inputs

On [RS117](surfaces117.md)'s original CR116 and PA116 premises, fix a single prescribed shell for each box and one fixed positive integer physical delay per box. Use its reflected joint law $P$, marginal $\mu$, likelihood $r=dP/d\mu^2$. For fixed integer $k\ge1$, $0<a<2\kappa$, set
$$
 h_z(x)=E_{Y\mid x}\left[\left(\frac{r(x,Y)}{z+r(x,Y)}\right)^2\right],
 \qquad \Psi_k=\sup_{z\ge S^a} z E_\mu h_z^k .
$$
If $\Psi_k\to0$ for each box then $g\ge G_\kappa$. Indeed for any event $D$ of probability $0<q\le S^{-2\kappa}$ with $b=P(D,D)/q>2S^{a-2\kappa}$ take $z=b/(2q)$. The region $r\le z$ contributes at most $zq^2=bq/2$. Thus $E[1_D h_z]\ge bq/8$, so
$$
                    \Psi_k\ge b^{k+1}/(2\cdot 8^k).               \tag{5}
$$
This contradicts RS117 (5) at that one delay if $g<G_\kappa$. Measure $h_z^k$ by $k$ independent continuations at the same first pin and two independent joined-versus-split assignment votes at each resulting pair, with prior odds $1/z$ as in TP117 (3). The product indicator estimates $E_\mu h_z^k$. Multiplication by $z$ gives variance at most $z^2 E_\mu h_z^k$ for a fixed $z$, potentially large. No control of a continuum supremum follows from a fixed number of samples.

For comparison with [round 117 §2](sources117-slow.md) one must leave slack in the cutoff. If $\eta=\sup_{z\ge S^{a'}}zP(r>z)\to0$ and $2a'<a$, then for $z\ge S^a$,
$$
 z E h_z^k\le z E h_z\le S^{2a'}/z+2\eta+\eta
$$
by splitting at $S^{a'}$ and $z$ and integrating the tail of the truncated square. To cover arbitrary $a'<a$ take the vote to a fixed power $j$ instead of two with $j(a-a')>a$. The two terms become $S^{ja'}/z^{j-1}$ and $(j/(j-1)+1)\eta$, and $8$ in (5) becomes $2^{j+1}$. Conversely take $k\ge2$ and a uniform $N$-state reset with eigenvalue $\epsilon=N^{-c}$ at that delay, $1/(k+1)<c<1/2$, $N$ growing fast enough that $N\epsilon/2\ge S^a$. The earlier weak tail diverges at $z=N\epsilon/2$. But $h_z\le 2\epsilon\min(1,(2N\epsilon/z)^2)+z^{-2}$, so $\Psi_k=O(N\epsilon^{k+1}+S^{a(1-2k)})\to0$. This improvement is independent of the stronger AP118 route.

## 5. Source readings, checks and next estimate

Reused [the code reading](reading-openai.md) and [TP117 §4](tensor117.md), then read the following steps in the original OpenAI LaTeX at d8a83e95f2784780115951f4e26343f0de305676. These are comparisons of proof methods only. No arithmetic theorem is assumed or audited.

* [Euclidean geometry, width.tex 274–332, 376–399](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L274-L399). For $1+\kappa\le a\le A$ the positive minimum of $v-b$ allows a rational $p>1$ keeping $v-pb>0$. Separate source and destination compaction and padding of the vacant slots preserve prescribed multiplicities. The induction then charges one substitution per amplified batch and slice under a fixed finite menu. Here the equal step counts in (4) include the extra free circle. There is no corresponding discount on independent conditional draws.
* [Arithmetic tensor geometry 3183–3225, 3298–3306](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3183-L3306). Thin positions receive one image for all their occurrences. The two lists of local edges partition the supply on the same expansion. Taking the smaller total therefore retains at most half before degree rounding. Getting a net contraction requires $J'_{\rm s}/(2(1-\delta_0))<1$ and paying for degree restoration. Switching pin laws separately for each occurrence would break the shared expansion in (1) or (4).
* [Adelic comparison 14326–14404](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14326-L14404). Balanced dyadic readings use the same uniform label per position, independent across positions. After discarding atypical pairs the conditional binning error is bounded by the square root of bin count times summed squared masses. Rebalancing and pairwise corrections use dyadic divisibility and the low-rank rule before the four-point estimate. The weighted Wilson row has neither those uniform labels nor a free negligible-mass correction to all tilted statistics, as §3 shows.
* [Simultaneous comparison 4861–4928](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4861-L4928). An additive gate with the specified floor and propagation rule admits exchange of its second input after attaching a difference read. To propagate through parallel chains, the other readings are attached before adjoining a fresh first factor. In (5) the first pin may be shared, but each conditional continuation must be fresh and the two votes need separate fields.
* [Dedekind zeta application 7382–7433, 7453–7484](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7382-L7484). The equality of ideals permits division of the partial numerator, without a recursion on generators. Removing the all-digit carry first leaves the next tensor independent of the data determining the partial carry. The three precision blocks reuse their first circuit design, with independent instances at each position. In (1) the $2L$ outer draw precedes both choices. Its pin retains the common weight. Using a single realized trajectory twice would not realize the product in (4).

Compared Andrew Gelman and Xiao-Li Meng, [Simulating Normalizing Constants, §3.2, pp. 169–170](https://statistics.fas.harvard.edu/sites/g/files/omnuum10116/files/statistics-2/files/xlm_statsci13-2_163-185_1998.pdf#page=7), on Bennett's acceptance ratio and a proposal between two normalized laws. Here the prior is applied to the two unnormalized branches at a given row. Main code and open PR searches for pinned Wilson purity returned no matching result. No priority claimed.

[Finite checks](tensors118.py) use only Python 3 standard arithmetic and elementary functions. They test a nonuniform reset transfer, both pin laws, the tilt and posterior draw costs, and the separated shell exponents. They do not evaluate a Wilson integral. Next bound the integrated loss at a typical $2L$ pin by comparing the **whole** returned middle-row law to $\eta_L$. The exact identity is
$$
 B(x,y)=\frac{K_L(x,y)^2}{K_L(x,x)K_L(y,y)}\le1,\qquad
 U(x)=E_{y\sim\eta_L} B(x,y),\qquad
 \nu_x(dy)=\frac{B(x,y)}{U(x)}\eta_L(dy).
$$
Indeed $B$ is the squared inner product of unit rows of $K_{L/2}$ by the common middle integral. The $2L$-bridge midpoint law $\nu_x$ therefore obeys
$$
 -\log U(x)=D(\nu_x\Vert\eta_L)+E_{\nu_x}[-\log B(x,y)] .
$$
The two charges are nonnegative. An upper $O(n)$ on their sum on a positive fraction of $\eta_{2L}$ pins suffices. Averaging and using (2) gives $2G_L-G_{2L}=2D(\eta_{2L}\Vert\eta_L)+I_{2L}(X_0;X_L)+E[-\log B(X_0,X_L)]$, with the last two quantities on the ordinary $2L$ circle. Discarding just the change of marginal here would undermine precisely the comparison tested in §3.

## 6. Using the existing late circle for the pin

There is a sharper version of (1) requiring only a single pin from the **existing $T$ circle**. For any integer $H>2L$ define
$$
 U_H(x)=\frac{K_H(x,x)}{Z_L K_{H-L}(x,x)},\qquad
 J_b(H)=E_{\eta_H}\frac{e^b U_H(x)}{1+e^b U_H(x)} .
$$
The joined branch keeps the entire $H$ circle through $x$. The split branch uses $H-L$ steps through $x$ and one independent free $L$ circle. Each has $H$ steps. Then
$$
 \frac{1}{1+e^{G_L+\Delta_H-b}}\le J_b(H)\le
 \frac{1}{1+e^{G_L-b}},\qquad
 0\le\Delta_H=G_{H-L}-G_H\le\frac{L}{H-2L}G_L .                \tag{6}
$$
Indeed $0<U_H\le e^{-G_L}$ by the local spectral diagonal and $E_{\eta_H}(1/U_H)=e^{G_L+\Delta_H}$. Repeat Jensen in (1). Compare the secant slopes of $G$ on $[L,H-L]$ and $[H-L,H]$ to get the final bound, using $G_{H-L}\ge0$. Thus at $H=T$ the log odds in (6) are separated by at most $O(m^{-1/2}\log S)G_L$ without the late hypothesis. In particular the prior tilt can use any fixed $A>B$ when $G_L\le Bn$, eventually giving $J_{An}(T)\ge1/2$. There is no need to amplify a small mean by making independent copies of a single realized pin.

With the late hypothesis $G_T\le\log(2-c)$ one may take $H=2T$ instead. Comparing the secant from $T$ gives $\Delta_{2T}\le L G_T/(T-L)=o(1)$ even without an early estimate. Moreover,
$$
 0\le E_{\eta_{2T}}[-\log U_{2T}]-G_L\le\Delta_{2T}.
$$
This follows by the pointwise lower bound and Jensen on $1/U_{2T}$. The same expected upper on the nonnegative excess holds up to the bounded factor $Z_{2T}$ if the pin is sampled from the actual stationary Perron density $\psi^2$, since $\psi^2\le Z_{2T}\eta_{2T}$. Even here the normalized free $L$ partition remains in the comparison. The estimate does not bound it.

## 7. Surface cost for the posterior draws

There is a smaller price in [SC56 §§1–2](cost56.md)'s exact local-operation model, counting independent Haar draws, uniforms, exact evaluations and comparisons at unit cost. Write $V=s^3$, $2L\le H\le s$, $\beta\ge2$. For (1) or (6) one independent pin and one posterior vote take expected work
$$
                       O(H V)\exp(81\beta V).                    \tag{7}
$$
For a given pin, draw two open pieces of $H-L,L$ spatial rows independently, with the first row of the first piece fixed to $x$. Include their full internal weights, owning every spatial plaquette once at its row. Omit the outgoing temporal links at the end of each piece. The two assignments concatenate the pieces cyclically or close each separately. Propose by the desired prior and fresh Haar on the omitted links. Accept on the $6V$ new mixed faces, restarting **both** pieces and the choice on rejection. The product of open-piece partition factors cancels because the pieces are the same in both choices. Mean proposals are at most $e^{12\beta V}$.

For sampling the open pieces and the original circle, SC56's recursion assigns each link to its base vertex and bisects all nonsingleton coordinate intervals, paying the omitted faces by rejection. At a node of longest side $a$ there are at most $24a^3$ such faces by counting two cuts per coordinate, three transverse directions per cut. Along each branch the sum of cubes of nonsingleton longest sides is at most $(27/19)s^3$ by rounding the halvings. Expanding the cost recursion gives $O(HV)\exp((1296/19)\beta V)$ per full set of pieces, uniformly in fixed pins. The cost ratio under fresh restarts uses mean trial work divided by acceptance probability even for correlated work and acceptance. Now $1296/19+12<81$. The tree integration of SC56 §1 also bounds the acceptance of the two-seam Haar step by $I_\beta^{2(V-1)}$, with $I_\beta=\int e^{-\beta(1-\operatorname{Re}q)}dq$ on unit quaternions. Retain just a spatial spanning tree in each seam and integrate from the leaves. Even this improved upper is not an efficiency claim.

For (4) a direct opening of all $J$ circles at once costs many seams. The log odds can instead be estimated with ≤3 seams at a time. For $1\le i\le J$ put
$$
 \theta_i(x)=\log\frac{K_L(x,x) Z_{(i-1)k}}
                            {K_{L-k}(x,x) Z_{ik}},
 \qquad Z_0\text{ here denotes an absent factor of value one}.
$$
Then $\sum_i\theta_i=\log V_k$. Use open pieces of $L-k$ rows starting at $x$, $k$ free rows and, if $i>1$, another $(i-1)k$ free rows. Concatenate the middle piece with the first or the third, leaving the remaining piece closed separately. At $i=1$ the second wiring just closes the first and middle pieces separately. This handles $k=1$ too. A one-step auxiliary circle means exactly the continuous transfer diagonal, with the same spatial row on both sides of its temporal crossing. Its outgoing temporal links are still fresh. All nonsingleton face-count bounds above hold for these pieces. There are at most $9V$ seam faces, giving $|\theta_i|\le18\beta V$ by the common open factors. A vote at offset $u$ has expectation $(1+e^{-\theta_i-u})^{-1}$. Expected work per such vote is $O(LV)\exp(87\beta V)$ since $1296/19+18<87$.

For $0<\epsilon<1$ use [BS113 (2)](swaps113.md)'s unbiased log-odds estimate independently at each step conditional on the pin, with variance $\epsilon^2/J$ per step. This uses $O(J\log(2+\beta V)+J^2/\epsilon^2)$ votes in expectation. The sum has conditional mean $\log V_k$, variance at most $\epsilon^2$. Applying the logistic function after adding $b$ gives absolute conditional bias at most $\epsilon/4$ by its derivative bound. The output is bounded by one. Thus independent outer pins and fresh inner estimates at accuracy below the desired fixed margin suffice in (4). This last construction estimates the posterior mean to chosen tolerance. It makes no claim of a single exact bit with those odds.
