# Repo search

FINISH row 2077, research at `92d1bf1c6`. I searched Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. The terms included running ceiling, section information, delayed face release, homogeneous pins, pinned stiffness and Cayley seam holonomy. The targeted searches gave no hits on those refs. Broader searches used the Schrödinger functional, zero-staple core, magnetic Hessian, spatial transfer and trace Hölder.

- **CITED.** Lüscher, Narayanan, Weisz and Wolff prove the Abelian minimum up to gauge in their angle and size range and calculate the response through one loop. Row 720 Q6 identifies the prescribed boundary matrix element and leaves the periodic thermal seed open. See `origin/main:research/mass-gap/library/prior/gap-fullread-1.md` §8 and `research/mass-gap/library/gap-phys-seed.md` §2.
- **CITED.** The integrated six-plaquette core realizes a score-covariance term $-u^2/4$. Its bare flat-sector estimate leaves the rough exterior open. See `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MANUSCRIPT_RG.md`, lines 199–225, also on `pr/10133`.
- **CITED.** The free decomposition $P=\sum_{i\le j}G_i+R_j$ with $|R_j(p,q)|\le C(a/a_j)^4$ is a hypothesis. It supplies no interacting section estimate. See `pr/10141:research/ym4d/library/tp1.md`, lines 71–88, identified by `library/prior/repo-search-2026-11-08.md` §2.
- **CITED.** In this checkout, row 1565 removes a pure wall term. The longitudinal integral in `library/gap-solve4-astra62.md` at (20) bounds a twisted product of positive circle operators. Row 2072 inserts two flat-wall rotations in a spatial transfer. Here the internal transverse pins can fail to commute with the rotation. See `library/gap-band-cut-covariance-astra62.md` and `library/gap-exit-astra62.md` (1)–(3).

The row-specific prior note is absent. The P4 entries in `library/open-registry.md` concern the earlier operator construction. I found no assignment there for the present estimate.

## Result at this scope

On a homogeneous SU(2) Wilson cube of side $N$ lattice spacings, the **sharp uniform ceiling over full faces** drops at every regular step, even at $b=\beta_K$. For the consumer's $L\ge13$, the drop is at least $bN(L-9)/12$. The same ceiling at the microscopic start is at least $b(N-1)(N-2)/12$. This exceeds the required starting budget on large cubes. A second result applies to **each parent fiber**. Keeping some fine planes for later releases supplies a three-quarter rate at all heights for bounded or slowly increasing strength. It reduces the sufficient information per section to order $\log N$. Equation (8) identifies the signed response still needed to carry a physically initialized ceiling at calibrated strength.

**CITED.** Row 2048 §0a C12/C15 fixes the net gain, carry and exit. Row 2064 gives $g_1\log L$ at the bulk Gaussian classical trace. Row 2067 supplies the compact face coordinates and Hessian identity. Row 2068 treats an anchored Gaussian channel and a single reflected seam. Row 2071 (A), (C2) and (C3) bound the score lost from a full moving plane at every parent and price the transverse area needed for a given section information. Its regular schedule proves the growing prefix. See `library/gap-crux-skeleton-combined.md`, `library/gap-net-screen-astra62.md`, `library/gap-p4-slab-astra62.md`, `library/gap-p4-slab-carbon.md` and `library/gap-p4-iter-astra62.md`.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, prove GL3, GL8, GL10 and GL16 for the Wilson convolution, transfer trace, contraction and same-normalizer elimination. RF10 asks for the lattice coefficient. RF23 gives drift $3c_0/4$ up to a bounded total error on an already formed weak prefix. See `YM4_sketch_500.tex` at `31a47c543775`, lines 2195–2231, 2313–2335, 2369–2381, 2510–2540, 20348–20369 and 20760–20797, and `library/sa-index/` chunks 02 and 19 and `obligations.md`. CA-I cites Tadeusz Bałaban's CMP 109 (1.22), Theorem 3, and CMP 116 (2.41) for bounded cumulative one-loop error. CA-II assumes H7 and its flow inputs. CA-III uses infrared decay or a gap as an input. See `theorem_0_complete_account_raw_I.tex`, lines 3882–3930, `theorem_0_complete_account_raw_II.tex`, lines 27042–27079, `theorem_0_complete_account_raw_III.tex`, lines 108223–108249, and `library/lit-balaban.md`.

PROVED denotes a written proof in the stated scope. All claims are research text and grant no status.

## Releasing fine planes at later steps

**PROVED using row 2071 (A), (C2).** Take a homogeneous SU(2) Wilson cube with $N$ sites in each spatial period and $N$ time links. Use the same outer walls, corrected frames, centered velocities and four-volume $V=N^4a^4$ as in row 2071. Start with all full spatial faces at spacing $a$. Let $s\ge1$, $2^s\mid N$, $8\mid N$ and $N\ge8s$. At level $j$ the prescribed spacing is $2^ja$. Fix $\Delta=(3/4)g_1\log2$, where $g_1=11/(3\pi^2)$. Allow any additional step cost at most $\Lambda\ge0$ in volume units.

Suppose row 2071's section estimate is at least $I=128s(\Delta+\Lambda)$ on each selected fully observed plane when it is released. Then there is a nested family of full-face observations, fixed before seeing any pin, with the following properties.

1. Its start is the prescribed microscopic observation. Every one of its marginals at scale $j$ projects exactly to the prescribed disk at that scale.
2. At each step, every ceiling $x$ on the auxiliary child extensions of a given auxiliary parent gives $H_{\rm parent}/V+\Lambda\le x-\Delta$ there. This holds at rough pins and at the last step even when $2^s=N$.
3. From a common uniform initial ceiling $x_0$, every prescribed disk at level $j$ has $H_j/V\le x_0-j(\Delta+\Lambda)$. The guaranteed net margin above two thirds of the one-loop rate is $g_1\log 2/12$ per step.

**Proof.** Among the interior odd planes choose those with $1\le k\le N/4$ or $3N/4\le k<N$. There are exactly $N/4$. Partition them in order into $s$ batches whose sizes differ by at most one. Each size is at least $N/(8s)$, since $\lfloor z\rfloor\ge z/2$ for $z\ge1$. At level $j$ keep all full regular planes at multiples of $2^j$. Also keep the batches assigned to steps $j+1$ through $s$. The sets decrease. Every batch is present just before its step and absent just after it. Odd planes cease to be compulsory at the first doubling.

For any surviving or auxiliary plane use its original microscopic angular speed $v_k=a^2(k-N/2)$. Integrating forgotten Haar coordinates gives the actual coarser density for every source. Differentiating twice gives the conditional mean of the child Hessian minus the conditional variance of the child score. In that variance, the $N$ section scores on each released plane have distinct tails. The independent root gauge change at any released tail can reverse its generator. It preserves the parent and all the other tail derivatives. Thus the selected scores have conditional mean zero and are orthogonal to the rest. This reasoning also holds for adjacent selected planes. Each selected section contributes at least $v_k^2 I$. This is row 2071 (A) on the indicated set of planes. Its local proof requires the whole selected plane to be free at the parent and observed at the child. It allows all the other surviving faces as exterior pins.

Here $|k-N/2|\ge N/4$. After division by $V$, a batch therefore gives at least

$$
\frac{N}{N^4a^4}\,\frac{N}{8s}\,a^4\frac{N^2}{16}\,I
=\frac{I}{128s}.
$$

This proves the one-step assertion. At each level integrate the extra planes and the prescribed high modes with their original Haar volumes. All means that survive this last projection have the same velocities in both integrals. The same Hessian identity carries the uniform upper bound to every prescribed pin. Take this marginal separately at each level. The next step uses the auxiliary ceiling, which the previous step has already supplied. No pin lifting and no event loss enter.

**PROVED.** For every fixed $0<b_-\le b\le b_+<\infty$ and fixed $\Lambda$, all the preceding steps are available on sufficiently large aligned cubes, up to and including $2^s=N$ on dyadic cubes. In fact (C2) gives a sufficient patch count with $\log m_I\le C\sqrt{1+I}\log(2+I)$. Here $I=O(1+\log N)$ since $2^s\le N$. The right side is $o(\log N)$, whereas $\lfloor N/5\rfloor^2\ge N$ for large $N$. This uses the actual Wilson law throughout. The late steps draw on different microscopic planes at each step. No variance is spent twice.

For $b\ge1$, row 2071 (C3) gives the same conclusion whenever

$$
C(1+b)^2\sqrt{1+I}\log(2+b+I)\le \log N,\qquad I=128s(\Delta+\Lambda).
$$

For example, all dyadic heights are allowed at fixed $\Lambda$ if $1\le b\le c(\log N)^{1/4}/\sqrt{\log\log N}$ for sufficiently small fixed $c$ and large $N$. This follows by substitution. The argument reduces the sufficient per-section information at the last scale from order $N$ to order $\log N$. The prescribed-disk ceiling at a late level alone does not supply its auxiliary lift. The claim is about a ceiling carried from their common start.

For any fixed integer $L\ge2$, put $\Delta_L=(3/4)g_1\log L$. Assume $L^s\mid N$ and $N\ge16s$. Use the planes in the same two end quarters whose indices are not multiples of $L$. With $m=\lfloor N/4\rfloor$, their number is $2(m-\lfloor m/L\rfloor)\ge m\ge N/8$. Hence at least $N/(16s)$ planes can be assigned to each step. The preceding proof applies with $I=256s(\Delta_L+\Lambda)$. It requires no divisibility by eight. This includes the odd blocking factors in row 2068's conditional consumer.

**ARGUED.** In the regime $s\asymp K$, $b=\beta_K\asymp K$ and $\log N\asymp K$, the left side of the displayed (C3) size test grows as $K^{5/2}\log K$. The available logarithm of area grows as $K$. The new schedule resolves the loss from the late height at fixed strength. The existing sufficient test still cannot certify the needed information at calibrated strength.

## The sharp ceiling on all full faces

There is a different comparison which works even at $b=\beta_K$. It measures a supremum over the entire rough class. Its size matters as much as its drop.

**PROVED.** Use flat outer walls on the same homogeneous Wilson cube. Write $F$ for any subset of the interior time planes on which the full spatial face is kept. Let

$$
B(F)=\sup_{w_F} H_F(w_F)/V,\qquad
q(F)=\sum_{k\in F}(k/N-1/2)^2.
$$

The Hessian includes all pure pin terms. The moves and the time origin are unchanged. Fix the same transverse frame construction in each electric column. In one transverse section let $Q_e$ be its corrected links and put

$$
S=\max_Q N^{-2}\sum_{e}|Q_e^\perp|^2,\qquad
A_0=4S,\qquad A_1=4\sqrt{2S}+2 .
$$

The sum reads the $2N^2$ oriented positive edges. The perpendicular projection is in quaternion norm, orthogonal to $\operatorname{span}(1,H)$. The maximum exists by compactness and continuity of the finite frame map. For any $F$,

$$
B(F)\ \ge\ bN A_0 q(F).                                      \tag{1}
$$

If successive pinned planes, including the two walls, are at least two time links apart, then

$$
B(F)\ \le\ bN\{A_1q(F)+1/2\}.                                \tag{2}
$$

**Lower bound.** On every plane of $F$ repeat a maximizing transverse field in every electric column. Work in its corrected frames and put all electric links equal to one there. This is one allowed full-face pin. The discarded site gauge variables have unit Haar mass after rotating the incident free links, as in row 2067. Thus one may use the fixed full-face representatives. The transverse links on the two outer walls remain one. On a moving internal plane the magnetic plaquette across edge $e$ has trace

$$
\operatorname{Re}(e^{v_k EH}Q_e e^{-v_k EH}Q_e^{-1})
=1-|Q_e^\perp|^2(1-\cos(2v_k E)).
$$

Conjugation fixes the real and $H$ components and rotates the other two components by $2v_k E$. The deterministic negative-log curvature of these plaquettes gives the right side of (1). All other plaquettes lying wholly on a pinned face have constant weight along this move.

The remaining integral has **nonnegative** negative-log curvature at this pin. To prove it, cut in the electric direction. All $N$ columns have identical data. At each column use as integration variables the free links in the other three directions. A transverse link on a pinned plane is fixed. A link along the original time direction is free, including links incident to the walls. On the product Haar space of the free links let $D$ be the tensor product of the one-bond Wilson convolutions. It is positive trace class by GL3. Let $M$ multiply by the product of within-column weights, with the fixed transverse links inserted. It is bounded, positive and independent of $E$. One can leave purely constant factors in $M$.

Each free link crossing to its copy in the next column contributes a convolution kernel, with the electric links at its two endpoints acting by vertex rotations. Integrating the electric links at the unpinned sites gives the orthogonal Haar projection $P$. The electric links at the pinned sites give a unitary $U_E$ acting on the free links at those endpoints. The crossing factors for fixed transverse links have already been taken out as the deterministic magnetic product. The central convolution commutes with every endpoint rotation. The free-site gauge average commutes with $M$, since free-site gauge changes preserve the inserted links and all plaquette traces. It also commutes with $U_E$, which acts at the other sites. These facts follow by Haar translation, with commuting left and right translations at opposing ends of a link.

Consequently the remaining integral is $\operatorname{Tr}[(T U_E)^N]$, up to a positive constant independent of $E$, where $T=P D^{1/2} M D^{1/2} P$. For the trace formula, multiply the column kernels around the circle, integrate the shared link variables, then use cyclicity to put half a convolution on each side of $M$. At zero, $U_0=1$. Since $T$ is positive trace class, GL10's trace Hölder inequality bounds the absolute trace by $\|T U_E\|_N^N=\operatorname{Tr} T^N$. The actual integral is positive and smooth for every real $E$. It has its maximum at zero. This proves the claimed sign, including all temporal plaquettes. The proof only moves $U_E$ through $D$ and $P$. No invariance of the rough transverse pin under $U_E$ is needed.

**Upper bound.** At an arbitrary pin extend the move by keeping the unpinned raw links fixed. This is allowed in the original Haar integral. With the transverse frames held fixed, the electric links on each moving section rotate on the left in those frames. For a spatial plaquette across edge $e$, one obtains $\operatorname{Re}(e^{v_k EH}D_e e^{-v_k EH}Q_e^{-1})$, with $D_e$ a unit quaternion from the far edge and the two electric links. Its second derivative in absolute value is at most $4v_k^2 |Q_e^\perp|$. Cauchy–Schwarz bounds the sum over a section by $4v_k^2N^2\sqrt{2S}$. A temporal plaquette contains at most one moving link under the spacing assumption. There are $2N^3$ such plaquettes incident to each internal pinned plane and $N^3$ at each flat outer wall. Each contributes at most $bv_k^2$ to the direct curvature. Outer spatial plaquettes stay flat. The score variance in the negative-log Hessian can only reduce this upper bound. Dividing by $V$ gives (2).

**An explicit frame choice.** Row 2067 allows the tree to be fixed before examining the weights. Take all vertical bonds except for one wrap in each column of the transverse torus. Join the columns with a horizontal open row at $y=0$. This is a spanning tree. Set all vertical links and all horizontal links at $y=0$ to one. Set all horizontal links on other rows to a unit imaginary quaternion perpendicular to $H$. In tree gauge the tree is already one. The imaginary chord field has zero lattice divergence, since the horizontal value is constant along each row. Thus the Coulomb correction of row 2067 is the identity. It follows that

$$
1-1/N\le S\le2.
\tag{3}
$$

For $N\ge64$, let $r=31/16$. Then $A_1/A_0=\sqrt{2/S}+1/(2S)\le10/7+32/63=122/63<r$. Indeed $S\ge63/64$ and $128/63<(10/7)^2$. This strict inequality below two will allow one comparison at every doubling.

## A calibrated-strength comparison at every height

**PROVED for global full-face ceilings.** Fix the comb tree of (3). Let $b\ge1$ take any value, including the actual $\beta_K$ when it is at least one. Let $2^s\mid N$, $s\ge1$, and $N$ be sufficiently large, uniformly in $b,s$. There is a prescribed nested family of faces $F_0,\ldots,F_s$. It starts with all internal microscopic faces. Its $j$th level includes every regular plane at spacing $2^ja$. It ends with exactly the regular planes. Every step satisfies

$$
B(F_j)-B(F_{j+1})\ge bN(A_0-1/2)\ge 3bN .                   \tag{4}
$$

Thus any **uniform** incoming ceiling on the auxiliary child class gives the same decrease to every auxiliary parent. Taking the exact disk marginal at each level transfers the propagated ceiling to the original pins. In particular every step pays $(3/4)g_1\log 2$ and any extra loss up to $3bN-(3/4)g_1\log 2$ in volume units. The construction itself has zero projection loss. This comparison of suprema uses a specific child pin that can lie over a different parent. The preceding Fisher argument accepts an incoming bound on the extensions of the individual parent.

**Proof of the schedule.** Write $P_j$ for the interior multiples of $2^j$. For $m=N/2^j$,

$$
q(P_j)=q_m=\sum_{i=1}^{m-1}(i/m-1/2)^2
       =\frac{(m-1)(m-2)}{12m}.
$$

Expand the square. The sums of $i$ and $i^2$ up to $m-1$ are $m(m-1)/2$ and $m(m-1)(2m-1)/6$, obtained by telescoping consecutive squares and cubes. In particular $q_{2m}-2q_m=(m-1)/(4m)\ge0$.

Set $\gamma=\log r/\log 2<1$. One sufficient size condition, in addition to $N\ge64$, is

$$
 (2-r)N/48-1/4\ \ge\ (4r/3)N^\gamma+1.                    \tag{5}
$$

This holds eventually since $N^{1-\gamma}$ grows without bound. Put $F_s=P_s$. For $s-1\ge j\ge2$ work backwards. Start with $P_j\cup F_{j+1}$. Add unused even planes in increasing index order until $q(F_j)\ge r q(F_{j+1})+1$, stopping at once if the union already meets the bound. Only the integers $N,s$ enter this choice.

Put $e_j=q(F_j)-q(P_j)$, so $e_s=0$. Suppose at the next level $e_{j+1}\le(4/3)(r^{s-j-1}-1)$. Since $r q(P_{j+1})\le q(P_j)$, the excess required above $q(P_j)$ is at most $r e_{j+1}+1\le(4/3)N^\gamma$. For $j\ge2$, $q(P_j)\le q(P_2)$. Also $q(P_1)-r q(P_2)\ge(2-r)N/48-1/4$, using $m/12-1/4\le q_m\le m/12$. Condition (5) puts the required weight within $q(P_1)$.

If the initial union suffices, $e_j\le e_{j+1}$. Otherwise the last added plane weighs at most $1/4$, so $e_j\le r e_{j+1}+5/4$. Since $(5/4)/(r-1)=4/3$, induction gives $e_j\le(4/3)(r^{s-j}-1)$. Set $F_1=P_1$ and $F_0=P_0$. When $s\ge2$, (5) implies $q(P_1)\ge r q(F_2)+1$. Also $q(P_0)-r q(P_1)\ge(2-r)N/24-1/4\ge1$, including $s=1$. Thus $q(F_j)\ge r q(F_{j+1})+1$ throughout. Every parent has only even interior planes, so it satisfies the spacing condition of (2). Equations (1)–(3) prove (4). For the rate comparison, row 2067 (1) gives $(3/4)g_1\log2<7/32$.

**PROVED on the regular schedule.** At a child with $Lm$ regular intervals the parent has $m$ intervals. Let $B_d$ denote the full-face supremum at spacing $da$. For $N\ge64$, (3) gives $A_0\ge3$ and $A_1\le10$. For every integer $L\ge6$, equations (1) and (2) give

$$
B_d-B_{Ld}\ge bN[3q_{Lm}-10q_m-1/2]
\ge bN\frac{(3L-10)m-5}{12}\ge bN\frac{L-5}{4}.             \tag{6}
$$

Use $q_{Lm}\ge(Lm-3)/12$ and $q_m\le(m-1)/12$. This includes the terminal $m=1$. For $N\ge64$ and $b\ge1$ the last bound exceeds $\Delta_L$, since $L-5\ge L/6$, $\log L<L$ and $g_1<1$. There are no extra planes. In particular (6) covers each allowed fixed odd $L\ge13$ at its actual strength and all aligned heights.

On the ordinary **dyadic** schedule a useful bound holds up to the last moving release, without the large size condition (5). For $N\ge64$, $N=2dm$, $m\ge2$ and $1\le b\le N/8$,

$$
B_d-B_{2d}\ \ge\ 7N/64-b/2\ \ge\ 3N/64.                    \tag{6a}
$$

To see this, improve just the wall term of (2). The electric link in the first free spatial plane adjacent to a wall is unpinned. At fixed exterior it has a linear tilt of norm at most $6b$ on the unit quaternion sphere. Row 2067's one-link proof bounds the conditional mean of each wall plaquette by $\sqrt{1+1/(16b^2)}-1/(4b)$. Indeed the coordinate mean $u$ in the tilt direction satisfies $3u\le6b(1-u^2)$ by integration by parts. Any unit linear test has mean at most $u$. Rationalizing the square root gives a deficit from $b$ of at least $1/4-1/(32b)\ge7/32$ in the direct cost. The parent wall term is at most $(b-7/32)N/2$. Now $2A_0\ge A_1$ by (3). The difference of the internal terms is at least $bN A_0(q_{2m}-2q_m)=bN S(1-1/m)$. Since $m\ge2$ and $S\ge1-1/N$, (6a) follows. At the single stationary terminal cut this argument has no moving internal face. Formula (4) supplies a separate dyadic schedule through that cut.

**PROVED for every transverse tree at the consumer's blocking factors.** Choose horizontal links $J^y$ in rows $y=0,\ldots,N-1$ and vertical links one, where $J$ is unit imaginary and perpendicular to $H$. At least $N(N-1)$ transverse plaquettes are $J$ or $J^{-1}$. All tree transports and the Cayley corrections of row 2067 stay in the circle generated by $J$. For a corrected link of angle $\theta$ put $z=\operatorname{dist}(\theta,\pi\mathbb Z)\le\pi/2$, so $|Q_e^\perp|^2=\sin^2 z$. At a purely imaginary plaquette, the four $z$ sum to at least $\pi/2$ by the triangle inequality for distance modulo $\pi$. Reduce them if necessary to have sum exactly $\pi/2$. For any pair $u,v$ with this sum bound,

$$
\sin^2 u+\sin^2 v=1-\cos(u+v)\cos(u-v)\ge 2\sin^2((u+v)/2).
$$

Average two disjoint pairs, then average across the pairs twice to make all four equal. Thus their sum of squares of sines is at least $4\sin^2(\pi/8)=2-\sqrt2$. Each edge is used at most twice. It follows that $S\ge(1-1/N)(2-\sqrt2)/2\ge1/4$ for $N\ge8$, using $\sqrt2<10/7$. Consequently $A_0\ge1$ and $A_1/A_0\le\sqrt8+2<5$. For $L\ge13$, $q_{Lm}-5q_m\ge[(L-5)m+2]/12>0$. Equations (1) and (2) now give, on the regular stack including the terminal release,

$$
 B_d-B_{Ld}\ \ge\ bN\,(L-9)/12 .                              \tag{6b}
$$

For example at $L=13$ the discount is at least $bN/3$. For $N\ge64$, $b\ge1$ it pays $\Delta_L$ for every $L\ge13$, since $L-9\ge4L/13$ and $\log L<L$. This uses the same chosen tree in every column, with no other restriction on that tree.

**Price of using (4) or (6).** At the common microscopic start, the original disk observes the full face. Equation (1) there gives

$$
 B(P_0)\ \ge\ 4S bN q_N
       =\frac{S b}{3}(N-1)(N-2).                              \tag{7}
$$

Every tree just treated has $S\ge1/4$. Thus a start of $b_K+O(1)$ is impossible on this all-rough, volume-normalized class of long stacks. The large discounts in (4) and (6)–(6b) spend the cost of moving frozen magnetic plaquettes. Their last absolute upper bound from (2), when only the two outer walls remain, is $bN/2$. An order-one upper bound on the physical exit does not follow. Equation (7) concerns the full rough class. The original disk has fewer observations at late scales.

### How the frame affects the start on flat faces

**PROVED for the comb and the original Cayley correction.** Even spatially flat pins can cost $bN/128$ at the microscopic start. Take $16\mid N$. Set all raw spatial links to one except the horizontal wrap on each transverse row. At plane $k$ give each such wrap value $\exp(J\theta_k)$, where $J$ is a unit imaginary quaternion perpendicular to $H$ and

$$
\theta_k=(\pi/2)\min(1,8k/N,8(N-k)/N).
$$

The ends are the prescribed flat walls. With temporal links one, all four-dimensional plaquette angles at zero source are at most $4\pi/N$. The spatial plaquettes are all one. For $N/8\le k\le N/4$, the wrap value is $J$. The transverse tree is already one. For the imaginary chord field $u^\circ$, the horizontal difference $d\xi$ of row 2067 equals its horizontal component minus the constant $J/N$. Indeed this difference field has zero period, is constant in the other coordinate and has the same divergence as $u^\circ$. Integrating along the row gives the mean-zero Poisson solution up to its additive constant. Across a wrap its norm is at most one. On this circle the Cayley angle is $2\arctan(z/2)$ with derivative at most one. Frame correction therefore changes the wrap angle by at most one radian. Each of the $N$ wraps has $|Q_e^\perp|\ge\cos(1)\ge1/2$, the last inequality following by integrating $\sin t\le t$. The section mean of the squared perpendicular norms is at least $1/(4N)$ on those planes. The sign proof of (1) permits different transverse fields at different times since it repeats columns in the electric direction. There are at least $N/8$ such planes of weight at least $1/16$ each. Their magnetic cost alone gives the stated $bN/128$. This is a pointwise start test. It makes no claim about the probability of these pins.

**PROVED, a frame repair on a restricted sector.** There is a smooth modification that pays at most $2\pi^2 b/3$ for the entire frozen magnetic curvature on the following sector. On each transverse section suppose the tree-gauged links belong to a common circle, have real part nonnegative, and have principal angle cochain closed around every plaquette as a real cochain. Its two periods must lie in $[-\pi,\pi]$. Also require the electric-transverse plaquettes on each observed face to be flat. This includes the preceding example.

In row 2067's frame equation replace $u^\circ$ by a smooth conjugation-equivariant function equal to $\log u$ on $\operatorname{Re}u\ge0$. For example multiply the principal log by a smooth scalar cutoff equal to one there and zero on $\operatorname{Re}u\le-1/2$, extending by zero near $-1$. Replace $C(\xi_y-\xi_0)$ by $\exp(\xi_y-\xi_0)$. Both derivatives at the identity agree with row 2067. The transverse coordinates still store the original chords. At fixed chords the new endpoint frame just translates electric links on the left and right. The Haar change is exact. This preserves the linear transverse filter at the classical trace.

On the stated sector subtract the constant horizontal and vertical angles given by the periods divided by $N$. The remaining cochain is exact. Integrating it along paths defines a potential because every elementary plaquette and the two generating cycles have zero integral. The Poisson correction removes this gradient exactly. Each corrected link thus has $|Q_e^\perp|\le\pi/N$. Flatness of the electric-transverse plaquettes gives $D_e=Q_e$ in the proof of (2). Hence the full frozen magnetic curvature in volume units is at most $4bN q(F)\,2\pi^2/N^2\le 2\pi^2 b/3$, since $q(F)\le q_N\le N/12$. This repair bounds one cost on a specified sector. It changes the nonlinear move away from the classical trace. The temporal curvature, sector probability and comparison to a prescribed partially observed disk still require estimates.

## What remains after charging the frozen magnetic action

**PROVED.** At full faces $F$ let $W_F$ be the microscopic product of all spatial plaquette weights lying wholly on those internal faces. Let $Z_F$ be the full pinned density, and $R_F=Z_F/W_F$. Evaluate both on the same pin curve as before. Write $\widetilde h_F=-\partial_E^2\log R_F/V$ at zero. This removes an explicit observed term. It leaves the zero-source conditional probability used for sewing equal to the one defined by $Z_F$. At a parent with only the physical outer walls, $W_\varnothing=1$ and $\widetilde h_\varnothing$ is exactly the physical stiffness.

Let $F'\subset F$ and fix its actual parent pin $y$. Write $P_y$ for the zero-source Wilson conditional law on $F$, $D_{ku}$ for unit left rotation of the electric mean in column $u$ of plane $k$, and $S_{\rm keep}$ for the score of $Z_F$ moving only surviving planes and walls. For every strength and spacing in the full-face construction,

$$
\widetilde h_{F'}(y)
=P_y\widetilde h_F-
\frac{\operatorname{Var}_{P_y}S_{\rm keep}
 +\displaystyle\sum_{k\in F\setminus F'}\sum_{u=1}^N
 v_k^2\,P_y[-D_{ku}^2\log R_F]}{V}.                         \tag{8}
$$

Indeed the full score is $S_{\rm keep}+\sum v_k D_{ku}\log Z_F$. The root symmetries used above kill every cross covariance involving a distinct released tail, including those with $S_{\rm keep}$. Haar integration of $D_{ku}(Z_F D_{ku}\log Z_F)$ gives $P_y[(D_{ku}\log Z_F)^2]=-P_y[D_{ku}^2\log Z_F]$. This integration stays on the released fiber, with its full normalizer. On those planes, only the spatial plaquettes involving the electric direction move in $W_F$. Each such plaquette reads just one column and one time. The surviving spatial terms cancel pointwise between child and parent. Substitution in the exact Hessian identity leaves (8). It pays the entire magnetic term, even if its conditional mean is negative. In particular (C2), which bounds information for $Z_F$, does not bound the signed summand for $R_F$.

**GUESSED, a sufficient local estimate for this route.** Fix the admissible $L$, the calibrated cubes $N=N_K$, their homogeneous strengths $b=\beta_K$, the common microscopic coordinate system, and the quartile schedule for $s=s_K$ steps. Fix $\eta=1/12$ and a loss allowance $\Lambda$ independent of $K$. At every required pre-exit release and every reached parent pin, ask for the following two statements, with the actual $P_y$.

1. The mean of $P_y[-D_{ku}^2\log R_F]$ over all columns and the planes in that step's assigned batch, **weighted by $v_k^2$**, is at least $256s(\Delta_L+\Lambda)$.
2. The sum in the numerator of (8) from all other released sections, plus $\operatorname{Var}_{P_y}S_{\rm keep}$, is nonnegative. More generally, subtract any certified negative part from the first bound in the same units before spending it.

The batch weight calculation proves that these two estimates suffice for a reduced ceiling on each such fiber, for all $K\ge K_0$ with the same $K_0$. One also needs a proved start $\widetilde h_{F_0}\le\beta_K+C$ with $C$ independent of $K$, or its paid, conditional version. A reduced ceiling equals the desired read when all internal planes are gone. Any earlier exit must pay the remaining face terms and the change to its prescribed read. None of these inputs follows from (1)–(7). A lower bound on the **entire** numerator in (8) merely restates the corresponding decrease from the conditional mean. The separate, logarithmic section test is sufficient. No converse is used.

**GUESSED, P4 in the frozen tree.** There must be a cutoff-independent $\eta>0$ and $K_0$ for the actual P1 class initialized by P3. For every required calibrated $K\ge K_0$, every aligned step $R\mapsto LR$ before first exit, every running ceiling $x$ in that range, and every reached parent, the premise $H_c\le xN_c$ on its required child class must imply

$$
 H_p/N_p+\ell_{\rm step}\le x-(2/3+\eta)g_1\log L .
$$

Here $N_c,N_p$ are the positive P2 units. All extra class, normalization and geometry costs enter $\ell_{\rm step}$. A restriction to likely pins must pay for their conditional Wilson mass and their response. P6 also needs any further strengths the chosen consumer requires. This display restates the target. Formula (6) gives its sharp-supremum comparison on one explicit class. Equation (7) prevents that class from meeting the required start in the same units. The first schedule gives the stronger individual-parent implication only in its stated strength range.

**CITED, exit.** Row 2072 (1)–(3) measures a wall Casimir. On a cube it gives a nonsinglet slab-trace fraction at most $2H$. A periodic neutral trace remains to be bounded. The present argument gives no such bound. C12 requires a seed tolerance with strict room below $(q-1)/81$ on an admissible side $n_0L^{K_*}$, with positive even $n_0$ fixed before finer cutoffs. M4 must connect the actual read to that seed, and M2b must carry it. See `library/gap-exit-astra62.md`, `library/gap-crux-skeleton-combined.md` §0a C6/C12/C15, and rows 1332/1335. No part of the argument transfers the SU(2) estimates to all compact simple groups.

## Verification

The proofs above are analytic. No computational result discharges a proof step. The separate integer check builds the nested sets directly and sums the squared speeds. It passed for all divisors of sides 1 through 160 and for a five-release example at side 4096. Its output is in `ym4d-p4-band/replay.txt`. The optional file `ym4d-p4-band/Band.lean` specifies finite rational checks, including the same five releases, with typed binders and kernel reduction. Its intended trusted base is the Lean 4.36.0 kernel with Init. It prints its theorem axioms. The executable was unavailable locally, so kernel verification is pending. Run `sh ym4d-p4-band/replay.sh` from the lane. The short checks use one thread and store no samples.

## Summary

**PROVED by hand in the stated scopes.** At fixed positive strength the individual-parent discount can reach the whole height of the cube. Assigning different fine planes to successive steps reduces the required section information from linear in the last height to linear in the number of steps. At calibrated strength, (6b) proves a whole-height discount for the sharp global full-face ceiling. Estimate (7) gives the price of that choice at entry. After removing the frozen magnetic action, (8) leaves a signed temporal response. Its uniform bound, the correctly initialized P4 implication and the exit to the cubic defect remain open.

RESULT: Row 2077, partial. All-height SU(2) gains hold pinwise at bounded or slowly growing strength, and for the global rough full-face ceiling at calibrated strength. The latter costs at least order $bN^2$ at entry. P4 from a $\beta_K+O(1)$ start, the neutral exit and the Clay claim remain open.
