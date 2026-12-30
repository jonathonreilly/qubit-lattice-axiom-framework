# PM295. One mixture of pinned Wilson laws dominates every pin on the inner cube

30 December 2026 UTC. Same-lineage working argument. Uses [SH229 (3b)](shell229.md) with its axial heat input [SH170i (2)](heat170i.md). The vacuum implications use additional hypotheses in §4. [Finite checks](pins295.py). No empirical input or independent verification.

## 1. A uniform bound even on rare events

Use isotropic pure Wilson SU(2) in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $\beta\ge2$. Let $B_t$ be the closed integer cube of radius $t$ in maximum norm with all internal links, $S_t$ its tangential surface links. Fix a sufficiently large integer $r$. For pins $y$ on $S_{2r+2}$, integrate the ordinary Wilson law in $B_{2r+2}$ with those pins, normalized **for that pin**. Write $K_y(x)$ for its density on $X=B_{r-2}$ against probability Haar. These are strictly positive jointly continuous densities. All conditional integrations below retain the incident faces. Surface-only factors cancel in a pinned law.

There is one probability $\pi$ on the pins, independent of the interior test and of any infinite-volume state, with
$$
 \rho(x)=\int K_y(x)\,d\pi(y),\qquad
 \boxed{\quad K_y(x)\le D\rho(x)\ \text{ for every } x,y,\qquad
       \log D\le C\beta r^{48/17} .\quad}                              \tag{1}
$$
One may take finite support, even a uniform list with repetitions of length $\le\exp(C\beta r^{48/17})$, increasing $C$. In particular $\int\sup_y K_y(x)\,dx\le D$. Every infinite Gibbs law has the same domination on $X$ by disintegration at the outer surface. This includes each component selected by a translation-invariant event of positive mass, with no inverse event probability. The reference is a finite Wilson experiment, with its own choice of boundary distribution. The bound gives no such comparison to a prescribed periodic or free boundary.

## 2. The two endpoint weights

For **any** finite sets of interior values $x_j$ and pins $y_i$, allow a joint table proportional to
$$
                         u_i K_{y_i}(x_j) v_j ,
$$
with nonnegative weights and positive total. Use conditional expectation between the two records in their own marginal second norms, deleting zero marginals. With singular numbers $s_k$ including the constant,
$$
 b=\lfloor r^{14/17}\rfloor,\quad L=\lfloor r/b\rfloor,\quad
           \sum_k s_k \le \sum_k s_k^{2/L}\le D_0=\exp(C\beta r^{48/17}).     \tag{2}
$$
The freedom to weight **both** ends will be used. SH229 states a bound on ordinary joint laws. Here are details for this extension.

Absorb each pin normalizer into $u_i$. Keep the two intermediate surfaces $S_r,S_{R'}$ with $R'=r+Lb\le2r$. The ordinary interior integral factors through them, since a plaquette crossing a surface can meet the opposite closed region only along that surface. Sum the finite weights at the two ends separately after integrating the unused layers. The joint density of the intermediate records against surface Haar is proportional to
$$
              A(z)\,(W_0 W_1\cdots W_{L-1})(z,z')\,B(z').
$$
Here $W_i$ integrates the width-$b$ annulus starting at $r+ib$, with **half** weights on each pure end-surface face. The missing halves at the extreme surfaces go into $A,B$. Within the product the halves recombine. At fixed $x_j,y_i$ changing $z$ or $z'$ changes the corresponding outer factor in log by at most $C\beta r^3$ since each affected link has at most six incident faces and no fixed value is on the intermediate surface. Integration and arbitrary positive mixing preserve this ratio. Thus both factors can be scaled separately into $[e^{-C\beta r^3},1]$, even for point masses at the endpoints. Conditional independence across the surfaces factors the original table prediction through this intermediate one by two contractions.

For clarity, write $f$ for the bulk log partition per site and $V_i$ for the difference of the two closed vertex counts of annulus $i$. Put $D_i=e^{-f V_i}W_i$. SH229 (3b) gives
$$
 \log\|D_i\|_{\rm HS}\le C\beta b r^2+
                           C\log(1+\beta)r^3 b^{-3/14}.
$$
This is the eight-tube estimate with spatial sides $2(r+ib)-2$ even, period $2b\ge4$, both spatial halves, integration of temporal links and each ordinary transfer divided by its own Perron value. SH170i (2) uses the spatial limit first at each fixed period. The finite-side correction to the log heat per spatial site is $O(\beta b/r)$ by the tiling comparison in SH229. Only its exponent $p>3/14$ is needed.

The Haar integral of the product of the $D_i$ has log of absolute size at most $C\beta r^3$. Indeed compare the free partition ratio of $B_{R'}$ to $B_r$. The normalized inner surface law has log density bounded by $C\beta r^3$ by varying the surface links, the extreme half weights cost the same order and the free box log partitions differ from $f$ times their vertex counts by surface errors of this order by tiling. Thus $f\sum V_i$ cancels. The added $A,B$ preserve the bound. The two marginal densities and their reciprocals are bounded by $e^{C\beta r^3}$ by the same link oscillation. Conjugating prediction to surface Haar therefore costs at most $e^{C\beta r^3}$ in the product of the two outside multiplier norms, including normalization.

As in SH229, exterior powers give weak majorization of the log singular numbers of a product by the sum of the ordered lists for the factors. Equivalently the sum of positive excesses over any log threshold is bounded by the corresponding one on the right, by maximizing over prefix lengths. Integrate this inequality against $q^2e^{qt}\,dt$ at thresholds $t$, $q=2/L$, and use sequence Hölder with all exponents $L$. Zero singular numbers contribute zero. The resulting power sum in (2) is at most
$$
          e^{C\beta r^3/L}\prod_i\|D_i\|_{\rm HS}^{2/L}.
$$
Here $b/r,1/L,b^{-3/14}$ are all of order $r^{-3/17}$. Since $L\ge2$ and conditional expectations contract, this proves (2). The derivation uses SH229's estimate on the integrated annuli, with no assumption that a pinned law is stationary.

## 3. From sums to a single mixture of actual pins

On any finite table put $A_{ij}=K_{y_i}(x_j)/\max_h K_{y_h}(x_j)$. Given any column probability $q$, form the row stochastic matrix
$$
                  B_{ij}=A_{ij}q_j/(Aq)_i .
$$
Assign each positive-mass column $j$ to one maximizing row $w(j)$. Keep just the rows winning a column and sum the columns in each winner class. The resulting square matrix $M$ is strictly positive stochastic. Use its stationary probability $\alpha$ on rows. Then the winning labels also have law $\alpha$. Conditional expectation of a function of the winning label given the row is $M$ on $L^2(\alpha)$, a compression of (2) with $v_j=q_j/\max_hK_{y_h}(x_j)$ and row weights $\alpha_i/(Aq)_i$ on the retained rows. In particular
$$
       \frac1{\max_i(Aq)_i}\le
       \sum_{j:q_j>0}\frac{q_j}{(Aq)_{w(j)}}=
                    \operatorname{Tr}M\le\sum_k s_k(M)\le D_0 .         \tag{3}
$$
The label lift is an isometry and compression cannot increase any singular number, by applying the same contractions to rank approximations. No self-adjointness of $M$ is needed for the trace inequality. We can take the maximum in the denominator over the original rows.

Consequently a row probability $\pi$ has $(\pi A)_j\ge1/D_0$ for every column simultaneously. Otherwise the convex hull of the rows and the upper orthant beginning at $D_0^{-1}\mathbf1$ separate strictly. The separating normal pointing to the orthant must be nonnegative, and normalizing its sum to one contradicts (3). This is the finite minimax step. Taking increasingly fine nets and weak limits of the row probabilities proves (1) with $D_0$, by compactness and joint continuity.

For a finite prescription, take deterministic nets in both endpoint spaces fine enough that changing either argument to its net point changes $\log K_y(x)$ by at most $1/4$. Mesh $c/(\beta r^4)$ in maximum link chord suffices by telescoping plaquettes and charging any normalization, with small enough absolute $c$. Each net has log size at most $C r^4\log(2+\beta r)$ by the sphere covering bound. Maximize $\min_j(\pi A)_j$ on the finite simplex, breaking ties by minimum squared Euclidean norm, and write $D_*$ for the reciprocal optimum. On the net the pointwise bound holds with $D_*\le D_0$. For an optional uniform list, draw $N$ pins independently from this optimum. For each column the summands $Z=A_{ij}$ lie in $[0,1]$ with mean at least $1/D_*$. The probability of an empirical mean below $1/(2D_*)$ is at most $\exp[-(1/2-e^{-1})N/D_*]$ by $e^{-Z}\le1-(1-e^{-1})Z$. Thus $N=O(D_*\log(2+\#\text{columns}))$ suffices for existence by a union bound. Keep the first successful list in a fixed ordering. Extension off both nets costs at most $e^{3/4}$, including the mixture denominator. This gives (1) with $D=2e D_*$ for either prescription. No efficiency is claimed.

## 4. A two-field test for the unselected vacuum

Use the ordinary stationary cylinder and spatial limit of [VP232 §4](vacuum232.md) and [SH229 §§2–3](shell229.md), at $\beta_m\asymp\log m$, with inverse spacing $m$. Time goes to infinity first at each finite spatial side, with the actual gauge projection, both halves and Perron normalization. Use their reflection, cone and all-family buffered completion inputs, including VP232 (4) on one fixed free ultralimit $\omega$. The following finite tests are auxiliary and do not replace the law being reconstructed.

Let $a$ be the radius of a local reading, and use $r>a+2$ in (1). Take a fixed nonempty grid of translates of $B_a$ fitting in $X$. For a gauge-invariant $0\le F\le1$ on $B_a$ write $\bar F$ for the average of these translates on one field. For integer $n\ge1$ define
$$
  J(F)=\big[(E_\rho\bar F^n)\,(E_\rho(1-\bar F)^n)\big]^{1/n},
  \qquad J^*=\sup_F J(F).
$$
Draw two independent fields with law $\rho$ including independent pins. Given the fields, sample $n$ locations independently with replacement in each field and a fresh bit of mean $F$ at each selected location. The probability of all ones on field one and all zeros on field two is $J(F)^n$. The readings may overlap. The independence of locations and coins is conditional on the fields, with the same $F$ on both. Even the event probability $4^{-n}$ at the constant half reading can make direct sampling prohibitive.

For two stationary Gibbs laws $\mu,\nu$ at this same coupling, write $p=\mu F$, $q=\nu F$. Jensen and (1) give
$$
       p(1-q)\le D^{2/n} J(F),\qquad
       d_\beta(a)\le D^{2/n} J^*,\qquad 1/4\le J^*\le1.                \tag{4}
$$
Indeed $E_\mu\bar F=p$ exactly and $p-q\le p(1-q)$. Here $d_\beta(a)$ is VP232's supremum over stationary laws of total variation on $B_a$, using event convention. Gauge averaging leaves the expectations under both laws unchanged by the local specification. The constant half reading gives the lower endpoint. No selection price enters (4).

Take $a=2\lceil Km\rceil$ for fixed integer $K\ge2$, $r=\lceil m^{7/2}\rceil$, $n=\lceil m^{169/17}\rceil$, and a regular four-dimensional grid of pitch $2a+2$ fitting in $X$, with $N\asymp_K m^{10}$ locations. Then
$$
   \log D/n=O(m^{-1/17}\log m),\qquad n/N=O_K(m^{-1/17}).
$$
The general window $\beta r^{48/17}\ll n\ll(r/m)^4$, with both ratios tending to zero, opens at $r\gg(\beta m^4)^{17/20}$ in the same sense. A boundary cost of order $\beta r^3$ would require $r\gg\beta m^4$ in this comparison. The reference law has changed.

By VP232 (4) an additional invariant orthogonal to the constant would force
$$
           \lim_\omega J^*\ge1-C/K .                                 \tag{5}
$$
Thus a strict fixed deficit from one for unbounded $K$ after the inner limit suffices for a simple vacuum on that completion. The test uses a supremum outside the expectations. It controls even rare phases through the availability of (1) for the two separate conditional laws. A value near one need not prove degeneracy.

### A single finite probability on the smaller matched space

On the tuning and fixed depth subsequence of [HM273 §§1–2](match273.md) and [GP274 §1](match274.md), take their real gauge-invariant tests $F_i\in[-1,1]$, with conditional histories averaged out, including products. Use $a=\lceil m\log m\rceil$, the same $r,n$, and retain $i\le\lfloor\log m\rfloor$ whose supports fit in $B_a$. Every fixed $i$ eventually qualifies. Pick one such index with weight $2^{-i}$, using leftover weight for the constant zero test. Pick $c$ uniformly on $\{-1,-1+1/n,\ldots,1\}$. With the **same** index and $c$ for both fields and all draws, use
$$
                   F=\tfrac12+(F_i-c)/4
$$
in the preceding experiment. Write $J_m$ for the $n$th root of its unconditional all-ones versus all-zeros probability. For fixed qualifying $i$, choose the grid point nearest $(\mu F_i+\nu F_i)/2$ and orient the two laws by their means. Keeping just that term gives
$$
  \left(\tfrac12+|\mu F_i-\nu F_i|/8-1/(4n)\right)^2
          \le D^{2/n}\,[2^i(2n+1)]^{1/n}J_m .                         \tag{6}
$$
This uses (4) and the nonnegativity of all contributions. If $\liminf J_m\le1/4$ on the chosen subsequence, every limiting invariant profile coordinate is constant. Otherwise condition above and below two continuity thresholds of a nonconstant coordinate with both probabilities positive in the limit, obtaining stationary Gibbs laws with means separated at every sufficiently late depth. Invariant conditioning preserves the specification by translating local approximants of the event outside any fixed box. This contradicts (6). HM273 then gives simplicity on its matched space, which contains the conditional nonstatic [UV235](outside235.md) columns. This conclusion has no force on static directions outside its generating list.

## 5. Tests that distinguish the premises

* With $d$ pins give row $i$ probability $1-\epsilon$ at one common symbol, and the remaining mass $\epsilon$ on $d$ other symbols, half uniform and half concentrated at $i$. The integral of the pointwise maximum is $1+(d-1)\epsilon/2$. Yet every mixture has some symbol where its density is at most $\epsilon/d$ and the largest row is $\epsilon(1+1/d)/2$, a ratio of at least $(d+1)/2$. Even the unweighted-output prediction at arbitrary row prior has singular numbers after the constant at most $\sqrt\epsilon$ by first revealing the independent rare-branch flag. The common branch predicts nothing. Thus an arbitrarily small power sum excess at a fixed positive exponent, obtained without output reweighting, misses the problem. In (3) the column player can concentrate entirely on the rare symbols.
* For independent disjoint blocks under the reference, with the same block distribution, every $F\in[0,1]$ gives $J(F)\le1/4+C\sqrt{n/N}+Cn/N$. Indeed the centered empirical mean has log moment generating function at most $t^2/(8N)$ by the tilted variance bound $1/4$ on $[0,1]$. Integration of its Gaussian tail gives $L^n$ norm at most $C\sqrt{n/N}$. Apply Minkowski to both factors. A field-wide static bit instead gives $J(F)=[p(1-p)]^{1/n}$ for a perfect reading of that bit of prior $p$. This tends to one for fixed $0<p<1$. Even $p=e^{-o(n)}$ does so if $1-p$ has the same lower scale. A bit absent in the unselected law can also be present in the reference.
* For a nontrivial gapped and massless comparison use a centered stationary Gaussian on $\mathbb Z^4$ with covariance $C_h(z)=e^{-h|z|_1}(1+|z|_1)^{-2}$, $h\ge0$. This is the mixture of covariance kernels $\exp[-(h+t)|z|_1]$ against $t e^{-t}\,dt$, each a product of four autoregressive covariances. In time the reflected one-particle space embeds into the direct integral of the spatial Gaussian covariance spaces with multiplier $e^{-(h+t)}$. Indeed a positive-time point at time $s$ embeds as the spatial point times $e^{-(h+t)s}$. Wick expansion gives the symmetric tensor powers on the higher chaoses, so $h>0$ gives a gap. At $h=0$ the point return decays polynomially. Both laws mix since covariances vanish at infinity and cylinder functions are dense.
* On a contiguous cube of $N=l^4$ Gaussian sites use $F=(1+\tanh G_z)/2$. At $h>0$ the covariance matrix has uniformly bounded norm by summability, so the empirical mean again has centered log moment generating function $O_h(t^2/N)$. To see this write it as a function $f$ of standard normals with Lipschitz constant $O_h(N^{-1/2})$. Jensen permits replacing its mean by an independent copy in the exponential. Rotate the two copies through $\pi/2$, integrate the derivative and use Jensen over the rotation angle. At each angle the derivative is a gradient paired with an independent standard normal, giving the bound. Hence $J(F)\to1/4$ when $n/N\to0$. At $h=0$, $\operatorname{Var}\bar G\asymp l^{-2}$ and $\operatorname{Cov}(G_z,\bar G)\asymp l^{-2}$ uniformly in the grid by shell summation and the maximum diameter. Tilt by $\pm u\bar G/\operatorname{Var}\bar G$ in the exponent with normalizing constants. The means shift pointwise by at least $c u$ in the respective directions at entropy cost $O(u^2 l^2)$ per field. Take $u\to\infty$ with $u^2 l^2=o(n)$, possible at the displayed powers. Under the positive tilt $\bar F\to1$ in probability by boundedness and the pointwise means, and under the negative tilt $1-\bar F\to1$. For each fixed $\delta>0$ the events of exceeding $1-\delta$ then have original probability at least $\exp[-o(n)]$ by binary entropy comparison. Thus $J(F)\to1$ even with a simple vacuum. These Gaussian controls use one site per grid location. They do not assert the Wilson hypotheses.

## 6. Sources and decision

Ibrahim Issa, Aaron Wagner and Sudeep Kamath, [Theorem 1 and proof, pp. 7 and 11–12](https://arxiv.org/pdf/1807.07878#page=7), identify the finite-alphabet sum of column maxima in their guessing problem. They restrict to positive-prior input letters, bound guesses by each column maximum and split each input mass into pieces bounded by the smallest positive mass for attainment. Here the extra step is to dominate pointwise by an actual pin mixture, using the column weights in (3).

Rosanne Turner, Alexander Ly and Peter Grünwald, [Theorem 1, extended proof §8.2, (8.3)–(8.4)](https://arxiv.org/pdf/2106.02693#page=33), take independent blocks, iid within each stream, with a common one-observation law under the null. Their alternative likelihood divided by the product of the pooled one-observation density has null expectation at most one by factorization and weighted arithmetic-geometric mean. Convexity enters their growth optimality statement. For equal-size Bernoulli blocks and alternatives one and zero, the statistic is $4^n$ times our event indicator. Under a common Bernoulli parameter $p$ its expectation is $[4p(1-p)]^n\le1$. Here there are **two random parameters** conditional on the fields. The common-null guarantee cannot be used on those fields. The lower in (4) instead uses the normalized pin comparison.

Main and open PR queries for Wilson subarea pin mixture, Wilson maximal leakage and Wilson shell minimax returned no matches. Compared SH229, VP232 and GP274 on this branch. No formal replay. **Decision.** Seek a fixed deficit in (5) by bounding the two opposing empirical moments together, or the sharper threshold $1/4$ in (6) on the bounded matched list. A bound on the average prediction singular sum without arbitrary output weights fails on the rare-symbol control. The Wilson moment upper, nontrivial total interacting match, unselected simplicity and positive physical edge remain open.
