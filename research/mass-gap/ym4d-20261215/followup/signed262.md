# SJ262. A cost of common conditioning on the signed Wilson path

29 December 2026 UTC. Same-family working argument. Use [CT260](triangle260.md) and [PS259](seam259.md), normalized probability Haar, four-dimensional pure isotropic Wilson SU(2), action $H_p=b(1-\operatorname{Tr}U_p/2)$ per face, $s=6h$, $8\mid h$, $h\ge b^4$, $V=s^3$. All estimates below are uniform for large $b$. The two ordinary geometries are $P=(1)(234)$ and $Q=(12)(34)$ on four runs of length $h$. Use the same three outgoing temporal fields in the two terms of each tilt. Write $\mu_{A,w}$ for the probability proportional to $e^{-bS_A+wU_{\bar A}}$, $0\le w\le b$. Thus $\mu_{P,b}=\mu_{Q,b}$ exactly.

## 1. A record separating the two normalized laws

Let $1\le d\le b^{1/170}$ be integral. In the long $P$ circle retain more than $2h$ rows, with all cyclic gaps at most $d$. In each retained row keep the spatial links except that one may erase **every** axis-one link with even transverse parity. Time links can all be erased. The test below uses only gauge-invariant functions of these records. In particular it survives the conditional integration of [FL261 §1](flat261.md), even doing it on both sides of the cuts when the erased links are integrated jointly.

Write $J_{A,w}$ for the resulting record laws, using the same row labels in both. There are absolute $c,c_0>0$ such that
$$
 \boxed{\quad \mathcal A(J_{P,w},J_{Q,w})
   :=\int\sqrt{dJ_{P,w}\,dJ_{Q,w}}
        \le e^{-c V/d^3},\qquad 0\le w\le c_0 b/d^3 .\quad}            \tag{1}
$$
The estimate at $w=0$ uses the block argument below. The stated range of positive $w$ uses [SG261](gauge261.md), with its inputs. Using [WG261](ym261wide.md) alone divides the range by $\log^3(2b)$. The proof uses gauge-invariant records such as row orbits. The upper therefore holds also for any richer record including raw retained links, since forgetting variables increases affinity. One can replace $J_{Q,w}$ by a mixture over arbitrary fixed permutations of the $4h$ rows before reading. Deterministically skipping up to $d-1$ consecutive rows at each seam is allowed subject to the count and gap conditions. The proof never freezes the conditional centers separately in the two geometries.

For any common probability $\xi$ on these records,
$$
 D(\xi\Vert J_{P,w})+D(\xi\Vert J_{Q,w})\ge -2\log\mathcal A
                      \ge 2cV/d^3 .                                \tag{2}
$$
Subtracting the first lower bound leaves twice the divergence from the normalized geometric mean. For the original labels take $\xi=J_{P,b}=J_{Q,b}$. With $\mathcal R$ the retained record, put
$$
 L_A=\log E_{\mu_{A,w}}[e^{(b-w)U_{\bar A}}\mid\mathcal R],
 \qquad D_A=D(\xi\Vert J_{A,w}).
$$
The exact remaining signed contribution is
$$
 \log p_h-G_P(w)+G_Q(w)=E_\xi(L_P-L_Q)-D_P+D_Q .                   \tag{3}
$$
Indeed $d\xi/dJ_{A,w}=\exp(L_A-G_A(b)+G_A(w))$. Thus even after this conditional integration at least one normalized reweighting has variance at least $\exp(cV/d^3)-1$ under its own starting law, by Jensen under $\xi$. More generally no common choice of typical exterior can cost $o(V/d^3)$ in both relative entropies. The **difference** in (3) could cancel. This is a restriction on pricing the two errors by their absolute sum, without any lower on the signed error.

## 2. Two separated rows, with fixed precision per box

On one ordinary periodic Wilson torus of time $n=3h$, take two rows $r$ apart, $1\le r\le d$. There are $M\asymp V/r^3$ bounded gauge-invariant scalars on each, using the allowed links, whose fixed-precision joint law $J$ satisfies
$$
          \sup_{u,v}\mathcal A(J,u\otimes v)\le e^{-cM}.              \tag{4}
$$
Here the competitors are arbitrary probability laws on each row's list, with no restriction on correlations within a list. Compare [AH216 §3](adhesion216.md) at contact, [TP79 (1)](typical79.md) for other joint information tests and [HD210b](density210b.md) for lower bounds on heat. The new use is an exponential test against arbitrary products on coarse separated records.

Tile each spatial axis into intervals with lengths in $[\ell,2\ell]$, $\ell=\lfloor b^{1/40}\rfloor$. Pack the resulting blocks with disjoint boxes of side $8r$ at distance at least $Kr$ from block boundaries, $K$ a sufficiently large fixed constant. This gives the stated count since $\ell/r\to\infty$. In each box choose a central site $z$ with $z_2+z_3$ odd. For spatial sites $x$ write
$$
 a_x=r^{-1}\prod_{i=1}^3(1-|x_i-z_i|/r)_+,\qquad
 Y_z=\sqrt b\sum_x a_x\operatorname{Ad}_{G_x}\operatorname{Im} U_{23}(x).
$$
Here $G_x$ runs from $z$ to $x$, first in axis one, then in two and three. All paths avoid the erased links. Use the scalar $f_z=\exp(-|Y_z|^2/2)-m_r$, with $m_r$ fixed below. Its absolute value is at most one.

### The Gaussian comparison values

On the infinite unit lattice take three independent real centered Gaussian face fields with covariance the orthogonal projection $P$ onto the closure of exact two-forms. Let $v_r,c_r$ be the variance and lag-$r$ covariance of a single color of the linear reading $\sum a_x F_{23}(x)$, using equal spatial centers. There are absolute bounds $v_r\le C$, $c_r\ge c>0$. To see the latter put $u_i=4\sin^2(k_i/2)$, $A=\sum_{i=1}^3 u_i$ and $\rho+\rho^{-1}=2+A$, $0<\rho<1$ off zero. Fourier projection gives multiplier $(u_2+u_3)/(A+u_0)$ for the $23$ component, by the projection formula $d d^*/|k_{\rm lat}|^2$ where $|k_{\rm lat}|^2=A+u_0$. Its time coefficient gives
$$
 c_r=\int_{[-\pi,\pi]^3}|\widehat a|^2
        \frac{(u_2+u_3)\rho^r}{\sqrt{A(A+4)}}\,\frac{d^3 k}{(2\pi)^3}.
$$
The time coefficient follows by summing the geometric series in $\rho^{|j|}$, with $-\log\rho=2\operatorname{arsinh}(\sqrt A/2)$. On $[1/(8r),1/(4r)]^3$ the centered cosine sum is at least $\cos(3/4)\sum a_x=\cos(3/4)r^2$, the fraction is at least $c/r$ and the volume is of order $r^{-3}$.

For the upper, on any exact field use
$\Delta_0F_{23}=\Delta_2F_{03}-\Delta_3F_{02}$ with forward differences. Replace the reading by the average of the next $r$ readings including the original, subtracting the corresponding telescoped increments. Summation by parts in space puts one difference on $a$. The resulting linear functional on all face coordinates has support in the box and $r$ consecutive times, with $O(r^4)$ coefficients each at most $C/r^2$. This proves the upper. It also gives a bounded joint operator norm for all boxes and times spaced $r$ apart, by bounded overlap, on open blocks whenever the supports fit. The same proof works on the closure of exact fields.

Set $m_r=(1+v_r)^{-3/2}$. The Gaussian single expectation of $f_z$ is zero, and the two-row product expectation is
$$
 \delta_r=((1+v_r)^2-c_r^2)^{-3/2}-(1+v_r)^{-3}
        \ge\delta_*>0                                               \tag{5}
$$
by the Gaussian determinant integral.

For the free Gaussian curl on an open four-block the covariance is the projection onto exact curls there. Its entries between two interior faces at distance at least $L$ from the boundary differ from the infinite ones by $O(L^{-4})$. Here are details. For a unit face or sum and difference of two, approximate the infinite exact projection by the curl of the lift $d^*\Delta^{-1}$ of each source cut off separately in a ball of radius $L/2$. By [WT261 §3](ym261signed.md) the lift decays as $(1+|x|)^{-3}$ and its differences as $(1+|x|)^{-4}$ about each source. A cutoff with differences $O(1/L)$ costs $O(L^{-4})$ in squared curl error. Testing the finite projection by $2\langle x,y\rangle-\|y\|^2$ on this compact curl $y$ gives that lower comparison by orthogonality. For the complementary projection use the codifferential of the cut-off three-form obtained by applying $d\Delta^{-1}$ to the two-form source, with the same bounds. Its image is orthogonal to every finite curl since its support is interior. The two infinite projections sum to identity by the Fourier formula off zero. This gives the upper and polarization gives the assertion. Consequently both Gaussian means above have error $O(K^{-4})$ for readings with margin $Kr$, since $\sum a_x=r^2$ and the determinant formulas have bounded derivatives on the bounded covariance set.

## 3. A uniform exponential test on the ordinary measure

For two rows $x,y$ put $B(x,y)=\sum_z f_z(x)f_z(y)$. For each fixed $\varepsilon>0$ choose $K$ large enough. Under the correct lag-$r$ law, for $|t|\le1$,
$$
 \log E e^{tB}\le tM\delta_r+C t^2M+\varepsilon M.                   \tag{6}
$$
The same bound with the linear term zero holds for $\sum_z a'_z f_z(x)$ on one row and *any* fixed coefficients $|a'_z|\le1$. Constants in the quadratic term are independent of $\varepsilon$.

Use the true transfer $T$ with both spatial halves and time links integrated. Put $D(x,y)=T^r(x,y)e^{tB(x,y)}$ where $T^r$ denotes composition. Schatten Hölder gives
$$
 \frac{\operatorname{Tr}(D T^{n-r})}{\operatorname{Tr}T^n}
 \le \frac{(\operatorname{Tr}D^n)^{1/n}
  (\operatorname{Tr} T^{(n-r)n/(n-1)})^{1-1/n}}{\operatorname{Tr}T^n}.
$$
$D$ is symmetric and $n$ even. The first trace repeats the mark at every $r$th step on a circle of length $nr$. After extracting its ordinary partition, the log cost of the unmarked powers is at most $G_{n-r}^{\,0}-G_n^{\,0}\le CbrV/n$, where $G_j^{\,0}=\log\operatorname{Tr}(T/\|T\|)^j$. This uses decrease and convexity, and $G_1^{\,0}\le12bV$ from the kernel range. The cost is $o(M)$.

For one-row $F(x)$ use the same Hölder inequality with $D_1=T^{r/2}e^{tF}T^{r/2}$, the exponential acting by multiplication. The trace against $T^{n-r}$ is precisely the desired insertion and $\operatorname{Tr}D_1^n$ repeats the one-row mark every $r$ steps by cyclicity. Fractional powers are operator powers only.

For clarity, on this repeated torus of volume $W=nrV$ the tilted log partition relative to the ordinary one is bounded above by the log moment of the internal Gaussian marks plus
$$
 C W\big(b^{-0.11}+\ell^{-1}\log b\big)
    +O(Kr/\ell)\,nM+o(nM).                                         \tag{7}
$$
Here are the uniformity details for [EQ227 §2](equilibrium227.md)'s block argument. Tile time also into intervals of length $[\ell,2\ell]$. Omit marks within $(K+3)r$ of a time boundary at the displayed absolute cost, including crossing pairs. Drop crossing plaquette costs for the upper. In each block fix a coordinate tree. With face chord cutoff $q=b^{-1/2+2/25}$, every internal exponential coordinate is $O(\ell^2q)$ by swapping steps in a tree path. The action plus Haar log differs from its Gaussian quadratic plus constant by $O(\ell^4 b^{-0.11})$ per block, since $b(\ell^2 q)^3\le b^{-0.11}$. Each transported scaled reading differs from its linear curl by at most $C\sqrt b\, r^3(\ell^2q)^2=o(1)$ by the $O(r)$ paths and $\sum a_x=r^2$. In these coordinates the linearized reading uses $\sqrt b$ times the curl, since the Gaussian density is proportional to $\exp(-b\|dA\|^2/2)$ for the exponential coordinates $A$. The scalar has bounded derivative. Outside the cutoff the block weight costs $e^{-bq^2/2}$ before marks. This is negligible even after an $e^{C\ell^4}$ tilt compared with the marked Gaussian integral, bounded below by $e^{-C\ell^4\log b}$ including scaling and Haar constants. Gaussian integration on tree-fixed coordinates gives precisely the stated projection since the tree-fixed curl maps bijectively onto the image of curl.

For the ordinary denominator restrict inter-block links in those gauges to radius $b^{-1/2}$ and charge the crossing faces by $O(1)$ each plus $Cb$ times squared incident internal coordinates. The extra quadratic has rank $O(\ell^3)$ per block and costs $O(\ell^3\log\ell)$ in the log determinant since the tree-fixed curl square has least eigenvalue at least $c\ell^{-8}$ by the same path bound. Haar caps cost $O(\ell^3\log b)$. Retain Gaussian curls at most $q/2$ in each block, with loss $o(1)$ per block by variance at most $1/b$ per component and a Gaussian tail. Then the corresponding group faces meet cutoff $q$ by the quadratic Taylor bound. These estimates give (7), with $W/(nM)=O(r^4)$ and $r^4 b^{-1/40}\log b=o(1)$.

The internal Gaussian sum is a function of independent standard normals with Lipschitz constant at most $C\sqrt{nM}$ by the spreading bound and the bounded derivative and magnitude of the scalar. Its centered log moment is at most $Ct^2 nM$. Indeed apply Jensen against an independent copy and then to the integral of the derivative along the quarter-circle rotation of the two copies. At each angle the velocity is standard normal independent of position, giving the bound $\pi^2t^2\operatorname{Lip}^2/8$. This is Bernard Maurey's rotation proof in the presentation of Gilles Pisier's inequality by [Bruno Volzone, slide 4](https://www.ceremade.dauphine.fr/dokuwiki/_media/wfi%3Avolzone.pdf#page=12). Now (5), the interior comparison and (7) give (6).

Choose a small fixed tilt in each sign and then $\varepsilon$ small. With probability $1-e^{-cM}$ the true pair has $B>3M\delta_*/4$. Independent rows drawn from its marginals have $B<M\delta_*/4$ with the same probability bound, conditioning on the second row and using the arbitrary-array estimate. Round each scalar to fixed error below $\delta_*/32$ within $[-1,1]$. The test at $M\delta_*/2$ still works.

Take **two independent** true pairs and swap their second lists. The test on the first pair separates the original and swapped laws with these two errors. Their affinity is at most $2e^{-cM/2}$ by Cauchy on the event and complement. For the matrix $C_{ij}=\sqrt{J_{ij}}$ the same affinity equals $\operatorname{Tr}(CC^*)^2$ by expansion, while the best product affinity equals $\|C\|_{\rm op}$ by positivity. This proves (4) after reducing the constant. By [AH216 (3)](adhesion216.md) a signed probability approximation with total entrywise absolute error at most $1-\epsilon$ for fixed $\epsilon>0$ requires rank exponential in $M$.

## 4. Return to the three cuts

Use the scalars at the gap of each successive retained pair in the long $P$ circle. Under any row permutation into the two $Q$ circles of length $2h$, some consecutive retained pair belongs to different circles, by the count and connectedness of the cyclic list. Under $Q$ at $w=0$ this gives a product. Forgetting other coordinates only increases affinity, so (4) applies. On the original labels with no deletions it already suffices to read the last row of run 2 and first row of run 3. For either geometry **before** permuting, the orbit upper [WG261 §1](ym261wide.md) and [SG261 (1)](gauge261.md) give on every gauge-invariant record
$$
 dJ_{A,w}/dJ_{A,0}\le e^{B_s(w)-G_A(w)}\le e^{CVw/b}.
$$
This is conditional expectation of the orbit integral divided by its full mean. Both adjacent layers remain in the test. Apply to the two densities in the affinity and choose $c_0$ small. A mixture costs at most the square root of its number of choices by subadditivity and Cauchy. Even $\log((4h)!)=o(V/d^3)$. This proves (1).

**Limits and decision.** As a control, take independent symmetric signs at dyadic lengths $l$ through the dyadic ceiling of $d$, with $\lceil V/l^3\rceil$ signs of excited ratio $e^{-1/l}$. The lag-$r$ circular correlation for $r\le l<2r$ is at least $e^{-1}$. Each sign's best product affinity is $(\sqrt{1+\rho}+\sqrt{1-\rho})/2$ at correlation $\rho$, so these artificial rows obey the separation scale while their log heat at $h$ tends to zero. Tensoring the zero-deleted massless even scalar of [DP256 §4](drift256.md) preserves that separation and adds at least $21e^{-2\pi}>1/31$ to excited heat at $3h$. A rare sign with power $x$ at $h$ contributes $(1+x^2)^2/[(1+x)(1+x^3)]$ to $p_h$, approaching one as $x\to1$ and reaching $8/9$ along a sweep from zero at $x=2-\sqrt3$. Reusing a single pair would invalidate the swap calculation. Independent copies multiply affinities and add log costs.

Retire a common exterior comparison that charges the divergences in (3) separately. Test their **difference together with** the conditional log terms, or integrate farther before imposing a shared exterior. At the [UV235](outside235.md) scale the interval in (1) reaches a fixed fraction of $b$ for $d=1$. The obstruction neither decides $\log p_h>\log(8/9)+2\eta$ on [FI261](fisher261.md)'s mesh nor implies a slow state. No matching, unselected vacuum or physical gap conclusion. [Finite controls](signed262.py) test the identities only. No independent or formal verification. Main and open-PR searches for Wilson separated product affinity, three-cut permutation and Hellinger adjacent plaquette gave no matches. For the distinct mathematical reading lines see [the OpenAI record](reading-openai.md) and [Alpöge sources](reading-alpoge.md). The shared labels in the swap are entire lists. The two starting pairs are independent, while conditioning several draws on one common list would change the fourth power. No arithmetic theorem is imported.
