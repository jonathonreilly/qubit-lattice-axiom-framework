# Repo search

Row 2152, research text at `1088bb63c`. Paths in this note use the lane directory unless they name an external source tree. No status or ledger change.

- The five-ref search used `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). Terms were Fisher zero, FZ-TORUS, zero-free lens/stadium, Borel–Carathéodory, and small torus sizes paired with Fisher zero, argument principle or density of states. The dedicated lens query and the small-torus query returned no matches. The broad search located the results below.
- **CITED.** `research/mass-gap/library/gap-zero-transport.md`, Theorems Z and ZB, transport an exponential finite-size error across a zero-free domain for the zero-flux dyadic partitions or free-wall boxes. `research/mass-gap/library/gap-zero-transport-check.md`, §§3,5, replaces a vacuous disc-containment hypothesis by a Harnack-chain bound. They assume nonvanishing. `research/mass-gap/library/gap-zf-box-x.md`, Theorem A, supplies the explicit rectangle $|\Re b|\le1/10$, $|\Im b|\le10^{-7}$ under (G1),(G2). Two-step periods can violate (G2). `research/mass-gap/library/gap-skeleton-final.md:232` proposes a numerical free-wall versus periodic comparison.
- **CITED.** `docs/BETA6_DELTA_ANALYTIC_CLASS_FRONTIER_NOTE_2026-05-30.md:181–201` reports off-axis numerical SU(3) zeros and quotes SU(2) numerical evidence at distance above $0.1$. Its location is explicitly uncertified. The other beta-six plaquette and radius hits use these numerical comparisons. On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/CODEX_REVIEW_LARGE.md:52–63` gives a zero at $r=\operatorname{asinh}(\pi/(2t))$ for a two-point kernel mixture. On PR 10141, `research/ym4d/gates/tp1-gate.md:26` treats a conditional healed-component estimate. Both concern different integrals. The proper-cubic covariance hits on the PR refs concern rotation errors. The November 8 digest, `library/prior/repo-search-2026-11-08.md`, concerns earlier RG and witness obligations. The target-specific prior file is absent. No matching Fisher-zero owner was found in `library/open-registry.md`. The pinned FINISH table contains row 2142 and ends before row 2152. The owner supplied the row 2152 brief.

## Sources used in the proof

- **CITED.** Row 2142, `library/panel-fable-2142.md`, Mechanism 1, supplies the conditional defect estimate and three tests. T1 used floating evaluation on surfaces, T2 used Monte Carlo on $4^4$, and T3 had no torus certificate. Row 2137 studies a Bessel denominator. Rows 2116–2119 supply a checked real KP majorant at $7/10$ for all-even periods at least six. Row 2120's signed single-walk rate and row 2121's decimation test concern $\beta=1$. Neither gives the complex lens here. Carbon (agy), row 2016, and Neon (agy), row 2105, supplied the link-colouring constructions. Rows 2097/2101 supplied the Haar projector.
- **CITED.** In Ethan Sussman and Levent Alpoge's account, authored with Claude and Codex, the index entries in `library/sa-index/chunk-01.md` (entire source and KP), `chunk-02.md` (GL3–GL4), `chunk-04.md` (normalized zero-free disc), `chunk-13.md` (UM15) and `obligations.md` lead to the following statements. At source revision specified as `31a47c543775`, `YM4_sketch_500.tex:327–339` gives a finite-source logarithm. Lines 4695–4729 prove the normalized Schwarz bound and exhibit $\cosh(Vz)$ at volume-dependent radius. Lines 1271–1347 prove the abstract implication “Under [the polymer criterion] ... $e^{L(z)}=Z(z)$.” Lines 1357–1373 leave the activity estimate to the application. GL3–GL4, lines 2206–2241, give the Wilson coefficients. Lines 14529–14536 explicitly disclaim zero-freeness on the enlarged RG coupling polydisc. `theorem_0_complete_account_raw_II.tex:64290–64305` gives nonvanishing of the normalized source integral $\mathsf h''$ on its per-ball polydisc. `theorem_0_complete_account_raw_I.tex:2610–2626` specifies ball-supported tests and an analytic shift of a weak-coupling trajectory. `theorem_0_complete_account_raw_III.tex:53386–53404` defines comparison of normalized residual-source integrals at two cutoffs. The per-ball bound's parameters are local sources. The finite bare-coupling problem here varies every plaquette together. The local source for Balaban's RG papers is `library/lit-balaban.md`. The argument below uses the Wilson character estimates in rows 2116–2119.

## Criteria fixed before computation

Use the entire bare Wilson integral and count zeros with multiplicity. Accept a count only with a certified winding number on the whole boundary or a written proof of that index. Check the contours at distance exactly $1/5$ from $[0,1]$ and $[0,2]$. A zero on either boundary must be reported separately. A zero in the first stadium on a fixed torus is a warning. Zeros in $D(1,1/5)$ on unbounded even cubes refute that particular width. A sequence approaching $[0,1]$ refutes every fixed positive width. The rate for such a sequence must be compared with $1/\log N$ separately. The $2^4$ test is below row 2142's side floor of six. The two rectangles supply no sequence of cubes. A scalar character-normalizer zero counts only after establishing that the bare torus integral vanishes there. A nearest-zero certificate needs an enclosure with existence and exclusion of all closer zeros.

First test the actual small-torus action with exact low Haar moments, a rigorous bound on the contour remainder and a lower bound on any remaining phase cancellation. If the enclosure contains zero, record the unpriced remainder. Do not infer an index from a partial boundary. Then check the four steps of Lemma A and test the complex character activities against the strict budgets of row 2118.

## Lemma A, checked line by line

**PROVED, conditional on the two zero-free tori.** The displayed inequality in row 2142 holds for integers $q\ge2$. Invoking the particular Lean consumer also requires $q\ge256$, even $N\ge3$, $\beta_0>0$ and the prescribed period lattice of side $2qN$. See `ym4d-term/GapChain/CubicSeed.lean:143–167`. `lean/gapchain/GapChain/Wilson.lean:127–161` counts both face orientations and divides by two. Its geometric identity gives one $1-X_p$ per face. Thus the Lean density $e^{-b(P-S)}$ subtracts $bP$ from the real logarithm used here. This cancels in the defect.

1. Differentiate the finite-volume cumulant generating function at zero. The $k$th derivative is the sum of the joint cumulants of **ordered** $k$-tuples of plaquettes, allowing repeats. For a disconnected link-intersection graph the multivariate moment generating function factors over independent Haar link sets. Its mixed logarithmic derivative vanishes. Fix the first plaquette of a connected tuple, its base vertex and its two positive axes. Lift its distinct faces along a spanning tree of the link-intersection graph. When a face is added along a shared link, each coordinate span of the lifted vertex set increases by at most one. The first span is at most one, hence each final span is at most the number of distinct faces, at most $k$. For $k<N$ projection is injective on these lifted vertices. Extra coincidences of links or faces seen in the torus must therefore be the same coincidences upstairs (positive directed links retain their axis and base vertex). This proves consistency on every non-tree adjacency. In particular every choice of the first lift determines the entire ordered tuple uniquely. Conversely a connected tuple upstairs projects to one downstairs with the same link identifications. Under the covering from side $qN$ to side $N$ there are exactly $q^4$ lifts of the first plaquette. Products and all subtuple moments consequently use identical independent Haar integrals. This proves the coefficient identity through $k=N-1$, one order beyond the requested $N-2$. In particular $\Phi(z)=O(z^N)$. Rooting removes any need to count translation orbits of unlabelled sets.
2. The stadium is simply connected. The branch $g_N=\log Z_N$ with $g_N(0)=0$ is real on its real interval since there $Z_N>0$. Put $B=\beta_0+\delta$. For $z$ in the stadium, $|Z_N(z)|\le Z_N(\Re z)\le e^{6N^4|\Re z|}\le e^{6N^4 B}$. The absolute value on $\Re z$ also covers the left cap.
3. Normalize a Riemann map $\psi:D\to\mathbb D$ by $\psi(0)=0$, let $\rho=|\psi(\beta_0)|$, $h=g_N\circ\psi^{-1}$ and $A=6N^4 B$. Since $\Re h\le A$, $h/(2A-h)$ maps the disc to its closure and vanishes at zero. Schwarz gives $|h|\le 2Ar/(1-r)$ on $|w|\le r$. Apply this to both volumes. The defect there has modulus at most $24(qN)^4 B r/(1-r)$.
4. Divide the defect in the disc coordinate by $w^{N-1}$, remove the singularity at zero, and apply the maximum principle on $|w|\le r$. At $r=(1+\rho)/2$ the result is
$$
 |\Phi(\beta_0)|\le24(qN)^4 B\,\frac{1+\rho}{1-\rho}
 \left(\frac{2\rho}{1+\rho}\right)^{N-1}.
$$
The printed $96/(1-\rho)$ holds because $24(1+\rho)\le48$.

**PROVED quantitative threshold.** Put $H_\rho=(1+\rho)/(1-\rho)$. Step 4 gives $24q^4 B H_\rho N^4(1-1/H_\rho)^{N-1}$. If $H_\rho\le H$, this is at most $24q^4 B H N^4 e^{-(N-1)/H}$. For fixed data, let $N_1$ be the first even integer at least $\max(6,4H,N_0)$ for which this explicit upper bound is $\le(q-1)/81$. It exists and the bound decreases thereafter by its logarithmic derivative $4/N-1/H$.

Here is a two-sided stadium estimate, including the cost of the end caps:
$$
 e^{\pi\beta_0/(2\delta)}\le H_\rho
 \le H=(1-e^{-\pi/2})^{-4} e^{\pi\beta_0/(2\delta)}.             \tag{1}
$$
The containing infinite strip has centered disc coordinate $\tanh(cz)$, $c=\pi/(4\delta)$. Schwarz gives the lower bound on $H_\rho$. For the other direction fix $0\le t\le\beta_0$ and put $l=\delta+\min(t,\beta_0-t)$, $r_t=\tanh(cl)$. The strip subdomain $|\tanh(c(z-t))|<r_t$ is contained in the stadium. Indeed its horizontal reach is $l$ and its defining inequality is
$$
 \cos(2c\,\Im z)>\cosh(2c(\Re z-t))/\cosh(2cl).
$$
In the left cap, $\Re z=-s\delta$, $0\le s\le1$, the right hand side is at least $e^{-(\pi/2)(1-s)}\ge s^2$. Here $\log s\le s-1$ and $\pi/2<2$. Also $\cos((\pi/2)\sqrt{1-s^2})\le s^2$, since $1-\cos u=2\sin^2(u/2)\ge4u^2/\pi^2$ for $0\le u\le\pi/2$ by concavity of sine on $[0,\pi/4]$. Thus $|\Im z|<\delta\sqrt{1-s^2}$. Reflection gives the right cap and the middle is in the strip by construction.

Apply Schwarz at the centre of the map $w\mapsto\psi(t+\operatorname{artanh}(r_t w)/c)$, after a disc automorphism at $\psi(t)$. It gives $|\psi'(t)|/(1-|\psi(t)|^2)\le c/r_t$. Integrating along the real segment yields
$$
 \operatorname{artanh}\rho\le
 2\log\frac{\sinh(c(\delta+\beta_0/2))}{\sinh(c\delta)} .
$$
Exponentiating twice this distance and using $\sinh v< e^v/2$ in the numerator proves (1). In particular the infinite-strip value of $\rho$ used in row 2142 is a **lower** bound. Substitution into the upper bound on the defect cannot certify a side length.

At $q=256,\ \beta_0=1,\ \delta=1/5$, **every even $N\ge786432$ suffices**, subject to nonvanishing on both tori. For a paper bound, $\pi<22/7$ and $e^{3/2}>13/3$ give
$$
 H<(13/10)^4(11/4)^8(7/8)<8192 .
$$
Use $e<11/4$ (sum through $1/3!$ and bound the rest by $(1/24)/(1-1/5)$) and $e^{-1/7}<7/8$. At $N=96\cdot8192=786432<2^{20}$ the prefactor is below $2^{5+32+13+80}=2^{130}$ and $(N-1)/8192>95$. Since $e>8/3$ and $(8/3)^5>2^7$, the exponential is below $2^{-133}$. In contrast, at $N=100000$, (1) gives $H_\rho>(13/3)^5>1500$. Hence $(1-1/H_\rho)^{N-1}\ge e^{-(N-1)/(H_\rho-1)}>e^{-67}>2^{-101}$, and the prefactor exceeds $2^{110}$. Even Step 4's sharper bound does not certify that particular side. These two comparisons assess the reported numerical scale of the **estimate**. The actual smallest seed side may be much smaller.

For a common width at least $\delta_N=C\beta_0/\log N$, restrict to that smaller stadium. Then (1) gives $H_\rho$ between $N^{\pi/(2C)}$ and a fixed multiple thereof. Every $C>\pi/2$ suffices because the exponential in the upper bound beats $N^4H$. If widths are specified separately at $M=N,qN$, using the smaller width at $qN$ replaces $N$ by $qN$ in $H$ for fixed $q$. At $C\le\pi/2$ the lower bound on $H_\rho$ shows that this particular Schwarz estimate no longer tends to zero. The cubic seed may still hold. In particular a shrinking width for which the seed estimate works is weaker than FZ-TORUS with fixed positive width.

## The small-torus falsifier

**PROVED by hand.** Let $P=6\prod_i N_i$ and $S=\sum_p X_p$. The Haar coordinate $u=\operatorname{tr}(g)/2$ has measure $(2/\pi)\sin^2\theta\,d\theta$, $u=\cos\theta$. Integration by parts gives $M_0=1$ and $M_{2j}/M_{2j-2}=(2j-1)/(2j+2)$. This gives $M_2=1/4$, $M_4=1/8$ and $M_{10}=21/512$. Each plaquette uses four distinct Haar links, also at period two. Multiplying link $(x,\mu)$ by $(-1)^{\sum_{\nu<\mu}x_\nu}$ reverses every $X_p$ on even tori, so $Z(b)=Z(-b)$. Distinct plaquettes have distinct boundaries and each has a private link relative to the other. Thus $\mathbb E S^2=P/4$ and $\mathbb E X_p^2X_q^2=1/16$ for $p\ne q$.

At fourth order the only further terms have four distinct faces forming a mod-two cycle, by the link-centre sign change. They are the flat $2\times2$ coordinate tori. To see this, intersect the cycle with every transverse slice $x_i=j+1/2$. A nonempty intersection is a transverse 1-cycle of length at least two. If some direction has every slice nonempty, its period must be two. Both length-two slices use all four faces. The boundary condition at the two vertex layers identifies the transverse cycles, each a doubled-period coordinate circle. If every direction has an empty slice, cut at those slices. Four faces in the cover cannot close, since the four sides of one square need four distinct other squares. With $A$ flat planes, the four-distinct contribution is $24A/256$. In fact three Schur gluings contribute $2^{-3}$, the remaining fundamental commutator has integral $1/2$ (conjugation averaging gives $\int\chi([g,h])\,dg\,dh=\int|\chi(h)|^2\,dh/2$), and four normalized traces contribute $2^{-4}$. The normalization of the gluing identity $\int\chi(Ug)\chi(g^{-1}V)\,dg=\chi(UV)/2$ at $U=V=1$ gives $4M_2=1$. Consequently
$$
m_4=\mathbb ES^4=P/8+6\binom P2/16+24 A/256,\qquad
A=\sum_{i<j:N_i=N_j=2}(\prod_d N_d)/4.
$$

| Torus | $P$ | $A$ | $m_2$ | $m_4$ | Lower bound on $\Re Z(i/5)$ |
|---|---:|---:|---:|---:|---:|
| $2^4$ | 96 | 24 | 24 | $6897/4$ | $13/25$ |
| $2^3\times4$ | 192 | 24 | 48 | $27609/4$ | $1/25$ |
| $2^2\times4^2$ | 384 | 16 | 96 | $55251/2$ | $-23/25$ |

The last column follows from $\cos t\ge1-t^2/2$. The same positive lower bounds hold on the imaginary chord $|y|\le1/5$ for the first two tori. For every real $x$, $\Re Z(x+iy)=\int e^{xS}\cos(yS)\,dU>0$ throughout $|y|\le\pi/(2P)$. Equality in $|S|\le P$ has Haar measure zero. Any closed contour in this strip has index zero.

**First enclosure.** At $b=x+i/5$, $x=1,2$, the degree-four Taylor disk centered at $T_4(b)=1+m_2b^2/2+m_4b^4/24$ fails on every torus. Its support-based remainder radius is $\sum_{j\ge3}m_4P^{2j-4}|b|^{2j}/(2j)!$. To see that the first term alone exceeds $1+m_2|b|^2/2+m_4|b|^4/24$, divide by $m_4|b|^4/24$, use $|b|\ge1$, $m_2\ge24$, $m_4\ge m_2^2$ and $P\ge96$. Thus this certified enclosure contains zero at a point on each contour. It gives no winding number. The integer pair-boundary enumeration in `ym4d-fz/small_tori.py` reproduces the plane counts by a different data path. The proof uses the slice argument above. No samples were taken.

### A certified enclosure containing a genuine torus zero

**PROVED by hand.** On each of $2^4$, $2^3\times4$ and $2^2\times4^2$ the bare integral has a zero in
$$
       |\Re z|<20,\qquad \pi/(2P)<\Im z<6\pi/5 .
$$
The one-plaquette normalizer has **no** zero anywhere in this horizontal strip. The enclosure proves existence and bounds the nearest height from above. Isolating a zero requires a finer enclosure.

Here are the coefficients and the exclusion argument that force existence. Set $V=P/6$ and $C=4V$, the number of elementary three-cubes. Through total character label six, the normalized integral is
$$
 Z(z)/A_1(z)^P=1+A r_1(z)^4+4 C r_1(z)^6+O(z^8).
$$
To verify completeness, the faces with odd label form a mod-two cycle. A cycle with fewer than four faces cannot close. If every direction has an empty slice, the cycle lifts and one square needs four neighbours. A direction with all slices nonempty costs at least four faces. Odd cardinalities are impossible, since the link-sign assignment that reverses every plaquette is a coboundary on faces. Equivalently its product around a mod-two cycle is one. The four-face case was proved above. All its edges have exactly two incident occupied faces. Raising one of its labels from one to three kills the integral by orthogonality on such an edge. Adding a single label-two face outside the plane leaves a private link. An all-even nonempty configuration through order six has at most three faces. Covering all edges of any one of three squares requires both others to share two edges with it. These must be its coplanar translates across its two different period-two directions. They share no link with each other and have exposed edges. Configurations with an exposed link integrate to zero.

Every six-face cycle is a cube boundary. If a direction has every slice occupied, its period is two, with either four or six faces running in that direction. Six would give two identical three-edge transverse cycles since no perpendicular faces remain. A bipartite torus has no such cycle. Four would give two transverse period-two circles. If they agree the two remaining faces cannot close. If they differ they are edge-disjoint. Each vertex layer needs one perpendicular square whose boundary is the sum of these two circles. A plaquette has four distinct vertices and cannot have this boundary. Otherwise all directions have empty slices and the cycle lifts. In the cover, slice along a direction it uses. A nonempty transverse cycle has at least four links and there can be only one occupied slice. Its two ends require at least one cap each. The slice therefore has length four, the two single-face caps are its square, and the six faces form a cube. Distinct cube bases and sets of three axes specify distinct positive-link shells even at period two. The Schur integral on the four-face torus and row 2117's exact cube integral give the two weights shown. The program also counts closed six-face supports through each rooted orientation, without using the slice classification.

GL3 now gives $r_1=z/4-z^3/96+O(z^5)$ and $\log A_1=z^2/8-z^4/384+z^6/9216+O(z^8)$. Thus the coefficients of $g=\log Z$ at orders two, four and six, divided by $P$, are
$$
 a_2=1/8,\qquad a_4=-1/384+A/(256P),\qquad
 a_6=(7P-6A)/(9216P).
$$
All the displayed coefficients are exact at finite volume.

Put $\lambda=24/5$, $r=999/1000$ and $z(w)=\lambda\operatorname{artanh}w$. Suppose the image of $|w|<r$ is zero-free, so $g(z(w))$ has a branch vanishing at zero. The Cayley transform has positive real part on the disc, hence $|\Im z(w)|<\lambda\pi/4$. Also
$$
 |\Re z(w)|\le(\lambda/2)\{\log4-\log|1-w^2|\}.
$$
This follows by writing the absolute log-ratio with numerator $\max(|1+w|^2,|1-w|^2)\le4$. Since $\Re g(z)\le P|\Re z|$, the analytic function
$$
 H(w)=P\lambda\{\log4-\log(1-w^2)\}/2-g(z(w))
$$
has nonnegative real part. On every smaller circle the Fourier coefficient of the nonnegative real part has modulus at most its mean. Taking the radius up to $r$ gives $r^6|[w^6]H|\le2H(0)=2P\lambda\log2$. But $-[w^6]H/P$ equals
$$
 D=\frac{23\lambda^2}{360}+\frac{4a_4\lambda^4}{3}+a_6\lambda^6-\frac{\lambda}{6}.
$$
The term $23/45=2/5+1/9$ is the sixth coefficient of $(\operatorname{artanh}w)^2$. The coefficient of $A/P$ in $D$ is $\lambda^4(8-\lambda^2)/1536<0$. Its minimum therefore occurs at $A/P=1/4$. There the four terms are $184/125,-144/125,114048/15625,-4/5$. In table order $D$ is $106548/15625,\ 4668/625,\ 123468/15625$. Even the smallest gives
$$
 (497/500)(106548/15625)-(7/5)(24/5)=113589/1953125>0 .
$$
Now $r^6\ge497/500$ by Bernoulli, and $\log2<7/10$ since the exponential series through degree three at $7/10$ exceeds two. This contradicts the coefficient bound. On this image $|\Re z|\le(12/5)\log1999<20$, since $e>8/3$ gives $e^8>1999$. Conjugation supplies a zero above the axis.

The global nearest height $d_{\min}$ is attained. For $x\to+\infty$ the tilted probability of $S\le P-\eta$ is at most $e^{-x\eta/2}/\mathbb P_0(S>P-\eta/2)$. The denominator is positive near the identity field. Hence $|e^{-iyP} Z(x+iy)/Z(x)-1|\le |y|\mathbb E_x|P-S|\to0$ uniformly for bounded $y$. Evenness gives the other real tail. Zeros of bounded height are therefore in a compact rectangle and are finite. On each torus this proves $\pi/(2P)<d_{\min}<6\pi/5$. Its exact value and location remain unresolved.

**One plaquette.** The integrand $e^{zu}$ is itself never zero. The scalar integral $A_1(z)$ has the zeros $z=\pm i j_{1,k}$, where $j_{1,k}$ are the positive zeros of $J_1$. One way to check the axis assertion is to multiply the radial Bessel equation for $f(s)=J_1(ks)$ by $\bar f$. At a nonzero root $J_1(k)=0$, integration by parts gives $k^2\int_0^1s|f|^2=\int_0^1(s|f'|^2+|f|^2/s)>0$. The endpoint at zero contributes nothing since $f(s)=O(s)$. Therefore $k$ is real. To check the height directly, put $t=y^2/4\le18/5$ when $|y|\le6\pi/5$, using $\pi<22/7$. The alternating series for $A_1(iy)$ is bounded below by $p(t)=1-t/2+t^2/12-t^3/144+t^4/2880-t^5/86400$. The terms decrease from degree one onwards. The derivative is negative because its first three terms sum to $-((t-4)^2+8)/48\le-1/6$, the positive cubic is below $4^3/720$, and the last term is nonpositive. Thus $p(t)\ge p(18/5)=572/78125>0$. The zero forced above cannot be a scalar-normalizer zero. Row 2137's pole $j_{1,1}/\sqrt{24}$ belongs to a local, squared-field response. It has no role in counting roots of $Z$.


### Direct finite-volume bounds on the prescribed contours

**PROVED.** The entire closed left cap of each requested stadium is zero-free on $2^4$. In fact $|Z(z)-1|<1$ for $|z|\le1/5$, so the argument principle counts zero on that whole disc. This uses the six coefficients at the origin and an independent Haar upper bound.

On a $d$-dimensional rectangular torus of volume $V$ one can choose $(d-1)(V-1)$ plaquettes with independent Haar holonomies in an axial gauge (independence of their traces suffices). Remove the non-seam links of the first axis in a forest gauge. If that period is $m$ and $W=V/m$, each transverse link at layers $1,\ldots,m-1$ then supplies a new plaquette holonomy against the preceding layer. Conditional on earlier layers the new link is fresh Haar. This gives $(d-1)(V-W)$ independent values, independent of the layer-zero links. In the seam, use one plaquette for each edge of a transverse spanning tree. Starting at its root, the child seam link is fresh Haar even conditional on all transverse links and previously used seam links. This gives $W-1$ more. Recurse within layer zero for $(d-2)(W-1)$, with zero faces in dimension one. The displayed total follows. Conditional on the forest, the site gauge changes are fixed left and right multiplications. They preserve product Haar on the remaining links.

On $2^4$ this gives 45 faces. Average their images under translations and axis permutations, transitive on the 96 faces. Hölder for the product over these images gives $Z(t)\le A_1(ct)^{45}$, $c=96/45=32/15$, because each face appears in the fraction $1/c$ of the images. The scalar series gives $A_1(s)\le e^{s^2/8}$ since $(j+1)!\ge2^j$. Thus $Z(2/5)\le \exp(512/125)<64$, using $\log2=2\operatorname{artanh}(1/3)>56/81$. Even Taylor coefficients of bare $Z$ are nonnegative Haar moments. The tail above degree six at $|z|\le1/5$ is bounded by $2^{-8}Z(2/5)<1/4$. The polynomial at $1/5$ is
$$
 1+12/25+6897/(96\cdot625)+54947/(192\cdot15625)<13/8 .
$$
It follows that $|Z(z)-1|\le Z(1/5)-1<7/8$ on the whole disc. At $1+i/5$ and $2+i/5$ this origin-centred estimate supplies no relative bound on the remainder. The private-Haar argument above uses the cubic symmetry only in the Hölder averaging step.

**PROVED spin cutoff on both full contours.** Truncate the *unnormalized* character expansion on each plaquette at $k=255$. On $|z|\le11/5$, put $R=11/5$ and let $W_K$ denote the partial sum. The scalar coefficients are $(k+1)2I_{k+1}(z)/z$, with removable origin. The full sum of their absolute character suprema is at most $e^R$, by the positive series evaluated at the identity. The tail at $k\ge n=256$ is at most
$$
 4(n+1)(R/2)^n/n! .
$$
Indeed the $k$th supremum is at most $(k+1)(R/2)^k e^{R^2/(4(k+2))}/k!$. The exponential is below two, and the ratios of the remaining terms are below $1/2$. Telescope the product over at most 384 faces. Both $W_K$ and the full local weight are bounded by $e^R$. Thus for the **integrated** truncation on any of the three tori,
$$
 \sup_{|z|\le11/5}|Z(z)-Z^{(\le255)}(z)|
 \le 4P(n+1)e^{(P-1)R}(R/2)^n/n! <2^{-250}.
$$
For the last bound, $\log(n!)\ge\int_1^n\log t\,dt$ gives $n!\ge(n/e)^n$. Use $e<11/4<3$, $3R/(2n)<1/64$, $4P(n+1)<2^{19}$ and $e^{(P-1)R}<2^{1265}$ from $e^2<8$ and $(P-1)R<843$.

**What failed in the argument-principle test.** The spin tail is small enough to be useful if the integrated truncation can be enclosed. The missing estimates are its complex value between contour nodes and a positive boundary margin exceeding the spin tail plus the contraction error. Direct summation after centre-parity pruning already has $2^{3V+3}$ binary candidates at $k\in\{0,1\}$. Indeed, $\partial_1$ has rank $V-1$ over $\mathbb F_2$, the cubical torus has first Betti number four, hence $\partial_2$ has rank $3V-3$ on $6V$ faces. For $2^4$ this leaves $2^{51}$ parity-allowed supports before higher representations. This is the size of this enumeration only. A direct product quadrature following tree gauge still has $3V+1=49$ independent group variables on $2^4$. Its required single-link degree bound is $6K$, as each link meets six faces. The exact run evaluated the low-order contractions. The full contraction remains unevaluated. No winding number on either prescribed boundary is certified on any of the three tori, and no nearest zero is isolated. Real positivity and conjugation give an even interior count with multiplicities for each stadium. Its value and any boundary roots remain undetermined. The finite enclosures do not decide a size trend or K1.

## Uniform complex lens above $7/10$

**PROVED in the written argument, using the checked real walk estimates of rows 2116–2119.** On every rectangular four-torus with all periods even and at least six, the bare partition function has no zeros on the closed set
$$
 {\cal C}=\{|z|\le63/100\}\ \cup\
 \{\,|z|\le353/500,\ |\Im z|\le1/50\,\}.
$$
In particular the **closed** stadium of radius $1/1000$ about $[0,141/200]$ lies in $\mathcal C$. Around the old segment $[0,7/10]$ the same estimate certifies the closed stadium of radius $3/500$. The proof does not assume a nonzero thermodynamic limit of partition functions.

**Complex coefficients.** Write
$$
 A_n(z)=\sum_{j\ge0}\frac{n!}{j!(n+j)!}(z^2/4)^j,\qquad
 A_1(z)=\int e^{zu}\,dg=\frac{2 I_1(z)}z,\quad A_1(0)=1.
$$
The moment check above gives $[z^2]A_1=1/8$. With $\chi_k(1)=k+1$ and $\chi_1=2u$, the fundamental coefficient of $e^{zu}$ is $z/2+O(z^3)$, since $2M_2=1/2$. GL3 yields the exact normalized coefficient $b_k=(k+1)I_{k+1}/I_1$. The uniform convergence of the character series follows from its factorial denominators and $|\chi_k|\le k+1$. After the node contraction of row 2116 the coefficient becomes
$$
 d_k(z)=b_k(z)k!/2^k=(z/4)^k A_{k+1}(z)/A_1(z).
$$
The normalized singlet at two strands has projection $|\epsilon\rangle\langle\epsilon|/2$ with $\|\epsilon\|^2=2$. On the fundamental cube the integral of the six unnormalized characters is $1/16$ (row 2117), so $b_1^6/16=4r_1^6$, $r_1=I_2/I_1$, as required by the factor four per projected walk.

Let $u_0=|z|$, $y=u_0/4$, $x_*=9/50$, $L=77/2000$. For $k\ge1$ the positive coefficients of $A_n(u_0)$ decrease with $n$. Thus
$$
 |d_k(z)|\le y^k\, A_2(u_0)/|A_1(z)|.
$$
The following **explicit sufficient set** applies row 2118's checked constants to complex couplings:
$$
 A_1(z)\ne0,\qquad y\le x_*,\qquad
 y\,A_2(u_0)/|A_1(z)|\le x_* e^{-L}.                 \tag{2}
$$
Indeed, a nonzero colouring with $F$ distinct faces, $K$ strands, and $E_s,E_u$ occupied links of the two sorts has $E_s,E_u\le F\le K$. The two link charges are $c+s$ and $c+u_*$, where $c=3/400+1/1000$, $s=3/400$, $u_*=7/500$. The combined charge equals $L$. After charging links, the product of the coefficient bounds is at most
$$
 y^{K-F}\big(y A_2(u_0)e^L/|A_1(z)|\big)^F\le x_*^K .
$$
All remaining operations are the **same positive walk sums** at $x_*$, including the centre-parity restriction. The projector and the one-link orthogonality apply to the fixed-colouring Haar integral, independent of $z$. Rows 2118/2119 then give the edge-rooted sum below $73/10000<3/400$. Summing over the links of a root polymer verifies the abstract KP criterion. The finite polymer partition $\Xi$ is nonzero by the theorem at `YM4_sketch_500.tex:1310–1347`. Finally $Z=A_1(z)^P\,\Xi$ follows by grouping the character expansion into link-connected components. This gives nonvanishing of the **bare** integral at each point of (2).

**Paper certificate for $\mathcal C$.** It suffices in (2) to beat $x_*(1-L)=17307/100000$. On $u_0\le63/100$ put $t=u_0^2/4<1/10$. The series-term ratios after the first correction give
$$
 A_2(u_0)\le1+(t/3)/(1-t/8)<245/237,\qquad
 |A_1(z)|\ge2-A_1(u_0)\ge1-(t/2)/(1-t/6)>56/59 .
$$
Their price is at most $(63/400)(245/237)(59/56)<172/1000$.

For the second set write $U=353/500$, $h=1/50$. Since $U^2/4<1/8$ the same numerator bound gives $A_2(u_0)<197/189$. With $v=\Im z$ the Haar integral gives
$$
 |A_1(z)|\ge\Re A_1(z)\ge(1-h^2/2) A_1(\Re z).
$$
For $u_0\ge h$ put $w=u_0^2-h^2$ and $f(u_0)=1+w/8+w^2/192$. Then $A_1(\Re z)\ge f(u_0)$ by its first three nonnegative terms. On $[h,U]$, $u_0 f'(u_0)=u_0^2/4+u_0^2w/48<1\le f(u_0)$, so $u_0/f(u_0)$ increases. At $U$, $w>249/500$ and $w^2>6/25$. Thus $f(U)>1+249/4000+1/800=2127/2000$, and $(1-h^2/2)f(U)>1063/1000$. The price throughout this part is at most
$$
 (353/2000)(197/189)(1000/1063)
 =69541/401814<17307/100000 .
$$
For the last comparison the cross-product difference is $94898$. The case $u_0<h$ is already in the first disc. Both pieces have $y<x_*$. The constants above use ordinary integer arithmetic displayed for hand checking. The new analytic bound does not depend on a numerical Bessel evaluation.

**What the earlier real endpoint implies.** Rows 2116–2119 as stated checked real $0\le b\le7/10$, including plaquette sign changes. Formula (2) is the complex set justified by their comparison with an explicit bound on the normalizer. The displayed $\mathcal C$ lies inside it. Extending the real assertion to the entire disc $|z|\le7/10$ by replacing $z$ with $|z|$ in the Bessel ratio would be incorrect. At $z=7i/10$, $t=49/400$, the alternating series give $A_2(z)\ge1-t/3>1-t/2+t^2/12\ge A_1(z)>0$. Thus even the exact fundamental price exceeds $7/40>x_* /(1+L)\ge x_*e^{-L}$. At real $z=1$ or $2$, the other requirement $|z|/4\le9/50$ itself fails. These are failures of the coefficient majorant. A torus zero would require evidence about the integral.

**Consequence for the named consumer.** Take $q=256$. For every sufficiently large even $N$ both cubes are in the proved family at $\beta_0=141/200$. The checked Lemma A gives $\operatorname{cubicDefect}(\beta_0,q,N)\le255/81$ there. This is the single-coupling hypothesis of `CubicSeed.lean:154`. The calibrated trajectory and the continuum mass gap are still open. The new complex-coefficient estimate awaits the other provider's check.

## Proof status and replay

- **PROVED** denotes the written arguments in this research note. Codex checked row 2142's Lemma A line by line. Its four steps hold with the rooted lifting argument, the stated consumer hypotheses and the threshold above. The argument for the new lens uses the positive headroom in the checked walk estimate. It does not grant a ledger status.
- **CITED** are the geometric, Haar and rooted-walk estimates of Carbon, Neon and rows 2097/2101 and 2116–2119, and the Sussman–Alpoge abstract polymer theorem. Row 2118's pre-existing `ym4d-walks-push/Push.lean` covers finite arithmetic and histograms. FINISH records the lead's kernel replay and row 2119's cross-provider check. The analytical argument here is on paper.
- **ARGUED** was row 2142's original status for the shrinking-lens implication and strip estimate. Equation (1) proves the sufficient rate with its constant and shows how the caps affect the estimate. **GUESSED** remains the specific $D(1,1/5)$ torus hypothesis at large even side. The certified small-volume roots lie in a larger enclosure. Neither the two requested contour counts nor the global nearest locations have been determined.
- `ym4d-fz/small_tori.py` and `ym4d-fz/small_tori.out` contain the independent exact enumeration and the rational diagnostics. They store only aggregates. The run finished in under a second with single-thread environment settings. No computation over a minute was used. The hand proofs of the face counts and inequalities are given above.
- `ym4d-fz/ScalarChecks.lean` is replay source for ten finite integer statements. They cover the two scalar prices and their auxiliary bounds, the numerical side threshold, the three strip-coefficient evaluations and contradiction, the alternating Bessel comparison, the left cap arithmetic and the spin-tail arithmetic. It uses Lean 4.36.0, `Init` and ordinary `decide`. Each theorem has a final `#print axioms` directive. The local machine lacked the Lean executable on PATH and at the replay script's configured toolchain location. Its integer expressions were checked directly, but **no new theorem was checked by the Lean kernel here**. The intended replay is `lean -j1 -M 512 ym4d-fz/ScalarChecks.lean` from the lane directory. The kernel and its imported environment are the intended trusted base. The file encodes arithmetic only.

RESULT: PROVED in the written argument, FZ-TORUS(141/200, 1/1000) for bare Wilson SU(2) on every even cubic side at least six, also on every rectangular four-torus with all periods even and at least six. This gives the single-coupling cubic seed for sufficiently large even cubes. No kill kind applies. The two requested small-torus winding counts and nearest-zero locations remain open. The recorded strong endpoint is 7/10 pending a cross-provider check of the new result. The weak endpoint remains existential.
