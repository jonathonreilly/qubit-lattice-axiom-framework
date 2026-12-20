# CR115. A stationary path can be compared on half the circle

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument on [TR114](transfer114.md), [OM114](midpoint114.md) and the [round 114 handoff](sources114-slow.md). No empirical or framework premise. Independent and formal verification remain open.

## 1. Reverse the likelihood comparison

Use the Wilson normalization and stationary row law $\pi$ of TR114 §2. Keep the actual Perron normalization, all temporal links and both magnetic half weights. For $0<a\le T/2$ on an even ordinary circle let $P$ be the stationary path law of length $a$ at this spatial volume and $Q$ the law of that whole segment on the circle. With $X,Y$ its endpoint rows, the relative density is
$$
 \frac{dQ}{dP}=\frac{k_{T-a}(X,Y)}{Z_T},\qquad
 k_t(x,y)=\frac{R^t(x,y)}{\psi(x)\psi(y)} ,
$$
since the closing arc accounts for the entire difference. Here $k_t$ is relative to $\pi=\psi^2$ against row Haar. Then
$$
 E_Q\left(\frac{dP}{dQ}\right)^2\le Z_T,\qquad
 D_{\rm KL}(P\Vert Q)\le G_T=\log Z_T.                        \tag{1}
$$

Indeed continue the stationary path from $Y$ another $T/2-a$ steps to $Z$, with $Z=Y$ at equality. Set $A=k_{T/2}(X,Z)$. Symmetry and the semigroup law give $E[A\mid X,Y]=k_{T-a}(X,Y)$. Since $Z$ given $X$ has density $A$ against $\pi$, strict positivity gives $E[1/A\mid X]=1$. Conditional Jensen gives $E_P[1/k_{T-a}(X,Y)]\le1$. Multiply by $Z_T$ and then apply log Jensen under $P$ to get (1). The second moment equals $Z_T$ at the half circle. Both bounds persist under the same randomized channel on the two laws, by conditional Jensen. In particular for $0\le U\le4$ on the output,
$$
                  E_P U\le 2\sqrt{Z_T E_Q U}.                  \tag{2}
$$
No total variation convergence between $P$ and $Q$ is required.

## 2. The one-circle condition with no logarithmic loss

In [TR114 (1)](transfer114.md) keep $4d\le T\le s/4$, take $T$ even and replace the hypotheses by
$$
 Z_T=O(1),\qquad Z_{s/4}\to1,\qquad I=I_Q(X_0;X_d)=o(S),
 \qquad I\le S^{\rho+o(1)},\quad 0\le\rho\le1 .                 \tag{3}
$$
Here the information uses the ordinary $T$ circle. Then TR114 (2) holds with the same edge $(3-\rho)/C$.

For a string of $n$ signs and preceding data, let $p_j^P,p_j^Q$ be the next conditional means with the data, and $l_j^P,l_j^Q$ the means omitting them, each keeping the earlier signs. For laws obtained by the same channel as in (1), the entropy chain and binary Pinsker give
$$
 \sum_j E_P |p_j^P-p_j^Q|^2\le 2G_T,\qquad
 \sum_j E_P |l_j^P-l_j^Q|^2\le 2G_T .
$$
If the data and string have information at most $I$ under $Q$, the same chain gives $\sum_j E_Q |p_j^Q-l_j^Q|^2\le 2I$. Use (2) on this bounded average, then squared triangle, to obtain
$$
 \frac1n\sum_j E_P |p_j^P-l_j^P|^2
      \le 12G_T/n+6\sqrt{2 Z_T I/n}.                           \tag{4}
$$

Use exactly the pitches and order of TR114 §3. In each transverse split take as channel the two independent stationary continuations from the two boundary rows of a length $d$ gap, followed by the two sign records and their private coins. Under $P$ this produces the actual stationary records in that axis. Under $Q$ their information is at most $I$ by data processing. The lengths $n=MN,N$ in the two splits obey $I/n=o(1)$ by the choice of the last pitch. Thus (4) tends to zero. The whole-record comparison from that stationary law to the ordinary $s^4$ law still costs $o(1)$ in variation by the late trace. For clarity, for either set of predictors the expected absolute change of a bounded sign mean under a change of joint law is at most four times the variation distance, by adding and subtracting the second conditional mean under its own prefix law and testing against the sign of the difference. Its squared change costs at most twice that. This transfers the averaged prediction estimate with no factor growing with the record length. The line reflection of TR114 is unchanged.

Now in the time direction the whole array of signs is in a slab of width $O(m)\le T/2$. Its stationary predictors have vanishing mean square on average by the same $s^4$ comparison. By the first chain estimate above they can be replaced under the stationary expectation by the actual $T$ predictors at averaged squared cost at most $2G_T/(M^2N)$. This proves TR114 (3). Reflect on $T$ as in TR114 §4, using [TC114 (7)](tensor114.md) and retaining the ground outer index. Its bound
$$
      o(1)+2\sqrt{Z_T}\big(e^{2dE/m}I/(M^2N)\big)^{1/4}
$$
vanishes for every $CE<3-\rho$. All changes of law precede this bound.

In particular choose $T=o(s)$ divisible by four with $4d\le T$. Keep [OM114 (3)](midpoint114.md)'s strict perimeter test at one admissible window, with $H=\max(1,TD/36)$ or a larger value. It implies $Z_T<3/2$, hence $Z_{s/4}\to1$. Only $I=o(S)$ is needed in addition for edge $2/C$. The perimeter test still requires an admissible integer window. No condition $dI/T=o(1)$ enters. The removal of the remaining spatial strip, simplicity, volume-first matching and nonempty complement require the same [CR113 §5](critic113.md), [FT112 §5](fourier112.md) and moving calibration inputs as in the round 114 handoff. No claim extends to arbitrary unbounded readings. Neither Wilson estimate nor an interacting identification has been obtained.

## 3. A strictly positive transfer that separates the assumptions

Take $T\sim s/\log S$ divisible by four with $2d/m\sim C\log S$ as before. Put $M_0=\lceil\exp(T/d)\rceil$ and use $M_0$ symbols with uniform stationary law. With $\Pi$ the constant projection, take
$$
       R=r\,{\rm Id}+(1-r)\Pi,\qquad r=[4(M_0-1)]^{-1/T}.
$$
This strictly positive symmetric transition matrix is positive definite with top one. Then $Z_T=5/4$, $Z_{s/4}\to1$, and $I\le\log M_0=o(S)$. Write $p_u=r^u+(1-r^u)/M_0$. The probability that the endpoint symbols coincide is $p_d\to e^{-1}$ under the stationary path. On the circle it is
$$
 q=\frac{M_0 p_d p_{T-d}}{Z_T}
       \longrightarrow \frac{e^{-1}+1/4}{5/4}.
$$
Both initial laws are uniform. Thus $e_T(d)$ of TR114 §2 is bounded below by the binary relative entropy of $q$ against $p_d$, with a strictly positive limit. Also $I=q\log M_0-h_2(q)+(1-q)\log(M_0/(M_0-1))$ by uniformity of the other symbols, where $h_2$ is binary entropy in nats. So $dI/T$ has a positive limit. This example separates the comparison hypotheses for positive transfers. It makes no assertion about the Wilson perimeter or four-axis symmetry.

[Exact rational controls](critic115.py) use a reversible path walk. At the central symbol the row is already stationary after one step. Thus there can be equality in the conditional bound before the halfway mark. An initial strictness check for every starting symbol failed for this reason. The revised control tests the non-strict pointwise inequality, strictness for this example after averaging, and exact saturation halfway. Output on Python 3 was `CR115: exact reverse moment, strict earlier bound and normalization control pass`. These tests concern finite algebra.
