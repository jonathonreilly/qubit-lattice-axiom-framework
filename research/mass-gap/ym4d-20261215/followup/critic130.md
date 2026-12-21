# CR130. A heat density test with space first

Working argument. Use the volume-first pure isotropic four-dimensional Wilson SU(2) phases of [MP112 §§1,4](match112.md), [TL124 (1)](lifts124.md), tail triviality [ET54 (1)](tail54.md), the reflected phase transfer as in [MA63](match63.md), [PI129 (3)](pins129.md) and [WH129 §3](whole129.md), with their stated inputs. No empirical premise or independent verification.

## A simultaneous test

At each fixed inverse spacing $m$ and coupling $\beta_m$, write $a(n)$ for the ordinary full log heat per spatial site **after** infinite spatial volume as in [UC129i](uniform129i.md). Time links are integrated, both spatial half weights and the actual Perron divisor are used. For an integer $d$ set
$$
     D(d)=\sum_{k\ge0}(2^k d)^3 a(2^{k+1}d).
$$
Take $d/m\to\infty$. For $E>0$ assume, for every fixed $K>0$,
$$
   e^{K W_m} [ D(d)+ e^{2d E/m}d^3 a(2d) ]\longrightarrow0,          \tag{1}
$$
where $W_m$ is PI129 (2). Then the full centered buffered local completion of bounded raw second norms has edge at least $E$ on a common fixed-window refinement. The upper (1) remains open. Only the explicitly displayed terms involve growing periods. No torus estimate uniform in both lengths and no rate of tail triviality are needed.

**Proof.** Work first at one cutoff with $d$ exceeding all widths of a gauge-invariant event $A$ of mass $b>0$. Put $X=1_A$, $F=X/\sqrt b$, $V=F-E_\mu F$, and $H=-m\log R_\mu$ for the phase energy. The finite-cutoff estimate is
$$
 \|1_{[0,E]}(H)[V]\|\le
       (C D(d)/b)^{1/2}
         + (C e^{2d E/m}d^3 a(2d)/b)^{1/4}.                       \tag{2}
$$
To prove it use an even auxiliary side $s$ tending to infinity at this cutoff and $H_p=\lfloor s/(64p)\rfloor$. For arrays of translates of $X$ use any subset of the four axes with pitch $4p$ and count $H_p$ along each chosen axis, possibly different $p$ along different axes. Write $h$ for joint entropy per entry in nats. By the chain rule and translation, adding an unused axis of pitch $4p$ decreases $h$ by a nonnegative amount at most
$$
                  (G_{2p,s}+3p d_s)/N,
$$
where $N$ is the old count of entries, $G_{2p,s}$ the full log heat, and $d_s=\log\lambda_s-s^3 p_\infty$. Indeed apply TL124 (1) to each new copy versus all preceding copies. Widths in the added direction are at most $p$, transverse spans below $s/8$, the lag can be taken as $p$ by padding the past, and the full trace dominates the weighted neutral comparison. For fixed $p$ the numerator divided by $s^3$ tends to $a(2p)$ by the pressure limit. Deleting any axis increases $h$ weakly.

Write $h_s(p)$ for the three spatial axes with common pitch $4p$. Start at $h_s(2p)$, insert time at parameter $p$, drop $x$, insert $x$ at $p$, drop $y$, insert $y$ at $p$, drop $z$, insert $z$ at $p$, drop time. The four insertions each have $N\ge H_{2p}^3$. Thus
$$
    \limsup_{s\to\infty} [h_s(2p)-h_s(p)] \le C p^3 a(2p).
$$
Telescope over **finitely many** dyadic steps, then send $s$ to infinity. At the terminal pitch $4P$ all other entries lie outside the radius-$P$ box of the current entry after translation, for large $P$. Therefore $h_s(P)\ge H_\mu(X\mid\mathcal B_P)$, with $\mathcal B_P$ the exterior in ET54. This tends to $H_\mu(X)$ at this fixed cutoff by reverse martingale convergence, tail triviality and bounded binary entropy. Send $P$ to infinity last. This proves
$$
        \limsup_s [H_\mu(X)-h_s(d)]\le C D(d).
$$
It avoids interchanging an intersection of exterior algebras with a join by an infinite past on a remaining line.

Order the $n=H_d^3$ entries arbitrarily and write $Q_i=E_\mu(V_i\mid X_{<i})$, $U_i=V_i-Q_i$. Pinsker and the entropy chain bound $n^{-1}\sum E Q_i^2$ by $[H_\mu(X)-h_s(d)]/(2b)$. Translate the marks so their first time is zero for (2), since a positive buffer can be restored by contraction. The true reflected array $Y$ across time gap $d$ determines the opposite $U_i'$. It has information with the first array at most $G_{2d,s}+3d d_s$ by TL124. Conditioning on $Y,X_{<i}$, using $E[(U_i')^2]\le1$, binary Pinsker and Cauchy gives
$$
 \sum_i\langle [U_i],R_\mu^d[U_i]\rangle
      \le\sqrt{n I(X_1,\ldots,X_n;Y)/(2b)}.
$$
Project onto $[0,E]$, apply the triangle inequality in the normalized direct sum and send $s\to\infty$. This proves (2).

For a fixed support and positive clearance, masses below $e^{-K W_m}$ are negligible in reflected norm by PI129 for sufficiently large fixed $K$. For every remaining mass (1) makes (2) uniformly small. Pass from normalized indicators to arbitrary centered bounded-raw-norm families by WH129 §3. The bound at fixed time $t>0$ is $2(1+Et)e^{-Et}$ for unit real raw readings in the common limit. Only then send $t\to\infty$ and take closed span. This gives the edge, with simplicity and nonzero motion subject to the cited phase and calibration inputs. Total interacting continuum identification is separate.

## Scale and controls

For $2d\sim C m\log S$ with $W_m=o(\log S)$ on the PI129 regime, a sufficient condition is $m^3a(2d)\le S^{-\rho+o(1)}$, $\rho>0$, and $D(d)\le S^{-\eta+o(1)}$ for any $\eta>0$. The edge is then at least $\rho/C$. The second saving need not match the first. For example it follows from $m^3 a(2p)\le S^{-\eta+o(1)}(d/p)^{3+\epsilon}$ on all dyadic $p\ge d$ with a common error and $\epsilon>0$. Conversely a strictly positive $n^{-3}$ lower at all sufficiently large dyadic periods makes the series diverge. A fixed number of extra slow levels contributes zero to $a(n)$, so an abstract heat density alone cannot detect a hidden global degree of freedom. The spatial information, tail and visibility inputs are essential to the implication.
