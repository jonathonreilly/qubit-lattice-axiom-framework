# TV195. Counting vacuum directions on the thermal rectangles

26 December 2026 UTC. Working argument on [SG194](sg194.md) and [IP191](offset191.md). The target here is the vacuum and the transfer of a nonconstant reading. [PV109](phase109.md) counts directions from stationary Gibbs phases at each cutoff. Here there need be no such phase representation at the cutoffs or in the limit. A short consecutive run of cells may occupy a vanishing fraction of the original circle. The lower-limit criterion (12) and the information input in (10) suffice for a positive open edge on matched words. The stricter pressure margin in (4) controls the vacuum. Even a very rare limiting value then costs a full unit of multiplicity. The same calculation gives a finite contraction for raw time averages. No required pressure margin, information rate or nonconstant Wilson match at an interacting calibration is established.

Use ordinary pure isotropic Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ at any $0<\beta<\infty$. Keep the same coupling throughout each comparison. Let $P$ have even periods $N=(H,s,s,s)$, and $P'$ have even periods $d=(b,D,D,D)\le N$, all at least eight, with $b\le D$. Use ordinary periodic partition integrals, pressure $p=\log Z/\mathrm{volume}$ and
$$
 A=bD^3(p'-p)\ge0.
$$
The sign follows by monotonicity of pressure in each reciprocal period using the positive axial transfers. With $G_t(D)=\log\operatorname{Tr} T_D^t$ using the full transfer on the spatial $D$ cube divided by **its own** Perron value, the secant of [SG194 §1](sg194.md) gives
$$
 A\le G_b(D)+14(b/D)G_{D/2}(D).                              \tag{1}
$$
Indeed the pressure on $(D/2,D,D,D)$ exceeds that on $(\infty,D,D,D)$ by $2G_{D/2}/D^4$. Each of three spatial extensions to infinity at most doubles this deficit relative to the first pressure by convexity in the reciprocal side. Subtract the initial deficit, and use $p\ge p_\infty$. This also specifies the bulk normalization. Replacing $G_b$ with a difference of log heats would generally lose a static color.

## 1. A small block on the actual large torus

In axis $i$ group $q_i\ge1$ consecutive cells of width $d_i/2$ into width $W_i=q_i d_i/2\le N_i/2$. Put $q=\prod q_i$ and
$$
 r_i=2\lfloor N_i/(2W_i)\rfloor,\qquad
 \rho=\prod_i N_i/(r_iW_i).
$$
For arbitrary bounded real gauge invariant $h_c$ in the strict interiors of these $q$ cells, read in translated cell coordinates,
$$
 16\log E_P\exp\left(\frac1{16}\sum_c h_c\right)
       \le q\rho A+\sum_c\log E_{P'}e^{h_c}.                   \tag{2}
$$
The large periods need not be multiples of the small ones. In particular, for any tilt $R\ll P$ the sum over cells of relative entropies of its observed marginals against the corresponding $P'$ laws is at most $q\rho A+16D_{\rm KL}(R\Vert P)$, by the entropy variational formula. The inequality bounds a sum of marginal costs. The joint divergence can be larger.

**First spread the block without changing any period.** Treat the whole exponential as a positive seed. Along one axis write $f(k)$ for the log expectation of $k$ consecutive copies of the seed, alternately reflected across the common cuts. Take $f(0)=0$. We need a repetition estimate with an empty remainder. Reflections across a cut include reversal and inversion of oriented links.

For a seed slab of width $W_i$ write $K$ for its integrated kernel and $T$ for the ordinary unnormalized transfer. For an even alternating string started with $K$, its expectation is
$$
  \operatorname{Tr}[(KK^*)^j T^{N_i-2jW_i}]/\operatorname{Tr} T^{N_i},
              \qquad k=2j .
$$
This is log convex in $j$ by expanding in the two separate eigenbases, with nonnegative squared overlaps. Exponents zero use the identity, including on null spaces. The other orientation uses $K^*K$ and is separately log convex. At $k=1$ ordinary reflection gives $2f(1)\le f(2)$ in the orientation that doubles the single seed. Thus $f(1)\le f(r_i)/r_i$ in that orientation. This proof needs no comparison of the two alternating strings with a remainder. Repeat for the other axes using the whole current product as seed.

**Then shorten all axes.** There are now $r_i q_i$ marked slabs per axis. In that axis use Hilbert–Schmidt norms on them and operator norm on the empty remainder of length $e_i=N_i-r_iW_i$. Their Schatten reciprocals sum to at least one, so trace Hölder and monotonicity give the bound. Bound the empty norm by $(\operatorname{Tr}T^{d_i})^{e_i/d_i}$ even when $e_i>d_i$. Each square is the actual slab and its reflected copy on period $d_i$ with the original spatial half weights, exactly as in [SG194 (3)](sg194.md). Shorten unmarked branches too. The total exponent on the shortened partition integrals is $\prod_i N_i/d_i$. Each fully marked branch has exponent $1/16$ and includes the sixteen images of one cell, so its probability factor before that exponent is at most $E_{P'}e^{h_c}$ by Hölder and the compact reflections. Divide the log by $\prod_i r_i$ and subtract the original log partition with its corresponding factor. This gives (2). Trying to retain the original period only on empty slabs in this second step would leave mixed pressures on unmarked branches. The first step is important.

## 2. A finite contraction when the pressure is below $\log 2$

Take $q$ cells in time and one in each transverse direction. Let $|Y|\le1$ be any real invariant reading inside a cell, $z$ any population median under $P'$, $Y_i$ the translated readings and $U=q^{-1}\sum_i Y_i$. If for $0<\eta<1/2$ and $c>0$,
$$
 \rho A+16c\le D_{\rm KL}(\mathrm{Bern}(1-\eta)\Vert\mathrm{Bern}(1/2)),
$$
then
$$
 (1+\eta)\operatorname{Var}_P U+\eta|E_PY-z|^2
       \le \operatorname{Var}_P Y+8e^{-cq}.                     \tag{3}
$$
In (2) use $h_i=t\mathbf1_{Y_i>z}$, $t>0$. Exponential Markov and $P'(Y>z)\le1/2$ give probability at most $e^{-cq}$ that at least $1-\eta$ of the readings exceed $z$, by taking $t=\log((1-\eta)/\eta)$. The same holds below. Outside the two exceptions at least $\eta q$ readings lie on the opposite closed side of $z$ from $U$. Thus $q^{-1}\sum_i(Y_i-U)^2\ge\eta (U-z)^2$ there. Take expectations, using stationarity and $|U-z|\le2$. This is an actual inequality for the Wilson measures without a correlation assumption.

For example if $K$ successive temporal cell widths multiply each time by $q$, the same test holds with the same constants on every level, and each next reading is the preceding $U$, the final variance is at most $(1+\eta)^{-K}+8e^{-cq}/\eta$. Include an interior margin for the initial reading. Transverse periods may change if the same spatial support fits. This can be used at moving scales, but vanishing variance of a moving average alone would miss a state whose lifetime diverges more slowly than its width.

## 3. Vacuum multiplicity without cutoff phases

Use any refining sequence with $m\to\infty$ inverse spacing and $H/m,s/m\to\infty$, in particular the rectangles of SG194. Write $a=\lceil m\rceil$. For each integer $B$ use the auxiliary periods
$$
 b=2Ba,\qquad D=D(m,B)\text{ even},\qquad D/m\to d_B<\infty,\qquad d_B\to\infty .
$$
The inner limit holds for fixed $B$. Let $A_m(B)$ be the actual pressure difference in (1). Assume a common match of the translated reflected Grams at fixed positive physical times of real, gauge invariant, uniformly bounded words of bounded physical widths in all four axes. Place their final faces at time zero. Include constants. For the general multiplicity bound require each fixed finite list to fit one common spatial box of bounded physical widths after a shared translation. For simplicity under a strict margin below $\log 2$ one can use each single word together with the constant, so separate word locations suffice. The match means a nonnegative self-adjoint $\mathcal H$ with these Grams given by its semigroup in the limit. Require totality of the vectors or their positive translates for a conclusion on the whole space. Then
$$
 \dim\ker\mathcal H\le\left\lfloor e^\alpha\right\rfloor,\qquad
 \alpha=\liminf_{B\to\infty}\liminf_m A_m(B).                    \tag{4}
$$
Use the actual matched sequence for both limits. Infinity gives no restriction. No uniformity in the label probabilities is needed. If $d_B/B\to\infty$, one may use just $G_b(D)$ in place of $A_m(B)$ on the right by (1) and monotonicity of log heat in its period. In particular a strict upper below $\log2$ suffices. This is a different order of limits from SG194's single moving compact cube.

**How a plateau is observed.** Fix a finite list $F$ of words on a common time interval $[-w,0]$, $w\le W a$ for an integer $W$ fixed along the sequence. For a scalar linear combination $J$ of this list let $J^*$ reverse that interval about its center, and $O=J-J^*$. At lags $k a>w$ less than $H-w$,
$$
 E_P O\,\tau_{ka}O=-B_O(ka-w)\le0
$$
by [IP191 (4)](offset191.md). Thus for $n$ consecutive translates at stride $a$ fitting without wrap,
$$
 E_P\left|n^{-1}\sum_{k=1}^n \tau_{ka}O\right|^2
       \le (2W+1)\|O\|_\infty^2/n .                              \tag{5}
$$
Here the span plus the support width is strictly less than the circumference. Padding earlier times does not change the vector anchored at the final face.

Along any subsequence extract the raw joint law of $F$ and its reversals at all integer strides in both directions by compactness on the countable product of bounded intervals. This is a stationary process. Its consecutive $n$-term averages converge in raw $L^2$ to a vector $V$ by the mean ergodic theorem. The next $n$-term average has the same limit by stationarity and invariance, as does any translated $n$-term average. By (5) the reversed list has the same limit. Pair the first average of $J$ against the next average of $J^*$. Except for lags $k\le W$, the summands are reflected returns at $ka-w$. To fix the physical gap when needed, take $w=Wa$ by padding. At each $k>W$ their limits are the matched returns at $k-W$. The fraction of summands at any bounded lag vanishes as $n\to\infty$. The limiting squared norm of the scalar average is therefore the plateau of $J$. Polarization gives
$$
                 E(VV^t)=\operatorname{Gram}(P_0[F_i]),\qquad
                 P_0=\mathbf1_{\{0\}}(\mathcal H).                \tag{6}
$$
For complex spans use the complexification of the real list. No matching of the reversed words or multi-time raw distribution is being assumed.

**Joint labels.** In each temporal half-cell of length $Ba$, use the average $Y$ of the translates of $F$ at strides $j a$, $W+1\le j\le B-1$, measured from its lower cut. The same spatial placement fits strictly inside a spatial half-cell for every sufficiently large $B$. For $q$ consecutive such cells, and any Borel set $E$ of vector values, (2) with cell factors $\mathbf1_{Y\in E}$, obtained by bounded positive approximation, yields
$$
 P'(Y\in E)\ge e^{-\rho A_m(B)}
       P(Y_1,\ldots,Y_q\text{ all in }E)^{16/q}.                  \tag{7}
$$
Here $\rho\to1$ for each fixed $q,B$. The pressure multiplies the comparison just once.

For precision about the two lower limits in (4), choose increasing $B_j$ realizing the finite outer limit. For each $j$ choose a cutoff subsequence realizing the inner lower limit. The resulting limiting raw processes could depend on $j$. One must control the translated averages uniformly across these processes. This follows directly from (5) and the fixed matched returns. Indeed for any two cells among a fixed $q$, pair the earlier average of $J$ with the reversed later average. In the inner limit this is an average of the **same** matched returns at integer lags $k-W$, with a vanishing fraction at bounded lags as $j\to\infty$. By (5) replacing the later reversed average by the ordinary one costs $O_J(B_j^{-1/2})$. For the squared norm of one cell, partition into $2^p$ consecutive equal subblocks up to a remainder of $<2^p$ terms. Each pair of distinct subblocks gives the plateau in the successive limits by the same argument, while the total within-subblock contribution is bounded by $2^{-p}\|J\|_\infty^2$. Send $p\to\infty$ last. Thus all $q$ cells have the same limiting value in mean square relative to each other and their limiting second-moment matrix is (6), even on different inner subsequences.

Extract a weak limit of the bounded vectors $Y_1$ along $j$. Its second-moment rank $k$ requires at least $k$ distinct support points. Take disjoint open balls about $k$ such points, each with a smaller concentric ball of positive mass $p_l$. For each fixed $q$ the lower limiting probability on the right of (7) for the $l$-th ball is at least $p_l$, by the mean-square agreement. One may extract the inner processes first and use the open-set lower bound at each limit. Sum (7) over the balls to obtain $1\ge e^{-\alpha}\sum_l p_l^{16/q}$. Let $q\to\infty$ last. Thus $k\le e^\alpha$. Since all finite lists are allowed, totality gives (4). The argument would fail if one used only the entropy of the limiting labels. A two-valued variable of arbitrarily unequal probabilities still costs $\log 2$.

## 4. A uniform transfer of compact medians

For this paragraph assume a sequence $B_j\to\infty$ with
$$
           \limsup_j\limsup_m A_m(B_j)<\log2.                 \tag{8}
$$
No matching premise is needed for the following conclusions. For every fixed physical support bound and $|F|\le1$ as above, allow varying words. Denote by $Y_B$ the trimmed temporal average just used. Then
$$
 \lim_{n\to\infty}\limsup_m\sup_F
 \operatorname{Var}_P\left(n^{-1}\sum_{i=1}^n\tau_{ia} F\right)=0,
 \qquad
 \lim_{j\to\infty}\limsup_m\sup_F
       |\operatorname{med}_{P'}Y_{B_j}-E_P F|=0.                    \tag{9}
$$
Every choice of population median qualifies. To see the first claim, a failure gives $n_l\to\infty$, a cutoff subsequence and words with variance bounded below. Extract their stationary raw processes at fixed strides as above. For any fixed $n$ the centered norm of the long average is at most that of an $n$-term average plus $2n/n_l$, by subdivision and Jensen. Thus the raw invariant projection has positive variance. Its two disjoint positive-mass neighborhoods contradict (7) and (8) on this one subsequence, as in §3, with the same raw limit for every $B_j$. For the second claim the probability under $P$ of any fixed window about $E_P F$ tends uniformly to one for $Y_{B_j}$. Apply (7) at $q=1$. The lower bound under $P'$ becomes strictly greater than one half. This forces all medians into the window. A median taken after multiplying the words can detect what separate medians miss.

In particular let $J_m$ be a single bounded gauge invariant mark as above, and $0<u<v$ fixed. Translate the entire product
$$
              F=J_m(\tau_{\lfloor mu\rfloor}\theta J_m-
                     \tau_{\lfloor mv\rfloor}\theta J_m)
$$
into the cell, where $\theta$ reflects at the final face. Rescale by a fixed constant for (9). A strictly positive $\liminf_j\liminf_m$ of the compact median of this averaged difference gives a positive lower on the original return difference. On any common match this reads $\int(e^{-uE}-e^{-vE})\,d\nu_J(E)>0$. It excludes both a purely static reading and a pure contact. The required Wilson lower in this finite-volume test is open.

**What always extracts.** Even without a supplied match one can obtain a time representation on any countable family of such bounded marks along a common subsequence. For a finite list use the same width $w$, and polarize IP191 (4). In the real positive transfer basis with eigenvalues $\lambda_a$, the thermal matrix measure has atoms at $E=m\log(\lambda_a/\lambda_c)$ weighted by outer products of the insertion entries $(M_i)_{ac}$ times $\lambda_a^{H-2w}/\operatorname{Tr}T^H$. Omit zero eigenvalues for positive interior gaps. Padding to an earlier starting face cancels against the corresponding power of $\lambda_a$. The diagonal masses are bounded by the raw squares. For $0<l<H-2w$, moving negative energies to zero changes a diagonal return by at most
$$
  \|F_i\|_\infty^2\sup_{x>0}e^{-(H-2w-l)x}(1-e^{-lx})
     \le \|F_i\|_\infty^2\,l/[e(H-2w-l)] .
$$
Use the other endpoint of IP191 (4) for the first inequality. Mixed errors follow by Cauchy. Extract the matrix measures weakly on $[0,\infty]$, diagonally over the list, and discard the atom at infinity. At every fixed $l/m\to t>0$ this yields the limiting Laplace Grams. Complete the span of the labels times $e^{-tE}$ for rational $t>0$ in the resulting matrix-measure inner product. Multiplication by $e^{-hE}$ is a strongly continuous symmetric contraction semigroup there by approximation and dominated convergence. Include the constant as a label. Under (8) this reconstruction has a simple vacuum by (4). A passing median test would make it nontrivial. On the additional inputs of SG194 (1) on the **same** sequence the reconstructed positive spectrum avoids $(0,(3-\delta)/C_*)$. This does not identify a total interacting continuum algebra, Euclidean rotations or a prescribed calibration.

## 5. Eliminate the separate moving compact heat in SG194

On the [SG194](sg194.md) rectangles, $H=2j$, $s=mL$, $j/m\sim C_*\log L$, take the conditional information $Q=I(X_r;X_{r+g}\mid X_0)$, $r=\lfloor j/4\rfloor$, $g=\lfloor j/2\rfloor$. Assume (8) with $D=2D_B a$, integers $D_B\ge B$. Then
$$
 Q\le L^{\delta+o(1)},\quad 0\le\delta<3
 \quad\Longrightarrow\quad
 \limsup B_F(l)\le e^{-(3-\delta)t/C_*},\qquad l/m\to t>0,        \tag{10}
$$
for every centered real invariant $|F|\le1$ of bounded physical widths. No further moving compact heat bound at $d\asymp j$ is required. Consequently the simple-vacuum conclusion and the full centered edge hold on a total such match. These pressure and information premises on the desired calibration remain open.

First (9)'s variance assertion holds also in the spatial $z$ direction. Use $q$ adjacent cells along that axis in (7), taking $D_B$ strides per cell and trimming the ends. All other lengths, in particular $b$, fit any fixed support eventually. For each $B$ the number of strides is fixed before the cutoff limit. The same stationary-process proof applies. Thus the axial reflected return $A_F^z(2u)$ of SG194 tends to zero whenever $m\ll u\ll s$. Indeed pad to width $Wa$ along $z$. For every fixed $k>W$, by convexity in the gap and boundedness by one,
$$
 A_F^z(2u)\le A_F^z((k-W)a)+O(u/s).
$$
Use the other endpoint $s-2Wa$. Average over $k=W+1,\ldots,W+n$. The principal average is the raw pairing of $F$ with the translated average of its reversal. Use Cauchy and spatial (9), sending $n$ to infinity last. This argument needs neither swap symmetry nor a jointly matched raw field.

Choose $B$ tending to infinity sufficiently slowly through (8) that $A=O(1)$, $D=o(H)$ and $D/m=L^{o(1)}$. This diagonal choice is possible by the inner upper limits. Use $u=\lfloor\sqrt{mb}\rfloor$, so $u/m\to\infty$, $u/b\to0$ and $u/s\to0$. For transverse sides $(v_1,v_2,v_3)$ each either $D$ or $s$, write $G_b(v_1,v_2,v_3)$ for their own normalized log heat. Then
$$
              G_b(v_1,v_2,v_3)\le 2A\,v_1v_2v_3/D^3 .             \tag{11}
$$
Indeed $p(b,v_1,v_2,v_3)\le p'$ and $p(H,v_1,v_2,v_3)\ge p$. By convexity in reciprocal length, the drop from $b$ to infinity is at most $H/(H-b)$ times the drop from $b$ to $H$, proving (11). Axial relabeling uses isotropy of the unmarked integrals with their periods permuted. It does not require invariance of any marked rectangle under a swap.

Use private signs and the ordered list of [SG194 §2](sg194.md), now with $M=\lfloor s/(2D)\rfloor$ lines per transverse dimension at pitch $2D$, and $K=\lfloor s/(16u)\rfloor$ sites per line at pitch $4u$. Use $n=M^2K$ signs. For the pin against the sign slab, both time gaps exceed $b$ eventually. By the gap-kernel product domination in SG194 §2 the information is at most $2G_b(s,s,s)$. For the spatial history we must avoid paying a factor $H/D$.

* Compare the unconditional law of **all** signs to that on $(D,s,s,s)$ by shortening time in [SG194 (3)](sg194.md). The signs lie in a single temporal interval of width $O(m)$, although they vary throughout space. The divergence costs at most $O(Ds^3(p'-p))$. On that shorter rectangle split into $x$ planes at additional cost $M G_b(D,s,s)$. Precisely, the shorter law is dominated by a product times the exponential of this second cost. Bound divergence to that product and minimize over products.
* For each unconditional plane on the **original** law, shorten both time and $x$ to $D$ afresh. This costs $O(D^2s^2(p'-p))$ per plane. Split into $y$ groups at additional cost $M G_b(D,D,s)$ per plane. All shortened coordinates contain the records strictly inside a half interval and the packing remainders have bounded factors.

Using (11) and the entropy chain rule, the cost of the pin plus the divergence to the product of unconditional line marginals is thus $O((D/b)A(s/D)^3)$. Per sign this is $O(Au/b)=o(1)$. On one line the earlier signs lie across a spatial reflection plane from the current mark, with at least $u$ steps to its final face. The line occupies at most a quarter period. Binary Pinsker between the two ordered predictions, orthogonality and the line reflection of SG194 (4) now bound the mean squared predictor by
$$
              A_F^z(2u)+O(Au/b)=o(1).
$$
Apply [IP191 (1)](offset191.md) with $n=L^{3+o(1)}$, $2g/m\sim C_*\log L$ and square after the predictor vanishes. This gives (10). The limiting spectral conclusion uses $t\to\infty$ only after the fixed-time limits, so even arbitrarily small nonzero weights are tested.

### A lower-limit version on an already matched sequence

Retain the information upper of (10) and the SG194 geometry. Now allow all the auxiliary choices of §3 with $D\ge b$. Assume only
$$
       \liminf_{B\to\infty}\liminf_m A_m(B)/B=0 .                \tag{12}
$$
Then on the given match the **open** band $(0,(3-\delta)/C_*)$ is empty for the matched bounded words. In particular $\alpha<\log 2$ in (4) suffices for the full centered conclusion and simplicity on a total such match, with lower limits in place of (8). This version uses the diagonal comparison of SG194. It does not use (9) or assert uniform median transfer. An auxiliary sequence attaining a lower limit for one growing width need not give (8) at the other fixed widths.

Indeed take $B\to\infty$ through a subsequence realizing (12). For each such $B$ choose one sufficiently late cutoff, increasing along the given match, to have $A=o(B)$, $2D=o(H)$ and $D/m=L^{o(1)}$. This is possible by the fixed-$B$ limits of §3. Use
$$
                     u=\lfloor\sqrt{mb/(1+A)}\rfloor.
$$
Then $u/m\to\infty$, $u/b\to0$ and $Au/b\to0$. The pin and spatial comparisons above still give the predictor bound $A_F^z(2u)+o(1)$ for any such unit bounded word. The spatial return need not be asserted small at this point.

Use the ordinary **$2D$ cube** to compare the local swap $R$ of time and $z$. Formula (11) holds also with all $v_i=2D$ since $D\le 2D\le s$. Thus $G_D(2D)\le G_b(2D)\le16A$. On a strict box of side $D$ the relative entropy from $P$ to that cube is at most $O((2D)^4(p'-p))=O((D/b)A)$ by [SG194 (3)](sg194.md), since the cube pressure is at most $p'$. For any fixed physical support bound and real invariant $|J|\le1$, place $N_*\asymp D/m$ separated copies of $(J-RJ)/2$ along the diagonal normal in this box. The odd-insertion product estimate used in [SG194 §3](sg194.md) on the $2D$ cube has log cost $N_*t^2+2G_D(2D)$ at strength $0<t\le1/2$. Its entropy argument therefore gives
$$
 |E_P(J-RJ)|\lesssim t+\frac{1+(D/b)A}{N_*t}=o(1)
$$
on choosing $t=\sqrt{(1+(D/b)A)/N_*}$. The cube size $2D$ ensures the untwisted heat is controlled even at $b=D$. No swap of the finite rectangular law is assumed.

For fixed $k/m\to v>0$, convexity and the local swap applied to the two-word product give $A_F^z(2u)\le B_{RF}(k)+o(1)$. To recall the restriction in SG194, on orders $\lambda_c/\lambda_a\ge e^{-E/m}$, $0<E<(3-\delta)/C_*$, the average residual return at $l/m\to t>0$ is at most $e^{(2g-l)E/m}2Q/n=o(1)$ by [IP191 (3)–(4)](offset191.md). Use the triangle inequality on these orders only and bound the predictor there by its full raw mean square. The complementary orders for $F$ cost at most $e^{-lE/m}$. Thus
$$
             B_F(l)\le B_{RF}(k)+e^{-tE}+o(1).
$$
Use this again for $RF$ at $v$ against $F$ at any fixed positive physical wait $h$. The matched return $f$ of $F$ therefore satisfies $f(t)\le f(h)+e^{-tE}+e^{-vE}$. Send $h,v$ to infinity after the cutoff limit. Positivity of the matched Laplace measure gives the open band as $E$ increases to the edge. Only $F$ needs matching for this inference. Under (4) with $\alpha<\log 2$, the identified constant exhausts the plateau on a total match.

## 6. Sources, controls and decision

* [Adam Artymowicz, Michael Ragone and Samuel O. Scalet, 23 December 2026, Lemma 3.3 and (3.33)–(3.39)](https://arxiv.org/pdf/2612.39095v1#page=24) obtain order-one variance of a dense spatial average from two distinguishable translation-invariant KMS states. The variance decomposition retains $p(1-p)$ in (3.35) and the finite-system passage in (3.37)–(3.38) controls **two** translated supports even when far apart. A local one-word match would not give that step here. The replacement is (5) and the subblock calculation of (6) using only fixed-lag matched reflected pairs, followed by (7). The exponent $16/q$ removes the dependence on each fixed positive weight in the multiplicity bound. No Lindbladian gap or KMS identification is transferred.
* [Jakob E. Björnberg and Kieran Ryan, Proposition 3.1](https://arxiv.org/pdf/2506.22254#page=6) use reflected dissemination of events on distinct cubes. Their [§4, (4.8)](https://arxiv.org/pdf/2506.22254#page=18) first factorizes the two halves at fixed boundary data and uses symmetry of those data. Here the ordinary Wilson site cut uses tangential links and two half weights. We spread the **entire** marked block before shortening axes, and retain empty remainders via the two-basis expansion. No loop-fugacity or independent-copy law for the placements is used. Searches of main and open PRs for Wilson finite-volume chessboard vacuum multiplicity, Wilson vacuum phase median time averages, compact heat transfer Wilson mutual information and phase coexistence entropy KMS returned no matching entries. Branch antecedents are [PV109](phase109.md), [MX46](mixcritic46.md), [IP191](offset191.md) and [SG194](sg194.md). No priority inference.
* With $k$ globally constant colors of equal weight and no other variables, $A=(1-bD^3/(Hs^3))\log k$ and the dimension is $k$. The threshold cannot include equality for these comparison models. A single extra two-state level of energy $1/n$ at physical period $n^2$ has moving log heat $\log(1+e^{-n})\to0$, while at each fixed period its log heat tends to $\log2$. This illustrates the need for the order in (4), without claiming that such a level satisfies the Wilson comparisons. A return $e^{-t}$ and a return $(1+t)^{-2}$ from density $E e^{-E}\,dE$ both pass the positive return-difference test. Only the former has a positive edge. The oscillator shell of [IP191 §3](offset191.md) fails the conditional information premise of (10) for the massless field, whereas a positive physical mass satisfies its heat upper by [SG194 §4](sg194.md). Neither computation establishes (8) for a different action.
* Independent copies require product Perron values, add $A$ and $Q$, and multiply the dimensions of the full vacuum spaces. Repeating an observation on one field has no such effect. The compact medians are population medians. If the compact probability of a target window is at least $1/2+\epsilon$, the empirical median of $n$ independent odd-count exact draws misses it with probability at most $1/(4n\epsilon^2)$ by the variance of the empirical fraction. No sampling or independent field simulation is assumed.

[Finite controls](thermal195.py), Python 3 with NumPy and flags `-B -W error`, test the noncommuting repetition with different orientations, the two-dimensional version of (2) with genuine remainders, the thermal negative orders and the median contraction. The spin checks use a different model and floating point for some inequalities. No independent or formal verification. Next test the pressure margin (8) and compact median of the **same** separated product on the prescribed calibration, and the conditional information of (10) there. Failure of (8) loses this uniform comparison, without deciding simplicity. A nonzero median without the information bound does not decide the gap. No interacting total field identification has been obtained.
