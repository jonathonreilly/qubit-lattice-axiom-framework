# AT181i. A required corner in the angular log moment at order four

23 December 2026 UTC. OpenAI Codex. Working proof on [SH170i](heat170i.md), [SC170i §1](signed170i.md), [MT169i §3](moment169i.md) and [RW180i](window180i.md). This tests a different spectrum from [MP180i](purity180i.md)'s one-side marginal. The two cuts below use **one and the same** positive operator at each size. The positive heat coefficient is a hypothesis for the test.

## 1. Claim

Use the isotropic four-dimensional pure Wilson SU(2) action, probability Haar, half trace, fixed $\beta>0$. Work in the two frames of [DC167i §1](corner167i.md), with spectator product $B$ as in RW. Take fixed spectators, or both to infinity first, then large squares of side $m$ admitting the previous turn. Suppose the larger of the two SH coefficients $\Gamma_h$ is positive and use that frame $h$. Put
$$
 W=\Gamma_h(hm)^a,\quad a=1-p,\quad g=2^{a/2},\quad c=2/a,\quad
 q=(1+c)/(2(2^a-1)),\quad
 d=(c-1)u^a,\quad z=3(1+c)/4-q/2 ,
$$
where $u$ is SH (5)'s minimizing ratio. Thus $0.8390<d<0.8391$ and $1.4341<z<1.4342$. Let $C_\omega$ be the angular kernel of [AT168i §1](angular168i.md) at the three pins $\omega=(s,l,t)$ with the off-diagonal pin duplicated, divided by its bulk. Integrate the three independent pin arrays over probability Haar **before taking powers** to obtain $C_*$. The side list spaces away from the pins are the same for every $\omega$. Define
$$
 M_m(v)=(BW)^{-1}\log\operatorname{Tr} C_*^v,\qquad v>1 .
$$
Then
$$
 \boxed{\begin{aligned}
 M_m(4)&\longrightarrow 2q,\\
 \liminf\,[M_m(4+t)-2q]&\ge t(q/2-d/4) &&(t>0),\\
 \liminf\,[M_m(4-t)-2q]&\ge -t(q/2-z/4) &&(0<t<3).
 \end{aligned}}                                                     \tag{1}
$$
In the spectator-first statement use iterated upper and lower limits. In particular every locally uniform limiting log moment has a jump of at least $(z-d)/4>0.1487$ in its derivative at four. Such subsequential limits exist along simultaneous choices realizing the stated input asymptotics. Convexity, the first trace upper and the lower estimates below bound the functions locally on $1<v<\infty$ and give equicontinuity on compact subintervals. The claim does not interchange the size limit and differentiation.

The proof also shows that the fourth-power weights of $C_*$ need two separate ranges of ranks. With natural logs divided by $BW$, one window can be arbitrarily close to $d$ and the other lies between $z$ and $2q(g-1)<1.535$ up to arbitrarily small enlargements. Each must have log fourth mass $2q+o(1)$ on this scale. Their probabilities after normalization can still tend to zero.

## 2. Moving a rank test to the same operator

Write $Q=Q_h(m)=qW+o(W)$ for the log supremum first trace per $B$. Uniformly,
$$
 B^{-1}\log\|C_\omega\|_4\le Q/2+O_\beta(1),\qquad
 B^{-1}\log\|C_\omega\|_2^2\le Q_{\bar h}(jm)+O_\beta(1)\le (qg+o(1))W .
$$
Use AT (1) for both, enlarging the second upper by $O_\beta(1)$ when comparing pins on the turned square. The estimate for the other frame uses our choice of coefficient. Both norm uppers survive averaging by the triangle inequality. Here $j=1,2$ in the axial and diagonal starting frames, respectively.

For any finite orthogonal projection $P$ let $F(\omega)=\operatorname{Tr}P C_\omega\ge0$. For $0<\delta<1$,
$$
 \sup_\omega F(\omega)
 \le \exp[B(\delta Q+C_{\beta,\delta})]
                        \left(\int F\right)^{1-\delta}.               \tag{2}
$$
Indeed there are $6B$ pin links. Write $C_\omega=H_\omega H_\omega^*$ using the triangle Gram of AT with half the bulk removed on each factor. In this realization the triangle variables on the shared side and the diagonal exclude the pinned endpoints. Split the endpoint weights symmetrically. For any subset of the pin links apply $(1-\Delta)^k$ on each of those links to $F$. The absolute result is at most $\exp[B(Q+C_{\beta,k})]$. To see this, expand derivatives on the two triangle factors before contraction with $P$. Each differentiated path weight on a triangle is bounded in absolute value by the original positive integrand times $\exp(C_{\beta,k} B)$. There are boundedly many incident factors per link, derivatives up to bounded order per face and at most that exponential number of product-rule terms. The split Gaussian features involve active links only. The pins are spectator links. Cauchy on the two Hilbert–Schmidt factors, with $\|P\|\le1$, costs just the original squared triangle norm $\operatorname{Tr} C_\omega$. There is no rank factor.

Use the product harmonics of [RE180i §3](row180i.md), writing $D=\prod(1+j_i)$ for the degree list. Each basis function is bounded by $D$ by rotational invariance of the sum of squares within each degree. Each coefficient is bounded by $D\int F$ by positivity, and also by $D^{-2k}\exp[B(Q+C_{\beta,k})]$ by integration by parts. Interpolate with weights $1-\delta,\delta$, multiply by $D$ at evaluation and count $D^2$ functions per degree list. Choosing $2k\delta>6$ gives absolute summability with cost $\exp(O_{\beta,\delta}(B))$, proving (2).

Consequently a rank at most $\exp[BW(s+o(1))]$ with
$$
      (BW)^{-1}\log\operatorname{Tr}P C_\omega
                        \ge q/2+3s/4-o(1)                            \tag{3}
$$
at even one pin choice forces the same lower for the sum of the largest that many eigenvalues of $C_*$. Fix the projection when applying (2), then send $\delta$ to zero after the size limits. The maximum projected trace is the sum of the leading eigenvalues by expansion in their eigenbasis. The argument applies along subsequences with convergent rank exponents and with any pin orientations carried back by their list isometries.

## 3. The small ranks from the unequal cylinder

Take $r=\lfloor um\rfloor$, $P_0=P_h(m,r)$, $U=m A_h(2r)$ and $H=m A_h(m+r)$. By SC (1) and SH (5),
$$
       (P_0-U)/W\to d,\qquad 12H=2Q+P_0+5U+o(W).
$$
We detail where a rank constraint enters. For $s>0$ let $L(s)$ be $1/B$ times the log supremum over pins of the second norm of the first $\lfloor e^{Bs}\rfloor$ angular eigenvalues. At each end of the cylinder split the normalized section as in [US169i §§1–2](unequal169i.md), using threshold $e^{-Bs/2}$. The upper part has rank at most $e^{Bs}$. For that part replace the angular fourth moment in [ES168i (2)](split168i.md) by $e^{B L(s)}$. Indeed the test $VV^*$ there has second norm at most one and support of that rank, so this follows by the trace pairing and spectral truncation. Thus the bulk-subtracted wide matrix has first norm at most $e^{B L(s)}$ and fourth norm at most $e^{O_\beta(B)}$ by [PS167i (4)](projection167i.md). Interpolation and the periodic bound on the narrow matrix cost at most $L(s)/3+U/2+O_\beta(1)$ for the log pairing per $B$.

For the lower bands between $e^{-B(s+j/B)/2}$ and $e^{-B(s+(j+1)/B)/2}$, $j=0,1,\ldots$, keep MT's fourth moment and the open bound on the narrower matrix. The log pairing per $B$ costs at most
$$
        Q/6+s/12+(P_0-s)/2+(1-5j)/(12B)+O_\beta(1).
$$
These bounds multiply the original section norms before integrating the pins. Sum square roots by the seminorm of the full positive transfer, as in US. The geometric sum and the two-term bound cost $O(1/B)$ in the log per $B$. Hence
$$
 H\le\max\{L(s)/3+U/2,\ Q/6+s/12+(P_0-s)/2\}+O_\beta(1).
$$
Choose $s=P_0-U+\varepsilon W$ for fixed $\varepsilon>0$. The second entry loses $5\varepsilon W/12+o(W)$. Thus $L(s)\ge Q/2+(P_0-U)/4-o(W)$. Choose pins approaching this supremum. On the retained eigenvalues, first norm is at least the cube of the second norm divided by the square of the fourth norm. The rank exponent in (3) is now $s/W$, tending to $d$ as $\varepsilon\downarrow0$, with the lower on its right side up to $3\varepsilon/4+o(1)$. Equivalently take a diagonal sequence of vanishing tolerances slower than the input errors. This selection works along every subsequence of sizes.

## 4. The large ranks from the doubled square

Use one copy in RW (4)–(5). In the positive integrand giving the doubled angular trace, keep the two windows there at tolerance $\varepsilon>0$. Their integral has log per $B$ at least $Q+P_h(2m,m)/2-o(W)$ by SC and RW. Choose pins attaining at least half this value in the original, unlogged units. By the first bound of RW (2), and the unrestricted fourth upper on either leg, the retained eigenvalues on each leg have fourth trace at least $\exp[B(2Q-o(W))]$. In particular one $C_\omega$ has such fourth mass on ranks with scaled logs between $z-\varepsilon$ and $s_{\max}+\varepsilon$ of RW.

Partition that interval into fixed bins of width at most $\varepsilon$. At least one bin retains the exponent. For a bin $[v,v+\varepsilon]$, monotonicity and the unrestricted fourth upper bound every eigenvalue there by $\exp[BW(q/2-v/4+o(1))]$. Divide the fourth sum by the cube of this maximum to get a lower on the first sum. Sending the tolerance to zero and extracting a convergent subsequence of bin endpoints gives (3) at some $s\ge z$. The second norm upper of §2 forces $s\le 2q(g-1)$ by Cauchy. This refines the upper endpoint $1.5449$ in the earlier test. We do not need the small-rank and large-rank pin tuples to agree.

## 5. Reading the corner

For either $s$ from §§3–4 the transferred first sum and Hölder give
$$
       M_m(v)\ge vq/2+(1-v/4)s-o(1),\qquad v>1 .
$$
At four use the common upper of §2. Above four use $d$ and below four use $s\ge z$. This proves (1), since any subsequence violating a lower would admit the same selections. For the rank-window assertion delete ranks below $\exp[BW(s-\eta)]$ for fixed $\eta>0$ in the transferred first sum. Their first sum loses $3\eta/4$ in scaled log by the fourth upper, so the remaining ranks still attain the fourth exponent by Hölder. Take any fixed enlargement of the stated windows.

A narrow distribution at order four with exponential tails outside a single shrinking range would now exclude a nonzero leading coefficient. Ordinary concentration without an exponential bound does not suffice. For example a diagonal matrix with two blocks of $\lfloor e^{Ls}\rfloor$ entries each of size $e^{L(q/2-s/4)}$ for $s=d,z$ has the kink as $L\to\infty$. This example just tests the moment inference. No such construction of Wilson kernels and no proof of differentiability are supplied. Even eliminating this coefficient would leave the physical exponential open. Independent checks requested.
