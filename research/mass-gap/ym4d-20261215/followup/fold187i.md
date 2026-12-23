# FD187i. Which angular tests reach the top of the ordinary transfer?

23 December 2026 UTC. OpenAI Codex. Working argument on the finite isotropic pure Wilson SU(2) integral, probability Haar, half trace, fixed $\beta>0$. Use the scaled squares of [SM170i](side170i.md), both frames with spectator product $B$ and bulk divided out as in [DC167i §1](corner167i.md). The transfer below propagates one step along the cylinder of circumference $2m$. It is unrelated to a heat bath. The finite inequalities in §§1–2 do not assume a positive leading pressure.

## 1. From adjacent sides to opposite sides

Write $K$ for an open square of side $m\ge4$ with prescribed corners. Let $u,z$ be adjacent sides and $E,F$ positive real operators of finite fourth norm on their list spaces. Put
$$
       I=\langle K,(E_u\otimes F_z)K\rangle,\quad
       P=P_h(m,m),\quad U=m A_h(2m),\quad Q=Q_h(m).
$$
Bisect on the diagonal **opposite** their common corner. Thus $(u,z)$ are on one triangle $H$, the other two sides on $H'$. Regard the triangle kernels as maps from the diagonal, with half the bulk divided out. $K=H H'^*$ as a matrix across this cut. Set $K_0=H H^*$, so the two off-diagonal corners now agree. With $D=E\otimes F$ we have
$$
 I^2\le e^{BP}\operatorname{Tr}(K_0 D K_0 D)
   \le e^{BP}\big(J_1 J_2\big)^{1/2}.                                \tag{1}
$$
The first step pairs $H^*D H$ with $H'^*H'$ in Hilbert–Schmidt norm. The latter has the norm of the other duplicated square. For the second step view $K_0$ as a four-list vector. Its tests are $E,F$ and their two reflected copies. Group them in **opposite** pairs, one $E$ and one $F$ in each pair. $J_i$ is the squared norm of the square acted on just by pair $i$. Apply Cauchy to the two resulting vectors. No sign change or exchange of adjacent with opposite lists on the original square is permissible.

Let $\widehat T$ denote the cylinder transfer divided by its bulk per step. Each $J_i$ is exactly a pairing of $\widehat T^m$ between the two end tests $\operatorname{vec}(E^2),\operatorname{vec}(F^2)$ with the two junction pins at each end held fixed. Indeed the untested long lists match between the two squares, and each tested list now carries the Gram of its operator. The end at a tested list consists of that list and its reflected copy, in opposite orientations around the circle. In particular use measure-preserving reversals with link inversion or conjugation of marks on the reflected list. By the periodic bound of [US169i (2)](unequal169i.md), with $b=\log(1+\beta)$,
$$
             J_i\le e^{B(U+Cb)}\|E\|_4^2\|F\|_4^2 .                 \tag{2}
$$
Here one can take absolute values of the end tests before freeing the pins. We will need the signed versions too. With the angular tests of SM, (1)–(2) recover its leading bound because $P(2m,m)\le P+U+Cb$. The price $P$ in (1) is essential to this calculation.

**Failed shorter route.** Reflecting through the common corner puts the two tests on different triangles, but the reflected test then meets its original on an adjacent side. Even for a symmetric four-leg tensor an opposite-leg Hilbert–Schmidt bound need not hold on adjacent legs. Put an independent unit pair $\sum_i\sqrt{p_i}|ii\rangle$ across every corner, one index on each incident leg, $p=(4/5,1/5)$. Each leg carries two indices. With $s=\sum p_i^2$, the maximum product pairing of two positive Hilbert–Schmidt unit tests on opposite legs is $s^2$, since the two marginals are independent with norm $s$ each. On adjacent legs use the first-coordinate projector on each shared index and $\operatorname{diag}(p)/\sqrt{s}$ on each unshared one. The answer is $p_1s>s^2$. This controls the inference only. It is not a Wilson tensor or a disproof of a stronger Wilson estimate.

## 2. Keeping the actual signed tests

For fixed interior tests $v,w$ of unit second norm, let $g(\xi,\eta)$ be their pairing against $\widehat T^m$ with the two junction arrays at each end fixed to $\xi,\eta$. Use the kernel as a continuous function of these arrays only. The tests may be signed. A pin function times $v$ denotes the corresponding vector on the whole row. The following implication will be used along large sizes with $W\to\infty$, $P=O(W)$ and $0\le U=O(W)$.
$$
  \sup|g|\ge e^{B(U-o(W))}
   \quad\Longrightarrow\quad
 |\langle a v,\widehat T^m b' w\rangle|\ge e^{B(U-o(W))}              \tag{3}
$$
for some unit product harmonics $a,b'$ on the pin arrays. This statement includes growing $B$. It does not let one silently unpin a signed projection.

Here are details. There are $8B$ individual pinned spectator links. For each product basis function with degrees $l_i$ write $D_0=\prod(1+l_i)$. Use a real orthonormal harmonic basis, with sup bound $1+l_i$, multiplicity $(1+l_i)^2$ and $1-\Delta$ eigenvalue $(1+l_i)^2$ on the unit three-sphere. The sup bound follows by summing the squares over a degree and using rotations. For each fixed integer $k$ the coefficient of $g$ has absolute value at most
$$
         D_0^{-2k}\exp[B(P+C_{\beta,k})].
$$
Indeed apply $(1-\Delta)^k$ on the pins and integrate by parts. The differentiated integrand is bounded by the positive undifferentiated integrand times $e^{BC_{\beta,k}}$. Each pin link occurs in boundedly many factors, each face has bounded total derivative order, and the unpaired marks in frame D do not use spectator links. Split the cylinder along the two length-$m$ joins starting at its junctions. Cauchy on the unit ends costs the Hilbert–Schmidt norm of the pinned cylinder. This kernel is a contraction of two scaled open squares along the joins. Its second norm is bounded by the product of their second norms, at most $e^{BP}$. No diagonal trace on an open list is used.

Let $M$ be the supremum of absolute harmonic coefficients, each a free pairing. Interpolate its bound with the differentiated one with weights $1-\delta,\delta$, $0<\delta<1$. Summing the supremum estimates including multiplicities for $2k\delta>5$ gives
$$
       \sup|g|\le M^{1-\delta}\exp[B(\delta P+C_{\beta,k,\delta})].
$$
The harmonic series converges absolutely and represents the continuous pin dependence. Take the size limits first and then $\delta\downarrow0$, using $M\le e^{BU}$. A sequence of coefficients at least half the supremum proves (3). This proof uses only a fixed number of pin links per spectator site. It does not assume uniform pointwise bounds on the interior test vectors.

## 3. A pressure consequence with two different rank ranges

Assume the positive leading coefficient hypothesis of [AT181i §1](turn181i.md) in a frame of maximal coefficient. Use its sizes admitting the preceding turn, at fixed spectators or along sequences realizing the spectator-first estimates. Write
$$
 W=\Gamma_h(hm)^a,\qquad c=2/a,\quad g_0=2^{a/2},\quad
 q=(1+c)/(2(2^a-1)),\quad z_0=3(1+c)/4-q/2,\quad z_1=2q(g_0-1).
$$
Thus $U/W\to1$, $P/W\to c$, $Q/W\to q$, and $Q_h(2m)/W\to q+(1+c)/2$ by [SC170i](signed170i.md). For $\delta>0$ let $\mathcal P_\delta$ be the true transfer projection on eigenvalues at least $\|\widehat T\|\exp(-B\delta W/m)$.

For each fixed $\eta>0$ small, choose the two angular operators $Y,Z$ of SM at suitable pins and retain sorted ranks with log divided by $BW$ between $z_0-\eta$ and $z_1+\eta$, giving $E,F$. For **each** of these operators, say $E$, there exists a whole-row unit vector
$$
     v_E=\phi\,\operatorname{vec}(E^2)/\|E\|_4^2
$$
with one orientation as in §1 and product pin harmonic $\phi$, such that
$$
 \boxed{\quad
    \|\mathcal P_\delta v_E\|\ge e^{-o(BW)}\quad
           \text{for every fixed }\delta>0 .\quad}                   \tag{4}
$$
Here $1.4341<z_0<1.4342$ and $z_1<1.535$. The same choice works with $\delta$ sufficiently slowly tending to zero. This is a log estimate. The overlap itself can tend to zero.

Indeed [RW180i (4)–(5)](window180i.md) removes the small ranks at exponentially small relative cost in the full maximal positive integral. To remove the upper tail at $v=z_1+\eta$ use $\|Y\|_2^2\le e^{B(qg_0+o(1))W}$ by [AT168i (1)](angular168i.md) and maximality of the coefficient. Thus $\|Y_{>v}\|_4^4\le e^{-BvW}\|Y\|_2^4$ up to rounding, strictly below the fourth moment budget $e^{2B Q}$ in leading log. Use SM (3) and the analogous estimate on $Z$. Positivity of the separate contractions then gives pins with $\log I/B=Q+(P+U)/2+o(W)$ for the two retained tests. By (1)–(2) and $\|E\|_4,\|F\|_4\le e^{B(Q/2+Cb)}$, each fourth norm has this leading log and each $J_i$ after normalizing the ends has log per $B$ at least $U-o(W)$. Apply (3). Divide the free transfer by its top eigenvalue. Its $m$th power outside $\mathcal P_\delta$ has norm at most $e^{-B\delta W}$. Cauchy gives (4) on both ends. Taking the window tolerance slowly to zero is allowed by the same diagonal choice.

Separately let $v$ be **any** unit whole-row test with matrix rank at most $e^{BW t}$ across the two complete half arcs. Then
$$
   \|\mathcal P_\delta v\|^2\le
          \exp\{BW[\delta+q/3+t/6-1+o(1)]\}.                         \tag{5}
$$
At each pair of end pin values the rank does not increase, by factoring the matrix first. Apply [MT169i §3](moment169i.md)'s square bound to each of the two equal arcs, splitting each normalized section by singular square roots. Cauchy costs $Q/3+tW/6+Cb$ in log per $B$ for their pairing. Integrating the two original section norms costs at most one. On the projected space the normalized $m$th power has eigenvalues at least $e^{-B\delta W}$, proving (5). Each initial junction array belongs to its own following half. In particular the product pin functions in (4) add no rank.

The smaller contact of AT181i has rank exponent $d<0.8391$ at its center, below $6-2q>1.08$. Even allowing $t=0.85,\delta=0.02$ gives strict exponential exclusion in (5). That contact concerns a pin average and does not assert large overlap of the corresponding row test. The necessity of the large ranks in (4) applies at particular pins. It does not identify the maximizers of the two contacts.

For instance take a normalized projected $v_E$ in (4). Its largest $\lceil e^{BW(z_1+\eta)}\rceil$ squared Schmidt weights sum to at least $e^{-o(BW)}$ by overlap with the unprojected test. Hölder then bounds every fixed Rényi entropy of order greater than one by $BW(z_1+\eta+o(1))$, strictly below $BW(c-1)$ at small $\eta$. There is no corresponding assertion for the von Neumann entropy or a prescribed Perron vector.

**Remaining obstruction.** A strict leading loss for the tests in (4) would preclude this positive coefficient. The proof of (5) stops below their ranks. None of these statements forces a nonzero physical gap even if the coefficient vanishes.
