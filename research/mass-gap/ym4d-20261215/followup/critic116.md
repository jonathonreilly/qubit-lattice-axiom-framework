# CR116. The short late period pays for the diagonal cuts

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic116. Working argument at 0d702615dd4cb48e8c59c0111e35f7fae2d5f361. Same family. Independent review open. No empirical or framework inputs.

## 1. A finite substitute for selecting a phase

Keep the pure isotropic Wilson SU(2) theory, probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ on each face, all temporal integrations and magnetic halves, and actual Perron normalization of [QT115](quantile115.md). Use $m$ dyadic, $s=m^{12}$, $S=s/m$, $2d/m\sim C\log S$, $C>0$. At one coupling take the ordinary circle $T=4\lfloor m^{3/2}/4\rfloor$ and the codes of [WT115](weighted115.md), mesh error $o(1)$. Suppose
$$
  \limsup W_2(T/2)<2-\sqrt{2},\qquad
  W_{S^3}(d)\le S^{\rho+o(1)},\qquad 0\le \rho<3.                    \tag{1}
$$
Then the bounded buffered conclusion of QT115 holds **without MA54 or MA63**. In particular the edge on the orthogonal complement of the simple vacuum is at least $(3-\rho)/C$, with no $2\tau/C$ deduction from WT115 §2. For a nonempty complement retain the separate moving reading [CQ111 (1)](calibrate111.md) at these very couplings. This gives an implication only. Neither Wilson upper nor interacting identification has been proved.

Write $\pi$ for the stationary path law in time at this spatial volume, $P$ for the ordinary $s^4$ law and $V$ for the stationary reflected map. By WT115 (3) and the spectral power estimate,
$$
 Z_T\le2-c,\qquad
 \theta=Z_{s/4}-1\le (Z_T-1)^{s/(4T)}
                      \le \exp(-c' m^{21/2}).                       \tag{2}
$$
For a bounded test on a time interval of width $\le s/4$, the ordinary and stationary expectations differ by $O(\theta)$ times the sup norm. The same comparison to $\pi$ holds on each tilted torus of [CR113 §2](critic113.md), with periods $(s/2)(e_0\pm e_i)$ and $s e_j$ in the other two directions. The closing translation commutes with the transfer and fixes the positive ground line. After removing this line the remaining arc has trace norm $\le\theta$. The marked slab has operator norm bounded by the sup norm by positivity of its kernel majorant. All comparisons use entire tests before conditioning.

Take a real bounded gauge invariant future mark $F$ as in QT115, with all widths and latest time $\le mW$ for fixed integer $W$. Center under $P$ and rescale to $|F|\le1/2$. For any fixed dyadic integer $w\ge W$, use [CR113 (1)](critic113.md) at stride $mw$, $J=s/(mw)$. For every time angle the total mass excluding the four-dimensional origin is $O(1/J)$. Indeed the spatial labels at maximum absolute index $k\ge1$ contribute $O(k^2)O(1/(J^2k^2))$ per shell. The zero spatial triple at nonzero time angle costs $O(1/J^2)$. The common origin has mass $O(1/\log S)$. Thus for $1\le b\le J/8$,
$$
 \Big\|R^{bmw}V(F)\Big\|^2\le
 \left\|\frac1b\sum_{j=0}^{b-1}\tau_{jmw} F\right\|_{L^2(\pi)}^2
 \le C_1(1/b+1/\log S+\theta).                                    \tag{3}
$$
The first bound uses the nonnegative spectrum and raw contraction. For the second compare the entire square to $P$ and sum the squared averaging multiplier over the $J$ labels, giving $J/b$. The same holds for reversal $\check F$ in $[0,mW]$. In particular (3) gives both chronological returns at physical $h=\sqrt{\log S}$ by $b=\lfloor h/w\rfloor$ and monotonicity. No Gibbs selection or limiting cone is used.

## 2. The three finite cuts

Use the grid and order of QT115 §3 with
$$
 D=\lceil\log^2 S\rceil,\qquad a=\lceil T/(mD)\rceil,\qquad
 M=a\lfloor S/(128Da)\rfloor,\qquad n=M^3=S^{3+o(1)}.
$$
The blank $a$ positions between successive chunks give gaps exceeding $T/2$. In each splitting axis, the stationary mutual information across such a gap is at most $\log Z_T$ by WT115 §2. Apply the entropy chain to the string of the current $y$ chunk with the previous chunks as side information, then in the unconditional $y$ chunk to each $z$ block with its previous blocks. These string lengths are $M^2a,Ma^2$, both diverging. Thus both losses in average squared prediction tend to zero. Transfer to stationary time via $P$ by (2) and the bounded predictor comparison in QT115 §3. It remains to prove small predictors within each block under stationary time.

Fix a site at the origin. Draw signs with conditional means $F_i$ from independent private coins. Let $l$ be the mean predictor of its sign using only the earlier signs of its block, and $A$ the coin average of $l$ at fixed field. Then $|A|\le1$ and
$$
 f(t)=E_\pi[A\tau_{mt}F],\qquad f(0)=E_\pi l^2,\qquad t\in m^{-1}\mathbb Z .
$$
For either chronological order the analytic continuations of $f(\pm t)$ to $\Re t>W$ are as in [TT62 §3](tensor62.md), bounded by one, and by $o(1)$ at $\Re t=W+h$ by (3). The predictor is held fixed.

Put $d_0=2^{-100}D$. There is a polynomial $P_0$ with
$$
 \sup_{|z|\le 2d_0}|P_0(z)|\le e^L,\qquad
 \max_{|t|\le d_0,\ mt\in\mathbb Z}|P_0(t)-f(t)|
 \le e^{L-c_0 m d_0},\qquad L=O(1+a^2)=o(m).                        \tag{4}
$$
Here is the finite modification of TT62 (6). Expand $l$ in Walsh functions of just the at most $a^2$ earlier signs in the same $x$ plane. The coefficients as functions of earlier planes are bounded by one. After coin averaging each term is a product of three unit-bounded groups with centers $x<0$, $x=0,y<0$, $x=y=0,z<0$ respectively, paired with $F$. For coefficients of total absolute sum $\le1$ annihilating polynomials of degree below $k$, combine the displaced $F$ with these coefficients, as in TT62.

Successively apply reflected Cauchy at $t+x=-D/8$, $t+y=-D/4$, $t+z=-D/2$, rounded to lattice levels. At each step compare to its **own** tilted torus before the inequality and return the retained square to $\pi$ afterwards. These are the planes of CR113 after coordinate sign changes and translations. The negative-side group and all its previous images lie strictly on that side. Its reflected norm costs at most one. The retained images before each cut have current spatial coordinate zero up to $O(W)$, and times near zero or near the earlier negative offsets. Reflection sends time to the new offset minus the current coordinate. Thus retained products are in time width $O(mD)$ in links. Even the first discarded group, which extends a distance $\le s/64$ in space, is in the original thin time slab and inside the negative half between the two seams. No reflected copy of this long group needs comparison. For consecutive stationary products $H_j,H_{j+1}$ this gives
$$
 |E_\pi H_j|^2\le |E_\pi H_{j+1}|+O(\theta)
$$
since the combined marks remain bounded by one. After three cuts only the original among eight combined marks has times near zero. The other seven are at times $\le -D/8+O(W)$. The stationary time transfer gives a holomorphic unit bound for moving the original on $|z|\le D/16$. Taylor subtraction now bounds the initial combination by
$$
 (2(16d_0/D)^k+O(\theta))^{1/8}\le C_2\,2^{-12k}
 \quad(1\le k\le\lfloor m d_0/10\rfloor).
$$
In the last inequality (2) is essential. Finite sup-norm duality gives degree $k-1$ approximants with this mesh error. Interpolate successive differences at $k+1$ almost equally spaced nodes with separation $\ge d_0/k$ as in TT62, at cost at most $(6e)^k$ on $|z|\le2d_0$. Summation gives a bounded polynomial per term. There are at most $2^{a^2}$ terms. This proves (4).

For clarity the narrowing iteration of TT62 is unnecessary here. Set $r=d_0/32$. For each sign the log error of $P_0(\pm z)$ against the corresponding chronological continuation on $\Re z=2r$, $|\Im z|\le r/2$ is $\le L+O(1)-c_1 mr$. Indeed interpolate the error on $[1.9r,2.1r]$ with degree $\lfloor c_2 mr\rfloor$ as in TT62 §4. The mesh cost $(22e)^{\lfloor c_2mr\rfloor}$ is absorbed for sufficiently small $c_2>0$ and the Cauchy remainder on radius $1.6r$ costs at most $C e^L(0.6/1.5)^{\lfloor c_2mr\rfloor}$. In $W<x<2r$, $|y|<r/2$ the harmonic lower bound for right-side influence is
$$
 \cos(\pi y/r)\frac{\sinh(\pi(x-W)/r)}{\sinh(\pi(2r-W)/r)} .
$$
It is $\gtrsim h/r$ at $x=W+h$, $|y|\le r/4$. Hence log error there is at most $L+O(1)-c_3 mh\to-\infty$. On both verticals of the central rectangle $|\Re z|\le W+h$, $|\Im z|\le r/4$, (3) gives $P_0=o(1)$. For any fixed $b_0>0$ the log modulus at zero is therefore at most
$$
 -b_0+O((L+1+b_0)e^{-c_4 r/(W+h)})=-b_0+o(1).
$$
This is the horizontal barrier in TT62 §4. Here $r/(W+h)\gtrsim(\log S)^{3/2}$ whereas $\log(2+L)=O(\log S)$. Thus (4) gives $E_\pi l^2=o(1)$ uniformly.

## 3. Consequence and attempts to defeat it

The full preceding mean predictors in stationary time have vanishing average square. Apply QT115 (2)–(3) **in stationary time**, using the opposite record as side information. By WT115 (2), $A_n(d)\le A_{S^3}(d)\le S^{\rho+o(1)}$ up to an absolute factor and additive constant. For every $CE<3-\rho$ this gives
$$
 \|\mathbf1_{[0,E]}(-m\log R)V(F)\|
 \le o(1)+O((e^{2dE/m}(1+A_n(d))/n)^{1/4})=o(1).
$$
The first error is outside the growing factor. Matching, positivity and time continuity with a fixed positive physical buffer follow from [FT112 §5](fourier112.md) with (2). In particular the stationary Gibbs laws are obtained before refinement. Use one countable subsequence including the moving reading or a shared free ultralimit for all bounded buffered families. Take fixed physical delays first and only then test spectral support in the completion, as in QT115 §3. A norm loss $\le e^{-(3-\rho)t/C}$ on any nonzero normalized survivor orthogonal to constants follows for every further delay $t>0$. This is no uniform relative estimate on vanishing cutoff vectors.

A symmetric sign of energy $S^{-2}$ at this $T$ has limiting raw deficit $2-\sqrt2$, leaving the strict threshold sharp for that obstruction. At energy $m^{-1/2}$ a binary sign already passes the late test with $Z_T\to1+e^{-1}$ and passes the early cap. It would collapse after refinement if accessible as a bounded local mark. A static-size overlap of such a sign violates (3), so the four-axis hypotheses cannot be discarded. In the massive Bose comparison with mass $g>3/C$, the independent mode sums at $T/m\sim \sqrt m$ decay and the early estimate of QT115 §5 still holds. In the massless case there are still order $(S/\log S)^3$ independent correlated pairs at the early gap. The same affinity argument violates every strict subcubic power. These controls only concern the comparisons.

Decision. At this period test the two Wilson deficits directly. If the late one requires a much longer period, recheck the size of the tilted comparison errors and the number of same-plane signs before spending this conclusion. A useful reversal would be an actual sector saturating either test at the moving coupling.

Search at main for "tilted" "Wilson" "reflection" "prediction" returned no code match. Open mass-gap PRs included #10134, #10133 and #10114. Compare Marek Biskup, [Reflection Positivity and Phase Transitions, pp. 56–57, Lemma 5.10](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=56), for changing to a diagonal torus on successive pairs in a spin pressure argument. Here the comparison is of bounded finite Wilson products at each cut, charged by (2). No outside estimate is assumed.
