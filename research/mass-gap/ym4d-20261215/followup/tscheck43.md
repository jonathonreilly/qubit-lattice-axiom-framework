# SC43. Spatial averaging before testing for a change

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tscheck43. Same-family working argument from [f89ff520](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/f89ff5208fa59e9c1c2b69f177b1ba5aa1aa710d). Uses [TS43 §§2–4, 7](tensor43.md), [AC43 §§2–3](critic43.md), [PL42 §§1–2](plane42.md), [AX42 §2 and appendix](critic42.md), [BF42 §3](freeze42.md) and [TR42 §§1–4](tensor42.md) as working inputs. No independent verification or construction.

In the setting of TS43 §1, ordinary isotropic Wilson SU(2), even spatial side $n$, infinite time first, true Perron normalization, full physical heat, $a\downarrow0$, $L=an\to\infty$, $2au\sim C_*\log L$, $C_*>0$, write
$$
 A=1+\log Z_{2u}=o(L),\quad T=L/A,\quad D=\log Z_{n/2},\quad
 m=\lfloor T^{1/4}/(\log T)^{3/2}\rfloor,\quad J=\lfloor T^{3/4}\rfloor.
$$
Take a real bounded gauge-invariant mark $|F|\le1$ supported in $[0,h]\times[-h,h]^3$, $ah$ bounded above and away from zero, $g=V(F)$ its initial-cut prediction, $\nu_g$ the spectral measure for $H=-a^{-1}\log R$. For each fixed $0<e<1/C_*$,
$$
 \boxed{\displaystyle
 \int_{[0,e]}\min(Tx,1)\,d\nu_g(x)\lesssim
 m^{-2/3}\asymp T^{-1/6}\log T.}                                      \tag{1}
$$
On the same band $[0,e]$ the bound also holds with the right side replaced by
$$
 \frac{\log m}{m}+\sqrt{\frac{D}{A m}}.                                \tag{2}
$$
The gain over TS43 and AC43 comes from reducing the noise at nearby times. A short spatial average suppresses it by PL42 before the time average is taken.

## 1. A first spatial difference with explicit losses

For $Y=1_{[0,e]}(H)g$ and any spatial axis translation $U$, one has, uniformly in positive integer $r$,
$$
 \|(1-U^r)Y\|^2\lesssim \frac{(1+ar)(\log T)^3}{T}.                    \tag{3}
$$
The same applies to the final-cut prediction by time reversal. TS43 §3 with large fixed difference order gives a subpower loss. To track this loss set $p=\lceil\log T\rceil$, $Q=\lceil256(1+\log p)^2\rceil$. Interpolate the value at 1 from the nodes $d_j=Qj^2$, $0\le j\le p$. Let $c_j$ be the cardinal polynomial coefficients at 1, so $\sum c_j f(d_j)=f(1)$ for degree at most $p$ by subtracting the interpolating polynomial and counting roots. Then $0\le c_0\le1$, and for $j>0$
$$
 |c_j|\le \frac1{Qj^2}\prod_{1\le i\le p,\,i\ne j}
                           \frac{i^2}{|j^2-i^2|}
 = \frac{2}{Qj^2}\frac{(p!)^2}{(p-j)!(p+j)!}\le\frac{2}{Qj^2}.
$$

Apply PL42 §2, proof of (6), to the bounded centered mark
$F'=(U^r-\sum c_jU^{rd_j})F/4$. Take buffer $b$ in lattice steps with
$W=ab\asymp Qp^2(1+ar)$, sufficiently large that $b\ge16rd_p$ and $b\ge 16h$. Use this only when $Qp^2(1+ar)$ is less than a sufficiently small constant times $T$, so all reflection placements fit. At axial log eigenvalue ratio $v$ the multiplier in the reflected expansion before squaring is
$$
 \tfrac14\left(e^{rv}-\sum c_j e^{rd_jv}\right).
$$
Taylor terms through $p$ vanish. Writing $q=b|v|$, the absolute remainder is at most
$C e^{q/16}(q/16)^{p+1}/(p+1)!\le C4^{-p}e^{q/2}$.
The two shifted pairings of PL42 at offsets $\pm b$ thus bound the reflected norm squared by $C16^{-p}$. Only integer displacements were used for the mark. The two transverse widths are unchanged. AX42 with the same counts as PL42 gives
$$
 \|(U^r-\sum c_jU^{rd_j})Y\|^2
 \lesssim 16^{-p}+ W/T+ e^{aue}\sqrt{A W\log^2 L/L^3}
 \lesssim W/T,
$$
since $T\le L$ and $C_* e<1$. Outside this range of $r$ use boundedness with $W$ replaced by $Qp^2(1+ar)$. Divide the first-difference triangle inequality by $\sqrt{1+ar}$ and take the finite supremum $S$ over $r\ge1$. As $\sum c_j=1$,
$$
 S\le C\sqrt{Qp^2/T}+ S\sum_{j=1}^p |c_j|\sqrt{d_j}
 \le C\sqrt{Qp^2/T}+S\,\frac{2(1+\log p)}{\sqrt Q}.
$$
The latter coefficient is below $1/2$. We obtain (3), in fact with $(\log T)^3$ replaced by $Qp^2=O((\log T)^2(1+\log\log T)^2)$. A supremum over all lattice steps avoids any regularity premise at one-link distances.

## 2. Improving the noise at short time lags

Average $F$ in the $x$ direction over $N=\lfloor T^{1/4}\rfloor$ points at even pitch $b_x$ with $ab_x\sim T^{1/2}$. Denote this spatial average by $\mathcal B F$. Its radius in $x$ is at most $h_x=h+(N-1)b_x$ and that in $y,z$ stays $h$. Use
$$
 G=J^{-1}\sum_{i=1}^J U_0^{2hi}\mathcal B F .
$$
For $ar=O(\log T)$ in the spare direction $z$,
$$
                   \|(1-U_z^r)G\|_2^2\lesssim(\log T)^4/T .         \tag{4}
$$
In fact put $B=(1-U_z^r)F/2$. By (3) both endpoint predictions of $B$ have squared low-energy norm $O((\log T)^4/T)$. For any two spatial translates, a time lag at least $v=2h\lceil C\log T\rceil$ with $C$ large gives the same bound on their absolute correlation, by Cauchy below $e$ and $e^{-a(v-h)e}$ above it. This estimate uses both endpoints, including for non-time-symmetric marks.

For distinct points of the $x$ average, apply PL42 (1) to $B$ and the other translate, with its averaging count equal to one, width parameter $v/2$ and separation parameter $b_x$. The unrestricted transverse axes there allow the $z$ shift. All distances are at least $b_x$ cyclically and $3v/2=o(b_x)$. The difference between equal-time correlation and that at lag $v$ is bounded by
$$
 C\left(\sqrt{v/b_x}+\sqrt{(1+D)b_x/n}\right)
 \lesssim T^{-1/4}\sqrt{\log T},
$$
using $1+D\le A$. The $N$ self-pairs cost $1/N$ after averaging. Thus $\|\mathcal B B\|_2^2\lesssim T^{-1/4}\sqrt{\log T}$. Cauchy gives this bound at all lags below $v$, constituting $O((\log T)/J)$ of the ordered time pairs. At the rest use the long-lag bound. This proves (4) without independence of any spatial or temporal samples.

## 3. Entropy, placement and return to the original word

Use $s$ divisible by four with $as\sim T/(128m)$ and $M=\lfloor n/(64s)\rfloor$. The $x$ radius, temporal extent and other radii of $G$ are all $o(s)$ because $as\asymp T^{3/4}(\log T)^{3/2}$. Keep one public uniform threshold and integrate after each fixed-threshold comparison. In TS43 §3 take the spare-axis buffer even with $ab\sim K\log T$, $K=64(1+C_*)$, as in AC43 §2. Then for each of the sloping array and the two straight arrays,
$$
 \overline{H_{\rm Sh}(\sigma)}=O(A).                                  \tag{5}
$$
For $b\ge 2u$ this follows from copying across $2h+2+b$ in $z$, TR42 (2) and (4). The mean bit mismatch is at most $C T^{-1/2}(\log T)^2$, costing $O(T^{-1/2}(\log T)^3)$ in binary entropy. Multiply by $O(A m^2)$. For $b<2u$ the choice of $K$ gives $T\le L^{1/32}$ eventually. Place $q\asymp L/(T+\log L)\gtrsim L^{31/32}$ time copies with gaps $2u$ inside a half time slab as in TS43 §3. Then $M\asymp A m$, and the average innovation pairing at $2u$ is $O(\sqrt{A/(q M(m+1))})\le L^{-2/5}$. BF42 (6)–(7) interpolate to $O(T^{-4})$ at $b$ with this $K$. Reflection Cauchy and (4) give the same per-bit entropy cost as above. Splitting the copies costs at most $qA$ by time data processing, then divide by $q$. This covers both regimes.

Use the straight rows at spacings $s/4+h_x+1$ and $s/4+h+1$ in $x$ and $y$, respectively. The categorical reflection in TS43 §7 now compares opposite orientations at distance $s/2$ in either axis. The prefix and target clear the reflection plane because $h_x,h=o(s)$. Reversing the order gives the second orientation. The expected number of successive mismatches on the sloping line is $O(A)$ by the same triangle argument. The projections $(k\pm j)s,(k\pm2j)s$ remain even. On fixing a pattern first, the diagonal bound is unchanged since the entire mark fits inside radius $s/10$. Apply TS43 (3) and the disjoint run grouping of §7 with group length $\lfloor m^{1/3}\rfloor$. The expected active fraction is $O(m^{-2/3})$. The threshold identity yields
$$
                    \|G-U_0^{ms}G\|_2^2\lesssim m^{-2/3}.
$$
For the alternative (2), take the straight array of AC43 §2 along $x$ with its large fixed spacing multiple, using radius $h_x$ there and $z$ for the spare comparison. Equation (5) still applies. AC43 §3 with pitch $2(d-h_x-1)$, even block origins and $k=\lceil K_2\log m+\sqrt{mD/A}\rceil=o(m)$ gives the bound (2) for the same displacement. The entropy of the selection, including its null values, remains in its variational estimate.

In either case the initial prediction is $J^{-1}\sum_{i=1}^J R^{2hi}\mathcal B g$. Its spectral multiplier on $\mathcal B g$ is bounded below on $[0,1/J]$. As in AC43 §3, the squared displacement dominates the initial prediction's quadratic form against $1-R^{ms-(2J+1)h}$, by positivity applied to the two endpoint predictions. Since $ams\sim T/128$ and $a(2J+1)h=o(T)$, this gives the claimed low-band bounds for $\mathcal B g$. By the sharper form of (3) and Jensen, the squared error on replacing $\mathcal B g$ by $g$ on $[0,e]$ is $O(T^{-1/4}(\log T)^2(1+\log\log T)^2)=O((\log m)/m)$. In both cases use the squared triangle estimate against a multiplier bounded by one.

## 4. A single diagonal removes the rest of the band

Use a different interpolation on the **original** $F$. Take $p=\lceil\log T\rceil$, $d_j'=1+j^2$ for $0\le j\le p$, $c_j'$ the interpolation coefficients at 0 on these nodes. Then
$$
 0<c_0'=\prod_{j=1}^p(1+1/j^2)\le e^2,\qquad
 |c_j'|\le 2e^2/j^2\quad(j\ge1).
$$
Indeed $\sum_{j\ge1}1/j^2\le 2$ by integral comparison, and the product bound of §1 applies to the other factors. Thus $\sum|c_j'|\le C_0=5e^2$, with Euler's number in this constant. Take $v=e_0+e_x$, $b_0=\lceil C_1 J/a\rceil$ with $C_0\exp(-C_1)<1/2$ and
$$
 B'=\left(F-\sum c_j' U_v^{b_0d_j'}F\right)/(1+C_0).
$$
This is a bounded gauge-invariant future mark. Its prediction is
$(1-\sum c_j' R^{b_0d_j'}U_x^{b_0d_j'})g/(1+C_0)$.
Spatial translations commute with $R$. On $[1/J,e]$ the sum has operator norm at most $C_0\exp(-C_1)<1/2$. Hence the projected norm of $g$ there is at most $2(1+C_0)$ times that of $V(B')$. This step needs no identification of the momentum of the low modes.

Use TR42 §§1–3 with private sign means $B'/2$, longitudinal rows along $x$ with even pitch $s'\sim K b_0d_p'$ for a sufficiently large absolute $K$, $m'\asymp n/s'$ such sites per row with at least this cyclic separation. Both transverse widths stay bounded in physical units, so the two transverse counts are $\asymp L/\log L$ at gaps $2u$. All time supports have width $O(b_0d_p')=o(n)$.

For each subset of $k\ge2$ distinct sites in a row, start on the ordinary torus with the product of the $k$ original $F$ marks. Use the single positive two-level diagonal transfer along $v$ in TS43 (4), equipping each mark with a displacement variable in that direction. Projected anchor separations in transfer steps are at least $s'/2$. On the polydisc of radii $s'/8$ the normalized trace is bounded by $Z_{n/2}^2/Z_n$ by the same dyadic padding and Schatten bound, with the tangential shift retained. Indeed the moving slabs before displacement need only width $O(h)$ and real gaps stay at least $s'/4-O(h)$. The integer displacements $b_0d_j'$ move the entire slab by $v$ per step and lie inside radius $s'/32$. The corresponding normalized interpolation functional in each variable annihilates powers through degree $p$. On degree $l>p$ its modulus is at most $(b_0d_p')^l$. Apply the functionals to the multivariate Taylor series, using Cauchy on radii $s'/16$. Thus the torus product of the $B'$ marks is bounded by
$$
 (Z_{n/2}^2/Z_n)
 \left(\sum_{l>p}(16 b_0d_p'/s')^l\right)^k
 \le (Z_{n/2}^2/Z_n)(4^{-p})^k
$$
for large $K$. A singleton has zero mean by translation. This argument uses one diagonal because the inverse bound above allows the spatial translation to remain in the prediction.

With $N'$ total readings, the one-row density expansion, TR42 (1) and transverse splitting TR42 (3) give sign divergence from fair per site $O(A/m'+4^{-p})$. For these signs the prefix prediction squares average at most twice this quantity. The projected squared error between the cut prediction of a sign and that of its prefix predictor averages at most $Ce^{aue}\sqrt{A/N'}$ by TR42 §3. Consequently
$$
 \nu_g([1/J,e])\lesssim A/m'+4^{-p}+e^{aue}\sqrt{A/N'}
 \lesssim T^{-1/4}(\log T)^2 .
$$
Here $m'\asymp L/(Jp^2)$, so the last error is at most $L^{-1+C_*e/2+o(1)} T^{-1/8}$. This completes (1) and (2), since $(\log m)/m\asymp T^{-1/4}(\log T)^{5/2}$.

### Joint control of time and momentum

There is a shorter way to obtain (3) and the needed high-band bound together. It gives, for $U=U_x$ or the analogous translation in any other spatial axis, $Y$ as in §1, $S_r=R^r U^r$ and **all** positive integers $r$,
$$
 \|(1-S_r)Y\|^2\lesssim Qp^2(1+ar)/T.                              \tag{6}
$$
Here $Q,p,c_j,d_j$ are those of §1. Apply the single diagonal calculation of §4 to
$(U_v^r-\sum c_jU_v^{rd_j})F/4$ with even lattice pitch $s'$ chosen by $as'\sim K W$, $W=Qp^2(1+ar)$, for $W\le cT$ with $c$ sufficiently small and $K$ sufficiently large. Indeed the new functional has total coefficient modulus at most one, all displacements at most $rd_p\le W/a$, and it still annihilates degrees through $p$. The unshifted support width is $o(W/a)$ uniformly, so the polydisc and all cyclic separations fit. The counts are $m'\asymp L/W$ and $N'\asymp L^3/(W\log^2 L)$. Applying the predictor estimate before the inversion step gives
$$
 \|(S_r-\sum c_j S_{rd_j})Y\|^2
 \lesssim W/T+4^{-p}+e^{aue}\sqrt{A W\log^2 L/L^3}\lesssim W/T.
$$
For $W>cT$ use contraction. With $S_0=1$ the weighted supremum argument at the end of §1 proves (6). Spectral decomposition gives $\|(1-R^r)Y\|\le\|(1-S_r)Y\|$ because for $0\le t\le1$ and $|z|=1$, $|1-t|\le|1-tz|$. By the triangle inequality $\|(1-U^r)Y\|\le2\|(1-S_r)Y\|$. This yields (3) with its sharper loss and, by $r=\lceil J/a\rceil$, a cost $O(JQp^2/T)=O((\log m)/m)$ on $[1/J,e]$. The separate interpolation in §4 saves the factor $Q$ on this last band.

## 5. Interpretation and attempted failures

Write $r$ for the smaller of the two rates in (1) and (2). A centered word with mass at least $\alpha>0$ on $[0,e]$ along a subsequence has mass at least $\alpha/2$ below $C_\alpha r/T$ there eventually. Indeed above this point the integrand is at least $C_\alpha r$ eventually. Thus
$$
 \langle g,R^{n/2}g\rangle\ge(\alpha/2)e^{-C_\alpha A r/2},
 \qquad Z_{n/2}-1\ge e^{-C_\alpha A r/2}.
$$
The latter uses orthogonality to the unique cutoff vacuum. For any fixed $\epsilon>0$ the following tests suffice to eliminate this mass.

* If $A\le L^{1/7-\epsilon}$, then $Ar=o(1)$ by (1), so a vanishing undifferenced centered return suffices irrespective of $D$.
* If $A(D+\log m)=O(m)$, then $Ar=O(1)$ by (2), again enough for vanishing returns. In particular $A\le L^{1/5-\epsilon}$ and $\limsup Z_{n/2}<2$ imply $D=O(1)$ and $Ar=o(1)$, so the heat alone then excludes the extra mass.

For $A\le L^{\delta+o(1)}$, $0\le\delta\le1$, TR42 §4 deals with fixed remaining bands below $(3-\delta)/C_*$. Under positive-time Gram matching to a strongly continuous positive-energy limit on a total centered family, continuous compact spectral tests including zero pass by polynomial approximation in $e^{-H}$ with zero constant. Those inputs would give simplicity and this edge on the intended complement. The corresponding ratio at every limiting wait and increment $d>0$ would be at most $e^{-d(3-\delta)/C_*}$. This leaves the interacting matching, totality, short heat and additional vacuum test open. The bounded marginalized two-circle read of [L29](lift29.md) at period $2u$ has mean between $Z_{2u}^{-2}$ and $Z_{2u}^{-1}$. A lower bound $\exp(-L^{1/7-\epsilon})$ therefore suffices for the first short test after reducing slack. Independent full replica pairs cost $k$ draws for relative RMS at most $1/\sqrt{k\,\mathrm{mean}}$ with exact evaluation. Shared sites and placements cannot supply these draws.

The entropy of a data-dependent sign is essential even with one fair input. Choosing the sign equal to this input changes a factor of expectation one to the constant two. TS43 first fixes the whole pattern, while AC43 pays the entropy of the selector. Neither rotates a conditional Wilson reference. Opposite orders of the straight-array comparison are essential for gluing two distances $s/2$ into a same-orientation displacement $s$. For a group of length $l$ in TS43 §7, any fixed witness covers at most $2(2D_0+1)$ rows per slope at exclusion distance $D_0$. Two witness hits may be on different rows, which costs another $2l$ in each projected strip. Subtracting the equations still bounds the spread of group starts by $4(D_0+2l)$, and disjoint starts have separation at least $l$. I found no defect there. A third reading in the spare axis sees the distinct change times alone. A common change costs just one witness in that reading, so this observation by itself gives no improvement here.

An independent two-state sector of energy $L^{-2}$ is static in the limit. Its log heat cost is at most $\log 2$. A total family cannot ignore that sector. In contrast, the massless Bose control of [GA30](activation30.md) with the zero oscillator removed violates $A=o(L)$ already by counting the nonzero momenta $2\pi j/L$ with $\|j\|_\infty\le L/(12\cdot 2au)$. Each contributes at least $-\log(1-e^{-1})$ to log heat. Neither is the interacting Wilson matching. Vanishing cutoff overlaps can still dominate arbitrarily late normalized cutoff waits. No extrapolation from finitely many lattice sizes is used.

Read the [prior digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round43.md), the TS43 and AC43 proof paths and supporting Wilson bounds. Targeted searches of main and open PRs on Wilson spatial averaging entropy, selected changes and Lagrange extrapolation found no matching derivation in the results. Broader PR hits included #10126, #10129 and #10131 on other topics. Literature searches on Wilson reflection positivity with entropy and on quadratic interpolation nodes gave no required external step. The coefficient and remainder arguments are included above. [Diagnostic](tscheck43.py) and [output](TSCHECK43.txt) exercise the finite estimates, one adverse adaptation and scalar controls. No Wilson pressure is evaluated.
