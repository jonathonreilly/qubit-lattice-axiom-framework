# MC114. Selecting a volume-first phase by two periodic rows or one remote boundary

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching probe, input 26cf3066dad10fcdf7f2f1b9c58c9c59475ce5a6. Same-family working argument. No empirical or framework premise, independent or formal verification.

## 1. Statement

Use the actual isotropic pure Wilson SU(2) law, Haar probability, plaquette exponent $\beta$ times half trace, $0<\beta<\infty$. Write $P$ for the ordinary periodic $s^4$ law, $8\mid s$, $X_j$ its full spatial row at time $j$. Use the normalized transfer $R$ including both spatial halves, temporal integrations and the true Perron divisor $\lambda_s$. Put $G_v=\log\operatorname{Tr}R^v$, $d_s=\log\lambda_s-s^3p_\infty$ for infinite-volume log pressure $p_\infty$. Use [PE55 (1)–(2)](period55.md) and take any stationary translation-ergodic Wilson phase $\mu$ satisfying [MA63 (1)](match63.md) at the same coupling. These inputs remain hypotheses. Then
$$
  0\le A=G_s+s d_s\le 15G_{s/2}.
$$
Take even widths $w\ge2$ with $w(1+A)/s\to0$. There is one gauge-invariant **event** $H$ on two spatial rows of this ordinary torus such that
$$
 -\log P(H)\le A+o(1+A),\qquad
 \|P(\,\cdot\mid H)_{\mathcal B}-\mu_{\mathcal B}\|_{\rm TV}=o(1).
 \tag{1}
$$
Here $\mathcal B$ contains all links in a four-box of width $w$. The rows are separated by between $s/8$ and $s/4$ and both are at temporal distance at least $w$ from the box. A common translation can place the box at the origin. Total variation is the supremum over events. The choice of $H$ can depend on the phase but works for **all** tests in that box simultaneously. It uses no independent coin.

**A second choice removes the size restriction on $A$.** For every $w=o(s)$ the same conclusion (1) holds with a single gauge-invariant event on a boundary of fixed lattice thickness at distance of order $s$ in place of the two rows. Section 3a proves this without the PE55 extension or any heat hypothesis on the crossing. If $(1+A)(w/s)^2\to0$, the boundary cost even satisfies $-\log P(H)\le A+o(1)$ with an **additive** vanishing error. The cost itself can still be very large.

At spacing $1/m$, $s=m^{12}$, $S=s/m$, an early bound $G_B=o(S)$ at $B/m\sim C\log S$ suffices for $w/m\to\infty$ in (1), with cost $o(S)$. No late normalized trace near one is needed. Thus a selected ordinary sequence matches every prescribed such volume-first phase locally, including all bounded buffered Grams. At the separate [RC113 (1)](robust113.md) calibration this gives a moving matched phase with simple vacuum on the inputs there, and edge at least $2/C$ under that early bound alone as detailed below. The boundary choice also works with the larger allowance of [SA114](rectangles114.md). At [CQ111 (5)](calibrate111.md) motion after this selection remains a separate question. Selection can be rare. Section 4 gives a test on the ordinary law for dispensing with it.

## 2. Close a stationary segment and charge the endpoints only once

Write $\pi$ for the stationary Perron row law and $k_t$ for the symmetric kernel of $R^t$ relative to $\pi$. Use $n=s/2$. Let $Q$ be the PE55 extension restricted to $[0,n]$, retaining temporal links. It has common row marginal $\nu=l^2\pi$ and agrees with $\mu$ on the entire process strictly inside a spatial half-side box. For stationary path measure $M$ on this segment,
$$
   D(Q\Vert l(X_0)l(X_n)M)\le n d_s .
$$
At finite cutoff the endpoint entropies are finite by PE55. Let $q$ be the two-end law of $Q$, $I=D(q\Vert\nu\otimes\nu)$, and $J$ its mean conditional relative entropy to the $M$-bridges given the ends. Disintegration gives
$$
 D(Q\Vert l(X_0)l(X_n)M)
   =J+I+D(\nu\Vert\pi)-E_q\log k_n .
$$
Indeed the reference end density against $\pi^2$ is $l(x)l(y)k_n(x,y)$, with the same bridges as $M$. Glue two conditionally independent $Q$ segments at their common ends with joint law $q$, traversing the second backwards, reversing oriented links. Call this circle law $W$. Under $P$ the ends instead have density $k_n^2 e^{-G_s}$ against $\pi^2$ and, conditionally, two independent $M$-bridges by the Wilson slab product and reflection. Hence
$$
 D(W\Vert P)=2J+I+2D(\nu\Vert\pi)-2E_q\log k_n+G_s
            =2D(Q\Vert l(X_0)l(X_n)M)+G_s-I\le A-I .
 \tag{2}
$$
This identity does not assert a Markov property for $Q$ or for $W$. In particular $I$ is subtracted once.

Place consecutive disjoint transition blocks of length $t=4w$ in $[s/8,s/4]$, starting at $a_i=s/8+it$ for $0\le i<N=\lfloor s/(8t)\rfloor$. In the forward entropy chain starting with $X_0$, each next block after the observed past has reference law under $P$ depending only on $Z_i=(X_0,X_{a_i})$. This follows by closing the remaining path back to $X_0$. Conditional Jensen reduces the target past to $Z_i$. Thus some $a=a_i$, $Z=Z_i$, satisfies
$$
 D(Q_Z\Vert P_Z)\le A,\qquad
 E_{Q_Z}D\big(Q(\text{block}\mid Z)\Vert P(\text{block}\mid Z)\big)
                  \le A/N .                                       \tag{3}
$$
In the first inequality use (2) and projection. For the second, sum the reduced conditional costs before choosing $i$. All blocks lie on the first segment. The law $P$ with just the $Z$ marginal replaced by $Q_Z$ therefore matches the whole inner block up to $\sqrt{A/(2N)}$ in variation. Ordinary likelihood truncation can spend much more than $A$ to implement that replacement.

## 3. One deterministic event for the entire box

Place the time interval of $\mathcal B$ in $[a+w,a+2w]$. For any real test $|F|\le1$ on the box, average it over a spatial $J_0^3$ grid of stride $w$ strictly inside the spatial half-cell, $J_0=\lfloor s/(4w)\rfloor$, obtaining $U$. One can first gauge average $F$ since the conditional laws given $Z$ and the phase are invariant at vertices of the observation box. By [PV109 (4)](phase109.md) from MA63, $E_Q|U-\mu F|\le C/J_0$. Indeed integration in one angle leaves a density bounded by a constant times the inverse maximum of the three remaining absolute angles. Split at $1/J_0$ and use the squared averaging multiplier's integral $J_0^{-3}$ outside. Therefore, with $Y(Z)=E_P(U\mid Z)$,
$$
 E_{Q_Z}|Y-\mu F|\le C/J_0+\sqrt{2A/N}=b,\qquad b=o(1).
$$
Take $\epsilon=\sqrt b<1/2$ (or any larger vanishing value) and use the gauge-invariant extension in PE55. Put
$$
 p_*=\exp\left(-\frac{A+h_2(\epsilon)}{1-\epsilon}\right),\quad
 h_2(x)=-x\log x-(1-x)\log(1-x),\qquad f=dQ_Z/dP_Z .              \tag{4}
$$
The clipped likelihood $g=\min(f/\epsilon,1/p_*)$ has $E_Pg\ge1$. Indeed put $D=\{f\ge\epsilon/p_*\}$. If $Q_Z(D)\ge1-\epsilon$, binary relative entropy in (3) gives $P_Z(D)\ge p_*$, so the integral on $D$ suffices. Otherwise the integral on $D^c$ exceeds one. Thus $r_0=g/E_Pg$ satisfies both $r_0\le f/\epsilon$ and $r_0\le1/p_*$. For every test above,
$$
 |E_P r_0 U-\mu F|\le E_P r_0|Y-\mu F|\le b/\epsilon\le\epsilon.
$$
By spatial translation invariance the left side is $|E_P r F-\mu F|$ where $r$ averages the inverse grid translates of $r_0$. This single gauge-invariant density on the same two rows has cap $1/p_*$ and works simultaneously on the entire box. The likelihood uses the unknown extension.

Finally the conditional law $K_z$ of the entire observation box under $P$ given $Z=z$ is continuous in total variation on the compact row pair space. Its density is a ratio of integrals of continuous strictly positive finite Wilson weights. It is constant on row gauge orbits since the observed vertices avoid those rows. Partition the row space into finitely many gauge-invariant measurable cells of $K_z$-diameter at most $\epsilon$, using preimages of a finite cover of the image. In each cell $D$ take a gauge-invariant subset of mass $p_*\int_D r\,dP_Z$. A spatial plaquette half trace in the first row has no atoms even restricted to $D$, by absolute continuity against Haar and integration over one private edge, so a threshold suffices. The union $H$ has probability $p_*$. Its conditional box law differs from the weighted one by at most $\epsilon$ since the normalized masses in each cell coincide. This proves (1) with error $2\epsilon$. The number of cells and the cost of finding this event are uncontrolled.

## 3a. One remote boundary at arbitrary pressure cost

Replace the two pinned rows by a four-dimensional Wilson boundary. This permits (1) at **every** even $w=o(s)$, regardless of $A$. The only inputs here are the finite half-cell comparison [PV109 (3a)](phase109.md), the spatial mean estimate used above and the Wilson conditional law.

Center coordinates at the middle of the half-cell. Write $I_j$ for all links with both endpoints in $[-j,j]^4$, and $Z_j$ in this subsection for the link record $I_{j+3}\setminus I_j$. Every plaquette touching $I_j$ uses only links of $I_j$ or this record. Consequently, under either $P$ or $\mu$, the conditional law on $I_j$ given its whole exterior is the same normalized Wilson kernel depending only on $Z_j$. This statement includes crossing links in the exterior. Take
$$
 j_1=\lfloor s/6\rfloor,\qquad j_0=\lfloor s/12\rfloor,\qquad
 J_0=\lfloor s/(64 w)\rfloor .
$$
The larger record is strictly inside the PV109 half-cell for large $s$. Thus $D(\mu_{Z_{j_1}}\Vert P_{Z_{j_1}})\le A$ by projection. In (4) use this marginal likelihood as $f$, take $b=C/J_0$ and $\epsilon=\sqrt b$. Indeed for the centered box and all its $J_0^3$ grid positions of stride $w$ the entire average $U$ lies in $I_{j_1}$. With $Y=E_P(U\mid Z_{j_1})$ the common conditional kernel gives
$$
 E_{\mu_{Z_{j_1}}}|Y-\mu F|\le E_\mu|U-\mu F|\le C/J_0.
$$
There is no entropy error inside the boundary. Apply the clipping and inverse spatial averaging in §3. Every translated outer record remains exterior to $I_{j_0}$, since shifts have maximum coordinate less than $s/64$. The resulting density $r$ has expectation one, cap $1/p_*$ and $|E_P r F-\mu F|\le\epsilon$ simultaneously for all unit-bounded tests on the centered box.

Now project to the **fixed smaller** record by $\widetilde r=E_P(r\mid Z_{j_0})$. The cap and normalization persist. For every test on $I_{j_0}$ the common Wilson conditional kernel under $P$ gives $E_P r F=E_P\widetilde r F$. This projection uses exterior measurability of $r$ and would be unwarranted after shifts reaching the smaller interior. Gauge invariance survives by equivariance of conditional expectation, with gauge averaging of a version if necessary. Purify as in §3 using the continuous conditional box kernel given $Z_{j_0}$ and a tangential plaquette wholly in $Z_{j_0}$ on the face at coordinate $j_0+2$. This gives a **single** event of probability $p_*$ on $Z_{j_0}$ with box variation at most $2\epsilon$. The observation box is fixed after the construction. Neither an extra translation draw nor a different event for each observable is required.

**Additive precision.** When $(1+A)/J_0^2\to0$ the loss in the exponent can be made $o(1)$. Put $\rho=1/(J_0\sqrt{1+A})$ and use (4) and the clipped likelihood with $\rho$ in place of $\epsilon$, denoting the probability there by $p_\rho$. By the same conditional Jensen argument and the *second* moment in PV109 (4),
$$
 E_{\mu_{Z_{j_1}}}|Y-\mu F|^2\le C/J_0^2,\qquad
 E_P r_0|Y-\mu F|\le \frac{\sqrt C}{J_0\sqrt\rho}
           =\sqrt C\left(\frac{1+A}{J_0^2}\right)^{1/4}.
$$
Indeed use Cauchy under $r_0P$ and $r_0\le f/\rho$. Purify at that last error tolerance, with event probability $p_\rho$. Since $A\rho\to0$ and $h_2(\rho)\to0$, $-\log p_\rho=A+o(1)$. For $w$ of order $m\log S$ this covers the full SA114 allowance below since $J_0\asymp S/\log S$ and $A\le15G_B$.

## 4. A test for leaving the ordinary torus unconditioned

Let $D_w(p)$ be the supremum of the variation distance between the ordinary box law and its law conditional on a gauge-invariant event of probability at least $p$ on a pair of rows as in (1), with the indicated margins. It suffices to test rows at times $a_i,0$ relative to the corresponding box positions of §3. Then
$$
 \sup_\mu\|P_{\mathcal B}-\mu_{\mathcal B}\|_{\rm TV}
       \le D_w(p_*)+2\epsilon .                                    \tag{5}
$$
The supremum is over the phases in §1. A common upper on $A$ can replace it throughout, e.g. $15G_B$. A sufficient open condition with $G_B=o(S)$ is vanishing $D_w(\exp[-16(1+G_B)])$ for some even $w/m\to\infty$ sufficiently slowly that $w(1+G_B)/s\to0$. One may keep just the time locations used in the proof. Unlike a test on all balanced bits, (5) asks whether the selected rows change a *local* law. It can ignore invisible levels, but it reaches rare row events. It does not match a half-side cell at macroscopic width. Inequality (5) also holds with the supremum over events on the one boundary of §3a, with that section's $\epsilon,p_*$ and no upper restriction on $A$. In particular on the original crossing this boundary test at $\exp[-16(1+G_B)]$ is available even when $G_B$ is superlinear in $S$. In the additive regime of §3a it is enough to use the threshold $\exp[-A-\eta]$ for any fixed $\eta>0$, with the corresponding vanishing variation error. Smallness of these suprema is open.

For the rest of this section assume the phase and transfer hypotheses of MA63 §§1–4 and [AR60 §1](array60.md), for instance for the ergodic choice of [MA54](match54.md). On the original crossing, vanishing of the right side of (5) makes CQ111's nonstatic difference survive under $\mu$. On the RC113 crossing its nonstatic difference already survives there without (5). In either case the ergodic phase has simple vacuum on its bounded buffered completion by [MA63 (2), §4](match63.md). For clarity, on the early bound the volume-first edge uses [AR60 §1](array60.md) with the last pitch of [EP113 §2](endpoint113.md). Put $2u=B$, $L=\min(\log S,\sqrt{S/(1+G_B)})$, $v=\lceil mL\rceil$, $M=\lfloor s/(64u)\rfloor$, $N'=\lfloor s/(64v)\rfloor$. For a centered real unit-bounded reading of fixed physical widths, use $M,M,N'$ at pitches $4u,4u,4v$. The plane and line splits cost $29(M+M^2)G_B$ by PE55 as in AR60 because they use only the first two axes. The last line predictor costs $O_F(L^{-2})$ by spatial reflection Cauchy and MA63 (2) across $2v$. Its slab and the full array still fit the required spatial half-cells. The opposite time record costs $29G_B$. The same binary chain and direct-sum triangle give the bound on the norm below energy $E$
$$
 \sqrt{O_F(L^{-2})+116G_B/N'}+
       (58 e^{2uE/m}G_B/(M^2 N'))^{1/4}.
$$
This vanishes for $CE<2$, or $CE<3-\gamma$ if $G_B\le S^{\gamma+o(1)}$, $0\le\gamma<1$. Pass to the matched limit by fixed-time spectral returns and density as in AR60. With the two-row choice in (1) the conclusion applies to the selected limit. With (5) tending to zero it applies also to the ordinary diagonal. The selected finite laws need not be reflection positive. Their limiting bounded Grams inherit the phase positivity by the variation comparison. No control on arbitrary normalized rare readings follows from (1).

**Larger allowance.** At the distinct RC113 calibration take the full reflection, phase, calibration and transfer premises of [SA114 §§1–3](rectangles114.md), including the [MP112 §4](match112.md) matching hypotheses. The boundary choice alone, with $w/m\to\infty$, $w/s\to0$, matches the moving phase and its simple vacuum before any thermal upper. Under SA114 (1),
$$
 G_B=o(mS/\log S),\qquad G_B\le S^{\gamma+o(1)},\qquad
 0\le\gamma\le12/11 ,
$$
its bounded completion has edge at least $(3-\gamma)/C$ by that argument, hence at least $21/(11C)$ from the first bound alone. The same delayed Grams and norm ratios are obtained in the boundary-selected limit since all fixed products fit in the growing box and are uniformly bounded. With the vanishing boundary version of (5), the ordinary diagonal has those same Grams. This identification also transmits the edge argument on the original crossing if the phase has the required inputs and the indicated heat bound there. SA114 (2) uses no motion premise, while motion on that original crossing then follows from (5) and CQ111. The unconditioned identification is not asserted without its comparison.

## 5. Tests, sources and decision

* In the changed model of $k$ equiprobable constant colors, a selected deterministic color has $A=\log k$ and no endpoint information within that phase. Any event giving its one-site probability $1-o(1)$ has mass at most $(1+o(1))/k$. A row color event attains this. This tests sharpness of the exponent in a hard-constraint control. It also shows why the ordinary mixture cannot be identified just from $A=o(S)$.
* Conversely take independent fresh visible rows and an independent hidden two-state transfer with physical energy $S^{-2}$. Restrict the observed algebra to the visible variables, while the row test can use both. Then every distant selection leaves the box law unchanged, even though the hidden contribution to $Z_{s/4}$ tends to two. Including the hidden sign in the local algebra destroys that conclusion. This is a separation of the tests in a changed model only. The massless Bose control of [GA30](activation30.md) fails the early hypothesis.
* Compare PE55, PV109, [MC113 §5](match113.md), [BH113](heat113.md) and [ET54](tail54.md). The last works at fixed coupling on a tail, while (1) uses moving finite rows. Main code searches for “Wilson bridge stationarity”, “relative entropy periodic” and “reciprocal process” returned no hits. The corresponding open-PR search returned #10131 and #10172 for the first query and no hits on the others. It supplied no additional result used here.
* Christian Léonard, Sylvie Roelly and Jean-Claude Zambrini, [Theorem 2.13 and proof, pp. 18–19](https://arxiv.org/pdf/1308.0576#page=18), disintegrate an absolutely continuous bridge mixture of a reciprocal reference by its endpoints. The converse weights the reference by an endpoint density. The argument above disintegrates directly and does not treat a bridge mixture as Markov. Adam Block and Yury Polyanskiy, [Theorem 3, Example 6 and proof sketch, pp. 6–8](https://arxiv.org/pdf/2302.04658#page=6), approximate a target from independent proposals by truncating its likelihood and bounding discarded target mass. The KL scale there involves accuracy in the exponent. Here concentration of each spatial mean, the two bounds on a clipped likelihood and subdivision of nonatomic Wilson rows instead recover the projected law at (4). Seiyun Shin, Juhyeong Pang and Kwang-Sung Jun, [Uniform Race, arXiv:2609.34639v2, §2 (7), Theorem 1 proof and Appendix B](https://arxiv.cnoctave.top/pdf/2609.34639#page=4) (4 November 2026, mirror), compare conditional choices from independent candidates with fixed-threshold clipped rejection. Here only the clipping form is reused, with a separate proof of its mass from binary entropy. None of these external results is needed as an assumption.

**Decision.** Test (5) on the actual ordinary crossing, first for spatial averages and the opposite conditional laws of (3), with the rare-event threshold retained. An order-one change in a local mean from such an event would obstruct that test. The early heat upper, insensitivity in (5) and interacting continuum identification all remain open. [Finite self-check](match114.py) · [output](MATCH114.txt). No independent or formal check.
