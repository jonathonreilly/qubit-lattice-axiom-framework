# RE180i. Rényi bounds for every vector in the upper transfer band

23 December 2026 UTC. OpenAI Codex. Working proof for the ordinary isotropic pure SU(2) Wilson transfer of [PS167i §1](projection167i.md) with Haar probability, half trace and $\beta>0$. Take the **axial** frame. The estimate uses whole arcs of the actual row without measuring their junctions. Compare the entropy arguments of [TC136 §2](tensor136.md) and [JA166i](joint166i.md).

## 1. Estimate

At spectator periods at least four with product $B$, put $b_*=\log(2+\beta)$. Use $n=w+r$, $w,r\ge4$ integers, and bulk-subtracted costs
$$
 H=w A_1(n),\quad U=w A_1(2r),\quad P=P_1(w,r),\quad Q=Q_1(w).
$$
Let $f$ be any real unit vector in the spectral subspace of the one-step transfer $T_n$ for values at least $\|T_n\|\exp(-Be/w)$, $e\ge0$. In particular $e=0$ allows its Perron vector. Divide the row into arcs of lengths $w,r$, including in each arc the spectator array at its starting vertex, as in JA. Write $p_i$ for the positive squared Schmidt coefficients of $f$, counted with multiplicity. Draw index $i$ with probability $p_i$. In nats per spectator site put
$$
 S=-B^{-1}\log p_i,\qquad
 h_q(f)=\frac{\log\mathbb E e^{(1-q)BS}}{(1-q)B},\qquad h_1(f)=\mathbb E S.
$$
Any position of the cut is allowed. There is an absolute constant $C$ such that
$$
 \boxed{\begin{aligned}
 12(H-e)-2Q-6U-Cb_*
   &\le h_{12/11}(f)\le h_1(f)\le h_{3/4}(f)
       \le [2Q+6P-12H+15e]/5+Cb_*,\\
 12H+\tfrac56[h_{3/4}(f)-h_{12/11}(f)]
   &\le 2Q+P+5U+\tfrac{25}2 e+Cb_* .
 \end{aligned}}                                                       \tag{1}
$$
The first lower bound can use $\log(1+\beta)$ in the error. The second line keeps a nonnegative term left out of [MT169i (3)](moment169i.md). The price for keeping the full pin variables here is a constant per spectator site even at small coupling. At zero band width this improves that estimate when the Rényi difference dominates this price.

## 2. Two tests at fixed rank

Use $d$ independent copies and $L=dB$. Write $f_1$ for the bulk free energy per site in PS, and set
$$
          R=(e^{-Bwn f_1}T_n^w)^{\otimes d},\qquad \|R\|=e^{LH}.
$$
For every real row test $g$,
$$
   \langle g,Rg\rangle\ge e^{L(H-e)}|\langle f^{\otimes d},g\rangle|^2. \tag{2}
$$
Indeed the projection onto the product of the spectral subspaces dominates this rank-one projection, and $R$ is positive. The reading $S$ on the product, with $L$ replacing $B$, is the mean of $d$ independent readings.

Suppose $g$ has matrix rank at most $k$ across the full arcs. After fixing the two pin tuples $\xi$, its section has rank at most $k$ almost everywhere, by evaluating each factor in a finite-rank expansion. Set $a_\xi=\|g_\xi\|_2$ in Hilbert–Schmidt norm. Pair two such ends in [US169i §§1–2](unequal169i.md), splitting section singular values by square roots. With bulks removed the square matrix $X$ and rectangle matrix $Y$ obey
$$
 \begin{aligned}
 \|X\|_2&\le e^{L(Q/6+Cb_*)} k^{1/12}(a_\xi a_{\xi'})^{1/2},\\
 \|Y\|_2&\le e^{L(U/2+Cb_*)}(a_\xi a_{\xi'})^{1/2}.
 \end{aligned}
$$
These are MT §3 and the periodic alternative of US (2), using only PS and the fourth moment of [AT168i](angular168i.md). Their pin costs here can use $b=\log(1+\beta)$. Cauchy and integration give
$$
     \langle g,Rg\rangle\le e^{L(Q/6+U/2+Cb)} k^{1/12}\|g\|_2^2 .      \tag{3}
$$

For a second test take one product of normalized real basis functions on the pin variables times an interior matrix $G$, with rank at most $k$, Hilbert–Schmidt norm at most $\sqrt\gamma$ and operator norm at most $v$. Denote this full test by $g_J$, indexing the pin product by $J$. Keep the pin functions outside the matrix pairing. The same $X$ estimate for $G$ costs $e^{L(Q/6+Cb)} k^{1/12}\sqrt\gamma$. The open estimate for $Y$ costs $e^{LP/2}v$, since the two column operator norms are at most $\sqrt v$. Each absolute pin function integrates to at most one, so
$$
       \langle g_J,Rg_J\rangle
          \le e^{L(Q/6+P/2+Cb)} k^{1/12}\sqrt\gamma\,v .              \tag{4}
$$
An operator norm bound on the whole $g$ need not survive point evaluation of the pins. We use (4) on integrated coefficients only.

## 3. Sum the pin frequencies

Take orthonormal real harmonics on the unit three-sphere for every pin link. At degree $j$ there are $(j+1)^2$ and $1-\Delta$ has eigenvalue $(j+1)^2$ by the homogeneous harmonic decomposition. There are $4L$ pin links at one end, two spectator directions at each junction. Write $D_J=\prod_\ell(1+j_\ell)^{40}$. The second estimate for (4)'s test is
$$
      \langle g_J,Rg_J\rangle \le e^{L(H+Cb_*)}\gamma D_J^{-1}.         \tag{5}
$$
To see this, on just the input pins apply $\prod_\ell(1-\Delta_\ell)^{20}$ to the full kernel of $R$. Its absolute value is bounded pointwise by $e^{CLb_*}$ times the original positive kernel. Before internal integration, each pin occurs in at most a fixed number of plaquette weights including the tangential half weights. Use a fixed frame of invariant unit derivatives for the Laplacian. Every weight is a scalar exponential with exponent a constant plus a multiple of a half trace. Derivatives up to order 160 of the half trace are uniformly bounded on the compact product. Each face has at most four differentiated links, so the differentiated exponential divided by itself costs at most $C(1+\beta)^{160}$ on that face. Each derivative has a bounded number of choices of incident face in the product rule. Only $O(L)$ faces are touched. This gives the asserted pointwise bound, including the product-rule count, and justifies integration through the derivatives. The positive path representation includes the temporal integrals for the gauge projection. Integrate by parts onto the kernel from the pin product, then pair absolute values using the full operator norm to obtain (5).

For general $g$ with rank $\le k$, operator norm $\le v$, $\|g\|_2^2=\gamma$, expand in the pin basis. Each coefficient $G$ is obtained by unit contractions on the two sides separately. Thus all three bounds used in (4) hold. Interpolate the scalar bounds (4),(5) with weights $4/5,1/5$, then sum in the seminorm of $R$ using
$$
       \sum_J D_J^{-1/10}
       =\left(\sum_{j\ge0}(1+j)^2(1+j)^{-4}\right)^{4L}.
$$
This is $\exp(O(L))$. The expansion converges in the original second norm and hence in the seminorm. Squaring gives
$$
 \langle g,Rg\rangle\le e^{L[(4/5)(Q/6+P/2)+H/5+Cb_*]}
          (k^{1/12}\sqrt\gamma\,v)^{4/5}\gamma^{1/5}.                  \tag{6}
$$
There is no dimension factor from the two arc interiors.

## 4. Retain the actual probability

Let $g$ retain a specified range of the Schmidt expansion of $f^{\otimes d}$ without renormalization. Then $\langle f^{\otimes d},g\rangle=\|g\|_2^2=\gamma$, the probability of that range. For $S\le t$ the rank is at most $\gamma e^{Lt}$. Substitute in (2),(3). For $t\le S<t+1/L$ the rank is at most $\gamma e^{Lt+1}$ and $v\le e^{-Lt/2}$. Use (2),(6). For positive $\gamma$ the remaining left powers are respectively $2-13/12=11/12$ and $2-2/3=4/3$. Hence, with
$$
     l=12(H-e)-2Q-6U,\qquad u=(2Q+6P-12H+15e)/5 ,
$$
we have the following finite-size tails, also true at zero probability:
$$
 \boxed{\begin{aligned}
   \Pr(S\le t)&\le \exp[L((t-l)/11+Cb)],\\
   \Pr(S\ge t)&\le C\exp[L((u-t)/4+Cb_*)].
 \end{aligned}}                                                       \tag{7}
$$
For the second sum the consecutive bands starting at $t$, with ratio $e^{-1/4}$ in the upper. These bounds hold at every copy number and all real $t$.

For $0<\lambda<1/11$ integrate the lower tail around $l-C'b$ to bound $\mathbb E\exp[-\lambda L(S-l+C'b)]$ by $1+\lambda/(1/11-\lambda)$ with $C'$ sufficiently large. The upper tail analog about $u+C'b_*$ for $0<\lambda<1/4$ has bound $1+C\lambda/(1/4-\lambda)$. Take $d$th roots using independence and send $d$ to infinity. Then send the two $\lambda$ to the endpoints by monotone convergence on the unshifted positive moment and bounded convergence on the negative moment. This proves the outer bounds in (1). Convexity of the log moment gives the ordering. Eliminate the two common heat terms to get the second line.

## 5. Consequence at the heat power

At the optimizer $u_0$ of [SH170i (5)](heat170i.md) take $r=\lfloor u_0 w\rfloor$, $a=1-p$ as there. At fixed $\beta$, fixed spectators or spectators first, for all the above vectors with $e=o(w^a)$,
$$
 \boxed{\qquad h_q(f)=(2/a-1)\Gamma_1 r^a+o(w^a)
                      \qquad (3/4\le q\le12/11).\qquad}              \tag{8}
$$
Indeed [SC170i §1](signed170i.md) proves $2Q+P+5U-12H=o(w^a)$ and $P-U=(2/a-1)\Gamma_1 r^a+o(w^a)$ at this aspect. The two endpoints of (1) therefore agree to the required accuracy, uniformly in cut location and band vector. In the spectator-first case take upper and lower limits at each size with a common band allowance. Formula (7) also gives exponentially small weight in $Bw^a$ outside any fixed positive tolerance on that scale. No lower on $\Gamma_1$ follows.

Even away from this aspect $h_{3/4}\le C(b_* n^a+e)$ at $w\ge r$, $r/n$ bounded below, by SH, [PS (3)](projection167i.md) and the uniform iteration for $Q$ in SC §1. A flat list of $\lceil e^{B(P-U)_+}\rceil$ probabilities can have the value (8) to leading order throughout this interval. Such a list puts no restriction on how many different transfer energies are present. A positive lower bound on the Rényi difference has not been proved. Neither the thermal exponential nor a continuum spectral claim follows from these estimates.
