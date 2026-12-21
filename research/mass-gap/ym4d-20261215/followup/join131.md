# JN131. A one-step comparison supported at the two temporal joins

Working addendum to [TH131 (1)–(5)](thermal131.md) on the same Wilson system. Use periodic transverse sides $b>n$ and $R\ge2$.

In TH131 (1) take $\delta X=X(L+1)-X(L)$, with one in place of the outside factor $L$ and $\epsilon_R=F_n-\delta W_R$. The same proof applies. At $k=2$ fix the total interval $[-R,L+R]$ and write $I_j$ for the action of two $n$-step time blocks sewn cyclically on $[0,j]$ and closed separately outside, $j=L,L+1$. The larger region has right cap $R-1$. Use the same initial spatial rows, intermediate rows and time links for both integrals. Only the assignments of terminal edges newly inside $[0,L+1]$ change. Thus $J=I_{L+1}-I_L$ involves at most $C b^2$ temporal plaquettes and spatial half plaquettes at the two joins on transverse side $b$, independent of $n,L,R$. With expectation under the normalized $I_L$ integral, put
$$
 r_L=\lim_{R\to\infty} E_{I_L} e^{-J}.
$$
Here $e^{-J}$ is a ratio of unnormalized weights on **one** set of independent Haar variables. There is no gauge fixing. A separate gauge transformation of a shared edge in just one of its two occurrences does not preserve the specified identifications. The ratio need not be invariant under each gauge symmetry of the original sewing. If an invariant observable under that sewing is desired, average the ratio over its gauge symmetries, with the same transformation at all identified occurrences, before taking the expectation. Haar invariance leaves the mean unchanged. Then
$$
  (b-n)^2 a_\beta(n)\le A_n\le 2A_n-A_{2n}\le -\log r_L,
  \qquad -\log r_L\downarrow 2A_n-A_{2n}\quad(L\to\infty). \tag{6}
$$

Indeed $v_{2,R}/\|K_n\|^{2(R-1)}$ tends in second norm to a positive vector $v$. Integrating the first exterior step is a fixed bounded integral map of the two closed exterior plane data. Its input is $[(K_n/\|K_n\|)^{R-1}w_n]^{\otimes2}$, which converges by the positive simple top. In the wider numerator the right cap alone loses one step. The common geometry cancels the two ordinary time-trace denominators. The unequal cap powers leave exactly $e^{-2F_n}$. Applying TH131 (2) to these possibly unequal end vectors therefore gives
$$
 r_L=e^{-2F_n}\frac{\langle v,K_{2n}^{L+1}v\rangle}
                           {\langle v,K_{2n}^L v\rangle}.
$$
The quotient increases to $e^{F_{2n}}$ by log convexity and positive top overlap. This proves (6). The required new estimate is a **lower bound near one** on the signed average $r_L$. Absolute action comparison alone costs $C\beta b^2$.

There is also a local signed formula. Assign each changed term to its transverse base site $z$, so $J=\sum_z j_z$, $\|j_z\|_\infty\le C\beta$. At finite $R$ use $I_\alpha=(1-\alpha)I_L+\alpha I_{L+1}$. Differentiating the log partition and using transverse translations, then taking $R\to\infty$ at fixed other inputs, gives
$
 -b^{-2}\log r_L=\lim_{R\to\infty}\int_0^1 E_{I_\alpha}j_0\,d\alpha .
$
At $b=2n$, four times this signed mean bounds $a_\beta(n)$ above. The number of plaquettes in $j_0$ is bounded independently of all sizes. The law in the expectation still depends on the entire geometry.

Compare Andreas Rabenstein, Norbert Bodendorfer, Pavel Buividovich and Andreas Schäfer, [Fig. 2 and (15)–(19)](https://arxiv.org/pdf/1812.04279#page=5), for width interpolation on branched Wilson lattices. Here the cut uses the exact half weights of TH131 (2). No numerical or continuum assertion from that comparison enters.

[Finite control](join131.py) on a two-row discrete gauge strip contracts first in time with both initial assignments and the three interface signs retained, then transversely with unequal exterior caps. It tests an omitted crossing, a fixed right cap, reciprocal weighting and the limiting sign. The toy period is two to allow direct enumeration. A first diagnostic demanding the limiting tolerance already at five exterior powers failed. Using twelve and sixteen powers meets the same tolerance. No convergence rate enters the proof.
