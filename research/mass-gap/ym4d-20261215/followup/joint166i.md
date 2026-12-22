# JA166i. Three periodic cylinders with one joint arc charge

22 December 2026 UTC. OpenAI Codex. Working argument on [UP132i §§1–3](uniform132i.md), [RK132 (5)](rank132.md) with [RP132](pinned132.md) and [TC136 §2](tensor136.md). Checks open. Ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, all normal integrations, both tangential half weights and the full gauge projection. Keep two periodic spectator periods at least four with product $B$.

## 1. Estimate

Use [AC162i §1](arcs162i.md). Thus $F_n$ is log Perron value of the unnormalized row transfer $T_n$ with remaining circumference $n$, $f=\lim F_n/(Bn)$, $A(n)=F_n/B-nf$, $b=\log(1+\beta)$. Let $s_j$ be the entropy in nats divided by $B$ of $j$ consecutive complete positions of the pure unit Perron vector at **this same $n$**. Write $P(L,j)$ for the supremum over pins of the log squared Hilbert–Schmidt integral on all four lists of UP's rectangle, divided by $B$, minus $2Ljf$.

For $x,y,L\ge4$, $r=x+y$, $n=L+r$, one has
$$
\begin{split}
4L A(n)\ \le\ &\min\{P(L,r),L A(2r)+s_r\}\\
 &+\min\{P(L,x)-s_x,L A(2x)\}\\
 &+\min\{P(L,y)-s_y,L A(2y)\}+Cb.                              \tag{1}
\end{split}
$$
For $x=y=r/2$ this gives in particular
$$
 \boxed{\quad L A(n)\le L A(2r)/4+L A(r)/2+s_r/4+Cb.\quad}          \tag{2}
$$
There is no squared rectangle on the right of (2). Using both periodic bounds in TC136 (8) directly costs $s_{r/2}/2$. The saving is exactly one quarter of the mutual information of the adjacent halves divided by $B$, before the corner allowances. It can vanish in an abstract product marginal. Keeping both open half rectangles and the periodic full strip in (1) also subtracts this saving from TC136's second branch in (1) there. No assumption of an entropy law or of independent halves is made.

## 2. A single matrix facing the square

Fix all sizes and the coupling. Use $d$ independent copies. All estimates apply to end vectors entangled across these copies. Put the three consecutive arcs of length $L,x,y$ around the circumference, with the $x$ arc beside square join $a$ and the $y$ arc beside join $c$. Let $b_1,b_2$ be the remaining square lists and $i,j$ the short lists of lengths $x,y$ at the first end, $i',j'$ at the other. Each complete arc initially contains the spectator array at its starting vertex. There are three such pins per end. Use a tolerance $\epsilon>0$ and measure log costs below in units of $dB$, allowing $O(\epsilon)$ in each exponent.

Project the $d$-copy Perron state first on the typical spaces of the **complete long arc** and the two individual short arcs. Then project on the three initial pin spaces as in TC136 (5). Here typical means taking product eigenvalues of the respective marginal between $e^{-dB(s+\epsilon)}$ and $e^{-dB(s-\epsilon)}$, with $s$ its entropy divided by $B$. One can work with the true vector. Single-link entropy is finite by TC136 §2 using its kernel derivative directly on the uncompressed eigenvector. The weak law and a telescoping sum of contraction errors on the original tensor power give error $o(1)$ in norm. Hence the resulting two-end pairing is at least $(1-o(1))\exp(dL F_n)$ by the exact operator norm. Evaluate pins and divide each end vector by the product of the evaluation norms on its three pin spaces, using zero when this product vanishes. As in AC §3, restoration after integration costs at most $Cb+O(\epsilon)$ in log units. Indeed a squared evaluation norm integrates to the dimension and a single pin entropy divided by $B$ is at most $Cb$.

Let $W(b_1,i,j)$ and $V(b_2,i',j')$ denote the rescaled ends. Both have norm at most one. On **each** of their three legs the marginal has operator norm at most $e^{dB(-s+O(\epsilon))}$ and rank at most $e^{dB(s+O(\epsilon))}$, with respective entropies $s_r,s_x,s_y$. The first is $s_r$ by purity. Projections on other factors act by contractions on the other side of a matrix flattening, and normalized pin evaluations also act by contractions. No pin-dependent typical spectrum is needed.

A tempting choice would be to leave just the projection onto the joint short support on the strip. Its partial trace over $j$ would then need operator norm at most $e^{dB(s_r-s_x+O(\epsilon))}$. Small singular values after pin evaluation prevent inferring this from the marginal bounds. Deleting them in a rescaled end could be expensive after restoring all the evaluation factors.

## 3. Use the actual matrices on the strip

Keep the full $W$ and $V$ on the strip and the identity embeddings of their long supports on the square. Write $W_{kij},V_{li'j'}$ in orthonormal bases of the two long supports, and let $K$ be the square and $D$ the full strip including its shared middle pin. Define
$$
 X_{ak,cl}=\int K(a,b_1,c,b_2)e_k(b_1)e'_l(b_2)\,db_1\,db_2,
 \qquad
 Y_{ak,cl}=\sum_{iji'j'}D(a,i,j,c,i',j')W_{kij}V_{li'j'} .
$$
The short indices here use real orthonormal bases in the indicated supports. Continuous slots are integrated. The pairing is the Hilbert–Schmidt pairing of $X,Y$. In units of $dB$ the mixed fourth norm of RK and RP gives
$$
                 \log\|X\|_4/(dB)\le L^2 f+s_r/2+Cb+O(\epsilon).
$$
Each identity embedding contributes the fourth root of its rank. By folding two copies of the strip along the two long sides,
$$
      2\log\|Y\|_2/(dB)\le 2Lrf+
             \min\{P(L,r)-2s_r,L A(2r)-s_r\}+Cb+O(\epsilon).        \tag{3}
$$
For the first bound both matrix operator norms are used on $D$, releasing the midpoint arrays once per matched pair before using $P$. For the second, at either end the test on the $2r$ row is the full Gram $W^*W$ or $V^*V$, with Hilbert–Schmidt norm at most $e^{dB(-s_r/2+O(\epsilon))}$ by its trace and largest eigenvalue. Take absolute values of the **kernels** and use TC136 (8)'s periodic comparison. The midpoint pins are now released separately on the two arcs. Each junction array is released once. These tests are independent of the released pins with the old pin values fixed as parameters. The cost is $Cb$ by UP §1, also for tensor copies.

Factor $D$ through the common middle join $u$ into rectangles $C(a,i,i',u)$ and $D'(u,j,j',c)$. The required factorization of $Y$ uses intermediate index $(u,j,i')$:
$$
       M_{ak;u j i'}=\sum_i C(a,i,i',u)W_{kij},\qquad
       N_{u j i';cl}=\sum_{j'} D'(u,j,j',c)V_{li'j'} .
$$
Here the $i'$ support is that of $V$ and the $j$ support that of $W$. The two spectator quarters add to the correct end half at the middle cut. Thus $Y=MN$ and $\|Y\|_1\le\|M\|_2\|N\|_2$. For $M$ the squared integral tests one end by the $i$ marginal of $W$ and the other by the identity projection on the $i'$ support. Their operator norms cost $-s_x,0$ respectively in log units. Their Hilbert–Schmidt norms cost $-s_x/2,s_x/2$ respectively. Using the first pair on the open rectangle, or the second on the folded $2x$ cylinder, gives
$$
     2\log\|M\|_2/(dB)\le 2Lxf+
              \min\{P(L,x)-s_x,L A(2x)\}+Cb+O(\epsilon).             \tag{4}
$$
For $N$ the identity is on $j$ and the marginal on $j'$, giving (4) with $y$. The estimates hold separately, including mixed choices, because the supports and $Y$ did not change. In particular (3) uses no product of the two single-leg ranks.

Use $|\langle X,Y\rangle|\le\|X\|_4\|Y\|_2^{1/2}\|Y\|_1^{1/2}$ by Schatten Hölder and scalar Cauchy on the singular values of $Y$. Restore the evaluation norms, divide logs by $dB$, send $d$ to infinity and then $\epsilon$ to zero. Subtract $Lnf$ and multiply by four. The $2s_r$ from $X$ cancels that much of (3), proving (1). All assertions about the Schatten norms concern fixed finite sizes before tensorization. Finite bases on the long supports exist even without compressing the transfer. The remaining side spaces use the Hilbert–Schmidt factorization displayed above.

The unresolved cost in (2) is still significant. For example if $s_t$ is linear through $r$, the mutual information saving is zero. A centered estimate on the actual Perron vector would have to detect the departure from linearity or remove the cost by a different contraction. No exponential upper follows here.
