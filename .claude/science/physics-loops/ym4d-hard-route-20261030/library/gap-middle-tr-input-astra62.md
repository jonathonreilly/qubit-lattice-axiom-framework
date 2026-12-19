## Repo search

Research at `7ba4a4029`, FINISH row 1928. Paths beginning with `library/` are relative to this lane. PROVED denotes a written hand argument in this note. CITED identifies an input. ARGUED and GUESSED identify steps that still need proof. This note grants no status.

**CITED.** I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). VIR-band, the item name and “collective level” returned no hits. Theorem TR, VIR_K, BAND-sc, action deficit and relative thermal transport located the following results. An additional search pairing $0.49$ or $49/100$ with $2^{20}$, finite-box seed, VIR-band, restart or period fold had no match on the five refs or in the lane sources then on file.

- On main, `research/mass-gap/library/gap-mid-max.md:120–134,150–156` proves transport given the Dini bound on the characteristic and the budget. `gap-mid-check.md` checks the consumer. `gap-dob-astra.md:344–404` in the same directory checks the $0.00037$ entrance, the $1/1650$ seed test, and continuity of a strict seed. `gap-vir-sc.md:89–98` gives B1 for $0<s<4$, with a spatial-volume term divided by the first gap. Theorem B removes this loss for $s\le\min(10^{-6},1/(10\lvert B\rvert))$. That range ends below $s_0$. `gap-u-astra.md:321–333` verifies B1 at real powers and permits any larger rate. `gap-phys-seed.md:131–135` assumes small symmetric-box defects along a sequence at fixed physical size. `research/mass-gap/ROWS.md` indexes the work.
- On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–164` gives a positive one-step centered Wilson-loop correlation for every positive coupling by bounding a finite-link convolution below by a rank-one form. This supplies a local comparison method. It gives neither the coupling derivative nor a temperature budget. The November 8 digest identifies it in `library/prior/repo-search-2026-11-08.md:395–399`. Other PR hits were frame-transport and workflow records.
- In this checkout, `library/gap-band-mid-fable.md:149–159` fixes $|B|=2^{60}$, $a=2^{19}$ and $t_0=20$. `library/gap-middle-arch-fable-check-astra62.md:122–124` confirms that both the budget and the derivative estimate are required. `library/open-registry.md:1018` assigns R11 to row 1517. That trigger asks for the dependence on box size at one coupling. Row 1928 asks for an integrated bound on one specified box. VIR-DOWN at line 1028 concerns a lower rate on neutral boxes along the cutoff trajectory.
- `library/gap-vir-band-fable.md:39–59,73–99` gives a sufficient estimate in a one-level model and an integer-time bound for rare action values. Its check `library/gap-vir-band-fable-check-astra62.md` shows exactly where the two results differ. A small-box estimate prices a level on that box. The large box needs a comparison of the two level energies and control of the other levels. A rare configuration event does not supply either. `library/gap-crux-agy-check-opus.md:240–252` gives a necessary lower bound on a momentum level under VIR-band. It does not exhibit a Wilson level below it.
- The search in `lean/` had no VIR-band or thermal-rate hit. The November 8 search digest covers source and UV problems. The target-specific prior is absent. No competing fixed-box result was found. The latest entries of `library/gap-band-ledger-opus.md:221–231` place the wide-scope bare edge at $2419/5000$, the effective-action ball at $11/25$, and a restricted height result at $52021/100000$. The height result requires two planar periods above $2^{31}$. The present cube has side $2^{20}$.
- The outline index has no VIR-band, VIR_K or thermal-rate entry. Sussman and Alpoge, with Claude and Codex, distinguish a positive spectral gap from decay of scalar correlations in `YM4_sketch_500.tex:31871–31882,32486–32490` at `31a47c543775`. The seed is outside the claims of CA-I at `theorem_0_complete_account_raw_I.tex:2704–2711`. CA-III uses a spectral gap as a hypothesis for reflected decay in `theorem_0_complete_account_raw_III.tex:108223–108256`.

## Result on the specified cube

**PROVED.** On $B=(2^{20})^3$, the literal Wilson inequality holds for every real $t\ge20$ on $[x,x+2^{-73})$, for any $12/25\le x\le49/100$. Its constant rate $2^{70}$ spends $1/8$ of the log-time budget. Choosing $x=2419/5000$ crosses the quoted wide-scope coupling. Choosing $x=49/100$ gives a fixed-box untwisted seed at $49/100+2^{-73}$. The planar comparison supplies the entrance through $49/100$. Theorem TR supplies the last $2^{-73}$. A single characteristic from $(1/25600,20)$ meets the original entrance-value comparison at every coupling through this endpoint. Literal VIR-band on the entire prefix remains open.

## Plan

1. Check the pinned sources, the task history and registry ownership. Trace the outline through the full-read index.
2. Read Theorem TR, its finite-box constants, the collective-level reduction and the TWIN test. Identify the inequality that still needs a Wilson proof.
3. Test a Wilson-specific estimate on an interval adjoining the proved edge. Check the signs, constants, quantifiers and the range of the source theorem. Record each result as it is obtained.
4. Verify any proof or counterexample against the exact target and state how far the edge moves. Record any remaining obligation.

## A bound for the slopes of the actual Wilson levels

**CITED.** Use the full gauge-invariant transfer space on the untwisted box. Use the unshifted plaquette weight $e^{s x}$, where $x=\operatorname{tr}(U)/2$. The scalar removed by this convention cancels from every normalized eigenvalue and every difference of level slopes. Write $v=b^3$, $X=\sum_{p\ {\rm spatial}} x_p$, and

```math
 T(u,w)=M_u C_w M_u,\qquad M_u=e^{uX/2}.
```

Here $u$ is the spatial coupling. $C_w$ is the product of the temporal link convolutions, restricted to gauge-invariant functions. Put $e=e(s)=\log\lambda_0(T(s,s))$. At an anchor $s>0$, take unit eigenvectors $\psi_i$ with eigenvalues $\lambda_i>0$. Put $E_i=e-\log\lambda_i$, $r_i=e^{-E_i}$, $m=E_1$, $S(t)=\sum_{i>0}r_i^t$ and $G(t)=\log(1+S(t))$. Define

```math
 m_i=\langle\psi_i,X\psi_i\rangle,\qquad
 k_i=\lambda_i^{-1}\langle M_s\psi_i,C'_s M_s\psi_i\rangle,\qquad
 d_i=m_i+k_i-e'(s).
```

These are diagonal matrix elements in one orthonormal eigenbasis. One may diagonalize the compression of the isotropic derivative in each degenerate eigenspace. For real transfer powers $t\ge 4$, the trace formula gives

```math
 (1+S)G_s/t=\sum_{i>0}r_i^t d_i,\qquad
 -(1+S)G_t=\sum_{i>0}r_i^t E_i .
 \tag{1}
```

This also holds at crossings. See §4 of `library/gap-vir-sc.md`, `library/gap-r11-thermal-solve-fable-check-astra62.md:14–27`, and the one-bond and transfer formulas in `YM4_sketch_500.tex:2195–2231,2313–2335`. Row 1635, Theorem 4.1(2) in `library/gap-vir-down-e2-neon.md`, already bounds a magnetic exponential moment of a single level by an anisotropic Perron eigenvalue. The following argument uses that factorization for one coordinate and a tilt of the electric coupling for the other.

**PROVED.** Let $s,h>0$ and $t\ge1$. Use $Z_t(u,w)=\operatorname{Tr}T(u,w)^t$, also for noninteger $t$. Then

```math
 \sum_{i\ge0} r_i^t e^{th d_i}
 \ \le\ e^{-t e-th e'(s)}
 \sqrt{Z_t(s+2h,s)\,Z_t(s,s e^{2h/s})}.
 \tag{2}
```

In particular the bound applies to the total weight of levels with a large positive coupling derivative. It counts multiplicity.

For the spatial tilt take the unit vectors $z_i=C_s^{1/2}M_s\psi_i/\sqrt{\lambda_i}$. They are orthonormal. The eigenvalue equation gives $M_s C_s^{1/2}z_i=\sqrt{\lambda_i}\psi_i$. For $H=C_s^{1/2}M_{s+2h}^2 C_s^{1/2}$,

```math
 \langle z_i,H z_i\rangle
 =\lambda_i\langle\psi_i,e^{2hX}\psi_i\rangle
 \ge\lambda_i e^{2h m_i}.
```

Jensen's inequality for the spectral measure of $H$ gives
$\langle z_i,H^t z_i\rangle\ge\langle z_i,H z_i\rangle^t$. Summing uses orthonormality. The positive spectra of $A^*A$ and $AA^*$ agree for $A=M_{s+2h} C_s^{1/2}$. Thus the sum of $\lambda_i^t e^{2th m_i}$ is at most $Z_t(s+2h,s)$.

For the temporal tilt fix the vector $M_s\psi_i$. Its quadratic form $f_i(w)=\langle M_s\psi_i,C_w M_s\psi_i\rangle$ is a series $\sum_{n\ge0}a_{in}w^n$ with $a_{in}\ge0$. Indeed the unshifted multiplier of a link of spin $j$ is $2I_{2j+1}(w)/w$. Its series has positive coefficients and starts at degree $2j$. Products over links preserve these facts. The Fourier projections contribute squared norms. The sum is finite at every finite positive $w$, since $C_w$ is bounded. At $s$, the numbers $a_{in}s^n/f_i(s)$ give a probability distribution of mean $s f_i'(s)/f_i(s)=s k_i$. The mean exists by convergence at $2s$. Its exponential moment and Jensen's inequality give

```math
 f_i(s e^{2h/s})\ge f_i(s)e^{2h k_i}=\lambda_i e^{2h k_i}.
```

Apply the same power inequality to $T(s,s e^{2h/s})$ on the vectors $\psi_i$. Now the sum of $\lambda_i^t e^{2th k_i}$ is at most $Z_t(s,s e^{2h/s})$. Cauchy–Schwarz on the common index $i$ gives (2) after normalization. Every estimate holds for real $t\ge1$.

## A pressure estimate with explicit constants

**PROVED.** For $t\ge20$, $b=2^{20}$ and $u,w>0$ one has

```math
 \frac{\log Z_t(u,w)}{tv}\le \frac{3p}{8}(u^2+w^2),
 \qquad p=\frac{40}{19}. \tag{3}
```

First reduce to the torus of side $n=20$. With the three spatial sides fixed, the Schatten norm $(\operatorname{Tr}T^t)^{1/t}$ is decreasing in real $t\ge1$. Reduce $t$ to 20. Reduce each spatial period to 20 in turn, applying the same norm inequality in that direction and dividing the log by the number of sites. The couplings stay attached to the orientations of the faces. In every choice of time, the crossing faces have positive convolution by GL3 and the slice factors are positive multiplication. This supplies the rectangular trace used in row 1890, also for these anisotropic couplings.

On the $n^4$ torus use the directional lists of `library/gap-middle-number-astra62.md:49–60`. For each direction $\mu$ and each of its $n$ cuts, take the faces containing $\mu$ whose base is outside the cut layer. Starting just past the cut, list these $n-1$ layers in order. Each square has a fresh transverse edge on its far side. Integrating those edges in reverse order makes the selected holonomies independent Haar variables. A given face belongs to $2(n-1)$ of the $4n$ lists. With $p=2n/(n-1)$ the product of its original factors equals the geometric mean of the $4n$ list products with factors raised to $p$. Hölder bounds the integral by the product of the single-face $L^p$ norms. There are three spatial and three temporal faces per site. Finally $H(y)=\int e^{y x}dU=2I_1(y)/y\le e^{y^2/8}$, since $(j+1)!\ge2^j$ in its series. This proves (3).

**CITED, with normalization.** For the bare unshifted weight, $e(s)\ge3v\log H(s)$ and $s e'(s)\ge e(s)$. To see the first inequality, keep only temporal faces. The constant state gives the transfer eigenvalue $H(s)^{3v}$. Flipping one spatial edge on every time slice preserves that law and negates any chosen spatial plaquette containing the edge. The mean of $X$ vanishes there. Jensen restores the spatial faces without lowering the integer-time partition function. Take the log, divide by the time length, and send it to infinity. The tangent bound follows from convexity of $e$, with $e(0)=0$. See `library/gap-crux-skeleton-check-astra.md`, its electric-only lower bound, and `library/gap-wmix-obstruct-astra62.md:29–32`.

**PROVED.** On $0<s\le1/2$ take $h=s/3$ in (2). Since $\log2>2/3$ (integrate the geometric series for $2\operatorname{arctanh}(1/3)$), $e^{4/3}<4$. Formula (3) bounds the logarithm of the geometric mean divided by $tv$ by

```math
 \frac{3p}{16}\left((5/3)^2+2+e^{4/3}\right)s^2
 <\frac{395}{114}s^2 .
```

Also $H(s)\ge1+s^2/8$ and $\log(1+y)\ge y/(1+y)$, so $e(s)/v\ge4s^2/11$. Subtracting $(e+h e')/v\ge16s^2/33$ leaves less than $3s^2$. Thus

```math
 \sum_i e^{-tE_i+ts d_i/3}\le e^{3tv s^2},\qquad
 \sum_{d_i\ge10s v} e^{-tE_i}\le e^{-tv s^2/3}. \tag{4}
```

In particular this estimate holds on $[12/25,1/2]$, across the quoted wide-scope edge. It concerns the actual Wilson energy levels even when several levels have the same energy. No phase label or assumption about a box-independent free-energy density enters (4).

## Cost of the large slopes in the TR inequality

**PROVED.** On the specified box, at every $s\in[12/25,1/2]$, the full transfer has an excited level with $1<E<45$. The index may depend on $s$. There is no volume factor in the energy bound.

Choose one spatial plaquette. Delete from the spatial multiplier all faces that use one of its four edges. There are at most thirteen. Each edge belongs to four spatial faces, including the selected one. The operator without these faces separates before gauge projection into four bare link convolutions and the transfer on the other links. The latter has a positive simple top vector. Gauge transformations preserve its kernel, so they fix this vector. The top of the full product is gauge invariant and is also the top on the invariant space. Multiply the top vector on the other links by the character of spin one around the selected square. This gives a nonzero gauge-invariant vector. On each of its four links it lies in spin one, including with the opposite orientation. Its eigenvalue divided by the product vacuum eigenvalue is $(I_3(s)/I_1(s))^4$.

Restoring the faces gives $T=M T_{\rm del} M$, where both $M$ and $M^{-1}$ have norm at most $e^{13s/2}$. For every ordered positive eigenvalue, $\lambda_j(T)/\lambda_j(T_{\rm del})$ lies between $e^{-13s}$ and $e^{13s}$. Indeed the eigenvalues of $M T_{\rm del} M$ are the squared singular values of $M T_{\rm del}^{1/2}$. The upper singular-value inequality follows by approximating $T_{\rm del}^{1/2}$ by operators of rank less than $j$ with one-based indexing. Apply the same inequality with $M^{-1}$ for the lower bound. This takes place on the invariant space. Dividing by the top costs at most another factor $e^{13s}$. Thus at the index of the deleted-system character there is a Wilson energy within $26s$ of $4\log(I_1/I_3)$. The index comparison allows degeneracy.

The positive Bessel series gives $I_{j+1}/I_j\le s/(2(j+1))$. Hence $I_3/I_1\le1/96$ at $s\le1/2$. Conversely $I_3\ge(s/2)^3/6$ and $I_1=(s/2)H(s)<s$, so $I_3/I_1>s^2/48>1/256$ on the interval. Now $26s\le13$, $\log96>\log64>4$, and $\log256<8$. The claimed bracket follows. The earlier one-step plaquette witness on PR 10114 bounds a Rayleigh quotient from below. The two-sided ordered-index comparison here also keeps one reference energy away from zero.

**PROVED.** For every $t\ge20$ and $s\in[12/25,1/2]$,

```math
 \sum_{i:\ d_i\ge10sv}d_i e^{-tE_i}
 \ \le\ 2^{-60}\sum_{i>0}E_i e^{-tE_i}. \tag{5}
```

Put $D=10s v$. The function $x e^{-thx}$ decreases above $D$ for $h=s/3$, since $thD>1$. Apply (4) to get an upper bound $D\exp(-tv s^2/3)$ for the left side. The reference level gives at least $e^{-45t}$ on the right before the factor $2^{-60}$. Since $s>1/3$, $v s^2/3-45>v/27-45>v/32$. Also $D\le5v<2^{63}$ and $tv/32>123$. Since $e>2$, the ratio is below $2^{-60}$.

Thus the levels in (5) use at most $2^{-60}/50$ of the log-time budget on this interval of length $1/50$. This bound includes any multiplicity and any number of collective levels in that class. Its use of Wilson is quantitative. The logarithm of the unshifted Wilson plaquette factor is $sx$. The Haar moment is $H(s)$ and the spin-$j$ electric coefficient first appears at degree $2j$ in $s$. For the TWIN logarithm $J((1+x)/2)^q$, the term linear in $J$ already contains spin one for $q\ge2$. Indeed $((1+x)/2)^q$ is a positive combination of powers of the fundamental character, including its square, whose tensor product contains spin one. The Wilson $I_3/I_1$ formula, and the spatial pressure tilt by $x$ for the coupling derivative, thus change in the TWIN. Its proved coexistence at $J_t$ is compatible with (5). See `library/gap-middle-fable.md:56–80` and the transcription in `library/gap-middle-arch-fable-check-astra62.md:122–124`.

## A cold entrance on the specified cube

**PROVED, using the cited hand bounds.** Set $c=49/100$, $A=2^{17}$, $b=2^{20}$. For every $0<s\le c$,

```math
      G(A;b^3;s)<e^{-2500},\qquad m(b^3;s)\ge1/48 .                 \tag{6}
```

The proof uses the ordinary square of Wilson links. It needs two spatial periods of length at least $2^{20}$ for this choice of square.

Take an open square of $N=b-2$ vertices per side in two spatial directions. This fits the box with the two required spare sites. The remaining spatial and time periods are at least six. In the notation of §5.1 of `library/gap-strong-bigblock-astra62.md`, the hand price $\beta_h=11733200000/23458086661>1/2$ gives both **infinite interior** row ratios below one for planar weight 2 and normal weight 1. This follows there by eleven local inequalities, two front-mass estimates and three first-hit counts. Each nonnegative ordinary walk has at least one factor $s/4$, including its entry. At $s\le c$ the interior ratios are therefore at most $c/\beta_h<49/50$.

Here is a direct bound on the loss at the four sides for ordinary walks. It uses the layer count from §5 of `library/gap-strong-planar-astra62.md`. Row 1910 marked the split for **joint** updates ARGUED. The present bound uses only the ordinary, single-link histories of row 1854.

For a given exterior event let $d$ be the distance from its nearest incident square vertex to a side. Unfold all child entries and returns. Record the starting event, the signed shared-face step and the child entry or return when it occurs. A physical step changes each planar coordinate by at most one. The initial face and the links of the next tested face lie within two lattice units of the incident vertex and the current step, respectively. Hence a word of length less than $\max(0,d-4)$ sees only interior incidences. The same word is allowed in the infinite square. Indeed the root pin is fixed by the first event. Each later child pin is fixed by the recorded launch section. Induction on the steps then gives the same links, pin exclusions, weights and terminal cost on the infinite rows. The step and launch records recover the finite word. This gives an injection for a fixed event. Interior normal inputs have at most four corners per vertex and two covered links per vertex. For a planar input there are at most four interior bridges per parallel bond and the cover count is $N(N+1)$. Thus the contributions of the short words divided by the exact cover counts are bounded by the infinite interior row ratios. Words at $d=0$ are all charged below.

For the other words, §2 of `library/gap-strong-bigblock-astra62.md:66–84` bounds the full ordinary history weight of any one event by 7 at comparison coupling $51/100$. This holds for finite squares, terminals of weight at most three, and all truncations. Every physical step pays $s/4$. The part of length at least $l$ costs at most $7\lambda^l$, where $\lambda=s/(51/100)\le49/51$. At most $4N$ vertices have any one value of $d$. For a fixed input orientation there are at most twelve incident faces at a vertex, four for each of the three other orientations. The input link in that direction must be the edge opposite the edge through the vertex. Charge each event to one nearest incident vertex. Divide by at least $N^2$ and by an orientation weight at least one. The extra row cost is at most

```math
 \frac{336}{N}\sum_{d\ge0}\lambda^{\max(0,d-4)}
 \le\frac{336}{N}\left(5+\frac1{1-\lambda}\right)
 \le\frac{10248}{2^{20}-2}<\frac1{100}.
```

Thus the finite, four-orientation matrix satisfies $\bar C v_{\rm or}\le q v_{\rm or}$ with $v_{\rm or}=(2,2,1,1)$ and $q=99/100$. The step uses the interior estimate at its proved value and pays for the actual finite square. The minimum square quoted for the endpoint $\beta_h$ itself is larger than this box.

For the untwisted period fold take $\theta=(1+q)/2=199/200$. The left weights from row 1843 satisfy $1\le w_j\le 6/(1-q/\theta)=1194$. The cover multiplicities are $n_P=N(N+1)$ and $n_N=2N^2$, so their ratio is below two.

Use the time-reflected comparison of `library/gap-strong-edge-astra62.md:223–269`. All square vertices are in one time layer. A response step from a block link to an exterior link changes midpoint time by a signed $d$ with $|d|\le3/2$. Average the coefficient matrix with its time reflection and translate. Reflection about a column link's midpoint pairs its step with one of opposite $d$ and of the same terminal orientation. Thus multiplying the step weights by $e^{\pm\eta d}$ gives matrices with left bound $\theta\cosh(3\eta/2)w^\top$. In the fold of a period $2n$ onto $n$, the bad layers are 0 and $n-1$. Paths from a central test plaquette to a bad link have absolute net time change at least $(n-4)/2$, including paths that wind. Bound their indicator by the sum of the two tilted path weights times $e^{-\eta(n-4)/2}$. The two geometric series in formula (8) of that source give a prefactor

```math
 \frac{4(\max n_j/\min n_j)\max w_j}{1-\theta\cosh(3\eta/2)}
```

times the sum of the link Lipschitz constants of the test. Set $\eta=1/24$. The series for $\cosh y$ gives $\cosh(1/16)\le (1-1/512)^{-1}$. Hence $\theta\cosh(1/16)<1-1/400$. The prefactor is less than $2^{22}$ and the sum of the four Lipschitz constants of a plaquette trace is at most four.

Translation invariance bounds all six differences of plaquette means in the same way. Integrate the two period derivatives from zero to $s$. The derivative of $2\log Z(n)-\log Z(2n)$ is $12nv$ times the difference of the corresponding mean plaquettes. Positivity of the transfer gives, for every integer $n\ge6$,

```math
 G(n)\le 2\log Z(n)-\log Z(2n)
   \le 2^{28}n v\,\exp[-(n-4)/48].
```

Indeed the middle term equals $2G(n)-G(2n)$, and $G(2n)\le G(n)$. See also `library/gap-strong-bigblock-astra62.md:273–285`. At $n=A=2^{17}$ the prefactor is $2^{105}$ and $(A-4)/48>2700$. Thus $G(A)<e^{-2500}$. At fixed $B$ let $n$ tend to infinity. Since $e^{-nm}\le e^{G(n)}-1\le2G(n)$ for sufficiently large $n$, taking roots gives $m\ge1/48$. This proves (6).

The weight enters at the first step of the square proof. For Wilson the one-link conditional is a von Mises–Fisher law on $S^3$ with field $s$ times the signed sum of staples. Its chord influence per shared plaquette is at most $s/4$. With every staple equal to the identity, the TWIN conditional instead has log density $6J((1+x)/2)^q$ up to a constant. For $J>0$ and $q\ge2$ its second derivative is positive on $-1<x<1$. A Wilson field aligned with the identity has log density affine in $x$. Conjugation invariance at this exterior forces any candidate linear field to have that alignment. The positivity of the history weights and the specific factor $s/4$ are both used above. See `library/gap-vmf-lip.md`, Theorem V, and `library/gap-strong-bigblock-astra62.md:36–65`.

## A literal TR step at the edge

**PROVED.** Put $v=2^{60}$, $Q=2^{10}v$ and $\delta=2^{-73}$. For every anchor $x\in[12/25,49/100]$, at every $s\in[x,x+\delta)$ and every real $t\ge20$,

```math
            \partial_s G(t;B;s)\le -Q\,t\,\partial_t G(t;B;s).
                                                                    \tag{7}
```

Thus $K(s)=Q$ is a continuous VIR rate on this interval and its integral is exactly $1/8$. It works in particular with $x=2419/5000$. This is the full signed thermal inequality for all levels together. It is stronger on this short interval than the large-slope estimate (5).

To prove it, use U′ of `library/gap-vir-sc.md:89–98`. For every excited branch and $12/25\le s\le1/2$,

```math
 -E'_i(s)\le {E_i(s)\over s\log(4/s)}
       +\left(9+{12\over\log(4/s)}\right)v
       \le 2E_i(s)+15v .
```

The same bounds hold for each of the first-gap branches at a crossing. The ordered first gap is locally piecewise analytic since its positive eigenvalue stays isolated from zero on a compact interval. The vacuum is simple. Integrating this inequality on the pieces gives

```math
 m(x+h)\ge e^{-2h}m(x)-15vh
```

for $0\le h\le\delta$. By (6), $m(x)\ge1/48$. Here $e^{-2h}>15/16$ and $15vh\le15/2^{13}<1/256$. Hence $m(x+h)>1/64$. Now (1), or Theorem B1 directly, gives a TR rate at most $2+960v<Q$. The positive trace denominator and $-G_t>0$ permit the larger rate $Q$, including at a crossing. Real-time differentiability gives the stated Dini bound. Wilson's link character series enters U′, and its exact conditional field entered (6).

On a characteristic started at $A=2^{17}$ at $x$, (7) gives $G(Ae^{1/8};B;x+\delta)\le G(A;B;x)<e^{-2500}$. Since $Ae^{1/8}<a$, the untwisted seed at the required period satisfies $S(a;B;x+\delta)<2e^{-2500}<1/1650$. Monotonicity in the time gives the same conclusion throughout that last step. Taking $x=c$ gives the included endpoint

```math
                         s_{\rm end}=49/100+2^{-73}.                \tag{8}
```

The entrance estimate (6) accounts for the interval up to $49/100$. The extra width paid for by one application of TR is $2^{-73}$. This same width crosses $2419/5000$ if the entrance is placed exactly at that value. The interval result concerns the fixed bare, untwisted cube. The two-stage SH recursion cited by row 708 then gives $m(L^3;s_{\rm end})\ge0.12/b$ for every integer $L\ge32b$, as in `library/gap-mid-max.md:150–156`. The transfer and SH steps use the untwisted Wilson weight.

## Relation to the specified characteristic from time 20

**PROVED.** On a single characteristic starting at $s_0=1/25600$, $t_0=20$, the endpoint comparison of Theorem TR holds at **every** coupling through (8).

```math
          G(t(s);B;s)\le G(20;B;s_0),\qquad t(s)<a .
                                                               \tag{9}
```

The pointwise Dini inequality holds on the final subinterval and the first ramp. On the intervening interval a direct strict estimate gives (9).

First bound the actual starting value from below. Use the deleted-square argument preceding (5), now with spin one-half at $s_0$. Its deleted eigenvalue ratio is $(I_2/I_1)^4$. The series gives $I_2(s_0)\ge s_0^2/8$, $I_1(s_0)<s_0$, and $s_0/8=1/204800>2^{-18}$. The same ordered-index comparison gives a genuine excited level of energy less than $72\log2+26s_0<73$. Since $\log(1+y)\ge y/2$ for $0\le y\le1$, this gives

```math
       e^{-1500}<G(20;B;s_0)<0.00037 .
```

The upper bound is Corollary TR1's strong-coupling entrance estimate in `library/gap-mid-max.md:150–156`. Thus the uniform bound $e^{-2500}$ in (6) is below the **actual** entrance value.

Let $\epsilon=2^{-90}$, $L_0=\log(A/20)$ and $K_0=L_0/\epsilon$. From $s_0$ to $s_0+\epsilon$ take $K=K_0$. During the next $\epsilon/(8L_0)$ units of coupling, decrease $K$ linearly to zero. Keep $K=0$ up to $x-\delta$. On $[x-\delta,x]$ increase it linearly to $Q$, then keep it equal to $Q$ through $x+\delta$. This continuous, nonnegative rate defines $t(s)=20\exp(\int_{s_0}^sK)$. The times at the end of the first constant segment, at $x$, and at $x+\delta$ are $A$, $Ae^{1/8}$, and $Ae^{1/4}$, respectively. Its budget is $L_0+1/4<\log(a/20)$.

On the first constant segment B1 and (6) bound the required rate by $25600+720v<K_0$. Indeed $s\ge s_0$, $\log(4/s)>2$ and $L_0>1$. Thus the literal TR inequality transports the original entrance through that segment. At every later point up to $x$ the time is at least $A$. By (6) and monotonicity in time, $G(t(s);B;s)<e^{-2500}<G(20;B;s_0)$. On $[x,x+\delta]$ formula (7) supplies the literal Dini inequality at that very characteristic, so its value cannot increase there. This proves (9) including the right endpoint. The checked first-exit version also holds on the full path. Its derivative condition concerns points where $0.000505\le G<0.001$. See `library/gap-r11-thermal-solve-fable-check-astra62.md:29–33`.

**GUESSED in row 1867, still open on the whole interval.** On the flat part of this characteristic, literal VIR would require $G_s\le0$ even below $e^{-2500}$. The absolute comparison proves (9) and leaves that derivative sign undetermined. Equation (5) controls the levels with $d_i\ge10sv$ for $12/25\le s\le1/2$. The outstanding signed numerator there is $\sum_{i>0:\,d_i<10sv}d_i e^{-tE_i}$, divided by $\sum_{i>0} E_i e^{-tE_i}$. Continuing to $11/5$ also requires estimates outside this range.

**PROVED logical distinction.** A uniformly cold transfer can require a large integrated derivative rate. For example take a symmetric two-state Markov matrix with diagonal entries $(1+r)/2$ and off-diagonal entries $(1-r)/2$, where $r=e^{-E}$ and $E(s)=2+\cos(20\pi(s-s_0)/(c-s_0))$. The excited energy lies in $[1,3]$, so $G(A)<e^{-A}$ at every coupling. The literal inequality requires $K(s)\ge(-E'(s)/E(s))_+$ at every transfer time. Each of the ten descents from 3 to 1 costs $\log3$, and $3^{10}>2^{19}/20$. This example checks the implication from coldness to the derivative bound. It is a two-state transfer and gives no verdict on the Wilson prefix.

**Verification.** All new estimates are hand inequalities. The existing `lean/strongedge/RECEIPT-BigBlockEdge.md` also records a Lean 4.36 kernel check of `handMassEdge` for the finite arithmetic of the cited interior input. Its source imports `Init` and its axiom report is empty. The analytic steps are given in the cited proof and above. No new numerical process or kernel run was used. The effective-action ball and the two-twist scope are separate from the untwisted TR conclusion.

RESULT: PROVED a Wilson TR step of width $2^{-73}$ at the $0.4838$ edge and a fixed-cube untwisted seed through $49/100+2^{-73}$. Literal VIR-band from $1/25600$ to $11/5$ remains open.
