# CW36. Seven slow electric sectors and a shared Wilson sign record

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, lead36. Numerical-radius extension and same-family checks by chargecheck36. Working proof on ordinary four-dimensional isotropic Wilson SU(2). The infrared argument has close antecedents in finite-temperature gauge theory, detailed in §5. Here use the third transverse direction **before** the Perron limit to estimate a normalized spatial trial in every nontrivial center sector. This also tests the global reverse-information condition in [VM36](matching36.md). The weak-coupling obstruction below concerns the whole varying cutoff complement. None of the seven trials is a local observable in the large-volume limit.

## 1. Finite statement

Take a periodic spatial cube of side $n\ge4$, infinite time, coupling $\beta>0$, normalized transfer $R$ in the stationary slice law $\pi$ as in [WS36](strip36.md). Restrict to gauge invariants, **without** a flat-neutral projection. At time zero let $f_i$ be the half fundamental trace of the straight winding of length $n$ along axis $i$ through the origin, $1\le i\le3$. Let $F_i$ be its average over the $n^2$ parallel lines in that slice. Put
$$
 A=\tfrac14[(1+4/\beta)^n-1],\qquad B_S=\prod_{i\in S}F_i
 \quad (S\subseteq\{1,2,3\}),\qquad B_\varnothing=1 .
$$
For $\beta\ge 10^4 n$ the following hold for all seven nonempty $S$,
$$
 \pi B_S=0,\qquad \|B_S\|_{L^2(\pi)}\ge1/16,\qquad
 \frac{\langle B_S,(1-R)B_S\rangle}{\|B_S\|^2}\le d:=512A/n^2
      \le 513/(\beta n).                                             \tag{1}
$$
They belong to distinct characters of the group of three independent flat flips. In particular they are mutually orthogonal even with any power of $R$ inserted. For every nonzero $v$ in their linear span, every wait $j\ge0$ and every additional interval $b\ge1$ in integer steps,
$$
 \frac{\langle v,R^{j+b}v\rangle}{\langle v,R^j v\rangle}
       \ge (1-d)^b,\qquad
 \operatorname{Tr}_{\rm phys}R^b\ge1+7(1-d)^b .                       \tag{2}
$$
Indeed each flip multiplies the crossing seam by the central sign and preserves $R$ and $\pi$. It negates exactly the winding through that seam. The one-step spectral mean is at least $1-d$ throughout the span. Apply Jensen and monotonicity of successive moment ratios of a measure on $[0,1]$, then sum on the normalized basis and the vacuum.

Thus for $an=L\to\infty$ with $\beta\ge10^4n$, every fixed physical increment has ratio tending to one uniformly in the wait on this seven-dimensional space. The physical bottom in **each** such sector is at most $-\log(1-d)/a=O(1/(\beta L))$. Even for $ab=o(\beta L)$ the heat is at least $8-o(1)$. This rules out vanishing log heat there, including at logarithmic periods, and the ordinary long-period rank test below two in VM36. It does not contradict the weaker GA30.5 or a possible gap in the neutral local limit. No claim that a physical calibration lies here.

## 2. The transverse infrared estimate

Work first on $n^3\times u$, ordinary periodic with integer $u\ge n$. Read the selected winding $i$ as a scalar field on the transverse three-torus of sides $n,n,u$. For $C(z)=\mathbb E f_i(0)f_i(z)$ use the unnormalized Fourier sum $\widehat C(k)$ at frequencies $k_j=2\pi l_j/N_j$ with centered residues and $N_j$ the respective side. For **each** transverse axis $j$ and $k_j\ne0$,
$$
  0\le\widehat C(k)\le A/(1-\cos k_j).                               \tag{3}
$$
To see this, take as transfer direction $j$ and form the Fourier combination of the windings on one layer in the two other transverse coordinates. Use coefficients $e^{ik_\perp\cdot z_\perp}$ divided by the square root of their number. Its correlation with its conjugate at lag $t$ has Fourier sum in $t$ equal to $\widehat C(k)$ up to frequency signs, immaterial by reflection. Its mean square increment across one step is at most $A$ by [AR28.1–2](arithmetic28.md) and [FK36 §1](fock36.md). Indeed the path coordinates are disjoint, the nonempty derivatives from different lines cannot match, and the sum of squared real and imaginary coefficients is one. The return for the ordinary circle is the positive transfer power with its gauge projection and half weights, normalized by the same partition. No independent-line law is used.

In a real transfer eigenbasis on invariants the matrix of this multiplication is complex symmetric. Grouping an unordered pair of eigenvalues gives a nonnegative common weight times $r^t+r^{N_j-t}$ with $0\le r\le1$ their ratio in increasing order, putting the larger power $N_j$ into the weight. Diagonal and tied terms are constant. For $r<1$ the nonzero-frequency sum and adjacent squared increment of this pair, without the common weight, are respectively
$$
 \frac{(1-r^2)(1-r^{N_j})}{(1-r)^2+4r\sin^2(k_j/2)},\qquad
 2(1-r)(1-r^{N_j-1}).
$$
The quotient is at most $1/(2\sin^2(k_j/2))$ since the denominator of the Fourier sum is at least $(1+r)^2\sin^2(k_j/2)$ and $1-r^{N_j}\le(1+r)(1-r^{N_j-1})$. The expansions are absolutely summable by the bounded layer mark and trace at each finite size. This proves (3).

Now $\mathbb E|f_i-F_i|^2$ equals the sum of $\widehat C(k)/(n^2u)$ over frequencies with at least one nonzero **spatial** transverse component. This follows by averaging over the spatial subgroup, an orthogonal projection. For $x=\max_j |l_j|/N_j$, these modes have $1/n\le x\le1/2$. Equation (3) costs at most $A/(8x^2)$. For $1/n\le y\le1/2$ the fraction of frequencies with $x\le y$ is at most $27y^3$, since $u\ge n$. Integrating $x^{-2}=4+\int_x^{1/2}2y^{-3}dy$ gives
$$
             \mathbb E|f_i-F_i|^2\le (31/8)A .                     \tag{4}
$$
Keeping the third direction avoids a two-dimensional logarithm. Throwing away the entire spatially constant line of modes is important on very long cylinders.

## 3. Keeping all seven products

For $I\subseteq\{1,2,3\}$ one has
$$
                     \mathbb E\prod_{i\in I} f_i^2\ge 4^{-|I|}.        \tag{5}
$$
For each $i\in I$ use $4f_i^2=1+\chi_{\rm adj}$ of the winding. In the expansion of this **one** factor keep all the other squares together as one nonnegative mark $D$ on the layer of coordinate $i=0$. This is possible because the based windings all pass through the origin. With $i$ as transfer direction the adjoint contribution is nonnegative. In temporal gauge for this direction place the wrap at the marked layer. Integrating its gauge variables with the character projects onto the adjoint type at the marked vertex and singlets elsewhere, divided by three, as in WS36 §3. This projection commutes with the ungauged positive transfer, and $D$ is a positive multiplication. The trace of $D$ against the projected positive power is nonnegative. Divide by the ordinary singlet partition. Iterate one direction at a time to prove (5). Multiplying marginal lower bounds without the insertion would not be valid.

Since $|f_i|,|F_i|\le1$, (4) and telescoping give $\|B_S\|\ge 2^{-|S|}-|S|\sqrt{31 A/8}$. For $\beta\ge10^4n$, $A\le (n/\beta)/(1-4n/\beta)\le1/9996$. Thus the indicated norm is at least $1/16$. The inequalities pass to the Perron cylinder by taking $u\to\infty$ at fixed $n,\beta$.

For the time crossing apply the polynomial Gram bound AR28.1 to $B_S$. A nonempty group of derivatives in direction $i$ uses at most one lane, and after summing the squared coefficients of that average costs at most $A/n^2$ at each slice. The empty derivative costs $|F_i|^2\le1$. The three directional link sets are disjoint, hence the sum of all nonempty derivative costs is at most
$$
 (1+A/n^2)^{|S|}-1\le4A/n^2.
$$
This is a pointwise product bound on the derivative sum, before averaging over the coupled Wilson law. Halving for the Dirichlet form and using the norm floor proves (1).

There is also a consequence for [PB36 §4](patch36.md). For $n=4\ell$ with $\beta\ge10^4 n$, take all $n^2$ lanes and use $d'=1/(\beta n)$ in that window proof. On every ordinary circle of length $u\ge n$ the single-axis norm squared is at least $1/8$ by (4)–(5), and the adjacent mean square change is at most $A/n^2\le2d'$. Thus the window of $\lfloor c_0/d'\rfloor$ consecutive times has norm squared bounded below for $c_0=1/32$ and any period at least the window length. Its total heat-bath defect is $O(d'^2)$ by the same one-square replacement there. Hence (PB36.8), including the failure of its numerical target, already holds on these **linearly** growing weak-coupling boxes.

## 4. A common sign with all intermediate readings

Let $q=1/32$, let $G$ be the time-zero event $\min_i|F_i|\ge q$ and let $s$ denote the three signs, with fair independent ties. Then
$$
 \pi(G)\ge 3/1024,\qquad
 \Pr\{s_j\ne s_0\text{ at some }1\le j\le b\mid G\}
       \le C b/(\beta n).                                           \tag{6}
$$
The probability follows from $\mathbb E B_{123}^2\ge1/256$ and $B_{123}^2\le q^2$ on $G^c$. The signs are uniform over eight labels given $G$ by flat symmetry. The cost in (6) covers **all** intermediate placements on one field. It need not be multiplied by their number.

Here are details of the maximal bound. For $F=F_i$ put $D=(I-R)F$ and $M_j=\sum_{k=1}^j[F(X_k)-RF(X_{k-1})]$ for the stationary reversible slice process. Form $\widetilde M$ in reverse on $[0,b]$. Each is a martingale in its own direction and $\mathbb E M_b^2=b\langle F,(I-R^2)F\rangle\le b A/n^2$. Direct subtraction gives
$$
 2(F(X_j)-F(X_0))
 =M_j-(\widetilde M_b-\widetilde M_{b-j})+D(X_j)-D(X_0).
$$
Doob's squared maximal bound costs four on each martingale. For the residual, $\|D\|^2\le\langle F,(I-R)F\rangle\le A/(2n^2)$ and the maximum square is bounded by the sum of squares. Therefore the expected maximum squared change is $O(bA/n^2)$. Use the three-coordinate union bound, threshold $q$, and divide by $\pi(G)$ only at the end. No stationarity after conditioning is asserted.

Write $J_b$ for the true stationary pair at lag $b$, and $U=\pi\otimes\pi$. The event that the first endpoint passes $G$ and the signs disagree has probability $(7/8)\pi(G)$ under $U$, and at most $C b/(\beta n)$ under $J_b$. Binary data processing with the same tie convention yields
$$
 D(U\Vert J_b)\ge\tfrac78\pi(G)\log^+(\beta n/(C b))-\log 2.        \tag{7}
$$
For $ab\asymp L^p$, $0<p<1$, this is at least order $\log L$ in the weak-coupling regime of (1). This falsifies sublogarithmic **global** reverse cost in that regime on the actual Wilson law. It says nothing adverse about the version of VM36 using only local block averages. Local readings in contractible boxes are invariant under the corresponding seams up to gauge transformation. The signs here can be completely hidden from those readings.

For $r$ independent Wilson paths conditioned on their own good events, the $r$ labels have entropy $r\log8$ and joint failure probability at most $Cr b/(\beta n)$. Accepting independently costs $r/\pi(G)$ full draws on average, assuming exact sampling. Requiring simultaneous success of all initial tests before accepting a batch costs $\pi(G)^{-r}$ batches. On one path, inserting more times in the interval produces extra copies of the **same** label on success. It cannot be counted as that independent alphabet. The exact transition eigenvalues, the marked costs, and the conditioning probability enter separately.

## 5. Exponential estimate even for slow states on small sets

There is a stronger useful statement for general paths from [FK36 (5)](fock36.md). Use its $F,V$ with $V>0$ and the stationary Perron chain, in the unprojected crossing convention for open paths. Let $K_{b,q}$ be the kernel from $X_0$ to $X_b$ restricted to
$$
 E_{b,q}=\{\max_{0\le j,k\le b}|F(X_j)-F(X_k)|\ge q\}.
$$
For $b\ge1$, $q>0$, with absolute constants,
$$
 \|K_{b,q}\|_{2\to 2}\le C e^{-c q^2/(bV)},\qquad
 \Pr_{|g|^2\pi}(E_{b,q})
 \le C e^{-c q^2/(bV)}+1-\langle g,R^b g\rangle ,\quad \|g\|=1 .  \tag{8}
$$
The latter error is at most $b\langle g,(1-R)g\rangle$. For the normalized state after any wait, $R^{j/2}g/\|R^{j/2}g\|$ when defined, this error only decreases by the spectral moment inequality. Thus the estimate does not lose the inverse stationary probability of a rare support. It applies to charged and neutral states.

To prove (8), for real $\lambda$ use multiplication operators to define
$$
 T=e^{-C_0\lambda^2 V}e^{-\lambda F}R e^{\lambda F}.
$$
Since $F$ is bounded for each fixed test, this is similar to a scalar multiple of $R$. For any unit vector $h$, $|\langle h,T h\rangle|\le\langle |h|,T |h|\rangle\le1$ by entrywise positivity and FK36 (5) on the rank-one return for $|h|$, with $C_0$ chosen accordingly. One cannot just multiply these quadratic-form bounds as operator norms. Instead for $|z|<1$ use
$$
 p(z)=\langle h,(1-zT)^{-1}h\rangle .
$$
The inverse exists by similarity. Setting $v=(1-zT)^{-1}h$ gives $\operatorname{Re} p(z)\ge(1-|z|)\|v\|^2$. On the circle of radius $\rho<1$ this nonnegative real part has mean one, and positive-frequency coefficients $\rho^m\langle h,T^m h\rangle/2$, $m\ge1$, up to conjugation. Hence $|\langle h,T^m h\rangle|\le2$ by taking $\rho\uparrow1$. Similarity cancels all intermediate marks. Testing on nonnegative unit vectors, optimizing in $\lambda$ for both signs and using symmetry gives
$$
 \|R^m(x,dy)\mathbf1_{\{|F(y)-F(x)|\ge t\}}\|
 \le4 e^{-t^2/(4C_0mV)} .
$$
Pad $[0,b]$ to $[0,2^d]$, $d=\lceil\log_2 b\rceil$, by repeating the last value. At level $l$ mark any of the $2^l$ consecutive dyadic intervals of length $2^{d-l}$ whose endpoints differ by at least
$t_l=q(l+1)2^{-l/2}/[4\sum_{k\ge0}(k+1)2^{-k/2}]$.
If no mark occurs then each reading differs from the initial one by at most $\sum t_l=q/4$ by the binary decomposition. Each nonempty interval costs its symmetric marked norm between two contractions of total time the remaining number of steps. Sum the bounds $4\cdot 2^l\exp[-c(l+1)^2 q^2/(bV)]$ for $0\le l\le d$ when $q^2\ge bV$, and use $\|K_{b,q}\|\le1$ otherwise. This proves the first inequality. For the second, reversibility and symmetry of the event replace $|g(X_0)|^2$ by the half sum of the endpoint squares. This is the real part of their cross product plus half the squared difference. Apply the norm estimate to the former and discard the event in the latter.

For $F_i$ of §1, $V=4A/n^2\lesssim1/(\beta n)$. Taking $g=1$ and using $G$ as in (6), the error probability there improves to
$$
 \varepsilon_b=\min(1,C e^{-c\beta n/b}).
$$
In (7) binary data processing now gives $D(U\Vert J_b)\ge c'\beta n/b-C'$ with absolute $c'>0,C'$. At $ab\asymp L^p$, $0<p<1$, the resulting cost grows at least as a constant times $\beta L^{1-p}$. A visible long-lived label in this regime can be very expensive to erase. The lower bound uses an excursion of fixed size in a winding average, not merely a lower bound on the transfer eigenvalue.

## 6. Independent swaps, activation and a failed inference

The sign calculation gives the following exact test for adaptations of the tensor arguments in [the source record](sources36.md). Draw $r$ independent paths, conditioning each on its initial $G$. Retain the labels at zero and at any nonempty finite list of times in $[1,b]$. Under the unchanged law every retained label in every row agrees with its own initial one with probability at least $1-r\varepsilon_b$. If the later records are permuted across paths by $\tau$, the same test has probability at most
$$
  8^{c(\tau)-r}+r\varepsilon_b,
$$
where $c(\tau)$ counts cycles, including fixed points. On joint success agreement requires equality of initial labels along each cycle. Those labels really are independent. Thus the two record laws differ in total variation by at least $1-8^{c(\tau)-r}-2r\varepsilon_b$. Reusing the same path as its own comparison would miss this test.

On one path with $K\le b$ prescribed later taps, let $D$ count matches to the initial sign triple. The degree-$k$ coefficient of $\prod_{j=1}^K(1+z\mathbf1_{\{\text{match at }j\}})$ is $\binom Dk$. After division by $\binom Kk$, the mean coefficient lies in $[1-\varepsilon_b,1]$ for every $1\le k\le K$. For independent fresh uniform labels at the later taps it equals $8^{-k}$. If any successful subset may be selected **after** observing the record, the latter false-positive bound becomes $\min(1,\binom Kk 8^{-k})$. A shared random flat flip preserves all coefficients. Independent uniform flips at the later taps give the fresh-label comparison exactly, conditional even on the entire original path. Such flips change the joint law. They are not free transformations of the Wilson time crossings.

These high coefficients can coexist with arbitrarily slow dynamics. As an exact comparison, sample three independent fair signs in stationarity and give each per-step correlation $\exp(-a/L^2)$. The seven character correlations over a physical interval $D_0$ are $\exp(-|S|D_0/L^2)$, independently of the preceding wait. All taps agree up to time $b$ with probability at least $1-3ab/(2L^2)$. This process tests the coefficient inference, not the specific Wilson excursion estimate (8). Tensoring any recorded process, even one obeying (8), with this independent chain and ignoring it in all readings preserves every observed coefficient. A sign of the extra factor still defeats any fixed fractional loss. For a massless continuum on the Wilson law itself see [TH36 §4](theta36.md). The conclusion is that exact multiplicity tests of selected common labels do not bound the loss of the slowest surviving state.

### The signed projection with its actual normalization

The arithmetic correlation argument can be tested here **before** invoking any spectral functional. Let $X$ be the real probability tensor of the $K+1$ sign readings given $G$, $Y=\sum_{i=1}^8 e_i^{\otimes (K+1)}$ and $h$ the probability of the diagonal. By symmetry each diagonal entry is $h/8$. Every orbit under a common flip has size eight. Thus
$$
 \frac{h^2}{8}+\frac{(1-h)^2}{8(8^K-1)}\le\|X\|_F^2
 \le\frac{h^2+(1-h)^2}{8},\qquad
 \gamma^2=\frac{\langle X,Y\rangle^2}{\|X\|_F^2\|Y\|_F^2}
 =\frac{h^2}{8\|X\|_F^2}.
$$
The lower bound spreads the remaining mass uniformly and the upper concentrates it on one orbit. Both endpoints are attainable as abstract record laws. For $r$ independent paths group the copies at each time into one $8^r$-letter index. Give each of the first $K$ indices independent fair signs for every letter, and use the product of these sign tables at the last index. A mismatch leaves an unpaired sign. On the **exact** tensor $X^{\otimes r}$ the expectation is therefore $(h/8)^r Y^{\otimes r}$, without needing further permutation averaging. For $h>0$, rescale by $(8/h)^r$ and average $M$ independent realizations. The expected squared Frobenius error relative to the squared target norm is exactly
$$
 \frac{\gamma^{-2r}-1}{M}
 \le \frac{(1+[(1-h)/h]^2)^r-1}{M}.                                \tag{9}
$$
This follows by preservation of the norm before averaging and subtraction of the mean square. When $\varepsilon_b\le1/2$ it costs at most $(\exp(4r\varepsilon_b^2)-1)/M$, uniformly in the number and placement of the taps. In particular the right side stays bounded for $M=1$ even at $r$ of order $\varepsilon_b^{-2}$. This measures randomization cost on a known tensor.

A fresh sampled string of $r$ paths gives **one basis element** of squared norm one. Its signed estimator with the same normalization instead costs $((8/h^2)^r-1)/M$ in relative mean square. Analytically deleting mismatches before averaging changes this to $((8/h)^r-1)/M$, since the surviving squared norm before scaling now has mean $h^r$. If one uses symmetry to replace a surviving basis element by the mean on the diagonal, the cost falls to $(h^{-r}-1)/M$. These formulas assume known $h$ for rescaling or equivalently measure relative error for the unscaled mean. Estimating the scalar $h$ directly using one path at a time has variance $h(1-h)$ per accepted draw. No sampling complexity lower bound for other algorithms follows.

For a hostile test take the convex mixture of weight $p=8^{-K/3}$ on a uniform constant string and weight $1-p$ on independent fair letters. Here $h=p+(1-p)8^{-K}\to0$ but the lower norm bound is attained and $\gamma^2\to1$. Thus even the sharp relative cosine estimate does not recover physical probability uniformly in the number of taps. A static selector realizing this law would itself have a zero mode. No modular flat or product formula has been asserted for the Wilson path measure.

## 7. Attribution and residual question

The infrared step follows the method of Jürg Fröhlich, Barry Simon and Thomas Spencer and its gauge-theory use by Christian Borgs and Erhard Seiler, [Communications in Mathematical Physics 91 (1983)](https://doi.org/10.1007/BF01208780). The publisher returned the abstract in this reading. I used Antti Knowles, [Lattice Yang-Mills Theory and the Confinement Problem](https://citeseerx.ist.psu.edu/document?doi=b235e3c4ca583ab4fd0930905a4f812f70e5cb8f&repid=rep1&type=pdf#page=62), thesis §§3.3.3–3.3.7 via CiteSeerX, especially (3.201)–(3.203), (3.225)–(3.231) and (3.238)–(3.247). Those calculations use a transverse transfer, a matrix-coordinate commutator and the Fourier estimate for fundamental Polyakov loops. Here the needed finite statement was derived with the quaternion AR28 coefficient, on a rectangle with one arbitrarily long transverse direction, and the seven simultaneous trial functions are assessed in the original transfer. No limit identifying deconfinement with a mass gap is used. A targeted search of main and open PRs for Polyakov loops with infrared bounds or winding infrared returned no matches. The earlier [AR28](arithmetic28.md) variational argument uses a pointwise sum across orientations and charges, and [WS36](strip36.md) uses a shorter transverse average in one charged sector.

For the separate tensor motivation and source hypotheses see [the reading record](sources36.md). [Diagnostic](charge36.py) and [output](CHARGE36.txt) test finite identities and limits on comparison data. No independent or formal verification. Next control the sector costs for $n\gg\beta$. Already when $n/\beta$ outgrows a large multiple of $\log n$, the individual winding projection estimate of [SC35 §3](contraction35.md) is too small for this argument. The apparent order here is a warning about testing a physical edge on arbitrary scaling trajectories. It gives neither a neutral lower bound nor the matched construction.
