# HL268. A stopped prediction test on the full Wilson circle

29 December 2026 UTC. Working argument in the setting of [CM267](common267.md). [Finite controls](hell268.py). Same-family work.

## 1. An absolute upper from one row revealed in blocks

Use the ordinary isotropic SU(2) Wilson transfer $T$, probability Haar, integrated temporal links and both spatial half actions. Put $K=T^{M/2}$, $M$ even. Take a nonnegative multiplication filter $f\le1$ on the first row, possibly $1$, with positive success. Define
$$
 p(x,y)=\frac{f(x)^2 K(x,y)^2}{\operatorname{Tr}(f T^M f)},\qquad
 Z'=\frac{\operatorname{Tr}(f T^M f)}{\|f T^M f\|}.
$$
These are opposite rows on the selected $M$ circle. Positivity of the kernel makes $\sqrt p$ exactly the normalized Hilbert–Schmidt kernel $fK/\|fK\|_2$. For any predictor law $q_X$, with Haar density, put $q=q_X\otimes p_Y$. Then
$$
             \operatorname{Aff}(p,q)\le 1/\sqrt{Z'}.                 \tag{1}
$$
Indeed this affinity is the matrix element between the unit square roots of the two marginals of $q$. The operator norm of the kernel is $1/\sqrt{Z'}$. This uses the entire trace. Complex filters need not give that positive kernel.

Reveal $Y$ first and then a deterministic partition of **all** the links of $X$ in any order. Write $H_i=X_{<i}$. A predictor $q_i(\cdot\mid H_i)$ for each block defines $q_X$ and cannot see $Y$. A rule seeing $H_i,Y$ may stop before block $i$, with $\delta$ the probability under $p$ of ever stopping. Put $d^2=1-\operatorname{Aff}$, half the squared distance in [DP266](patch266.md), and
$$
 B_i=E_p\!\left[1_{\{\text{not stopped through decision }i\}}
           d^2\!\left(p(X_i\mid H_i,Y),q_i(\cdot\mid H_i)\right)\right],
 \qquad c=\prod_{j\ge1}(1-2^{-j})^{-1}<3.47 .
$$
Then
$$
              \boxed{\quad \frac1{\sqrt{Z'}}\ge
               1-\left(\sqrt\delta+\sqrt{c\sum_i B_i}\right)^2 .\quad}   \tag{2}
$$
Consequently on CM267's tuning with $s=2M$, $M/m\to A_0>0$ and its success and interference hypotheses, a strict limiting upper below $1-\sqrt{9/10}$ on the squared parenthesis suffices for [OR263 (1)](orbit263.md). For the unfiltered test one can use (1)–(2) directly. The right side of (2) must be positive before inversion.

**Proof and sources.** We use the conditional substitution in Foster, Han, Qian and Rakhlin, [Online Estimation via Offline Estimation](https://papers.nips.cc/paper_files/paper/2024/file/4b6908c6695009dd84846e273d6c2607-Paper-Conference.pdf#page=28), Lemma F.2, pp. 28–29, especially (23). Their constant is seven. We use the padding and matching proof following T. S. Jayram in [Yihong Wu's lecture, scribed by Max Lovig](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf#page=2), Lemmas 1–3 and (8)–(12), pp. 2–4. Here is the full variant needed.

Let $r$ use $p$ up to the first stop and the predictor kernels from then on, retaining $p_Y$. Thus $d^2(p,r)\le\delta$ by agreement off stopped paths. Pad the list to a power of two with deterministic variables. For index set $S$ replace just those kernels of $r$ by the predictor, obtaining $r^S$, and set $g(S)=d^2(r,r^S)$. Fix versions everywhere, including histories of zero probability. For disjoint $S,T$, the pointwise product of the densities of $r^S,r^T$ equals that of $r,r^{S\cup T}$, so $d^2(r^S,r^T)=g(S\cup T)$.

For any partition into $N=2^j$ sets $S_i$, Hilbert space variance of the square roots about their mean, compared with variance about $\sqrt r$, gives
$$
       \sum_{i<l}g(S_i\cup S_l)\le N\sum_i g(S_i).
$$
A uniform perfect matching pairs each pair with probability $1/(N-1)$. Some merging in pairs thus costs at most $N/(N-1)$ times the original sum. Iterate down to a single set from the singletons. This proves $d^2(r,q)\le c\sum_i g(\{i\})$. The product bound follows by retaining ten factors and lower bounding the remaining direct product by $1-2^{-10}$. The singleton cost is precisely $B_i$, since later common kernels integrate out, stopped costs vanish and live prefixes have their true law. Use the triangle inequality for $d$ and (1). No number of descendants of a stopped history enters.

### The optimal predictor and the sampling cost

At a true prefix $h$ let $a_i(h)$ be the probability of being live after the decision. When positive, let $Y_1,Y_2$ be **independent conditional** draws from this live opposite-row law. Write $v_y$ for the positive unit square root of the next-block density at $h,y$ and
$$
 D_i(h)=E[d^2(v_{Y_1}^2,v_{Y_2}^2)\mid h,\ \text{both live}].
$$
The best predictor has square root $E v_{Y_1}/\|E v_{Y_1}\|_2$ in this live law. Its inner product with the conditional mean is maximal by Cauchy, and $\|E v_{Y_1}\|_2^2=1-D_i(h)$ by independent pairing. The optimal charge is
$$
 B_i=E_{p_{H_i}} \left[a_i(H_i)(1-\sqrt{1-D_i(H_i)})\right].          \tag{3}
$$
Use zero contribution when $a_i=0$. This lies between one half and one times $E[a_iD_i]$. Draw a true prefix with its opposite row, score zero on stopping, and on a live path draw one more independent live opposite row conditional on that prefix and evaluate the squared distance. This estimates $E[a_iD_i]$. Reusing the same row gives zero even in the parity example below. Drawing two rows at the prefix before checking survival of both instead pays $a_i^2$.

For $r$ blocks draw a uniform block index, then perform this experiment. If $D=\sum_i E[a_iD_i]>0$, the score has mean $D/r$ and variance at most $D/r$. Thus $\lceil r/(D\epsilon^2\zeta)\rceil$ independent exact trials suffice for relative error $\epsilon$ with failure probability at most $\zeta$. Rejection at a live prefix costs $1/a_i$ draws on average from the opposite-row law at that prefix. This excludes evaluating densities or obtaining exact conditional samples. On $k$ independent whole systems with no stopping, separate ordered tests pay $k$ times the sum, and $Z'$ becomes $(Z')^k$.

## 2. What can already be charged

In the [CQ266](overlap266.md) regime, $8\mid M,s$, $M,s\ge\beta^4$, $\beta\asymp\log m\to\infty$, take $f=1$, $B=\lfloor\beta^{1/29}\rfloor$.

* Start with $k$ radius-$j=o(B)$ row cubes at mutual distances at least $20B$. Predict each by its common Gaussian reference. The exterior of its enclosing four-box of scale $B$ contains $Y$ and all earlier cubes. By [DP266 (3)](patch266.md) on the circle as in [CQ266](overlap266.md), the conditional cost given that exterior averages $O((j/B)^4)$. Discarding pins only reduces this upper by concavity of affinity. Thus $k=o((B/j)^4)$ such initial charges sum to $o(1)$, without first comparing a product of $k$ predictions at fixed exterior.
* End with $k'$ disjoint DP266 patches of radius $a=o(B)$ with every collar to $l=\lfloor\sqrt{aB}\rfloor$ already revealed. For instance use centers separated by $4l$, away from the initial cubes. Predict by $q_C^2$ from DP266 (1). The pins in that formula include the entire complementary row and four-box exterior and hence $H_i,Y$. Again discard excess pins by concavity, keeping the collar. The sum costs $O(k'(a/B)^2)$ by CQ266, vanishing for $k'=o((B/a)^2)$.

These estimates do not cover the intervening blocks. Only the actual prediction error after the earlier reveals counts. In particular it is insufficient to compare each block to its marginal with no prior reveals.

## 3. Checks for lost states

On $n$ bits let $u$ be the constant unit vector and $v$ the unit parity sign vector. Put $K=uu^*+t vv^*$, $0\le t\le1$. This is the half-period power of a positive semidefinite transfer, with strictly positive entries for $0<t<1$. With $f=1$, $Z'=1+t^2$. Every proper subset of $X$ is uniform independent of $Y$. With the uniform predictions, only the last bit has a cost, exactly $1-1/\sqrt{1+t^2}$ by summing the two possible signs. Thus ignoring the history loses the entire obstruction. Taking $t=e^{-M/(2m^2)}$ or $t=1$ retains the slowly decaying or static sector, while $t=e^{-gM/(2m)}$ for fixed $g>0$ passes (2) for sufficiently large fixed $A_0$.

For the local Gaussian control of [CR266 §1](crit266.md), use one block per real Fourier mode and each marginal for prediction. The two opposite readings standardized to equal unit variance have correlation $z=\operatorname{sech}(M\omega_j/2)$, by summing the periodic images of $e^{-\omega_j |t|}$, or multiplying the two Mehler kernels. In detail the ratio is $2e^{-M\omega_j/2}/(1+e^{-M\omega_j})$. The spatial transform is orthogonal and the pairs independent. Completing the two-dimensional Gaussian square gives
$$
 B_j=1-\frac{(1-z^2)^{1/4}}{(1-z^2/4)^{1/2}}\ge z^2/8 .
$$
Indeed $(1-x)^{1/4}/\sqrt{1-x/4}\le(1-x)^{1/8}\le1-x/8$ for $x=z^2$, by concavity. On the massless running the six unit modes alone have $z\to\operatorname{sech}(\pi/2)>1/3$, so even their cost exceeds $1/12$ in the limit. The zero mode separately costs asymptotically one. On the massive running $B_j\le z^2\le4e^{-M\omega_j}$, so CR266's summable domination gives a limiting sum tending to zero as $A_0\to\infty$. These are controls on the test. Neither its total Wilson cost, the nontrivial simultaneous match, unselected simplicity nor the physical edge has been established.
