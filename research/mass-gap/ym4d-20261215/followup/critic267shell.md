# CS267. If variance escapes, a rare amplitude interval detects a positive band

29 December 2026 UTC. Working continuation of [CR267](critic267.md) and [§9](critic267.md#9-a-test-with-bounded-amplitudes-in-the-original-physical-units). [Finite check](critic267shell.py). Same family.

Assume additionally $\sup_m\|g_m\|_\infty<\infty$. Use the same fixed-grid extraction and a match containing all the bounded continuous amplitude readings below, centered, at each fixed $L$ and with the same two physical returns. These are countably many prescribed functions. Fix a subsequence of the $L$'s yielding weak covariance $bG$ as in §9, without requiring (12). Let $V_L$ denote $X_L(h)$ under the inner fixed-grid limiting law. On this law $|V_L|\le C_h L$. All raw pairings at fixed $L$ pass exactly by boundedness, so $A$ in (1) is the residue of the actual grid law. The Gaussian convergence and (11) apply to this iterated sequence. For (11), if varying open tail events violated the bound, choose the inner diagonal to preserve their probability lower bounds by weak convergence at each fixed $L$, in addition to the requirements of §9.

Suppose $A>b$. For real amplitude functions $f,g$ let $D_L(f,g)$ be the reflected pairing at $Ld$ minus that at $2Ld$ of $f(V_L),g(V_L)$. It annihilates constants. It is positive semidefinite by positivity of $e^{-LdH}-e^{-2LdH}$, or by the same difference before matching. With $I(x)=x$, set $\gamma=\langle h,G(h_1-h_2)\rangle>0$. Then
$$
 D_L(I,I)\to A\gamma,\qquad
 \lim_{j\to\infty}\lim_L D_L(I_j,I_j)= b\gamma,
 \qquad I_j(x)=x\chi(2^{-j}|x|),
$$
where $\chi$ is continuous, one through 1, linear to zero at 2 and zero thereafter. The second equality uses bounded continuous tests first, then Gaussian integrability. The cross term with $I-I_j$ vanishes in the same iterated upper limit. Indeed it costs at most $4\cdot2^j E[|V_L|1_{|V_L|>2^j}]$, tending to zero by (11) and Cauchy with the bounded second norm. Choose $j_L\to\infty$ sufficiently slowly and $a_0>0$ with
$$
                D_L(I-I_{j_L},I-I_{j_L})\ge a_0.                       \tag{14}
$$

Put $f_i=I_{i+1}-I_i$, supported on $2^i\le |x|\le 2^{i+2}$. For $i\ge j_L$ only $O(\log L)$ such shells are needed. Write $s_i=E f_i(V_L)^2$ and $d_i=D_L(f_i,f_i)$. The sum of $s_i$ is bounded by $E V_L^2\le C$ by nonnegative partition weights, and $0\le d_i\le s_i$ by contraction. For $k>i$ the raw absolute product on either reflected pair is at most $2^{i+2-k}$ times the square of the second argument restricted to its shell. Thus all ordered pairs with $|k-i|>p$ cost at most $C'2^{-p}$ by bounded overlap. Fix $p$ making this below $a_0/2$. For the remaining pairs use $|D_L(f_i,f_k)|\le(d_i+d_k)/2$ by positivity. Hence $\sum d_i\ge a_0/[2(2p+1)]=a_1>0$.

Indices with $d_i<a_1s_i/(2C)$ contribute at most $a_1/2$. Thus some $i=i(L)$ satisfies
$$
 d_i\ge c/\log L,\qquad d_i/s_i\ge c,\qquad
 s_i\to0,\qquad \Pr(|V_L|\ge2^i)\to0.                               \tag{15}
$$
Use (11) at $2^{i-1}$ for the last two. Thus $f_i(V_L)/\sqrt{s_i}$ has supremum $O(L\sqrt{\log L})$. Its centered reflected vector has norm at most one and satisfies (13) by the two-return argument using $d_i/s_i$. The continuum limit comes first for each fixed word. This treats lost variance by a localized reading. It gives neither a lower on $A$ nor a proof of uniform integrability.

For comparison [HG266 (2)](gain266.md) gives only one direction of transfer between levels. For dyadic $B,K$ with $BK\le J$ let $Z_B=B A_B g_m$, so $Z_{KB}=K A_K Z_B$ at stride $B\ell$. Write $\alpha=(2-q)/q$, $\epsilon=\eta_q/(2-q)$ for $1<q<2$. With $W=Z_B1_{|Z_B|>V}$,
$$
 |E[ Z_{KB}1_{|Z_{KB}|\le U}\,K A_K(W-EW)]|
              \le C_q (K^{1-\epsilon} U/V)^\alpha.
$$
Both block variables have bounded second norms by HG266's multiplier estimate. The conjugate norm of the first factor costs $C U^\alpha$, and $\|W\|_q\le C V^{-\alpha}$. The enlarged block is scalar so HG266 gives the remaining power. Reversing the restrictions costs $CKV/U$ directly. Neither suppresses comparable levels. Equation (14) keeps those levels together before estimating.
