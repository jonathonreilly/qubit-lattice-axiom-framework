# RR46. Reflecting a whole row before taking a diagonal difference

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead46. Working proof on the supplied isotropic Wilson SU(2) model. Uses the transfer and padding proofs [GA30](activation30.md), [NT39 §1](tensor39.md), [TR42 §§1–2](tensor42.md), [VH45 §2](visible45.md) and [PL42 §1](plane42.md). No real-time locality or matching premise in the finite inequalities.

## 1. Two ordinary periods on the original box

Use probability Haar and action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\beta>0$, infinite time first at each even spatial side $n$. Write $P$ for the stationary law, $R$ the physical transfer in that law at the actual Perron normalization, $H=-a^{-1}\log R$, $Z_i=\operatorname{Tr}R^i$, $L=na$. Assume along $a\downarrow0$, $L\to\infty$
$$
 2au\sim C_*\log L,\qquad
 A=1+\log Z_{2u}=o(L^2),\quad A\le L^{\delta+o(1)},\quad
 D=1+\log Z_{n/2}=o(L),\qquad 0\le\delta\le2,\quad C_*>0 .           \tag{1}
$$
The same bounds with ordinary flat-neutral heat suffice by [J9](joint9.md), paying $\log8$ in both logs. Neither bound is established here at the positive stationary [MC35](matching35.md) crossing.

For **every** real gauge-invariant reading $|F|\le1$ supported in $[0,h_0]\times[-h_0,h_0]^3$, $ah_0$ bounded above and away from zero, let $g$ be its initial-slice prediction and $\nu_g$ its physical spectral measure. Then
$$
  \nu_g([e_0,E])\longrightarrow0
     \qquad (0<e_0<E<(3-\delta)/C_*).                                \tag{2}
$$
This uses no intermediate pressure bound. [TR42 (7)](tensor42.md) paid a whole cut per row, requiring a sublinear log heat at the second direction's pitch. Here the sublinear requirement is only at half the **full side**, while both transverse counts can be $L^{1-o(1)}$. In particular (1) works at $\delta=2$ with the indicated little-oh.

## 2. A conditional estimate for a plane of signs

Choose three distinct spatial axes $x,y,z$ and $v=e_y+e_z$. For positive integers $k,s$ with $s$ even, $s\ge 10^4(h_0+k+1)$ and $s\le n/1000$, use
$$
    G=(1-U_v^k)F/2,\qquad r=\lfloor n/(100s)\rfloor .
$$
In one plane at fixed $x$ take $r$ rows in $y$ and $r$ sites per row in $z$, both at pitch $4s$, indexed from zero. Given the path, use independent private signs with means $\rho G_{ij}$ at these sites, $0<\rho\le1/4$. With $U$ the independent fair law, the sign law $P_{\rm pl}$ satisfies
$$
 \boxed{\qquad
 D_{\rm KL}(P_{\rm pl}\Vert U)
    \le r\log Z_{n/2}+C r^2(\rho^4+\rho^2 k/s).
 \qquad}                                                            \tag{3}
$$

**Reflect the conditional density.** In the chain rule disclose an entire row at a time in increasing $y$. For row $i$ let $\mathcal P$ be the preceding signs. The conditional squared density integral relative to fair signs is, by the orthonormal Walsh products,
$$
 \sum_{S\subset\{0,\ldots,r-1\}}\rho^{2|S|}
             \left|\mathbb E_P\left[\prod_{j\in S}G_{ij}\mid\mathcal P\right]\right|^2.
$$
Relative entropy is at most its logarithm. Put the spatial site reflection $\theta$ at $y=4si-s$, with second plane half a period away. All earlier rows are on the opposite half. For $B_S=\prod_{j\in S}G_{ij}$, spatial reflection Cauchy gives
$$
              \mathbb E_P|\mathbb E_P[B_S\mid\mathcal P]|^2
                        \le \mathbb E_P[B_S\theta B_S].             \tag{4}
$$
Indeed pair with any unit real $L^2$ function of $\mathcal P$ and average its private coins first. This gives a contraction in $L^2$ supported on that opposite half. Its reflected norm is at most one by ordinary Cauchy. Site reflection follows by cutting at the two planes in an ordinary time circle and passing to infinite time. Jensen over the prefix therefore costs at most
$$
              \log\mathbb E_P \prod_j (1+\rho^2 G_{ij}\theta G_{ij})
$$
for this whole row. This use of positivity precedes fixing any outcome. A bound on single-sign conditional biases would not control the joint density.

**Move only the original copies.** Write $B_j=G_{ij}\theta G_{ij}$, $Q$ for the ordinary $n^4$ law. For every nonempty $S$,
$$
       \left|\mathbb E_Q\prod_{j\in S} B_j\right|
          \le \frac{Z_{n/2}^2}{Z_n}(C k/s)^{|S|}.                    \tag{5}
$$
In the $y+z$ projection the centers are $4s(i+j)$ and $4s(i+j)-2s$. Distinct levels have cyclic separation at least $2s$, i.e. $s$ in two-level transfer steps. The reflected difference translates along $-e_y+e_z$, tangential to this projection. Keep it as a single fixed bounded insertion. Each original difference is along the transfer direction $v$ itself. Its base and shifted positions lie in a slab of width at most $w=8(h_0+k+1)$ in transfer steps.

For detail, [NT39 §1](tensor39.md) splits each crossing plaquette between level vertices by a private four-dimensional normal. Reflection fixes both ordered endpoints and pairs the two paths. The two-level kernel is nonnegative and positive semidefinite, with every bounded insertion of modulus at most one dominated by the corresponding unmarked power. The tangential closing translation stays in the trace. Its operator norm is one. The trace without this translation has periods $n(e_y-e_z),(n/2)(e_y+e_z)$. Reading along $y$ gives length $n/2$ with closure and spatial $z$ length $2n$. Drop the unitary and bound the double-length trace in $z$ by the square of the single-length trace. Isotropy thus bounds the plain trace by $\lambda^n Z_{n/2}^2$, where $\lambda$ is the ordinary Perron value on $n^3$. The actual divisor is $\lambda^n Z_n$.

With one complex displacement per original mark subtract that displacement from the following gap and add it to the preceding one. On discs of radii $s/4$ real gaps are at least $s/2-w$. [GA30.3](activation30.md) with the largest dyadic $p\le n/(2w)$ reserves $n/(2p)-w<w$ per insertion. The remaining Schatten reciprocals and one $1/p$ per insertion sum to one because all shifts telescope. This gives the preceding trace ratio on the full polydisc. Positive real gaps give holomorphy. Cauchy on discs of radii $s/8$ about the real segments and integration over $[0,k]$ prove (5). Moving the reflected copy too would differentiate a different function. Using $z$ alone would put each pair at the same level.

**Pay for the stationary law once per row.** Put $M=\prod_j(1+\rho^2 B_j)$. [TR42 (1)](tensor42.md) in its squared-density form gives
$$
   (\mathbb E_P M)^2\le Z_n \mathbb E_Q M^2,\qquad
   M^2\le e^{C r\rho^4}\prod_j(1+2\rho^2 B_j).
$$
The first inequality uses the common time slab of width $h_0<n/2$, and the second uses $|B_j|\le1$ and $1+2\rho^2B_j\ge7/8$. Expand the last product using (5) and $Z_{n/2}^2\ge Z_n$. The factor $Z_n$ cancels, giving
$\log\mathbb E_P M\le\log Z_{n/2}+Cr(\rho^4+\rho^2k/s)$.
Summation proves (3). For independent symmetric signs $B_j$ one still has $\mathbb E M^2=(1+\rho^4)^r$.

## 3. Physical propagation and the undifferenced band

Place $q$ such planes in disjoint $x$ slabs with cyclic gaps at least $2u$, with $q\asymp L/\log L$ in (1). Only the $x$ width of $F$ enters the pitch there. Let $N=qr^2$ and $D_*$ be the whole sign divergence to fair. By [TR42 (2)](tensor42.md) applied once to the $x$ slabs,
$$
       D_*\le q\log Z_{2u}+q r\log Z_{n/2}+C N(\rho^4+\rho^2 k/s).
$$
For $P_E=1_{[0,E]}(H)$, [VH45 (5)–(6)](visible45.md) gives the finite bound
$$
 \|P_E(1-U_v^k)g\|^2 \le C\left[\rho^2+k/s+
      \frac{A/r^2+D/r}{\rho^2}
         +\frac{e^{2auE} A}{\rho^2 q r^2}\right].                    \tag{6}
$$
Indeed reflect the signs in time into the past, let $p_i$ be their conditional means in any order given predecessors, and predict $p_i$ at the zero cut. The sum of squared predictor norms is at most $2D_*$ by conditional Jensen and binary divergence. Conditioning additionally on the raw cut at $u$ changes the means in summed mean square by at most twice the mutual information with that cut. The information is at most $\log Z_{2u}$ by the squared transition density and data processing. Conditioning the changes back onto the later cut gives $R^u$ applied to the difference of the original sign predictions and the predictions of $p_i$, by the Markov property. Project, invert at cost $e^{auE}$ and use spatial translation. This proves (6) with no exponential on the cost of the preceding signs.

Choose $as\to\infty$ subpower sufficiently slowly that $A/r^2+D/r\to0$, and $ak\to\infty$ with $k=o(s)$. Then $ak D/L\to0$. For fixed $E$ as in (2), $e^{2auE}A/(qr^2)\to0$. Taking $\rho\downarrow0$ after the cutoff proves $\|P_E(1-U_v^k)g\|\to0$.

To remove the spatial difference take a physical wait $b\ge1$, $j=\lceil b/a\rceil$, $h=j+2h_0+1$. Compare the pairing
$$
       \langle U_v^k g,R^j(1-R^{2h})g\rangle
$$
with zero. Apply [PL42 (1)](plane42.md) with averaging length one, spatial coordinate $y$, separation $k$, and tests $F$ and its translated time reflection across the gap $j$. Indeed before the $2h$ shift the two marks occupy $[0,h_0]$ and $[-j-h_0,-j]$ up to a common translation. They fit in $[0,h]$ after that translation. The $z$ displacement of the partner is unrestricted in PL42. Its bound is $C(\sqrt{h/k}+\sqrt{Dk/n})=o(1)$ for fixed $b$. Replacing $U_v^k g$ by $g$ costs at most the square root of the bound in (6) below $E$ and $2e^{-ajE}$ above. Thus
$$
 \limsup \nu_g([e_0,E'])\le 2e^{-b(E-E')}/(1-e^{-2b e_0})
                   \quad(0<e_0<E'<E).
$$
Take $b\to\infty$ and vary $E$. This proves (2) without making a matching assumption on a mark observed at a growing time.

## 4. Discrimination and limits

On a matched family, compact continuous positive-energy tests pass by polynomials in $e^{-H}$ with zero constant and positive-time Gram convergence. If the span is total, (2) gives a fixed loss at least $1-e^{-\tau(3-\delta)/C_*}$ over every physical increment $\tau>0$, after **every** waiting time, on the complement of the entire kernel. Nontrivial matching and rank one of that kernel still need proof. No statement about all cutoff ratios follows. Weights $1-L^{-8},L^{-8}$ at energies $1,L^{-2}$ have a massive fixed-time limit and ratio tending to one after wait $16\log L$. A permanent neutral bit, or an independent bit with energy $L^{-2}$ tending to zero, costs at most $\log2$ in either log heat. The former violates simplicity already at cutoff. The latter can leave an additional invariant. No sign test omitting the bit sees it.

The massless Bose comparison without the zero oscillator fails (1) since at least $c(L/\log L)^3$ momenta have thermal exponent at most one. A fixed positive mass passes for sufficiently large $C_*$ by [VH45 §4](visible45.md). To see the difference in heat budgets take $\lfloor L^3\rfloor$ independent bits at fixed energy $\mu$ with $1<C_*\mu<2$. Then $A=L^{3-C_*\mu+o(1)}$ and $D\to1$, so (1) passes while the sublinear short test fails. These spectra test the implications only.

The $\rho$ coins never supply independent Wilson draws. Copying one row deterministically through $r$ rows leaves joint sign entropy at most one row's entropy and can cost order $r^2$ against fair even with perfectly fair marginals. Conditional reconstruction by rejection of $k'$ specified signs costs between $(2/(1+\rho))^{k'}$ and $(2/(1-\rho))^{k'}$ independent full paths in expectation. Independent replicas multiply all heats, hence add their logarithms.

[Finite tests](rows46.py) check (4), its summed conditional cost, the torus projection geometry, the fourth-order loss and spectral controls. No Wilson simulation or independent verification. See [the search record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md). Next prove (1) at the same crossing or exhibit a surviving positive band that violates its consequence. To go beyond $o(L^2)$ the first term $q\log Z_{2u}$ needs a saving. Reflecting an entire plane would leave a product of paired insertions along each row, whose density cannot be bounded by multiplying unconditional row estimates.
