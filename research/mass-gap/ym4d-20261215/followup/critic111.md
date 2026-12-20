# CR111. How a third level affects the two-phase comparison

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument and adverse reading in the same lineage. No independent verification, formal standing or empirical input. Branch input 7b0aa01a1. The mechanism is that of [CY110 §§2–5](cylinder110.md). We vary the isolation length independently of the physical unit and use ordered spectral weights before discarding the purity denominator.

## 1. A long-period tail suffices

Use precisely the pure isotropic four-dimensional Wilson SU(2) model, probability Haar, plaquette exponent $\beta$ times half trace, $0<\beta<\infty$, and the component and finite-transfer inputs of [CY110 §1](cylinder110.md). In particular take infinite volume first at each coupling, with the phase symmetries and [MA63 (1)](match63.md). On a separate even periodic spatial cube of side $s$, $R$ includes the temporal links, both spatial half weights and division by the true Perron value $\lambda_s$. Write $1=r_0>r_1\ge r_2\ge\cdots\ge0$, including multiplicities, $d=\log\lambda_s-s^3p$ with the same infinite-volume pressure convention. Let $m=1/a\to\infty$, $S=s/m\to\infty$. Suppose two allowed components differ by $\delta>0$ or more on a real gauge-invariant $[0,1]$ reading in a box of widths at most $Wm$, for fixed $W,\delta$. Components and reading may move.

Put
$$
 t=\lfloor s/100\rfloor,\qquad U=\sum_{k\ge2}r_k^t,\qquad
 h=\min(S,-\log U)
$$
with $-\log0=+\infty$. The only spectral hypothesis needed in this section is $U\to0$. Then for a fixed $c>0$
$$
              sd+1-r_1^s=O(e^{-c h}).                              \tag{1}
$$
No heat at a logarithmic time, rate of decay of $U$, dyadic refinement or matching hypothesis enters (1).

**Scales.** By [PE55 (1)](period55.md), $0\le sd\le14\log(2+U)$. Set $q=\lceil s/h\rceil$, so $q\ge m$, $qd=O(h^{-1})$ and $r_2^q\le e^{-1}$ since $r_2^t\le e^{-h}$. For all integer lengths $u\ge t$ the omitted trace is at most $e^{-h}$. Symmetrize the reading as in CY110 §2. For each component use one stationary extension on the central box of side $s/4$ from PE55 (2),(4a), with nonnegative unit row root $\ell_i$. The same extension works for all time lengths. On $w=O(m)$ steps the path root and each endpoint root differ by at most $\sqrt{wd}=o(1)$ in second norm. The separated means give a fixed positive lower bound for the least eigenvalue of the two-root Gram matrix by nonnegativity and the variation bound by root distance. On the span their $I-R$ form is at most $C_\delta d$ by form Cauchy. Hence
$$
 1-r_1\le C_\delta d,\qquad r_1^s\ge c_\delta>0,\qquad
 \|(I-\Pi)\ell_i\|^2\le \frac{d}{1-r_2}\le Cqd=o(1),                \tag{2}
$$
where $\Pi$ projects on the first two levels, separated from the rest for large $h$. This also follows using the $q$-step form directly. Every spatial translation preserves the plane. The shifts by one spatial link move each root by $O(1/s)$ by PE55 (4a). Their projections are a uniformly conditioned basis, so these shifts differ from the identity there in norm by $O(1/s)$. On the real one-dimensional second eigenspace the only alternative to the identity is a sign flip. Thus all translations fix the plane pointwise, even when $s/2$ is odd.

**Rotated tests.** All long gaps in CY110 §§3–4 are at least $t$, so deleting the higher levels costs $O(e^{-h})$ in each trace by the trace norm ideal inequality. For the reflected pair of width $u$, if the first gap is $g$ and the other is $g'=s-2u-g$, the second difference with step $b_0$ nearest even to $s/6$ of the two-mode terms is exactly
$$
 (1-r_1^{b_0})^2\big(r_1^{g-b_0}|A_{01}|^2+
                         r_1^{g'-b_0}|A_{10}|^2\big).
$$
Use the gaps at the central displacement. The first-axis transfer has fixed gaps for all three placements and only transverse translations change. Its two-mode answer is constant with the same normalization by isotropy. By (2) and concavity of $x\mapsto1-r_1^x$ the displayed difference bounds the sum of squares times $c(1-r_1^s)^2$ from below. If $1-r_1^s\ge e^{-h/4}$ both off-diagonal entries are $O(e^{-h/4})$. This holds for every bounded real slab mark in the boxes of CY110 §3, including entire prefixes.

For the other case and the layer tests choose odd $J\sim\kappa h$ and even stride $D$ nearest to $s/(100J)$ as in CY110 §4. For any fixed large $K$ one can take $\kappa>0$ small enough for $D-w\ge Kq$. The grid fits inside $s/32$. MA63 (1) with stride $D$ gives component variance $O(J^{-2})$ for the spatial layer mean, by integrating the time angle as in CY110 (8). Its symmetric transfer $F$ therefore has on the projected roots diagonal entries $c_i+o(1)$ and crossed entry $o(1)$, and those roots have mutual overlap $o(1)$. For the overlap split the two path roots at the midpoint of the means, apply Cauchy and Chebyshev, then replace both by their respective endpoint roots. This also controls the crossed marked term. The compression $F'$ has eigenvalue separation at least $\delta/2$.

When $1-r_1^s<e^{-h/4}$ replace every low gap power by the identity at cost $O(e^{-h/4})$. Keep $F,F,A,A^*$ in four boxes separated in **both** axes, with first spatial positions fixed. Permute the time positions with internal offsets fixed for each mark. In the first spatial trace each change is a transverse translation. Thus the three compressed traces with words $F'F'A'(A')^*$, $F'F'(A')^*A'$, $F'A'F'(A')^*$ agree up to $O(e^{-h/4})$. Their combination with coefficients $1,1,-2$ is $\|[F',A']\|_{\rm HS}^2$. In the eigenbasis of $F'$ the off-diagonals of every $A'$ are consequently $O(e^{-h/8})$. In the larger-splitting case keep the transfer eigenbasis, where $F'$ already has exponentially small off-diagonals. In either case, by the fixed separation of the two eigenvalues of $F'$, the chosen basis $\phi_j$ agrees with the two roots up to $o(1)$ in norm after signs and permutation. In the larger-splitting case take $\phi_0=1$.

**Signed tests and pressure.** Here is the accounting for the changed scale in CY110 (10)–(13). A bad layer for $j$ has mean at distance at least $\delta/4$ from $c_j$ and gives signed diagonal $o(1)$ by the endpoint comparison. For an intersection of $k$ of these events the opposite component of every prefix is $O(e^{-h/8})$ by the preceding uniform estimate. Free powers rotate the chosen plane by at most $O(e^{-h/4})$ in the smaller-splitting case and are diagonal otherwise. Between selected layers the high norm contracts by at most $e^{-K}$. Thus for the absolute selected coefficient $a$ and high norm $b$, one step and the following gap give
$$
 a'\le o(1)a+b+O(e^{-h/8}),\qquad
 b'\le e^{-K}(a+b+O(e^{-h/8})).
$$
Choose $\rho>0$ with $3\rho^{\delta/8}<1$ and then $K$ large so $a+2b/\rho$ contracts by $\rho$ up to $O_\rho(e^{-h/8})$. Only the first inequality is needed at the last mark. The intersection has absolute signed diagonal at most $\rho^k+C_\rho e^{-h/8}$. The Boolean expansion for at least $\delta J/8$ bad layers has coefficient sum in absolute value at most $3^J$ with no lower degrees. Choose $\kappa$ sufficiently small also for $3^J e^{-h/8}=O(e^{-c h})$. The wrong-majority bound now has error $O(e^{-c h})$, including unmarked end pads. This calculation concerns the signed diagonal of the bad-count event, before passing to absolute endpoints.

Use the same $L=s/2$ cells, $2^4$ centers per cell and midpoint test of the full grid in CY110 §5, with wrong-side multiplier $e^{-h}$. For signed endpoints charge the discrepancy $b_j$ of CY110 (12) only once per grid. In the smaller-splitting case $b_j\le1-r_1^L\le e^{-h/4}$. Otherwise $b_0=0$ and $b_1\le(1-r_1^L)|\langle1,|\phi_1|\rangle|^2=o(sd)$ since $|\phi_1|$ tends in norm to its nonnegative root and this root has overlap $o(1)$ with $1$. With absolute endpoints a wrong decision implies the bad-count event. For component zero apply the union bound over the fixed number of grids, and for component one retain a single multiplier. The normalized cell transfer $M$ is positive semidefinite by the two reflected halves with the possible central step. The outer unmarked pads have combined length at least $t$, hence $\operatorname{Tr}((I-\Pi)M)=O(e^{-h})$. As a result
$$
  1-\|M\|,\ \operatorname{Tr}M-\|M\|
        \ \le\ O(e^{-c h})+o(1)sd .
$$
For clarity on unequal sides, at fixed transverse volume $A$ the marked pressure as a function of reciprocal period $x=1/(kL)$ is
$x A^{-1}\log\sum_j\mu_j^{1/(Lx)}$
for the eigenvalues of the **unnormalized** positive cell transfer in that direction. Hölder gives convexity and monotonicity follows by the ordered power norms. With $P_*,P_0$ as in CY110 §5, any pressure with one side $L$ and others at least $s$ is at most $P_*$ by axis symmetry. Starting with very long time and spatial sides $s$, the initial deficit from $P_*$ is at most $P_*-P_0$. For each of the three spatial extensions the secant at $1/s,2/s$ at most doubles this deficit. Bound the last marked integral by the unmarked one and send the long period to infinity at fixed cell and coupling. Therefore $P_0-p\le7(P_*-P_0)$ and
$$
 sd\le -2\log\|M\|+14\log(\operatorname{Tr}M/\|M\|).
$$
Since $sd$ is bounded, absorb the $o(1)sd$ and use (2) to obtain (1).

## 2. A quadratic margin above one third

Take any positive integer $b=o(s)$ with the required traces finite and set
$$
 v=b/s,\quad x_i=r_i^b,\quad y=x_1,\quad z=x_2,\quad
 T_b=\sum_i x_i,\qquad P_b=\frac{\sum_i x_i^2}{T_b^2}
           =e^{G_s(2b)-2G_s(b)}.
$$
In particular $P_b\le1/T_b$. At $T_b\le C$ one has $sd=O(1)$ by PE55. With two distinguishable components the two-root minimax argument before (2) still gives $1-y=O(v)$, without any prior isolation. Independently of components,
$$
                  U\le T_b z^{t/b-1}                                \tag{3}
$$
eventually. The following are sufficient for (1) with $h$ replaced by $H$ in the corresponding row.

| Hypothesis | Scale $H$ |
| --- | --- |
| $T_b\le C$, $-s\log r_2\to\infty$ | $\min(S,-s\log r_2)$ |
| $T_b\le3-L_b$, $0<L_b\le1$, $L_b/v\to\infty$ | $\min(S,L_b/v)$ |
| $P_b\ge1/3+\eta_b$, $\sqrt{\eta_b}/v\to\infty$ | $\min(S,\sqrt{\eta_b}/v)$ |

For the trace row, $z\le T_b-1-y\le1-L_b+O(v)$. For the purity row, appending a weight no larger than the previous ones can only decrease purity. Indeed the derivative of $(D+x^2)/(A+x)^2$ is $2(xA-D)/(A+x)^3\le0$ when $A,D$ are the previous sum and sum of squares and $x$ is at most every previous weight. Pass from finite lists to the convergent sum. Consequently
$$
 P_b-\tfrac13\le
 \frac{(1-y)^2+(1-z)^2+(y-z)^2}{3(1+y+z)^2}
 \le \frac23\left(\frac{1-z}{1+2z}\right)^2 .                       \tag{4}
$$
This gives $z\le(1-\xi)/(1+2\xi)$ for $\xi=\sqrt{3\eta_b/2}$. Use (3) in each row to obtain $h\ge c H$ eventually. In particular the purity row allows $v^2=o(\eta_b)$ and $\eta_b=o(v)$ simultaneously. Replacing $P_b$ first by $T_b\le1/P_b$ would lose this range.

If $T_b\le C$ and two components are distinguishable but $sd+1-r_1^s$ stays bounded away from zero, (1),(3) force $-s\log r_2=O(1)$. Otherwise take a subsequence on which it diverges. Hence $T_b\ge3-O(v)$ and $P_b\le1/3+O(v^2)$. The additional level need not be a third distinguishable phase.

## 3. Near one half and a limiting control

Put $\tau=\sum_{k\ge2}x_k$. If $P_b\ge1/2-\epsilon$, $0\le\epsilon=o(1)$, then
$$
 \tau^2+2(1+y-z)\tau
        \le (1-y)^2+2\epsilon T_b^2,\qquad
 P_b-\tfrac12\le \frac{(1-y)^2}{2(1+y)^2}.                           \tag{5}
$$
For the first inequality bound the tail sum of squares by $z\tau$ and expand. For the second truncate after two levels. If two components are distinguishable the preliminary bound $1-y=O(v)$ now gives $\tau=O(v^2+\epsilon)$. From $U\le\tau^{t/b}$, (1) yields, with $H_*=\min(S,v^{-1}\log(1/(v^2+\epsilon)))$,
$$
 sd+1-r_1^s\le C e^{-cH_*},\qquad
 \tau\le C\epsilon+C v^2e^{-2cH_*},\qquad
 (P_b-\tfrac12)_+\le C v^2 e^{-2cH_*}.                              \tag{6}
$$
Here $1-y\le b(1-r_1)\le C b d$ by the one-step minimax estimate. In particular (6) applies when $b/m\sim C_*\log S$ and $\epsilon=O(S^{-\alpha})$ for any fixed $\alpha>0$, giving $H_*\ge c_\alpha S$. This directly charges the squared splitting in the purity tolerance. Taking $\epsilon=0$ gives the small positive margin test also for nonlogarithmic $b=o(s)$.

For a bare spectral control take $(r_0,r_1,r_2)=(1,e^{-a/s},e^{-a/s})$, $a>0$ fixed, with no higher levels. This is the positive reversible transition $e^{-a/s}I+(1-e^{-a/s}){\bf1}{\bf1}^{\mathsf T}/3$ on three states. Then $3-T_b\sim2av$, $P_b-1/3\sim 2a^2 v^2/27$ with equality in (4), and $U\to e^{-a/100}$. This tests exactly the scale at which ordered weights alone cease to give $U\to0$. The chain supplies neither the Wilson rotation nor a phase counterexample.

A different reversible example has the list $(1,e^{-1/s^2},e^{-a/s})$ for large $s$, hence $1-r_1^s\to0$ while the third mode still contributes to $U$. With $f=(1,1,-2)^{\mathsf T}/\sqrt6$, $g=(1,-1,0)^{\mathsf T}/\sqrt2$, take the transition $\mathbf{1}\mathbf{1}^{\mathsf T}/3+r_1 f f^{\mathsf T}+r_2 g g^{\mathsf T}$. Its off-diagonals are $(1-r_1)/3$ and $(1-r_1)/3+(r_1-r_2)/2$, all positive. Observations constant on the first two states stay in the span of $\mathbf{1},f$ under multiplication and transfer. Their entire history misses $g$. No implication from the list to the number of visible phases is used. Likewise two static labels tensored with a massive oscillator field as in CY110 §7 allow a polynomial excess above two and moving readings. The enlarged range in §2 concerns the splitting test, and does not replace the positive-band witness of [round 110 §1](sources110-slow.md) by arbitrary motion at polynomial tolerance.

**Consequence for the vacuum.** Under [MI107 §2](mixtures107.md) including the component hypotheses, constants, a total matched family of local readings and uniformly integrable raw squares, a nonsimple matched vacuum supplies the two separated means on a further subsequence by CY110 §6. Thus any strict violation of (1) at the indicated scale along a matched subsequence excludes nonsimplicity. For example on one of the three rows in §2 a positive lower on $sd+1-r_1^s$ whose log magnitude is $o(H)$ suffices. This is a conditional finite-size test. Neither the required bounds on the physical running nor a nontrivial total Yang–Mills limit have been established.

**Adverse reading.** The artificial long wait in [round 110 (3)](sources110-slow.md) is permitted on the single fixed-cutoff extension of PE55 (2). Its $O(e^{-cS})$ errors and the entropy continuity cost for the full alphabet use the power-small allowance there. A general $h\to\infty$ in (1) need not make $S^3e^{-ch}$ small. Do not substitute it into that estimate without the rate. For the signed comparison, inserting absolute endpoints in each Boolean summand instead of once after the expansion would multiply the $o(sd)$ term by up to $3^J$. For the rotated comparison the long gaps along the second direction and the reflected copy in the first are essential. The finite [controls](critic111.py) and [output](CRITIC111.txt) concern algebraic interfaces only. They use 3,003 ordered lists of six weights and the unequal-side pressure inequalities for independent Ising sheets in each of the six coordinate planes with an interior multiplier in cells of side two and three. Both comparisons use exact integer or rational inequalities. The pressure method and its related literature are credited in CY110 §7. This same-lineage reading does not settle the imported infinite-volume reflection and extension arguments.
