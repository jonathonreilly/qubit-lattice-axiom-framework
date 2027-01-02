## Repo search

Row 1833, pinned checkout `a64dd6fc4`. Research text. The target-specific prior card is absent. The November 8 digest covers main and PRs 10114, 10133, 10134 and 10141. Its closest soft-route hit bounds a single centered loop correlation after one time step. I read `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 on PR 10114 and compared its blob on PR 10133. The positive one-step witness and its fundamental character coefficient do not bound a thermal trace. The split-link reflection argument in `HRP_LOG.md` 124–133 compares two partitions. It supplies no signed scale error. On main at `8b11ae2bb`, `research/mass-gap/library/gap-phys-seed.md` 409–420 identifies the wrapping and terminal integrals left by vacuum cancellation. PR 10141 contains snapshots from this lane. I also searched the five fetched trees for a quarter-weighted central plaquette and the three-cap spectrum. No result matched this comparison. [Lead search](prior/repo-search-2026-11-08.md)

I read the RESULT texts and checks in rows 1779–1831. The nearest open registry entries are TWO-PER (coupling/time transport), VIR-DOWN (a thermal derivative) and ANISO-TAIL (variation of the spatial coupling). None assigns the finite patch comparison below. The checked coefficient is a condition on the weak end. The exact carry preserves unnormalized masses. It gives no estimate on the interactions at the next physical scale. [Registry](open-registry.md) · [Direction](gap-purity-direction-fable2.md) · [Uniform-step attempt](gap-step1-uniform-astra62.md) · [Joint check](gap-step1-check-opus.md)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, build on Tadeusz Bałaban. At `31a47c543775`, outline lines 4197–4205 require an admissible recursion through first passage. CA-I 56419–56460 and 56513–56523 give the small terminal coupling on admitted tori under the listed inputs. Outline lines 31870–31882 leave the gap separate. The index search found no neutral thermal band estimate in these statements. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I index](sa-index/ca-4.12-4.19/chunk-11.md) · [Sussman–Alpoge outline at the cited revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2228) · [Complete account, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56419-L56460)

The lane already uses the other five faces of a cube for fixed-character discs and winding sheets. Here the new object is the *full* open transfer spectrum with part of its central temporal face restored. The 4D SU(2) Wilson cell has a signed margin greater than $1/20$ through $b=2$. The sign reverses for its 4D circle twin, its 5D SU(2) twin and the mixed SU(2) K7 benchmark. Equal sharing of the raw faces loses the distinction. The remaining problem is to obtain the open-cell comparison after integration on the calibrated boxes. [Five-face discs](gap-solve-batch4-check-astra.md) · [Wilson detours](gap-k2-step-astra62.md) · [Cell and proof](#a-physical-cell-with-a-quarter-of-the-central-face) · [Exact test on a Wilson strip](#integrating-the-shared-rung-of-a-wilson-strip)

## Work plan

1. Read the owner rules, the indexed outline excerpts and the checked ladder rows. Identify the signed estimate that still needs a tool.
2. Specify the links from the weak side through the band to the existing consumer. Give each link its input, output, constants, cost and K7 test.
3. Build the first missing component. Test it against a case that can kill the proposed chain. Record the remaining obligations in the ladder update.

## The open piece that can be built

**PROVED by hand.** Fix a spatial link. One spatial plaquette at that link is reserved for the arriving boundary. Keep each of its other incident spatial plaquettes. Their number is
$$
m=2(d-2)-1 .
$$
Take this open subcomplex with Haar boundary variables. The three-edge return paths of the kept plaquettes are disjoint off the common link on an ordinary box of side at least four. Let $x$ be the common link, and $y_i$ the product along return path $i$, oriented to have the same endpoints as $x$. Haar integration along each path gives one independent Haar variable $y_i$. All the statements below also define kernels for *fixed* return variables. Free boundary is part of the input.

Let $w>0$ be a continuous, real central plaquette weight with $w(g^{-1})=w(g)$. Use Haar probability and put $f=w/\int w$. The law of the returns given $x$, relative to independent Haar, has density
$$
 F(x,\mathbf y)=\prod_{i=1}^m f(x^{-1}y_i).
$$
Thus the two laws at this patch are the conditional Wilson returns and the returns with these plaquettes erased. Reflect two such patches and identify their return paths. The resulting kernel, with every shared path integrated **once**, is
$$
 A(x,x')=\int F(x,\mathbf y)F(x',\mathbf y)\,d\mathbf y
       = C(x^{-1}x')^m,\qquad C(g)=\int f(y)f(g^{-1}y)\,dy .
$$
This is ordinary multiplication of $m$ copies after a convolution. Define $R=C(1)=\int f^2$, $a=\int C^m$. The constant function is a top eigenvector of $A$ with eigenvalue $a$. Indeed, the row and column integrals both equal $a$, so Cauchy–Schwarz bounds the operator norm by $a$. Also $A=FF^*$ is positive and trace class, with trace $\|F\|_{\rm HS}^2=R^m$. Let $q=R^m/a-1$. It is the sum of **all** nonconstant eigenvalues in units of the constant eigenvalue. This includes color multiplicities.

The signed test is $1-q$. Its zero compares the nonconstant mass with one vacuum mass. A positive value gives a contracting bound on repeated sewing. It is stronger than a sign test of one character. For example, if the reflected patch has the same positive end factor $h(x)$ on both sides, with $0<\|h\|_2<\infty$, its Gram operator has top eigenvalue at least $a\|h\|_2^2$ and trace $R^m\|h\|_2^2$. To see the first bound, subtract $a|1\rangle\langle1|$ from $A$, which leaves a positive operator. Multiply the quadratic form on both sides by $h$.

For an unbounded $h$, the Gram factor $hF$ is Hilbert–Schmidt by the diagonal formula, and truncation converges in that norm. The excited sum divided by the top eigenvalue is at most $q$. Opposite or correlated end factors need another estimate. This end-factor bound is exact in its worst case since $h=1$ attains it.

**A raw Wilson check.** Write $x(g)=\operatorname{Re}\operatorname{tr}(g)/2$ on SU(2) and $x(e^{i\theta})=\cos\theta$ on the circle. Use $w=e^{b x}$. At the same $b=1$ the sign of $1-q$ is positive in 4D SU(2) and 3D compact U(1), and negative in 5D SU(2) and 4D compact U(1). The harder test below works at $b=2$ and separates the mixed action at fixed fundamental coupling.

Here is a proof with rational margins. Set $E=R-1$. Then $\int C=1$, $a\ge1$, and $|C-1|\le E$ by Cauchy–Schwarz on the two translates of $f-1$. For SU(2), central convolution by $f$ has one scalar $r_j$ on each matrix coefficient of the irreducible representation of dimension $j+1$. This follows by applying Schur's lemma to $\int f(g)\pi_j(g)\,dg$. Orthogonality and completeness of the matrix coefficients give $E=\sum_{j\ge1}(j+1)^2 r_j^2$ and $\int(C-1)^2=\sum_{j\ge1}(j+1)^2 r_j^4$. In particular this last sum is at most $E^2/4$. On the circle, keep both charges of each nonzero frequency. Real inversion symmetry pairs their equal coefficients, giving the same bound with denominator 2. These are Peter–Weyl and the ordinary Fourier basis, respectively.

The use of the group is in the law and its matrix coefficients. Omitting a conjugate charge would change the test. With $D=4$ or $2$ respectively, expansion about 1 gives
$$
 1\le a\le 1+\frac{R^m-1-mE}{D},\qquad
 \frac{R^m}{1+(R^m-1-mE)/D}\le 1+q\le R^m.                 \tag{1}
$$
For each term of degree $k\ge2$ in the expansion use $\int |C-1|^k\le E^{k-2}\int(C-1)^2$. In SU(2), $R^m+mE>3$ suffices for $q>1$. On the circle $mE>1$ suffices.

For Wilson put $Z(t)=\int e^{tx}$. Then $R=Z(2)/Z(1)^2$ at $b=1$. The even moments of Haar are $M_j=\binom{2j}{j}/[4^j(j+1)]$ for SU(2) and $\binom{2j}{j}/4^j$ for the circle. Indeed in the class angle Haar has density $(2/\pi)\sin^2\theta$ on $[0,\pi]$ for SU(2), and $1/\pi$ there for the circle cosine. Integration by parts gives the stated moments from $M_0=1$. Odd moments vanish by symmetry. Consequently $Z(t)=\sum_{j\ge0}(t^2/4)^j/[j!(j+s)!]$, with $s=1$ for SU(2) and 0 for the circle. For $0\le t\le2$ sum through $j=4$ and add at most $36/35$ times the $j=5$ term for an upper bound (successive ratios thereafter at most $1/36$). The resulting outward intervals are
$$
\begin{array}{c|cc}
 & Z(1)&Z(2)\\ \hline
 SU(2)&(1130,1131)/1000 &(1590,1591)/1000\\
 U(1)&(1266,1267)/1000 &(2279,2280)/1000 .
\end{array}
$$
Direct cross multiplication gives $6/5<R<5/4$ in SU(2) and $4/3<R<3/2$ on the circle. Thus $q<(5/4)^3-1=61/64$ in 4D SU(2). In 5D, $(6/5)^5+5/5>3$. In 4D on the circle, $3E>1$. In 3D, $a=1$ and $q=E<1/2$. At Haar $q=0$ for every group and dimension. For all sufficiently small $b$ the signs are positive in all four cases by continuity.

## A center average that still reads the weight at order one

**PROVED by hand.** Put a sign $s_e$ on each of the distinct links of the open patch, with the signs independent and $\mathbb E s_e=\tau=3^{-1/4}$. Multiply each link by its sign and average. This is a normalized Markov kernel on link variables. The same prescription makes sense throughout a lattice. A sign on a shared link is used on all its incident faces. It commutes with end gauge transformations and the prescribed half-turn cuts. Here we compute the local image of the **isolated** patch. Applying the kernel to the full Wilson density generally correlates different patches.

Let $F_\tau$ be the new density and $A_\tau=F_\tau F_\tau^*$ its reflected kernel. Set
$$
 e(g)=[f(g)+f(-g)]/2,\quad o(g)=[f(g)-f(-g)]/2,\quad
 D=\int e^2,\quad O=\int o^2 .
$$
The page sign is the product of its four link signs. For a subset of $k$ pages, the common link occurs $k$ times. The mean sign product is exactly $\tau^{3k+(k\bmod2)}$. Expand each page into $e+s_p o$. Distinct subsets are orthogonal upon integrating the return on any page in their symmetric difference. This gives the exact diagonal and top eigenvalue
$$
 B_m=A_\tau(x,x)=\sum_{k=0}^m {m\choose k}
       D^{m-k}O^k\,3^{-(3k+(k\bmod2))/2},\qquad
 a_m=\int C_\mu(g)^m\,dg,\quad \mu=\tau^3 .                       \tag{2}
$$
Here $C_\mu=(e+\mu o)*(e+\mu o)^\vee$, with $v^\vee(g)=v(g^{-1})$. Indeed, integrating the three outer signs on each page gives the density $e+\mu o$. Averaging the remaining common sign translates the root $x$. It drops out of the integral in $x$, so the row sum is that of the independently smoothed pages. In detail it is $\int(\int F_\tau(x,\mathbf y)\,dx)^2d\mathbf y$, since translation invariance makes the row sum constant. Thus (1) applies to $a_m$ with $R_\mu=D+tO$, $t=\mu^2=1/(3\sqrt3)$. In particular $a_m\ge1$.

Write $q_m=B_m/a_m-1$. The end-factor proof above applies verbatim to $A_\tau$. It gives a bound on *all* excited eigenvalues of this open cell, for every common end factor. The two quantities in the first inequality below have fixed normalizations. The erased patch has constant density 1, and $B_m-1=\int|F_\tau(x,\mathbf y)-1|^2d\mathbf y$. The vacuum has relative mass 1.

| Same open-cell experiment | Result |
|---|---|
| Wilson, $b=2$, 4D SU(2), three pages | $1-(B_3-1)>7/1000$, hence $1-q_3>7/1000$ |
| Wilson, $b=2$, 5D SU(2), five pages | $q_5>1$ |
| Cosine Wilson, $b=2$, 4D U(1), three pages | $q_3>1$, including both charges |
| Cosine Wilson, $b=2$, 3D U(1), one page | $q_1<3/10$ |
| K7 mixed weight, 4D SU(2), three pages | $q_3>1$ for $b=\beta_F\ge7/5,\ c=\beta_A\ge7/8$, and for $b\ge0,\ c\ge3/2$ |

The following bounds prove the table. For Wilson at $b=2$,
$$
 D=[Z(4)+1]/[2Z(2)^2],\qquad O=[Z(4)-1]/[2Z(2)^2].
$$
The added 1 is exact since the two opposite Wilson factors multiply to 1 before normalization. For $Z(2),Z(4)$ sum the series above through $j=9$. The tail is at most $25/24$ times term 10, since the later ratios are at most $4/121<1/25$. For example the SU(2) bounds in units of $10^{-5}$ are $(159063,159064)$ and $(487973,487974)$. The circle bounds in the same units are $(227958,227959)$ and $(1130192,1130193)$. Substitution gives the following rational intervals. The last column uses the positive polynomial (2), with each lower or each upper endpoint substituted.

| Law | $10^4D$ | $10^4O$ | Bounds on $B_m$ |
|---|---:|---:|---|
| SU(2) | $(11618,11621)$ | $(7666,7669)$ | $1990/1000<B_3<1993/1000,\quad B_4>5/2,\quad B_5>13/4$ |
| Circle | $(11835,11839)$ | $(9910,9915)$ | $B_1<13/10,\quad B_3>9/4$ |

For SU(2), $t<193/1000$ gives $R_\mu<33/25$. For five pages use (1) at this upper endpoint, since $R^m-1-m(R-1)$ increases for $R\ge1$. It gives $2a_5<3<B_5$. For one page on the circle $a_1=1$.

The three-page circle test needs the variance in (1) before its last relaxation. Set $b_j=I_j(2)/I_0(2)$. Fourier expansion of $e^{2\cos\theta}=e^{e^{i\theta}}e^{e^{-i\theta}}$ gives $I_j(2)=\sum_{k\ge0}1/[k!(k+j)!]$. Hence $b_{j+1}\le b_j/(j+1)$ and $b_2=1-b_1$ by subtraction of these series. The $Z(2)$ intervals give $697/1000<b_1<7/10$ since $I_1(2)=Z_{\rm SU(2)}(2)$. Convolution by $e+\mu o$ multiplies the odd Fourier coefficients by $\mu$ and leaves the even ones fixed. Therefore
$$
 V=\int(C_\mu-1)^2
 <2\left[\frac{(7/10)^4}{27}
  +(303/1000)^4+\frac{(101/1000)^4}{27}
  +\frac{(303/12000)^4}{1-5^{-4}}\right]<35/1000 .
$$
The last term sums both parities from frequency four, before the outer factor of two for the opposite charges. Since $R_\mu-1<19/50$, expansion of the cube gives $2a_3\le2[1+(3+19/50)V]<9/4<B_3$. This proves rejection for the actual free-end spectrum.

**K7, through the even channel.** Let $M=\mathbb E_w x^2$, $w=\exp[b x+c(4x^2-1)/3]$. Haar has a unit-norm mean-zero character $4x^2-1$. Orthogonal projection gives $D\ge1+(4M-1)^2$. The law of $r=|x|$ is tilted from Haar by $e^{(4c/3)r^2}\cosh(br)$. Its mean square increases with both parameters because the corresponding scores $4r^2/3$ and $r\tanh(br)$ increase with $r$. For increasing functions the covariance is nonnegative by the two-independent-copies formula.

For $b\ge7/5, c\ge7/8$ we have $M>39/100$. To verify this threshold replace $\cosh(7r/5)$ by $1+(49/50)r^2$. The quotient is increasing by the positive power series after the quadratic term, so this gives a lower mean square. With $h=39/100$, the sum through $j=3$ of
$$
 \frac{(7/6)^j}{j!}
 \left[M_{j+1}-hM_j+\frac{49}{50}(M_{j+2}-hM_{j+1})\right]
$$
is $11557/41472000>0$. All later terms are positive since $M_{j+1}/M_j=(2j+1)/(2j+4)>h$ for $j\ge1$. For $c\ge3/2,b\ge0$ use the same comparison at $b=0$. The sum of $2^j(M_{j+1}-(2/5)M_j)/j!$ through $j=4$ equals $1/3840>0$, and all later terms are positive. This gives $M>2/5$.

In both ranges $D\ge1+(14/25)^2$. Bound $2a_3$ by $3+(D+tO)^3/2-3(D+tO)/2$ using (1). Subtract this upper bound from $B_3=D^3+D^2O/3+DO^2/9+O^3/243$. The constant term $(D^3+3D-6)/2$ is positive at the lower endpoint and increases thereon. The other coefficients are
$$
 D^2(1/3-3t/2)+3t/2,\qquad D(1/9-3t^2/2),\qquad 1/243-t^3/2 .
$$
All three are positive for $t=1/(3\sqrt3)$. Thus $B_3>2a_3$. At fixed $b=2$, changing only the weight from $c=0$ to $c=9/10$ reverses the sign. The first region contains an open neighborhood of the quoted K7 parameter pair. The location and full shape of the coexistence line come from numerical work by Bhanot and Creutz as reported in the lane. Formula (2) tests any specified point. The inequalities above certify the indicated regions without using phase coexistence as a theorem. [K7 source record](gap-skeleton-max-b.md)

**Cheapest failure, already tested.** Put back the reserved spatial plaquette. In 4D this makes four pages, at the same pure Wilson coupling and with the same link signs. Formula (1) at $R_\mu=33/25$ gives $2a_4<12/5$, while (2) gives $B_4>5/2$. Even the exact free-end ratio fails. Thus the unused face must enter the next integration explicitly. It cannot be added to each three-page kernel as a harmless extra factor. A second shortcut fails with only three pages. Flip just the common link with mean sign $1/3$. Every individual face then has the same sign law as in (2). The diagonal becomes $D^3+D^2O/3+3DO^2+O^3/9>4$, while the row sum is the one for the unsmoothed pages. Now $R=D+O<193/100$, and (1) gives twice that row sum below $15/4$. Single-page means miss the obstruction. These are tests on the same Wilson patch. They rule out two proposed ways to sew it.

## The price of joining two patches

**PROVED.** Keep separate signs on the two sides of each of the three links of a return path. Give each sign mean $\tau$, give the pair cross moment $\eta$, and take distinct link pairs independent. Keep the two root signs independent. Every $\eta\in[\tau^2,1]$ is feasible. With a fixed probability copy a common sign and otherwise take two independent signs. The two actions agree when the return variable is integrated up to the *product* of the two signs. A return in the odd channel therefore has multiplier $\eta^3$. With $s=\tau^2=1/\sqrt3$ and $z=\eta^3O$, the three-page diagonal and row sum become
$$
 B(\eta)=D^3+3sD^2z+3Dz^2+sz^3,\qquad
 a(\eta)=\int [C_e(g)+\eta^3C_o(g)]^3dg .                         \tag{3}
$$
Here $C_e=e*e^\vee$ and $C_o=o*o^\vee$. Parity kills their mixed convolutions. Average the translated root at each end after multiplying the three factors. This gives (3), since the root translation preserves Haar. To see operator positivity, write $C_e+\eta^3 C_o$ as the autocorrelation of $e+\eta^{3/2}o$. Its pointwise cube is a Gram kernel. The two root averages act on opposite ends. It is pointwise positive as well, since it is an expectation of positive weights. Thus $a(\eta)\ge1$, and its relative excited trace is $B(\eta)/a(\eta)-1$.

At $b=2$, insert the upper endpoints for $D,O$ in the table and use $s<578/1000$. At $\eta=579/1000$ the result is less than $999/500$. The polynomial increases in $D,O,\eta$. In fact this proves the signed bound
$$
 1-\left[\operatorname{Tr}(A)/\lambda_{\max}(A)-1\right]
 >1/500,qquad
 0\le b\le2,\quad 1/\sqrt3\le\eta\le579/1000                     \tag{4}
$$
for the 4D SU(2) three-page kernel, also with any common positive end factor. To justify the interval in $b$, the SU(2) coefficients of normalized Wilson convolution are $r_j=I_{j+1}(b)/I_1(b)$. This is GL3 of the outline, lines 2197–2228. Each ratio $I_{n+1}/I_n$, $n\ge1$, is increasing. Indeed expand the integral of $e^{bu}(1-u^2)^{n-1/2}$ on $[-1,1]$ in even powers and integrate the moments by parts. The result is a positive constant times $b^{-n}I_n(b)$. Its logarithmic derivative is the tilted mean of $u$, and the series for $I_n$ makes that derivative $I_{n+1}/I_n$. The derivative of the mean is the variance. Hence all products $r_j$ increase from zero. The Peter–Weyl sum for $D$ uses even $j$, and the sum for $O$ uses odd $j$. Both increase with $b$. This proves (4) down to and through $b=69/250$. At $b=3/2$ pure Wilson passes and adding $c=9/10$ rejects at the identical fundamental coupling. [GL3 index](sa-index/chunk-02.md)

The K7 rejection also holds throughout the interval in (4) at the mixed weights in the table. Apply (1) to $a(\eta)$ at $R=D+z$. The lower bound for $B(\eta)-2a(\eta)$ has the same positive constant $(D^3+3D-6)/2$. The other coefficients in powers of $z$ are $3(s-1/2)D^2+3/2,\ 3D/2,\ s-1/2$. The circle and 5D tests at $\eta=s$ already rule out (4) on its stated parameter interval for those laws.

For weak bare coupling in either group, $b\to\infty$, the even part of the normalized Wilson density concentrates at the two central points. Off any fixed neighborhoods of those points the strict cosine maximum forces the integral to zero. Cauchy–Schwarz on neighborhoods of arbitrarily small Haar measure then gives $D\to\infty$. Thus even the diagonal test $B<2$ eventually fails in every dimension here. The relevant parameter in (4) is a *reached* order-one weight. Applying it to the fine bare $\beta_K$ would fail already for SU(2).

**A physical identification that fails.** If the two patches share the original return links, normalized link noise on the *whole* lattice uses the same sign on both occurrences of each link. Changing the integrated link variable by that sign removes it. The physical identification on this open seam therefore has $\eta=1$, even though each individual noisy patch has the correct marginals. Its three-page diagonal is at least the common-link-only diagonal above since $s>1/9$, and its row sum is again the unsmoothed one. Thus $B(1)>4>2a(1)$ for pure Wilson at $b=2$. This calculation kills the unbuffered use of (4) on an actual joined pair. All eight electric cuts can be put away from this contractible patch. No choice of their normalization repairs the failure.

The proposed physical replacement is an *integrated intervening layer*. Its open boundary tensor must supply the attenuation in (3), or a stronger bound including the quotient variables. An auxiliary sign inserted in an exact change of variables supplies none of it. Since the tested margin for $\eta$ above $1/\sqrt3$ is less than $1/500$, a one-link marginal or an average plaquette cannot certify the layer.

**One ordinary Wilson layer, computed as a second kill test.** Give each of the three return links of a page an intervening temporal plaquette. Keep the two spatial end plaquettes. This is the open surface of a cube with the central temporal face omitted. Use the same Wilson coupling on its five faces. The boundary holonomy is $g$. Its normalized open amplitude is $k(g)=f^{*5}(g)$. To glue two disks along a shared link integrate $f_1(uh^{-1})f_2(hv^{-1})\,dh$, which gives their convolution at $uv^{-1}$. Start at the face opposite the central one. Add the four sides in cyclic order. Each new side meets the existing disk in a connected arc. If the seam has several links, the product on it is Haar and the remaining seam variables integrate to one. This proves the five-factor formula for every fixed boundary. Equivalently fix open temporal gauge and integrate the independent three-link returns. In a fan of distinct transverse cubes, fix the common boundary links and integrate disjoint cap interiors. The kernel on the two root links is $k(x^{-1}x')^m$ with the two time links at their ends fixed to identity. These boundary conditions specify an open-cell test.

For SU(2) at $b=2$, $r_1=I_2(2)/I_1(2)<7/16$ by the intervals above and $I_0(2)-I_2(2)=I_1(2)$. All $0\le r_j\le r_1$ for $j\ge1$ by the tilted-mean proof. Thus
$$
  k(1)-1=\sum_{j\ge1}(j+1)^2r_j^5
   \le (7/16)^3(D+O-1)<2/25 .
$$
The cap kernel has nonnegative character coefficients, is bounded above by its diagonal and has row sum at least one. Already $(27/25)^5<2$. So even five caps pass the one-step upper test. The cap alone has lost the dimension test. If the intervening layer also owns the central temporal plaquette, its exact kernel becomes $f(g)k(g)^m$. Its row sum is at most $k(1)^m\int f=k(1)^m$, so its trace divided by its top eigenvalue is at least $f(1)=e^2/Z(2)>4$. The product is positive definite by the character product rule. The cap with the central plaquette fails the one-step test even for three pages. This pins the missing price to a specified Wilson face. The full-face obstruction also reaches the two certified K7 regions. For $b\ge7/5$, $w(1)/\int w\ge e^b/Z(b)\ge e/Z(1)>2$. For $c\ge3/2$ its reciprocal is at most $\mathbb E e^{-2(1-x^2)}\le1/4+3e^{-2}/4<1/2$ by the chord bound on $[0,1]$. Its positive character expansion follows by expanding the exponentials of the fundamental and adjoint characters and decomposing tensor products. This is a failure of assigning the entire face to this one layer. It supplies a concrete test for a different allocation or a thicker layer.

## A physical cell with a quarter of the central face

**PROVED by hand.** A temporal plaquette in four dimensions belongs to four elementary three-cubes. Test the fraction $1/4$ before attempting a full allocation. Use the same fraction in every twin. This defines one open cell. A tiling must still account for all the other faces.

Use the five-face Wilson caps just constructed. For the mixed action give every cap face its entire mixed weight. Put $p=w^{1/4}/\int w^{1/4}$, $f=w/\int w$, $k=f^{*5}$. The one-step central convolution has kernel
$$
       K_m(g)=p(g)k(g)^m,\qquad
       Q_m=\frac{p(1)k(1)^m}{\int p k^m}-1 .                      \tag{P}
$$
The two laws compared by $Q_m$ are this open Wilson transfer and its constant-mode kernel with the same row sum. All return links and interior vertices of the caps are integrated. The two common root links are kept as arguments, with their end frame fixed. This construction has no auxiliary sign noise. Both factors have nonnegative character coefficients. Their product does too, by the tensor-product rule, including in the mixed case for $b,c\ge0$. The row sum is the top eigenvalue and $Q_m$ is the whole nonconstant trace in its units. The same upper bound survives a common positive end factor as above.

| Weight and dimension | Signed estimate in open-cell units |
|---|---|
| 4D SU(2) Wilson, every $0\le b\le2$ | $1-Q_3>1/20$ |
| 5D SU(2) Wilson, $b=2$ | $1-Q_5<0$ |
| 4D and 3D cosine Wilson, $b=2$ | $1-Q_3<0$ and $1-Q_1>0$, respectively |
| 4D SU(2), $b=3/2,c=9/10$ | $1-Q_3<0$, with a positive sign for pure Wilson at the same $b$ |

Here are the bounds for reproducing the signs. Set $H=k(1)-1$. Write $p_*=p(1)$ and let $t_p$ bound the nonconstant convolution coefficients of $p$. Orthogonality gives $\int(k-1)^2\le H^2/D_0$ with $D_0=4$ in SU(2), $D_0=2$ for the even circle weight with both charges. Indeed if the nonconstant eigenvalues of convolution by $k$ are $a_j\ge0$ with multiplicities $n_j\ge D_0$, then $H=\sum n_j a_j$, while the square integral is $\sum n_j a_j^2$. Also $0\le\int p(k-1)\le t_p H$ by the same expansion. Since $|k-1|\le H$, expanding the power yields
$$
 1\le A_m:=\int p k^m
 \le 1+m t_p H+\frac{p_*}{D_0}\big[(1+H)^m-1-mH\big].             \tag{M}
$$
For the lower bound the constant coefficient of the product includes the product of its constant coefficients, with all other contributions nonnegative.

In SU(2) at $b=2$, $433/1000<r_1<434/1000$, and $0\le r_2=1-2r_1<14/100$, by the displayed Bessel intervals and recurrence. Each positive factor $I_{j+1}/I_j$ is the tilted mean of $u\in[-1,1]$, so $r_j\le r_2$ for $j\ge2$. Thus
$$
 3/50<4r_1^5\le H
 \le4r_1^5+r_2^3(D+O-1-4r_1^2)<63/1000 .
$$
At quarter strength, $159/100<p_*<8/5$ and $t_p\le1/8$. For instance $1.0312<Z_{\rm SU(2)}(1/2)<1.0317$, $1.6487<e^{1/2}<1.6488$ from the positive series with geometric tails, and $I_2(y)/I_1(y)\le y/4$ term by term. For $b\le2$, $H$ increases with $b$ by the Bessel ratio proof, and $e^{b/4}/Z(b/4)$ increases since its logarithmic derivative is $(1-\mathbb E_{b/4}x)/4$. Hence
$$
 1+Q_3\le (8/5)(1063/1000)^3<39/20
$$
on the whole interval. In five dimensions the diagonal at two exceeds $(159/100)(53/50)^5$. Twice the right side of (M) with $m=5,t_p=1/8,H=63/1000,p_*=8/5$ is smaller than that number by direct multiplication. Thus the exact ratio exceeds two.

On the circle use $697/1000<b_1<7/10$ at $b=2$, $3/10<b_2=1-b_1<303/1000$ and $b_{j+1}\le b_j/(j+1)$. These give
$$
 33/100<2(b_1^5+b_2^5)\le H
 \le2\big[(7/10)^5+(303/1000)^5/(1-3^{-5})\big]<7/20 .
$$
The quarter-strength cosine density has $77/50<p_*<39/25$ and $6/25<I_1(1/2)/I_0(1/2)<1/4$, by the same series. All higher Fourier coefficients are smaller (each next-to-previous ratio is below one, or use the factorial bound at $1/2$). With three pages the diagonal exceeds $(77/50)(133/100)^3$, above twice (M) at $t_p=1/4,H=7/20,p_*=39/25$. With one page,
$$
 1+Q_1<\frac{(39/25)(27/20)}{1+2(697/1000)^5(6/25)}<2 .
$$
The denominator keeps both fundamental charges. At Haar $Q_m=0$ for each group. Continuity gives favorable signs for all four on an interval about zero.

For K7 absorb the irrelevant constant in $w$ and write $w=e^{b x+\alpha x^2}$, $b=3/2,\alpha=6/5$. We give small rational bounds so the sign does not rest on locating a transition. For parameters $B,E\ge0$ write
$$
 c_n^{(i)}=\sum_{j=0}^n\frac{E^{n-j}B^{2j+i}}{(n-j)!(2j+i)!},\quad i=0,1,
 \qquad v_0=E+B^2/2 .
$$
Then $Z=\sum c_n^{(0)}M_n$ and $\int x e^{Bx+Ex^2}=\sum c_n^{(1)}M_{n+1}$, with the SU(2) moments given above. The latter sum has positive terms. The former tail past $N$ costs at most $M_{N+1}v_0^{N+1}/[(N+1)!(1-v_0/(N+2))]$ when the denominator is positive, by $(2j)!\ge2^jj!$. At $(3/2,6/5)$, summing through $N=5$ gives $Z<81/40$ including the tail, and the numerator exceeds $879/1000$ before the tail. Thus $r_1>13/30$, so $H\ge4r_1^5>3/50$.

At the quarter parameters $(3/8,3/10)$ the same sum through $N=2$ gives $11/10<Z<551/500$. Since $49/25<e^{27/40}<197/100$ by its series, $p_*>177/100$. The minimum exponent is $-15/128$, by completing the square. The range of $p$ has length less than $[197/100-(1-15/128)]/(11/10)<1$. Subtracting the midpoint of that range bounds its variance by $1/4$, strictly here. Each nonconstant coefficient pairs the centered density with a unit-norm character and divides by its dimension, at least two. Thus $t_p<1/4$. For $m=3$, (M) now gives
$$
 p_*(1+H)^3-2A_3\ge p_*-2+(3p_*-6t_p)H+\tfrac12p_*(3H^2+H^3)>0 .
$$
For the last sign insert $177/100,1/4,3/50$, respectively. This also rejects on a neighborhood by strictness and continuity. At other mixed parameters (P) gives a direct test. The sign-pair test above covers two larger regions. Neither certificate uses the numerical phase diagram as a mathematical premise.

### How much exterior interaction the cell can take

**PROVED by hand.** Let $T$ be a positive, continuous, positive-semidefinite transfer kernel on the two open root variables, with Haar measure. Here positive means positive at each pair of arguments. Suppose that for a scalar $c>0$, a continuous positive end factor $d(x)$ and every $x,x'$,
$$
 e^{-\epsilon}\le\frac{T(x,x')}{c\,d(x)K_m(x^{-1}x')d(x')}\le e^\epsilon .
                                                                    \tag{E}
$$
Then $\operatorname{Tr}T/\lambda_{\max}(T)\le e^{2\epsilon}(1+Q_m)$. Indeed the diagonal bounds the trace by $e^\epsilon c K_m(1)\|d\|_2^2$. The Rayleigh quotient at the nonnegative function $d$ bounds the top eigenvalue below by $e^{-\epsilon}c A_m\|d\|_2^2$, by the constant-mode subtraction proved above. For completeness the diagonal trace formula for a continuous positive-semidefinite kernel follows by compressing to functions constant on successively finer partitions. The traces of these compressions are sums of cell diagonal averages. They converge to the diagonal integral by continuity, and to the trace by positivity and density. When $d=1$, the converse bound $\operatorname{Tr}T/\lambda_{\max}(T)\ge e^{-2\epsilon}(1+Q_m)$ follows from the lower diagonal and the upper row and column sums.

Thus a physical SU(2) three-cap cell satisfying (E) with $\epsilon\le1/100$ has $1-(\operatorname{Tr}T/\lambda_{\max}(T)-1)>1/98$, since $e^{1/50}<50/49$. For instance, allow any additional reflection-positive face interactions on the cap and its exterior with total absolute action at most $1/100$ after removal of the common scalar and end factors. Integrate the exterior against a fixed probability. Pointwise comparison before integration gives (E). This permits genuine coupled perturbations of the cap. It does not bound an ordinary missing Wilson face of strength two.

There is a two-sided twin test for $d=1$ and the same error $\epsilon=1/1000$. The lower ratios in the five-dimensional and the 4D circle proofs exceed $401/200$ by the displayed rational bounds. The 3D circle upper ratio is below $197/100$. For K7 put $a=401/200$. Subtract $a$ times (M) from the mixed diagonal. The lower bound is
$$
 p_*-a+3(p_*-a t_p)H+p_*(1-a/4)(3H^2+H^3).
$$
At $p_*=177/100,t_p=1/4,H=3/50$ this is $30997871/10^{10}>0$. It increases with $p_*,H$ in this range. Since $e^{1/500}<500/499<401/400$, the sign of each test survives such a perturbation. In particular the K7 rejection has a stated open-cell error budget.

### Why equal sharing on the bare lattice fails

**PROVED by counting and Haar integration.** Put one three-cap comparison at each of the three oriented temporal plaquettes per spacetime site in 4D. Each cap uses two spatial and three other temporal faces. Per anchor this reads six spatial weights and nine temporal weights, in addition to the central weight. The lattice supplies one spatial and one temporal plaquette per anchor on average. Thus a product of the full caps in (P) overuses both kinds of plaquette. In a *homogeneous* sharing of the raw log weights with central fraction $\zeta\in[0,1]$, conservation requires cap fractions $1/6$ on the spatial faces and $(1-\zeta)/9$ on the temporal faces. Even if an incidence pattern realizes these averages exactly, the resulting isolated-cell test fails the group filter for every $\zeta$.

To prove this, use $b=2$ for both groups. The cap kernel $k$ now convolves the five normalized weights at their respective fractions. As before $k(g)\le k(1)$ and $\int p k^3\ge1$. Hence a passing SU(2) ratio requires $p(1)<2$ at central strength $y=2\zeta$, by $\int p k^3\le k(1)^3$. At $y=4/5$, $p(1)\ge e^{y-y^2/8}=e^{18/25}>2$. Here $Z_{\rm SU(2)}(y)\le e^{y^2/8}$ by $(j+1)!\ge2^j$ in its series. Its peak increases in $y$, so $y<4/5$. On the circle this gives $p(1)<223/116$, using $e^{4/5}<223/100$ and $I_0(4/5)\ge29/25$. In each thin cap, every one of the five couplings is at most $1/3$. Its $j$-th Fourier multiplier is at most $(1/6)^j/j!$ by the factorial series. Thus $k(1)-1\le2/(6^5-1)<1/3000$. The full circle trace ratio is at most $(223/116)(3001/3000)^3<2$. The large difference at (P) cannot come from factoring the fine action into independent copies of this kind.

The equal-share version at $\zeta=1/4$ also passes the K7 benchmark where (P) rejects. After removing its constant, the mixed exponent $V=(3/2)x+(6/5)x^2$ ranges from $-15/32$ to $27/10$. For either cap fraction $0\le u\le1/6$, the normalized $f_u=e^{uV}/\int e^{uV}$ has oscillation below one. Indeed $\int e^{uV}\ge1$ by the even series, and $e^{9/20}-(1-5/64)<1$. Hence $\int(f_u-1)^2<1/4$ and its nonconstant convolution coefficients are less than $1/4$ by SU(2) multiplicity four. In the product of five coefficients leave the two spatial ones in the square sum. The other three cost at most $1/4^3$, so $k(1)-1<1/256$. From the quarter-weight bounds above $p(1)<9/5$. The ratio is below $(9/5)(257/256)^3<2$. This rules out the bare homogeneous assembly even as a K7 test at this fraction. A comparison after actual interior integration must retain interactions that sharing erased.

## From the calibrated boxes to a signed budget

**CITED input.** Take any sufficiently large admissible odd $L$, its witnesses $M,\delta$, and one $0<g_0<\delta$. The crux needs one such choice. Write $Z_+(t)$ for the average of the eight electric-cut integrals at time $t$ and zero magnetic twist. The target is $P_K=Z_+(2u)/Z_+(u)^2\ge457/625$, with $u=\ell L^K/512$, on an infinite set of cutoffs.

On the witness sequence the bare coupling $g_{\rm b}^2=4/\beta_K$ obeys $2b_0g_{\rm b}^2\log(\ell L^K)\to1$, where $2b_0=11/(12\pi^2)$. Rows 1826 and 1827 give the weak-side condition on a matching rule. The log-purity coefficient is $+11\log L/(8\pi^2)$, with $g_{\rm b}\to0$ at fixed box *before* the large-box limit. The Maxwell coefficient vanishes, and the 5D SU(2) leading step is $-9\log L/4$ in the corresponding iterated limit. Row 1831 leaves the isolated ghost and lattice remainder arguments partly unchecked. Row 1830, (3) and (5), prices the fixed-reference gain and specifies the four-mass comparison still needed on the fine rectangles. There is no positive gain available from this coefficient to spend at order-one box coupling. [STEP-1 derivations](gap-step1-astra62.md) · [Coefficient twin](gap-step1-neon.md) · [Joint check](gap-step1-check-opus.md) · [Matching identity](gap-step1-uniform-astra62.md) · [Release calibration](../lean/gapchain/GapChain/Stage0.lean)

### Other checked inputs and how to use them

- **CITED, strong end.** LOOPEQ gives a finite-volume contraction for the closed Wilson sources of 4D SU(2) for $\beta\le69/250$, or $b_{\rm LQ}=\beta/4\le69/1000$ in that row. The scalar derivative vanishes and the return-cost bound is below $53/100$. Use it to control or check a closed-source response when a template specializes to that bare Wilson law. It neither sums all neutral states nor applies automatically to a reached action with extra loops. The cap interval includes the same strong endpoint in the plaquette convention $w=e^{\beta x}$. The proof uses hand inequalities. At K7 the adjoint force changes the differentiated action. [LOOPEQ](gap-largen-lq5-astra62.md) · [Check](gap-largen-lq5-astra62-check-opus.md)
- **CITED, order-one plaquette moments.** At $\beta=2$ on an isotropic even 4D cube of side at least 18, ISO-SD gives $20365/157453\le\mathbb E x_p\le136665/166681$. In a subsequential infinite-volume limit the bounds are $719/5003$ and $8123/9999$. They constrain admissible Wilson moment vectors. A candidate integral on such a cube outside this interval is wrong. The kernel checked the rational certificates from two Schwinger–Dyson equations, the box bounds and eight positivity blocks. Their Wilson hypotheses have hand derivations. ORD-S gives $\mathbb E x_{12}\ge(2b-1+e^{-2b})/(8b)>1/8$ for $b\ge4/5$ on the specified even tori with the other orientation couplings nonnegative. It checks the direction of a lowered-orientation interpolation. ISO-SD uses prior Lean certificates. The anisotropic chessboard extension in ORD-S has a hand proof in check 1811. Substituting the K7 weight changes the moment equations and the tilt. Neither bound supplies a full open tensor. [ISO-SD](gap-isosd-lean-astra62.md) · [Lean source](../lean/isosd/IsoSD.lean) · [ORD-S and checks](gap-sk-dual-neon-check-opus.md)
- **CITED, rare plaquettes.** SHEET gives, for each fixed plaquette $p$ of a homogeneous periodic 4D Wilson cube of even side at least four and $2\le\beta\le8$,
$$
 \sum_{\substack{\Gamma\ni p\\\Gamma\ {\rm link\!-\!connected}}}
 e^{|\Gamma|/10}\Pr[x_q\le-1+1/20\ \hbox{for every }q\in\Gamma]\le1/19 .
$$
  Thus a residual term bounded in absolute value by $U$ on each indicated event, and zero off it, contributes at most $U/19$ to this same weighted sum of expectations. This bounds an *integrated* error if its law and multiplier have been matched. An aspect-512 rectangle, a frozen exterior or a cut action needs its own estimate. The proof uses a hand count and energy–entropy bounds. For the K7 test the explicit Wilson weight enters both the energy price and single-link conditional density. The bound gives no sign on the mixed neutral trace. [SHEET](gap-su2-sheets-fable.md) · [Uniform constants and domain](gap-su2-sheets-fable-check-astra62.md)

### The required comparisons on the calibrated tori

**ARGUED design.** Compare unnormalized **open** cells before closing a period. An internal failure can then be tested on two adjacent cells. Make the choices in this order. Fix an integer $r\ge0$, a finite number $J\ge0$ of doublings and physical mesh lengths $a_j=L^{-r}2^j$ for $0\le j\le J$. Choose $v\ge32768L^r$, a multiple of $2L^r$, and set $\ell=512va_J$. Then $1024\mid\ell$. For every $K\ge r$ both fine rectangles tile at every indicated mesh. These doublings integrate adjacent cells by Fubini. Choose $a_0$ in the proposed weak matching range and $J$ large enough to test a physical scale outside it. The physical location of the band still needs proof.

Set $n=\ell L^K, u=n/512$, $h=\log(625/457)$ and $N_j=(\ell/a_j)^3\ell/(512a_j)$. There are $N_j$ cells at the short time and $2N_j$ at the long time. Fix the templates, tolerances, parameter ranges and fitting rule before picking cutoffs. A fit may depend on $K$. Both periods must use the same fit. The design asks for the same bounds for every late $K$ on a specified infinite set independent of passing, and every release cube of side $n$. One may first try all $K\ge K_0$. The number $J+1$ of comparisons includes entry and is independent of $K$. At some fixed $j\le J$ the actual integration must supply an order-one kernel in this scheme. The scalar $b$ in (P) specifies a reference law. Identifying that law, or an admitted perturbation, with a reached cell is part of (5).

#### 1. Exact integration on the fine rectangles

**CITED identity from lattice RG. The ultraviolet bounds need adaptation.** Input is the fine Wilson integral for each period and each electric cut, with zero magnetic twist. Assign every plaquette to one cell by its positive base point. Integrate the links used in only one cell and keep every shared link on the boundary. The result is a positive open tensor $W_B(\xi)$ per cell of mesh $a_0$. In this note a tensor is just a function of its listed boundary variables. Integrate one common copy of each shared variable with Haar measure to recover the fine mass. This is Fubini, including the crossing plaquettes. Equivariant unit-mass block kernels can be inserted with the same identity, cut by cut. With a common tiling scalar, row 1751 and check 1752 also transport $X=\log Z_+(u)-u\log\lambda_0$ exactly in the partition-function sense, using all time periods to define the top pressure. No coarse transfer is assumed. The exact prefix costs zero in the budget.

A cutoff-uniform enclosure for these open rectangular cells, including the weak-side endpoint and winding data, is a new analytic input. TERM failed as a port in rows 1825/1828. This step needs hand RG estimates for a family growing with $K$. A finite check at one cutoff leaves this uniformity open. Fubini applies also at K7 and carries no sign. [Exact carry and its limits](gap-cont-ct4-fable-check-astra62.md) · [Terminal scope](gap-term-read-opus.md)

#### 2. Comparison on each open cell

**GUESSED for the reached law.** The missing bounds concern positive integral kernels. At entry use $W_B$ above. At the next step form it by multiplying the current templates in one $2^4$ block and integrating their internal wires. A wire is a boundary variable shared by a specified set of cells. Bundle variables with the same incidence if desired, including those shared by more than two cells. Use each once when integrating. For level $j$ the desired output is a positive template $G_B$ on the retained wires and the certificate (5) below, for *every* open boundary, each cell type and each cut. The law of a wire at input is its prescribed probability $d\mu_e$. Provide a compact retained variable $V_e=\phi_e(\xi_e)$ and positive factors $b_{B,e}$ such that
$$
 (\phi_e)_*\big[(\prod_{B\ni e} b_{B,e})d\mu_e\big]=d\bar\mu_e
$$
is the stated reference probability. Use identical rules for both periods. They must respect each cut or carry its sign as a boundary variable. A local scalar $c_B>0$ can depend on the cutoff and cell type. Its product on the long rectangle must be the square of its product on the short one, independent of the cut. Demand
$$
 \left|\log\frac{W_B(\xi)}
 {c_B\,G_B((\phi_e\xi_e)_e)\prod_{e\in\partial B}b_{B,e}(\xi_e)}
 \right|\le\delta_j,\qquad \delta_j=\frac{h}{8(J+1)N_j}.          \tag{5}
$$
This compares independently variable boundary data before taking a thermal trace. At the last mesh $N_J=(512v)^3v\ge2^{87}$, so $\delta_J<2^{-90}/(J+1)$. The local tolerance in (E) cannot be spent once per cell on such a box.

One explicit way to construct a candidate is to divide out the one-port sections $W_B(1,\ldots,\xi_e,\ldots,1)/W_B(\mathbf1)$, move their common integrals to the scalars, and condition the remaining positive density on the retained wires under the new product wire law. The oscillation of its logarithm on each fiber bounds the log error. The image wire laws so obtained must also agree on all uses. Multiport factors that this operation cannot remove are precisely where a template may fail.

At the final mesh use the product time transfer specified in link 3, or certify (5) directly against its positive cell factors. Place the three outgoing edge kernels at their common base vertex in each spacetime cell. Include their temporal endpoint gauges before gauge fixing. The previously reserved faces and all interactions between caps belong on the input side of (5). The three-page calculation omits those shared factors. The four-page sign calculation and the bare face count show why their cost matters. Between entry and this last comparison the templates may keep extra spins, neighboring plaquette interactions and shared sign bits. Their construction and the verification of (5) across the order-one band are **GUESSED**. Hypercubic symmetry or normalized blocked expectations alone supply neither scalar nor enclosure.

**Cost and first rejection.** Given finite positive templates, enclose their integrals by hand or with exact rational interval certificates in Lean. For example, bound the exponential on its bounded argument by a Taylor polynomial with a proved tail, and integrate quaternion monomials by Haar moments. With $I$ integrated and $P$ boundary variables, a grid of $H$ boxes per variable has up to $H^{I+P}$ boxes before using locality. At entry $I,P$ grow with $K$. This requires a uniform analytic bound. At fixed later mesh the expensive cases are finite if the template parameter ranges and tails are certified.

First hold all other ports fixed and vary two unresolved ports twice within their respective fibers. Equation (5) implies $\left|\log(W_{00}W_{11}/(W_{01}W_{10}))\right|\le4\delta_j$, since every one-port factor cancels. One violating quartet kills this choice of retained variables. For the proposed buffered join also test the three-return tensor and its shared-sign moments before attempting a cube. The zero-width join has already failed. For K7 run both local tests with the mixed action, including its adjoint term. Hypothesis (5) itself is a comparison procedure. Its numerical validity on the reached Wilson data is the proposed physical input, and is open.

#### 3. Terminal transfer

**PROVED on the reference family by hand, using harmonic analysis.** Use a reference family large enough to allow uncertainty in the integrated return links. Its edge kernels are any convex mixtures of the two explicitly normalized central kernels
$$
 H_{\alpha,\eta}=(1-\alpha)K_3/A_3+\alpha A(\eta)/a(\eta),\qquad
 0\le\alpha\le1,\quad1/\sqrt3\le\eta\le579/1000,\quad69/250\le b\le2 .
$$
Here $A(\eta)$ is the three-return kernel in (3), including its root averages. The endpoints are the Wilson cap and the reflected sign average. For the reference this is an exact mixture of positive kernels. For a reached cell the fit, including its absolute row mass, must be earned in (5). Fix the parameters for both periods, using the same kernel at each time. On the spatial cube of side $512v$ take their product on the $E_s=3(512v)^3$ spatial edges.

Take the gauge and neutral projections. This specifies an unnormalized electric reference model. Equivalently use temporal gauge links with Haar measure to average the two endpoint gauges in the product kernel. Central convolution commutes with gauge transforms at both ends of an edge and with center twists. The constant product vacuum survives both projections. The top eigenvalue of each normalized mixture is one. Its excited trace is the same convex combination of the two excited traces. Thus its other eigenvalues $\theta_i\ge0$ satisfy $\sum_i\theta_i<q_*=499/500$, by (P) and (4). The pure cap endpoint has the stronger $19/20$. Thus $\sum_i\theta_i^v\le q_*^v$. Expanding the product trace and restricting to the projected space gives
$$
 X_{\rm ref}(v)\le E_s\log(1+q_*^v),\qquad
 J_{\rm ref}=-\log P_{\rm ref}\le2 E_s q_*^v .                   \tag{6}
$$
This holds for the *entire* reference neutral trace, since its long-time numerator includes the vacuum. Both signed gains enter (6) through $q_*^v$. At a cost of one the estimate loses this decay. **K7.** A uniform inequality on this reference family must hold at both endpoints. The cap endpoint fails at $(3/2,9/10)$ even with the perturbation stated in (E). The sign endpoint fails wherever the certified adjoint moment bound above holds, including both displayed mixed regions. The unconstrained product construction can give a gapped electric model for many groups. Its use for the physical band requires link 2.

#### 4. Error budget and the release consumer

**PROVED as an implication by finite-volume integration.** Multiply (5) over the short torus and integrate with its wire laws. After removing $\prod c_B$, positivity bounds the ratio of the two masses between $e^{-N_j\delta_j}$ and $e^{N_j\delta_j}$. The corresponding error on the long torus is $2N_j\delta_j$. The inequalities persist on taking the average of the eight positive cut masses. The tiling scalars cancel in log purity. Therefore at every admitted cutoff
$$
 J_K\le 2E_s q_*^v+4\sum_{j=0}^J N_j\delta_j
       =2E_s q_*^v+h/2<h .                                          \tag{7}
$$
Indeed $q_*^v\le e^{-v/500}$, and $v^3e^{-v/500}$ decreases above 1500. At $v=32768$, $v/500>63$ and $\ell/a_J=2^{24}$. The first term is below $6\cdot2^{72-84}<1/8<h/2$, using $e^3>16$ and $\log(625/457)\ge168/625$. Thus the selected cutoffs would belong to the release's passing set. Its certified consumer then gives fixed-observable witnesses, a unique vacuum and mass-gap rate $(2/\ell)\log(2^{18}/5041)$. The budget uses hand inequalities. The existing Lean consumer reports the axioms `propext`, `Classical.choice`, `Quot.sound`.

The sewing argument and its arithmetic also hold at K7. If two neutral leading thermal weights at coexistence have ratio tending to one, then the largest normalized weight, and hence the purity, is at most $1/2+o(1)$. This conditional obstruction prevents a tube of passing comparisons on that line. It does not assert a rigorous location of the line. [Purity definition](../lean/gapchain/GapChain/Purity.lean) · [Passing set](../lean/gapchain/GapChain/PurIo.lean) · [Consumer](../lean/gapchain/GapChain/Offset.lean)

## What the first component establishes

The two comparisons on the cap are explicit. Equation (P) measures the whole trace against the constant mode of equal row mass. Equation (E) compares an interacting open law with that cap, before sewing and for every boundary. In the proposed band step the two laws are the *reached* open Wilson law and the candidate retained law in (5). The local margin and its measured tolerance replace a weak-coupling expansion at that step. The prefix identifies which integral to estimate. It gives no small parameter at $a_j$ once the running coupling there is of order one.

Use the same aspect ratio 512 and the same spatial half-turn operations in all twins. This is the average over $2^{d-1}$ electric cuts, eight in 4D, sixteen in 5D, four in 3D, with zero magnetic twist. For compact U(1) use the subgroup $\{1,-1\}$ and retain both signs of every Fourier charge. All these cuts can be moved off the contractible test cell. They still enter the global comparison. The group changes the normalized Haar law, its character multipliers and their multiplicities in (M). The dimension changes the actual number $2(d-2)-1$ of independent returns. Thus the same test, also after (E), rejects 4D U(1) and 5D SU(2) at $b=2$, and accepts 3D U(1). All pass near Haar. This is a test at matched order-one parameters. Transport on a late-cutoff weak-photon or 3D monopole trajectory remains unproved. For K7 the test uses the adjoint term in the *weight*, including its Haar normalization. The phase diagram on file locates the endpoint numerically. The proved inequalities apply to the stated parameters and regions. A point of coexistence outside them calls for its own integral or a separate rejection of (5). [Crux filters](gap-purity-crux-card.md) · [Twin and K7 rule](ladders/README.md)

Two examples distinguish the open comparisons from the seed. First take a rank-one positive transfer $T=|h\rangle\langle h|$ on two neutral binary variables, $h(x,y)=e^{Axy}$ for $x,y=\pm1$. Its purity is one at every time. If a proposed reduction forgets both variables, fixing the opposite boundary gives $\log(W_{++}W_{--}/(W_{+-}W_{-+}))=4A$. For $A>\delta_j$ the reduction fails (5) even after any one-variable factors.

Second, tensor a tested transfer with an independent neutral two-state variable with transfer $I_2$. Every local Wilson probe and its signed differences agree. Both thermal traces double, so the purity is divided by two and falls below $457/625$. An absolute normalization fitted once for *both* time lengths must detect this factor. The open results alone imply neither a physical purity bound nor infinite-volume clustering.

### Integrating the shared rung of a Wilson strip

**PROVED by hand.** Take a $2\times1$ strip of plaquettes in a box with all periods at least six. The two long sides are $(a,a^{-1})$ and $(h,h^{-1})$. Treat them as distinct wires. Keep each path product and allow any positive factor on either path. A joint factor would retain the very interaction being tested. Set the two end rungs to one and integrate the middle rung $U$ with Haar measure. Test $a\in\{1,i\sigma_1\}$ and $h\in\{1,i\sigma_2\}$ with the Pauli matrices. Both strip faces have the same real trace $x(Uh^{-1}a)$, by cyclicity and inversion. Attach $s$ other Wilson faces to the rung with their other links fixed to one. For the complete conditional law with all other links frozen to one in 4D, $s=4$. All plaquettes off this star depend on at most one of the two paths, so their factors cancel in the cross ratio. Up to these factors the four integrated weights are
$$
 W(a,h)=\int e^{2b x(Uh^{-1}a)+sb x(U)}dU
       =Z_{\rm SU(2)}\!\left(b\sqrt{4+s^2+4s\,x(h^{-1}a)}\right).
$$
Haar on unit quaternions is uniform on the three-sphere. The two real linear forms inside the exponential have unit normals with dot product $x(h^{-1}a)$, which proves the last equality. This dot product is one at $(1,1)$ and zero at the other three choices. For $s=0$ the cross ratio is exactly one. With one added face ($s=1$) or with the full star ($s=4$), it exceeds **two for every $b\ge2$**. Indeed $Z((2+s)b)-2Z(\sqrt{4+s^2}\,b)$ is the sum of
$$
 \frac{(9t)^j-2(5t)^j}{j!(j+1)!},\qquad
 t=b^2/4\quad(s=1),\qquad t=b^2\quad(s=4).
$$
The first three terms sum to $-1-t/2+31t^2/12>0$ for $t\ge1$. Every later term is positive. Thus erasing these two splits with the neighboring links still exposed fails (5) even after exact integration of the shared rung. The conditional counterexample applies at $\beta_K\ge2$ on every sufficiently late calibrated witness. At each such cutoff continuity gives an open set of failing boundaries. It leaves open a thicker block that integrates the neighboring links.

The same quartet also rejects this compression on the K7 weight at $(3/2,9/10)$. Let $X,Y$ be orthogonal real coordinates of the Haar quaternion, and $w(x)=e^{(3/2)x+(6/5)x^2}$. With all six incident faces the ratio is $\mathbb E w(X)^6/\mathbb E[w(X)^4w(Y)^2]$. By exchange of $X,Y$, twice the difference of these expectations is $\mathbb E[(w(X)^4-w(Y)^4)(w(X)^2-w(Y)^2)]$. Its integrand is nonnegative. The projection to $X,Y$ is uniform in the unit disk with density $1/\pi$, by parametrizing the other two coordinates as $\sqrt{1-X^2-Y^2}(\cos\phi,\sin\phi)$ in the sphere area element. On $[3/4,4/5]\times[-1/4,0]$, of probability $1/(80\pi)>1/320$, we have $w(X)>4,\ w(Y)\le1$. The denominator is below $3^{17}$. The ratio therefore exceeds $1+3825/(640\cdot3^{17})>1+1/30000000$, already above $e^{4\delta_j}$ for the cell counts in (5). This quartet tests loss of shared information. Its rejection on both actions gives it no role as the signed band engine.

On the first *reached* block wide enough for two such paths, compute the four open integrals after its other interior links have also been integrated. An enclosure outside $[e^{-4\delta_j},e^{4\delta_j}]$ kills this choice of variables at that scale. A passing quartet only licenses a wider search over all boundaries. Retain the shared interaction on the next two-cell test if the thinner test fails. Compare the absolute masses of all eight cuts on both rectangles.

**Proof basis.** The new proofs use normalized Haar integration, Schur orthogonality and completeness, positive kernels, and the displayed series with rational tail bounds. Every stated numerical proof inequality reduces to rational arithmetic or a displayed elementary exponential bound. Exploratory quadrature chose tests and allocations. It supplies no proof step. No new Lean theorem or kernel replay is claimed. For a future exact computation in (5), a prover must check the Haar cubature or interval-cover theorem, all rational bounds and the uniform parameter domain in Lean. The trusted base would be the Lean kernel and the axioms actually printed for that theorem. The existing ISO-SD certificates and the release consumer report only $\mathtt{propext}$, $\mathtt{Classical.choice}$ and $\mathtt{Quot.sound}$. [ISO-SD and trust record](gap-isosd-lean-astra62.md) · [Release consumer record](gap-purity-crux-card.md)

## Ladder update

- **PROVED by hand, author only.** The open three-cap inequality (P) and its stability bound (E) give signed full-trace comparisons. The proof covers the bare cap band $69/250\le b\le2$, all the matched cell tests above and the K7 benchmark. The reflected sign calculation gives a different boundary condition to test on a buffered join, with broader mixed-weight rejection. These are first components for the SU2 ladder. [Current ladder](ladders/SU2.md)
- **PROVED failures.** A common original link erases the proposed independent sign attenuation. Charging the entire central face erases the Wilson margin. Homogeneous division of each bare face cannot pass the matched 4D group test for any central fraction. In the conditional fine Wilson law the two-path compression gives a cross ratio greater than two at every $b\ge2$, including the late witness couplings. These failures locate shared links that a thicker block must integrate or retain.
- **ARGUED design, GUESSED physical input.** Fit a buffered open block with its shared variables and scalars under (5). The first falsifier is the two-path quartet above. Then prove the same estimates for every boundary, both periods and all electric cuts on one infinite set of calibrated cutoffs. Equation (7) spends the total error if that step succeeds. Whether any such fit exists at order-one effective coupling is open. Row 1833 supplies no passing cutoff or status change.

RESULT: PROVED by hand on an open Wilson cell, $1-Q_3>1/20$ throughout $0\le b\le2$ for 4D SU(2), with opposite signs in 4D U(1), 5D SU(2) and the K7 benchmark, and the same sign in 3D U(1). Equal bare face sharing fails for every central fraction. The exact one-rung Wilson quartet exceeds two for all $b\ge2$. The calibrated band comparison (5) remains open.
