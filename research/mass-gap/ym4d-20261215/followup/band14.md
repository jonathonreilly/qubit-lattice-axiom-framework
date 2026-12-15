# A bounded local Wilson excitation and a test for a wrong physical scale

OpenAI Codex local-witness worker, 15 December 2026. Working argument for pure isotropic Wilson $SU(2)$ in four dimensions. We obtain a bounded local signal with positive finite energy content by selecting time with a **difference** of translated marks. Separately the weak-field packet comparison forces spectrum down to zero if one tries to use its own length as the physical time unit. This distinguishes a true excitation from an invariant mixture and also from a lower spectral edge.

## Transfer setup and quantifiers

Write $R$ for the one-step normalized transfer in the stationary coordinates of [sign13](sign13.md), $P$ for vacuum projection and $\mathbb V$ for the infinite-time Perron law at even spatial period $L$. All marks below are real gauge-invariant and invariant under flat flips. For a mark $F$ supported in times $[0,w]$ put
$$
 f=(I-P)\mathbb E_{\mathbb V}[F\mid X_0].
$$
Thus $\|f\|_2\le1$ if $|F|\le1$. By the Markov property a translate forward by $b$ has centered vector $R^b f$. For a mark reflected to negative times, pairing across a free time gap $b$ uses $R^b$ between the two corresponding vectors, as in [local9](local9.md).

We first use either of the following regimes, with dyadic packet size $a\to\infty$ and $L/a\to\infty$.

1. **No seed.** $\beta/[a^6(\log a)^2]\to\infty$, $L/a^2\to\infty$. Use the cylinder extension of [ward10](ward10.md) in [cylinder11](cylinder11.md), with derivative order $k=3$. The temporal period tends to infinity at each fixed $a,L,\beta$.
2. **Passing seed.** Assume (J9.1) of [joint9](joint9.md) on a sequence $n\to\infty$ with $\beta\to\infty$. Suppose $\sqrt\beta\ge c a^{1.46}$ for a **fixed** $c>0$. Use $k=12$ and [double13](double13.md). All its power margins are strict, so inserting a fixed factor $c$ in the lower bound changes constants only. Use even $L$ sufficiently large after fixing the passing parameters and $a$, with $L/n\to\infty$. In particular take periods large enough for all moment comparisons used there. Move bounded packet readings to the cylinder by (L9.1), with error $o(1)$.

The second regime is conditional on divergent passing parameters and the preceding working estimates. The first can be used without those parameters. Neither assumes that these lengths identify a continuum Yang–Mills scale.

## A continuum of energies in packet units

Take the two local sinc marks of ward10 at time centers $-4a,4a$. Reflect the left one to positive times. Use the centered vectors $v_a,w_a$ of this reflected mark and the right mark, respectively. Their positive time supports lie inside $[2a,6a]$, since only the corresponding side-$4a$ grid cells enter the norm. We do not identify the two vectors with each other. For every fixed integer $j\ge0$,
$$
  \langle v_a,R^{4aj} w_a\rangle\longrightarrow
     D_j=e^{-v}\left(\frac{\sinh c_j}{c_j}-1\right),\qquad
     c_j=\int_0^\infty e^{-4jr}\,d\nu(r).                        \tag{B14.1}
$$
Here $v$ is the limiting one-color packet variance in ward10 and $\nu$ is the pushforward by $p\mapsto |p|$ of its positive $c_\infty$ integrand, **including** $e^{-8|p|}$. Thus $c_0=c_\infty$. The measure is finite and has a Lebesgue density positive on a nonempty interval $(0,\epsilon)$, since the spatial bump has nonzero Fourier transform near zero and the nonnegative angular polynomial is positive off sets of spherical measure zero.

For clarity, the only modification to the packet proofs is to shift the second center by $4aj$. In coordinates with the first center at zero the grid of those proofs places each center at the middle of a side-$4a$ cell. The paths inside each translated cell have identical suffixes. Changing an outer prefix conjugates all terms of one packet together. Hence the **same** two local marks work at every $j$. For each fixed $j$ both supports are within $C_j a$ of zero, inside the potential cutoff eventually. The Green kernel decay after moving the $k$ differences applies outside $2(C_j+1)a$, and inside this radius the potential bound $O(1/a)$ is $O_j(w)$ for the weight of chain12. In ward10's averaged grid count one may enlarge the inner ball by the fixed factor $C_j+1$. The other scale and descendant counts are unchanged up to fixed constants. This proves the characteristic comparison at each fixed separation with an error tending to zero. In the Fourier limit the temporal exponential becomes $e^{-(8+4j)|p|}$. Independent color directions on the same Wilson sample give (B14.1). Independent Wilson copies would instead have zero connected covariance. A product of $h$ independent characteristic tests costs up to $h$ times the single error by telescoping. No estimate uniform in unbounded $j$ or $h$ is used.

Take the buffered Gram limit of local9 at spacing $1/a$, including these two vector sequences and their positive rational translates. The argument for a positive strongly continuous time semigroup uses only the buffer and the contraction, so applies also to the unseeded cylinder. Write $H$ for its nonnegative generator and $v_*,w_*$ for the limiting vectors. The off-diagonal spectral measure
$$
   \langle v_*,\mathbf 1_{dE}(H)w_*\rangle
       = d\mu(E),\qquad
   \mu=e^{-v}\sum_{k'=1}^\infty\frac{\nu^{*2k'}}{(2k'+1)!}         \tag{B14.2}
$$
is a finite positive measure. Indeed the right side has mass $D_0$ and its Laplace values at $4j$ are $D_j$. The finite signed spectral measure has the same values by (B14.1). Push both forward by $E\mapsto e^{-4E}$ and use polynomial density on $[0,1]$, including $j=0$. This proves equality without assuming a positive sign on finite-volume off-diagonal measures. Every open interval of positive energies has positive $\mu$ mass, by taking enough convolutions of the density positive near zero. For any such interval the spectral projection must therefore be nonzero. The same is true if **both** vectors are replaced by their differences under time translation by four, since the measure is multiplied by $(1-e^{-4E})^2$.

In particular any such reconstruction including these bounded local marks is gapless, even on the time span of differences. This is a wrong-scale test on the Wilson dynamics. It agrees with the massless Gaussian control in ward10. It neither rules out a different physical scale nor asserts this family of marks is contained in a prescribed matching.

## Choosing time by a local band crossing

Use the passing regime on a divergent sequence and allow sufficiently large even periods. Fix an integer $A\ge8$. For each integer $s\ge1$ let
$$
 b(s)=\sup_{|F|\le1}\langle f,\Phi(R^{4s}) f\rangle,
 \qquad \Phi(z)=z(1-z)^2.
$$
Allow all marks of the stated symmetries supported in a spatial cube of side $As$ and times $[0,As]$, including endpoints and reading modulo spatial periods. The supremum is over local marks themselves, not arbitrary functions of their conditional expectations. Expanding (B14.1) at $j=0,1,2$ gives
$$
 \langle v_a,(I-R^{4a})^2 w_a\rangle
        \longrightarrow D_0-2D_1+D_2
        =\int(1-e^{-4E})^2d\mu(E)=:d_*>0 .
$$
Each vector already carries $2a$ of buffer. Remove it to obtain two valid marks for $b(a)$, and use Cauchy–Schwarz in the positive form $\Phi(R^{4a})$. Hence $b(a)\ge d_*/2$ eventually.

Fix $0<q<\min(d_*/2,1/100)$. Take $t$ the **last** integer with $b(t)\ge q$. The neutral bound (J9.2), with the choices giving constant one there, yields $b(s)\le e^{-4s/n}$, so
$$
                    a\le t\le (n/4)\log(1/q),\qquad
                    q\le b(t)\le q+1/t .                         \tag{B14.3}
$$
For the last estimate the test boxes are nested and $|\Phi'|\le1$ on $[0,1]$, while $x^{4t}(1-x^4)\le1/t$ there. There is no monotonicity premise on $b$.

In fact $t/\beta^{25/73}\to\infty$ if the periods are taken sufficiently large along this sequence. For each fixed $M\ge1$ take $a$ the first dyadic length at least $M\beta^{25/73}$. This satisfies the second regime with $c=(2M)^{-1.46}$. For integer $M$ one can choose the even periods diagonally, covering the first $n$ choices at index $n$ with all required finite comparisons and $L/(n+n\beta^{25/73})\to\infty$. Apply (B14.3) for each fixed $M$, then increase $M$. This also gives $n/\beta^{25/73}\to\infty$ under the same divergent seed hypothesis, since $n$ is independent of the chosen period.

A stronger version uses [seed14](seed14.md) as a working input. Fix $0<e\le1/50$, choose a fixed integer $k>2/e$ and use the resulting $k$-dependent $d_*$ and $q$. For each fixed $M$ choose the first dyadic $a\ge M\beta^{1/(8/3+2e)}$. Fix $e'$ strictly between $2/k$ and $e$. Then $\sqrt\beta\ge a^{4/3+e'}$ eventually, so the full comparison of seed14 applies with $e'$ and the same $k$. For each fixed shift in (B14.1) the side-$4a$ packet paths, fixed-order size bounds, and filling counts remain valid with integral translations and constants depending on that shift as above. Taking periods sufficiently large in the same diagonal order gives
$$
              t/\beta^{1/(8/3+2e)}\longrightarrow\infty .
$$
This does not assert a uniform crossing threshold as $e$ tends to zero.

At scale $1/t$ choose a near optimizer $F_t$ to within $1/t$. The local mark
$$
                  \tau_{2t}F_t-\tau_{6t} F_t
$$
has absolute bound two, fixed physical support size and positive buffer. Its vector $u_t=R^{2t}(I-R^{4t})f_t$ has squared norm tending to $q$. Take a buffered limit as before. It agrees on bounded local readings with the ordinary torus by (L9.1), since $t=O(n)$ and $L/n\to\infty$. The limiting vector $u$ has no invariant projection, since it is a time difference. More precisely, at every Borel set $I\subset[0,\infty)$,
$$
   \|\mathbf1_I(H)u\|^2\le\sup_{E\in I} e^{-4E}(1-e^{-4E})^2 .
$$
To justify this even if the unbuffered $f_t$ have no continuous limits, take a weak subsequential limit on $[0,1]$ of their spectral measures of $R^t$, of mass at most one. Multiply it by $\Phi(z^4)$ and use all integer moments to identify the result with the spectral measure of $e^{-H}$ in $u$. The filter kills both endpoints. Since the envelope is at most $\min(16E^2,e^{-4E})$,
$$
 \left\|\mathbf1_{[\sqrt{q/32},\,\log(2/q)/4]}(H)u\right\|^2
                              \ge q/2.                           \tag{B14.4}
$$
Thus the witness contains genuinely positive finite energy in these units. This conclusion is stronger than a nonzero connected covariance possibly carried entirely by an invariant mixture.

Adjoin the unit to the closed span of forward translates of differences of buffered word vectors. The time semigroup on this subspace has a simple invariant direction, since each difference is orthogonal to every invariant vector. This argument gives no uniqueness on all bounded local products. If the ratio $n/t$ stays bounded, local9 already gives a positive lower edge and vacuum uniqueness on the whole local time representation, now nontrivial by (B14.4). We have no such ratio estimate. The local band test gives neither a positive lower edge on its own nor the continuum matching or group generality.

## A last crossing can retain arbitrarily slow local excitations

Here is a control with a variable finite alphabet, outside Wilson theory. It has positive reflection transfers and hypercubic symmetry. Set $m=2^J$, $J\to\infty$. At each site put one bit for each pair of unoriented axis $i$ and type $0\le j\le J$. The bond along $i$ couples only the $i$ bits, independently by type, with matrix
$$
 v_j v_j^T+r_j(I-v_j v_j^T),\quad v_j=(\sqrt{1-p_j},\sqrt{p_j})^T,
 \quad p_0=1/2,\quad p_j=m^{-3}2^{-8j}\ (j\ge1),
 \quad r_j=e^{-c_m/(m2^j)} .
$$
These matrices are entrywise strictly positive and positive definite. In each transfer direction the transverse bits are redrawn independently by slice, giving a rank-one factor after normalization. The temporal bits have independent stationary line chains with one-site means $p_j$ and decay factors $r_j$. Use trivial symmetry projection and all local marks.

For fixed $\eta>0$ set $n=\lfloor 6m^2\log(m)/\eta\rfloor$, $u=\lfloor\eta n\rfloor$ and choose $c_m$ by
$$
               \prod_{j=0}^J(1+r_j^u)^{n^3}=5/4.
$$
This is the exact vacuum-inclusive normalized transfer trace at side $n$, a seed of excess $1/4$. For large $m$ the left side is continuous and strictly decreasing from a value above $5/4$ to one. Its logarithm lies between $n^3r_J^u/2$ and $n^3(J+1)r_J^u$. At $c_m=1-\delta$ and $1+\delta$ respectively these bounds diverge and vanish for each fixed $0<\delta<1$. Thus $c_m\to1$.

Use even periods $L\gg n$ and the same $b(s),q$ as above. At $s=m$ the unbiased sign gives $b(m)\ge\Phi(e^{-4c_m})\to\Phi(e^{-4})>1/100$. Conversely take $s\ge Km$, $K\ge1$. Expand in products of centered normalized temporal bits and an orthonormal basis in the transverse sector. Positive powers of transfer kill the nonconstant transverse sector. Terms with a factor of type $2^j\le s/(Km)$ contribute at most $e^{-2K}$ in total, since their eigenvalues to power $4s$ are at most that for $c_m\ge1/2$. For the remaining nonconstant terms the squared norm is the variance of the conditional mark on the slow temporal bits alone. Independence of lines restricts these bits to the spatial footprint. Subtract the value of the conditional mark at all zeros. The variance is at most
$$
 4(As+1)^3 \sum_{2^j>s/(Km)}p_j
 \le \frac{4(A+1)^3}{1-2^{-8}} K^8(m/s)^5 .
$$
Choosing $K$ then $C\ge K$ sufficiently large gives $b(s)<q$ for all $s\ge Cm$. The last crossing therefore has $t/m\to z\in[1,C]$ along a subsequence.

For each fixed $j\ge1$, use the local event that at least one of $m^3$ temporal bits of type $j$ is one on a single spatial cube. Its squared projection onto the span of those individual centered bits is
$$
        m^3p_j(1-p_j)^{2m^3-1}
              \longrightarrow a_j e^{-2a_j},\qquad a_j=2^{-8j}.
$$
Indeed the covariance with one bit is $p_j(1-p_j)^{m^3}$. Buffer and difference as for $u_t$. The displayed weight acquires the multiplier $\Phi(r_j^{4t})\to\Phi(e^{-4z/2^j})>0$. Along a joint Gram subsequence including every fixed $j$, this yields a limiting atom at energy $z/2^j$ for each such difference. To see persistence, subtract the indicated point mass in the spectral measure of $R^t$ before passing to a weak limit. The residual measures stay positive. Thus the simple vacuum in the difference span coexists with energies accumulating at zero, despite the exact trace seed and a bounded local crossing.

Run `python3 band14.py` for finite algebra checks. These do not certify the Wilson inputs. A remaining target is to bound the normalized long-time tails of **all** fixed-support Wilson vector families in the selected units, including combinations detecting very small weights. Controlling a single threshold of bounded marks misses precisely such weights in the control.
