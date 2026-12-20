# SR115. Selecting a volume-first Wilson phase on one ordinary spatial row

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching probe. Working argument from [MC114](match114.md), [PE55 (1)–(2)](period55.md) and [PV109 (4)](phase109.md). No independent verification, formal audit, framework axiom or empirical premise.

## 1. Quantifiers and result

Take the ordinary isotropic four-dimensional SU(2) Wilson law with probability Haar and plaquette exponent $\beta$ times the half trace at $0<\beta<\infty$. Hold $s$, the spatial side, fixed when changing the time period $v$. Write $P_v$ for the periodic probability, $R$ for the actual transfer including temporal data and both spatial halves, divided by its true Perron value $\lambda_s$, in stationary coordinates $\pi$. Write $M_x$ for its stationary path transition started at row $x$, $k_v$ for the symmetric density of $R^v$ against $\pi$, $G_v=\log\operatorname{Tr}R^v$, and
$$
 d_s=\log\lambda_s-s^3p_\infty,\qquad A=G_s+s d_s,
$$
with $p_\infty$ the four-dimensional bulk pressure in the same normalization. Assume PE55 and any stationary translation-ergodic Wilson law $\mu$ at the same coupling satisfying [MA63 (1)](match63.md), as in MC114. Use $8\mid s$, an even width $w\ge2$, $J=s/w\to\infty$. The coupling and phase can vary with $s$.

Suppose for fixed $C<\infty$, $\epsilon>0$,
$$
             G_{s/2}\le C\log J,\qquad A\le (2-\epsilon)\log J.        \tag{1}
$$
There is **one gauge-invariant event $H$ on the single spatial row at time zero** such that
$$
 -\log P_s(H)=A+o(1),\qquad
 \|(P_s(\cdot\mid H))_{\mathcal B}-\mu_{\mathcal B}\|_{\rm TV}=o(1). \tag{2}
$$
Here $\mathcal B$ contains all links of a four-box of width $w$ at times $[w,2w]$. Use total variation as a supremum over events. The event works for all tests on that box. The entropy budget comes from the full ordinary four-torus. This is a smaller pin set under a stronger hypothesis than MC114, whose remote four-boundary permits arbitrary $A$. The more general condition (6) uses the actual trace drop. The bound is additive even for rare selections.

## 2. A squared likelihood estimate on the actual circle

Let $t=2w$, eventually $t<s/2$. Under $P_s$ the row at zero has law $\eta_s(dx)=e^{-G_s}k_s(x,x)\pi(dx)$. Write $\eta_s M_t$ for the path of length $t$ with the same initial row and ordinary Perron transitions, retaining all temporal links. By integrating out the complementary arc,
$$
 \frac{d(P_s)_{[0,t]}}{d(\eta_s M_t)}=L(X_0,X_t),
 \qquad L(x,y)=\frac{k_{s-t}(x,y)}{k_s(x,x)}.
$$
No periodic endpoint is replaced by a stationary draw in this identity. Split the numerator as the inner product of $k_{s/2}(x,\cdot)$ and $k_{s/2-t}(y,\cdot)$ in $L^2(\pi)$. Cauchy gives
$$
 L(x,y)^2\le \frac{k_{s-2t}(y,y)}{k_s(x,x)},\qquad
 E_{\eta_s M_t}(L-1)^2\le e^{G_{s-2t}-G_s}-1=:\Delta.                \tag{3}
$$
Indeed the denominator cancels the tilt of the first marginal. Integrating $k_t(x,y)$ against $\pi(dx)$ gives one. Subtract one since the relative density is normalized. This proof applies at fixed cutoff to every integer $1\le t<s/2$. It bounds the mean conditional chi-square divergence on a whole segment and uses the trace at the same spatial side at both periods.

For a row density $0\le r\le 1/p$ of mean one under $\eta_s$, and any mark $0\le D\le1$ of the segment, put $a=E_{\eta_s M_t}rD$. Then
$$
              E_{P_s}rD\le a+\sqrt{a\Delta/p}.                     \tag{4}
$$
Apply Cauchy to $E_{\eta_s M_t}rD(L-1)$ using $(rD)^2\le rD/p$. The small factor $a$ is important when the selected row has probability much less than the unconditional error in (3).

## 3. Apply the estimate uniformly before choosing the test

Let $Q$ be the stationary PE55 extension on the spatial torus reproducing the entire inner half-side process, with row law $\nu$. By PE55 (2) and [MC114 (2)](match114.md),
$$
 D(Q_{[0,t]}\Vert\nu M_t)\le t d_s,\qquad D(\nu\Vert\eta_s)\le A .
$$
For the latter, on $[0,s/2]$ glue two conditionally independent copies of the segment given its two ends, traversing the second backwards. Their periodic entropy is twice the segment entropy to $l(X_0)l(X_{s/2})M$, plus $G_s$ minus the mutual information of the two ends, $l^2=d\nu/d\pi$. Projection gives the stated bound.

For any $|F|\le1$ real on $\mathcal B$, average it to $U$ on a spatial grid of $\lfloor s/(8w)\rfloor^3$ positions of stride $w$ inside the half-cell. Put $D=|U-\mu F|^2/4$. We may gauge-average the local test first since the pin is away from its vertices. PV109 (4) gives $E_QD\le C J^{-2}$ by the tangential density bound from MA63. For two probabilities the difference of square roots of their expectations of a $[0,1]$ mark is bounded in absolute value by the square root of relative entropy. Indeed use the reverse triangle inequality on square-root densities, then Jensen on their overlap. Consequently
$$
                     E_{\nu M_t} D\le C'(J^{-2}+t d_s)=:\kappa .
$$
For $0<\rho<1/2$ put
$$
 p=\exp[-(A+h_2(\rho))/(1-\rho)],\qquad
 h_2(r)=-r\log r-(1-r)\log(1-r).
$$
The MC114 clip gives a common normalized gauge-invariant row density $r$ against $\eta_s$ with $r\le1/p$ and $r\le (d\nu/d\eta_s)/\rho$. Indeed take the minimum of these two caps and normalize down. If the region where the first cap wins has $\nu$-mass at least $1-\rho$, its $\eta_s$ mass is at least $p$ by binary entropy. Otherwise the complementary integral already exceeds one.

For this single $r$ the first term in (4) is at most $\kappa/\rho$, uniformly in $F$. Hence
$$
             E_{P_s}rD\le \kappa/\rho+\sqrt{\kappa\Delta/(\rho p)}.  \tag{5}
$$
In particular (1) may be replaced by the more general condition
$$
      (1+A)(J^{-2}+t d_s)\big(1+e^A\Delta\big)\longrightarrow0.     \tag{6}
$$
Take $\rho=\sqrt{(J^{-2}+t d_s)(1+e^A\Delta)/(1+A)}$. Then $\rho(1+A)\to0$, so $-\log p=A+o(1)$ and (5) vanishes. Under (1), $t d_s\le 2A/J$ and $\Delta=O(J^{-1}\log J)$ by convexity and monotonicity of $G_v$ on $[s/2,s]$, since $G_{s-2t}-G_s\le (4t/s)(G_{s/2}-G_s)$. This proves (6). It follows that $|E_{P_s}rU-\mu F|=o(1)$ uniformly.

Average the inverse spatial translates of $r$ over the same grid to obtain a single density on the same row for the original $F$. Its cap and normalization persist. Convert this density to an event of probability $p$ as in MC114 §3. The compact row space has a continuous map into the total variation laws of the box conditional on the row, by positivity and continuity of the finite integral. Partition it into gauge-invariant cells of vanishing image diameter. In each take a gauge-invariant subset of mass $p$ times its weighted mass using thresholds of a tangential plaquette half trace. This trace has no atom even upon restriction, by a private edge and absolute continuity to Haar. Matching cell masses costs at most the image diameter in variation. This proves (2).

## 4. Scope

For $s=m^{12}$ and $S=s/m$ one may use $w$ of order $m\log S$ in (1). Thus a sufficient criterion for matching the ordinary diagonal to every indicated phase is vanishing variation response of the width-$w$ box to events on just that row of probability at least $e^{-A-\eta}$ for any fixed $\eta>0$. The threshold may use a valid upper bound on $A$. This statement follows by the triangle inequality and (2). It leaves open the response itself, (1) on either physical calibration, interacting field identification and unrestricted rare normalized readings. The bounded selected Grams inherit simplicity under MA63 and motion on the separate RC113 crossing with its hypotheses. Under (1) and those of SA114 on that crossing, monotonicity alone does not give the earlier heat bound at $B/m\sim C\log S$. That separate upper remains necessary for the SA114 edge conclusion.

## 5. Endpoint control for the one-row implication

Here is a finite reversible control outside Wilson theory. It tests the exponent in deriving (2) from a stationary extension, concentration of its spatial means and a periodic trace. Put $b=1/s$, $a=b^2/(1-b)$, $w=2$, $N=s^2/8$. On $N$ ordinary labels and $N$ trap labels take a symmetric stochastic matrix
$$
 T=(1-s^{-5})\begin{pmatrix}
   a I+(1-b-a)J_N & b I\\ b I & (1-b)I
 \end{pmatrix}+s^{-5}J_{2N},
$$
where $J_k$ has all entries $1/k$. It has strictly positive entries. On the two constant label spaces its eigenvalues are $1$ and $z=(1-s^{-5})(1-2b)$. For each contrast of labels the two by two block has determinant zero and nonzero eigenvalue $r=(1-s^{-5})(1-b+a)$. Its projection at $r$ has ordinary diagonal $d=a/(1-b+a)$. Thus the transfer is positive semidefinite and $G_v=\log(1+z^v+(N-1)r^v)$.

Take $Q$ to be the independent uniform ordinary process and $\nu$ its marginal. It has relative entropy rate to this transition at most $d_s=-\log[(1-s^{-5})(1-b-a)]=O(1/s)$, by the ordinary minorization. Its row-to-stationary density is 2 on its support, so the endpoint versions of PE55 (2) hold with this $d_s$. The spatial test here reads only the ordinary-or-trap status, replicated at every placement. It cannot see the label. Its spatial average has zero variance under $Q$ even though the pin may use the entire label. Then $s d_s\to1$ and $A=G_s+s d_s=2\log(s/w)-\log 2+o(1)$ and $G_{s/2}=2\log(s/w)+O_w(1)$.

In the periodic trace at $s$, for any integer $1\le j<s$, the probability of an ordinary label at $j$ given an ordinary label at zero is
$$
 \frac{(1+z^j)(1+z^{s-j})/(4N)+(1-1/N)r^s d^2}
 {(1+z^s)/(2N)+(1-1/N)r^s d}.
$$
Indeed sum $T^j(x,y)T^{s-j}(y,x)$ over ordinary $y$, using the two orthogonal constant and contrast projections, then divide by $T^s(x,x)$. For a trap label at zero replace both plus signs in the numerator by minus signs, $d^2$ by $d(1-d)$, and $d$ in the denominator by $1-d$. The latter probability tends to zero. In the former at fixed $j=w$, $s^2 d\to1$, $r^s\to e^{-1}$ and $z^s\to e^{-2}$. Its limit is
$$
 \frac{1+e^{-2}}{1+e^{-2}+e^{-1}/4}<1.
$$
No event, or even positive reweighting, on a single row achieves the ordinary mark of $Q$. Independent uniform auxiliary variables on each row make the control nonatomic without changing this conclusion. In contrast two different ordinary labels imposed at the two ends exclude the leading return through one private trap. This is an obstruction to extending the one-row estimate to the critical coefficient from these abstract inputs alone. It asserts no hidden trap in the Wilson law.

## 6. A finite spectral alternative to testing rare row events

Assume (1). Take simultaneous orthonormal eigenvectors of $R$ and spatial translations with eigenvalues $r_a$ and lattice momenta $p_a$, omitting zero transfer eigenvalues. Only finitely many eigenvectors enter the test below by compactness. Distances between momenta use principal angles coordinate by coordinate. Use
$$
 \ell=\lceil4\log J\rceil,\qquad b=\lfloor s/(32\ell)\rfloor.
$$
For a real gauge-invariant box mark $|F|\le1$, put $F_c=F-E_{P_s}F$. Translate it from $[w,2w]$ back to $[0,w]$ for its insertion $K$, the $w$-step Perron transition kernel marked by $F_c$, with the starting row as its first argument. In particular $\|K\|\le2$ by domination by $2R^w$. Let
$$
 \mathcal V(F)=e^{-G_s}
 \sum_{a,b'\ \mathrm{in\ range}}
        r_a^{s-4w} r_{b'}^{2w} |\langle b'|K|a\rangle|^2,
 \qquad
 \begin{cases}
 -\log r_a\le 3(C+4)\log J/s,\\
 -\log r_{b'}\le 2\log J/w,\\
 |p_a-p_{b'}|_\infty\le 2\pi/b .
 \end{cases}                                                      \tag{7}
$$
Then uniformly over all the phases in §1,
$$
        |\mu F-E_{P_s}F|\le o(1)+(1+o(1))e^{A/2}\sqrt{\mathcal V(F)}. \tag{8}
$$
Thus $e^A\mathcal V(F)\to0$ suffices for each required bounded product. A uniform version yields box variation. The sum includes the diagonal and the entire unresolved low band. There is no assumption that the Perron vector alone contributes.

To prove this, before inverse translating the density in §3, further average $U$ by the sum of $\ell$ independent lattice shifts, each uniform on $\{0,\ldots,b-1\}^3$. This specifies deterministic averaging weights. The extra displacement is at most $s/32$ per coordinate, so all tests fit inside the half-cell. Jensen under $Q$ preserves the estimate on $D$, hence (5) still gives $E_{P_s}rU=\mu F+o(1)$ for this new $U$. Put $V=U-E_{P_s}F$. By conditional projection at the pin and Cauchy,
$$
 |E_{P_s} rV|^2\le (p^{-1}-1)
 E_{P_s}|E_{P_s}(V\mid X_0)|^2
 \le (p^{-1}-1) E_{P_s}(\theta V)V .
$$
For the second inequality, condition on $X_0,X_{s/2}$. The two halves are independent reflected bridges and the last return is the squared norm of the prediction with both rows. This is reflection at the pin in the **ordinary** law. It does not reflect a conditionally selected law across the middle of its box.

As in [MC113 (5)](match113.md), the last return is the unrestricted sum in (7) with an extra squared modulus of the spatial averaging multiplier at $p_a-p_{b'}$. Indeed the trace before division by $e^{G_s}$ is $\operatorname{Tr}(K_U^*R^{2w}K_U R^{s-4w})$ with $K_U$ the average of the corresponding spatial conjugates of $K$. The multiplier has modulus at most 1. Outside the momentum range, one of the new one-coordinate factors has modulus at most $\pi/(b|p_{a,j}-p_{b',j}|)\le1/2$ by the geometric sum, with principal difference. Thus the squared multiplier is at most $4^{-\ell}$ there. Its cost is $O(J^{-4})$, since the unrestricted sum without multipliers is bounded by the raw second moment of $F_c$ by reflection Cauchy.

For outer indices $a$ above the indicated energy, sum each column with $\|K\|\le2$, retaining $r_a^{s/2}$ and using $s/2-4w\ge s/3$ eventually. The price is at most $4J^{-C-4}e^{G_{s/2}-G_s}$. For inner indices $b'$ above their threshold use $r_{b'}^{2w}\le J^{-4}$, at cost at most $4J^{-4}e^{G_{s-4w}-G_s}$. Both are $O(J^{-4})$ by (1) and the secant bound in §3. These errors vanish even after multiplication by $p^{-1}=e^{A+o(1)}$. This proves (8).

When applying (8) or (2) to a reflected Gram, translate the **whole** two-sided product into the selected box. Its original reflection plane moves with it. In centered box coordinates this is a reflection in the translated interior, distinct from the time-zero pin used in proving (8). Positivity in the limit comes from matching the volume-first law. Neither (7)'s smallness nor (1) has been shown on an interacting calibration. A constant color shared across the entire torus would survive the equal-momentum diagonal of (7) when visible to $F$, whereas a hidden independent transfer sector on which the centered mark has zero matrix elements incurs no such charge.

[Exact algebra checks](checks115.py) · [output](CHECKS115.txt). These are finite stress tests only.
