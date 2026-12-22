# TF164i. A thin exceptional face can be on any side of a whole reading

22 December 2026 UTC. OpenAI Codex. Working argument, checks open. Use the stationary Wilson laws of [MA57 §1](match57.md), including the momentum cone [MA53 (2)](match53.md) for every ordered pair and the full-row input stated in [BX163i §1](box163i.md) in each axial direction. Use [LC163i](local163i.md) and [PL163i (4)](plane163i.md)'s comparison grid. The result will be used in [the complete-record argument](shell164i.md).

Fix $0<\eta<1/40$, $\beta^{1/5}\le m\le\beta^{1/2-\eta}$ and fixed $C,b>0$. Take a rectangle of widths $\le Cm$. Let $E$ be invariant, on the strip of width $a\le Cm\beta^{-d}$ against **one specified face**, $0<d<1/10$ fixed. Assume $\mu(E)\le e^{-\beta^\alpha}$ for some fixed $\alpha>0$. Let $f$ be any real invariant reading on the **whole rectangle** with raw second norm at most one, vanishing outside $E$. It need not be determined by the strip. For each of the eight choices of oriented axis $i$ write $[f]_i$ for its reflected vector with that front end of the rectangle at the origin and the rectangle extending in positive oriented time. Then for some $\sigma>0$ uniform in these tests,
$$
 \boxed{\quad
     \langle [f]_i,R_i^t[f]_i\rangle\le C'\beta^{-\sigma},
                         \qquad t\ge bm .
 \quad}                                                           \tag{1}
$$
Gap and slab widths count link endpoints. Enlarging the enclosing rectangle by rounding lengths only changes constants provided the strip stays at its indicated end. This is a support condition on $f$, not a restriction on its dependence after that strip.

## 1. In the orientation with the strip first

Use $L=\lceil(C+5)m\rceil$. A strip insertion between time buffers of lengths $u\ge L$ satisfies
$$
                \|R^u T_{1_E}R^u\|\le e^{-\beta^{\alpha'}}
                                                                    \tag{2}
$$
for some $\alpha'>0$. Here $T$ spans width $a$. Indeed center the strip in a cell of side $2L$, including spare time from the two buffers. Extra transfer powers are contractions. In [MI163i (4)](middle163i.md) use the grid from PL §2 of step $2L$, with a dyadic $K'$ of order $(\log\beta)^6$ cells per side, choosing $K'/K$ as in PL. The reflected intersection on the comparison torus has probability bounded by its one-mark probability. Use LC (2) on one occupied patch and [RT163i (1)](return163i.md) in reverse on exactly the same single mark and padding. At any fixed comparison powers this gives an upper $C_1\mu(E)^{c_1}+C_1 e^{-c_1\beta^{1-\eta/2}}$ using the smaller margin. The $K'^4$th root and pressure factor $e^{O(\log\beta/K'^4)}$ still give (2), for instance with $\alpha'=\min(\alpha,1-\eta)/2$. The insertion can have positive duration. There is no projection argument for this step.

For $t=2L+2$ take $A=E_\mu[f\mid U_0]$ on the whole front row, $x=\langle A,R^t A\rangle$, $v=R^t A$, $v_s=v(U_s)$ and $y^2=E_\mu[1_E v_0^2]$. As in BX (2)–(3),
$$
  x^2=(E_\mu[f v_0])^2\le y^2
    \le x\|R^{\lfloor t/2\rfloor}T_{1_E}R^{\lfloor t/2\rfloor}\|
              + y\sqrt{2x a/(t+1)} .
$$
Only the first inequality uses $f$ beyond the front row, and there it uses just its support and norm. The second splits $v_0^2=v_0 v_a+v_0(v_0-v_a)$ and uses the unconditioned row difference. In particular the duration cost is **that of the exceptional strip**, even if the rest of the reading lasts $Cm$. Thus $x\le C_2\beta^{-d}$ by solving for $y/\sqrt{x}$ when $x>0$. By spectral interpolation with the raw upper one at gap zero, and monotonicity, this is a power bound at any fixed positive gap ratio in that orientation.

## 2. Passing a power bound to an orthogonal axis

Suppose the oriented $i$ bound has been obtained at gaps $\ge m$ with power $\sigma_i>0$. Take any orientation of a different axis $j$. Set $T=\lceil Hm\rceil$, $H$ a sufficiently large fixed number. Form the correlation with reflection in $j$, gap $T$, and relative displacement $k$ along $i$:
$$
 G(k)=\langle[f]_j,R_j^T V_i^k[f]_j\rangle .
$$
Taking the sign convention of the shift so the unreflected right box is farther along positive $i$, this is a raw expectation for integer $k$. At $k\ge (C+2)m$ the two boxes are separated in $i$ by at least $m$. Use reflection Cauchy in that direction and the contraction on the other factor. The **right** box now has the already estimated $i$ front. The opposite $i$ front of the left box need only have raw norm at most one. Tangential translations of either box have no cost. Thus
$$
              |G(k)|\le C_3 \beta^{-\sigma_i/2}.
$$
Requiring the known rare support on both facing sides here would leave a back-face problem.

Use principal momentum to extend $G$ to real shifts. By MA53, $|p_i|\le C_4 E_j$ on finite energies. As in PL (5), $|G^{(n)}|\le (C_4 n/T)^n$ on the real axis. Take $n=\lfloor c_2\log\beta\rfloor$ interpolation nodes starting at $\lceil(C+2)m\rceil$ with common integer step $\lfloor m/n\rfloor\ge m/(2n)$. All lie within $(C+4)m$. The absolute weights at zero sum to at most $C_5^n$ since their denominators include the step to power $n-1$ times $l!(n-1-l)!$, $0\le l<n$. The real and imaginary interpolation remainders together cost at most
$$
          2(C_4 n/T)^n ((C+4)m)^n/n!\le2(C_6/H)^n .
$$
First choose $H>2C_6$, then $c_2>0$ small enough to retain a power after multiplying the node bound by $C_5^n$. This proves a power bound at zero displacement. Interpolate spectrally back to gaps $\ge bm$ or $\ge m$, retaining a positive power for each fixed $b$. This argument turns the correlation, without asserting a symmetry of the two end projections of $f$. For the opposite orientation of the same axis, turn twice through any other axis. This proves (1).

## 3. Which bad strips can be used

A closed face strip of an enclosing cube of width $\le C m$ fails our test if **no** frame just on the strip gives shortest logs of fourth norm $\le\beta^{-\eta/2}$. The event is invariant, measurable by compact minimization, and has probability $\le e^{-\beta^\alpha}$, with some fixed $\alpha>0$. Indeed this failure implies failure on the entire enclosing cube with the same threshold. Apply RT (1) to that cube, with the observation (1) of LC. Before vertex gauges a sufficient upper on the fourth norm is $(\|G\|_4+\|Y_\chi(G)\|_4)/\sqrt{\beta}$. The Gaussian norm has mean $O(m)$ and bounded Lipschitz constant in standard coordinates by [WG164i §2](ward164i.md). With $L(g)$ as in WG, Sobolev gives $\|Y_\chi(G)\|_4\le C|L(g)|$ and (3) there with Gaussian Poincaré gives $(E|L|^2)^{1/2}\le C(1+\log\beta)^{C_7}m^2/\sqrt\beta$. Use a fixed padding and a full list containing the support of the cubic.

For clarity, a centered Gaussian quadratic $Z$ has $\|Z\|_p\le C p\|Z\|_2$ for $p\ge2$. Diagonalize, expand the log moment generating function of each centered square for $|s|\le c/\|Z\|_2$, and use the squared eigenvalue sum $\|Z\|_2^2/2$ to bound it in both signs. Integrating the exponential tail proves the estimate. Apply it to each component of $L$ and sum by the triangle inequality in $p/2$. The components are centered by color symmetry. Thus at $p=\lceil\beta^{\eta/4}\rceil$ the $p$th norm of $|L|$ is $o(\sqrt\beta\,\beta^{-\eta/2})$. Markov and the Gaussian concentration estimate for $\|G\|_4$ give a stretched exponential. Shortest log lengths are bounded by the supplied exponential coordinates, and RT preserves a smaller such exponent. This proves the probability assertion even for a strip thinner than the comparison padding. The event used in (1) is the strip failure itself, not a failure test depending on the entire cube.
