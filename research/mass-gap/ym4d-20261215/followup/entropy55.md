# EN55. Charging the face in the second Ward discrepancy

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matchcrit55. Exploratory same-family derivation for [MA55](match55.md). No independent or formal verification. Use the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md), the axial reflection and DLR arguments of [MA53 §3](match53.md), and the deterministic grid, variations and discrepancy expansion of [W11.2–9](signed11.md). No framework, empirical, heat or gap assumption.

For any translation-invariant Wilson DLR law there, pure isotropic four-dimensional SU(2), probability Haar, $h_p=1-\operatorname{Re}U_p$ in half trace, $\beta\ge4$, put $\lambda=\sqrt\beta$, $a_p=\lambda|1-U_p|$. The dyadic length in W11 is denoted by $M$, $J=\log(2M)$. We improve the factor $J^{3/2}$ in W11.6 to $J$. With the annulus estimate in MA55 §1 the resulting unit-frequency characteristic error is
$$
       C\big(M^{-1}+M^2J/\lambda+M^4J^2/\lambda^2\big).                 \tag{1}
$$
The constants are uniform in the law and the scales, with the fixed profiles of W11. We specify the lag dependence below.

## 1. An arbitrary pattern of parallel faces

For every finite set $A$ of distinct plaquettes of one orientation,
$$
           \log E\exp\left(\tfrac14\sum_{p\in A}a_p^2\right)\le C|A|.       \tag{2}
$$
First work on an even side-$n$ torus, $n\ge 8$. Use the transfer in [S11.2](stokes11.md) along each coordinate in turn. If the coordinate lies in the face, each step operator has its crossing coefficients reduced to $\beta/2$ on precisely the selected links in that step, retaining the action constants. This is a positive operator by the linkwise positive convolution, commuting gauge projection and two equal spatial half weights. In a transverse coordinate use $T^{1/2}M_jT^{1/2}$ for the slice multiplier $M_j$. Thus in both cases trace Hölder on the $n$ factors bounds the partition ratio by the geometric mean of the ratios for the $n$ patterns obtained by repeating a single layer. The ratios all use the same unmarked denominator. After four directions a final pattern is either empty or full in this orientation, with fraction $|A|/n^4$ full. The full ratio is at most $Z(\beta/2)/Z(\beta)$ by $h_p\ge0$ on the other orientations. Its log is $O(n^4)$ by [H17.1](heat17.md).

For the infinite law enclose the bases in $[0,L)^4$ after translation. Apply the doubling of MA53 §3 to the **whole product**. Across a high boundary at coordinate $l$ use the site cut $l$ in a face direction, the bond cut $l-1/2$ otherwise. In both cases a base coordinate $j$ becomes $2l-1-j$, so the reflected bases are disjoint. Reflected Cauchy against 1 bounds the squared expectation by the expectation for the doubled pattern. Repeat to side $B=2^kL$ with $2^{4k}|A|$ bases. Compare to the $(B+2)^4$ torus by the DLR boundary oscillation, costing $O_\beta(B^3)$ in log. Divide by $2^{4k}$ and send $k\to\infty$ at fixed $L,\beta$. This proves (2), with no conditional face estimate. By convexity of log moment in the weights, (2) holds with each summand weighted by any $0\le t_p\le1$ and $|A|$ replaced by $\sum t_p$. Indeed take a random subset with inclusion probabilities $t_p$ and apply Jensen to its indicator vector.

## 2. Put the entire squared face on the outer factor

Fix the outer singleton center $x$ in W11.4–6 and a component $B_\alpha$ there, with its outer potential weight removed. Write
$$
 H_x=\lambda^2|B_\alpha|^2/s_x^2,\qquad
 H'_y=\lambda^2|1-V_{e(y)}|^2/s_y^2,\qquad
 d_y=K(y-x)s_y\,\mathbf1_{\{|y-x|\le3M+C\}},\quad D=M+|x|.
$$
Here $K(v)=(1+|v|)^{-3}$ and $e(y)$ is any of the boundedly many local edge choices in W11.6. From the second norms there $E H_x,E H'_y\le C$. Crude area sorting with the fourth face moment gives $E H_x^2\le C s_x^4\le C'M^8$. The same bound covers the second type of $B$ by telescoping its short face word. Thus
$$
 E[H_x\log H_x]\le (E H_x)\log(E H_x^2/E H_x)\le CJ
$$
by Jensen under density $H_x/E H_x$, with the zero case separate. W11.3 and its seam distance bound give $\sum_y d_y\le CDJ$ and $\max_y d_y\le CD$.

Put $Z_x=\sum_y d_y a_{z(y)}^2$ for one fixed local offset and orientation of the face in W11.6, splitting into finitely many such choices. By (2), $\log E e^{c Z_x/D}\le CJ$ for an absolute small $c>0$. Hence $E H_x Z_x\le CDJ$. Indeed apply $uv\le u\log u-u+e^v$ with $u=H_x$ and $v=c Z_x/D-\log E e^{c Z_x/D}$. In particular no independence between the face and either discrepancy is needed. Cauchy in the joint sum and integral now gives
$$
\begin{aligned}
 &\sum_{|y-x|\le3M+C} K(y-x)\,E|B_\alpha(1-V_{e(y)})a_{z(y)}|\\
 &\qquad\le \frac{s_x}{\lambda^2}
      \left(\sum_y d_y E H'_y\right)^{1/2}
      (E H_x Z_x)^{1/2}
 \ \le\ C s_x D J/\lambda^2 .
\end{aligned}
$$
The other discrepancy $a_z a_{z'}/\lambda$ costs at most $C s_x/\lambda^2$ per unit coefficient by orders two, four, four. Its kernel mass is $O(M)$. This proves the stated replacement of W11.6. Summing against $w(x)$ uses $\sum_x w(x)s_x D\le CM^4J$ from W11.3. The revised W11.5 in MA55 and unchanged W11.7–8 including the last path summation give (1).

## 3. Scale consequence

At fixed lag $N$ in MA55 (2) the outer potentials cost at most $CN^2 w$, with at most one additional test factor as in its §1. The new estimate is uniform in the component and uses the phase only through modulus one. Thus the same $CN^4$ allowance in (1) suffices. With $M\asymp Nr$, $r\le a\beta^{1/4}/\sqrt{\log(2+\beta)}$, the tree condition $M^2\sqrt J/\lambda=o(1)$ holds at fixed $N,a$. The resulting bound in MA55 (2) is still $C(N^6a^2+N^8a^4)$, now at this larger scale. The cumulative test and its diagonalization can therefore use $\beta^{1/4}/\sqrt{\log(2+\beta)}$ in place of $b_\beta$. In particular at the original $b_\beta$ every fixed finite comparison error vanishes. This is a local comparison, without a conclusion on the physical running or the spectral edge.

## 4. Reproduction and adverse test

[entropy55.py](entropy55.py) compares the trace Hölder step on a noncommuting pattern of positive matrices and verifies the weighted entropy estimate on a two-outcome law. It also tests why $\sum d_y$ alone is insufficient. With $J=\log(2M)$, take $P(A)=e^{-J}$, $H=e^J 1_A$ and $a^2=J1_A$. Then $E H=1$, $E H^2=2M$ and $E e^{a^2/4}\le2$. A single weight $d=DJ$ yields $E[H d a^2]=DJ^2$, losing the target order if the maximum restriction is dropped. This control is outside Wilson. [Output](ENTROPY55.txt).

At the original scale of [MA55 §1](match55.md) the improved first comparison now tends to zero for each fixed lag. Thus if that note's original cumulative test is used with its summable bounds at the original scale, its predecessor divided by that original scale must tend to infinity. Otherwise the failed sum on the bounded-ratio subsequence would converge by domination to the Gaussian sum, strictly below the threshold. For a fresh stop one may use the enlarged scale above throughout the construction, where its dichotomy remains open. Neither argument chooses a prescribed physical coupling.
