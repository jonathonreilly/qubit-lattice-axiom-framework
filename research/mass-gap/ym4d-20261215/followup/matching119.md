# GM119. The price of the plaquette gate and a Wilson reading without it

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching119. Working arguments on [SG114i §1 and §2](surface114i.md), [LR114i (2)](likelihood114i.md), [MP112](match112.md) and [RC113](robust113.md). No empirical inputs, independent or formal check. Use the ordinary isotropic four-dimensional Wilson SU(2) law with probability Haar, $h(U_p)=1-\operatorname{ReTr}U_p/2$, weight $e^{-\beta\sum h}$. No restriction is put on the law.

## 1. The exponential rate of one negative plaquette

Fix a unit face $p$ at the origin. Use closed integer cubes of radius $R$ in maximum norm, retaining the elementary faces contained in the cube. Define
$$
 E_R=\min_{\operatorname{ReTr}U_p\le0}\sum_{q\subset[-R,R]^4} h(U_q),
 \qquad E_*=\sup_R E_R .
$$
The minima use free boundary links. The monotone limit satisfies
$$
  1\le E_*\le 1+\pi^2/8 < 1+20(1-\cos(\pi/8)).                 \tag{1}
$$
Use stationary infinite Gibbs laws with the action moment [LR114i (2)](likelihood114i.md), or ordinary periodic $s^4$ laws with $s$ even tending to infinity, $\log(2+\beta)=O(s^4)$. In the latter case the proof of LR114i (2) before the infinite limit costs $C|A|(1+\log(2+\beta)/s^4)$ in log for an arbitrary face set $A$. As $\beta\to\infty$, uniformly in the indicated sense,
$$
   \lim -\beta^{-1}\log P(\operatorname{ReTr} U_p<0)=E_* .           \tag{2}
$$
For a cube of side $m$ in links (inside the torus with room, as at $s=m^{12}$), let $G$ indicate all its plaquettes have nonnegative half trace. As $m,\beta\to\infty$,
$$
 \limsup\frac{\beta}{\log m}<\frac4{E_*}\implies P(G)\to0,
 \qquad
 \liminf\frac{\beta}{\log m}>\frac4{E_*}\implies P(G)\to1 .   \tag{3}
$$
There is no assertion in the transition window.

**Compact cost.** Write $Y_r$ for the sum of $h$ on faces contained in the boundary sphere of radius $r$. For sufficiently large $r$ its links can be continued inward to identity in a band of width $\lfloor r/100\rfloor+2$ at additional cost at most $C rY_r$. They can equally be continued outward at that cost. This is the one-boundary construction of SG114i §2. After its gauge (1), project to the sphere along rounded rays, taper the shortest logarithms of projected edge words linearly to zero, then extend by identity. Both directions have bounded dilation on this band. Each projected square has bounded filling and each surface neighborhood multiplicity $O(r)$. The estimate there for an interpolated square gives $CrY_r$ on summation. Extend the gauge off the boundary by identity when undoing it.

Thus $E_*$ also equals the infimum for fields equal to identity off a finite set with strictly negative central trace. The inequality from below follows by restriction. For the other direction, take minimizers on increasing boxes and a diagonal subsequence on finite link sets. The limit has total action $\le E_*$ by positivity and central trace $\le0$. Finiteness follows already from varying one link. A zero trace may be made strictly negative with arbitrarily small cost by rotating one link infinitesimally. Since $\sum_r Y_r<\infty$, arbitrarily large $r$ have $rY_r$ as small as desired. Use the outward continuation and keep the interior.

For the lower bound one can even use $E_*\ge1+20(1-\cos(\pi/10))$. Each of the four elementary three-cubes incident to $p$ gives five other faces whose angles from the identity sum to at least $\pi/2$ by the cube identity and the triangle inequality for the geodesic metric. The four lists are disjoint. Reduce each list to sum $\pi/2$ and apply convexity of $1-\cos$ there.

For the upper bound in (1) restrict to a fixed circle subgroup, writing edge angles as a finitely supported real one-form $a$. Let $P$ be the orthogonal projection onto the closure in $\ell^2$ of their curls. In Fourier variables away from the single zero frequency this projects onto the image of exterior multiplication by $(e^{ik_i}-1)_{i=1}^4$, of rank three on the six face components. Indeed the orthogonal complement is the pointwise adjoint kernel by testing on finitely supported edges. Signed permutations make the six diagonal entries at one lattice site equal, hence $\langle e_p,P e_p\rangle=1/2$ for the unit face vector $e_p$. Approximate $\pi P e_p$ by finitely supported curls, rescaling so the central angle tends to $\pi/2$ from above. The remaining squared angles sum to $\pi^2/4+o(1)$. Pay the central cost exactly and use $1-\cos x\le x^2/2$ elsewhere.

### Two shells of the variational problem

For the same $E_*$ put $\varphi(x)=x^2/2-1+\cos x$. Then
$$
 1+20(1-\cos(\pi/10))+
   \left(\tfrac12-\tfrac{\pi^2}{384}\right)\frac{4\pi^2}{148}
 \le E_* \le 1+\pi^2/8-20\varphi(\pi/10).
$$
In particular $E_*>2.10$ and $4/E_*>1.797$.

For the upper bound use the compact circle-valued competitors above. On the twenty neighboring faces the absolute **real curl** angles have sum at least $2\pi$ by the four cube identities. The function $\varphi$ is increasing and convex on the nonnegative half-line. Thus at least $20\varphi(\pi/10)$ can be deducted from the previous quadratic cost by Jensen.

For the lower bound work on the infinite limiting minimizer above and write $\theta$ for geodesic angles. Put $p$ in the $12$-plane on $[0,1]^2$. Continue the four parallel caps of the first cubes one more step in their respective signed transverse directions. For each of the sixteen other first neighbors, with directions $i,a$ where $i\in\{1,2\}$ and $a\in\{3,4\}$, form the cube extending one step beyond the original square in the remaining horizontal direction. Each of these twenty new cubes contributes five outer faces. Their multiplicities $n_q$ are four on the four horizontal neighbors of $p$ in its own plane and one on eighty-four other faces. Indeed a continued cap gives a further cap and four sides in the next transverse interval. Each extended side gives its parallel translate, two sides in the new horizontal interval, and two horizontal squares at transverse levels zero and signed one. Only the level-zero squares coincide, once for each of the four signed transverse directions. None belongs to the first lists or is $p$.

Bianchi and the triangle inequality now give $\sum n_q\theta_q\ge 2\pi$, with $\sum n_q^2=148$. After deducting the center and first ring from $1+\pi^2/8$ there is less than $1-\cos(\pi/4)$ left. Thus every outer angle is at most $\pi/4$. Use $1-\cos x\ge (1/2-\pi^2/384)x^2$ there and apply weighted Cauchy. The incidence and rational bounds are checked in [extra119.py](extra119.py).

### Probability estimates

**Upper on the probability.** Fix small $\eta>0$ and large fixed $R$ with $E_R>E_*-\eta$. Call radius $r$ good if $rY_r\le\eta$. Take $R'>R$ fixed so large that $\eta\sum_{r=R}^{R'}1/r>12(E_*+1)$. The spheres use disjoint face sets. LR114i (2) bounds the probability none is good by
$\exp(C_{R'}-\beta(E_*+1))$.
At each fixed radius condition on its sphere and exterior, retaining good surfaces. The Wilson conditional weight inside omits pure surface faces. With central trace negative its action is at least $E_r-Y_r$. The normalizing integral is at least $c_{R',\eta}e^{-\beta(C+1)\eta}$ by the inward continuation and a small product Haar neighborhood of that filling. The constants are uniform in pins by uniform continuity on these finitely many compact spaces and translation invariance of Haar. Goodness at this one radius is exterior measurable. Sum the probability bounds over the fixed list of radii, then let $\eta$ decrease. No conditioning on a selected innermost radius is needed.

**Lower and packing.** Fix a strictly negative compact competitor of cost $\le E_*+\eta$. Use one fixed radius $r$ large enough to contain it well inside the identity region of the inward continuation. At every good boundary the conditional probability of a negative center is at least
$$
            p_\eta=c_{r,\eta} e^{-\beta(E_*+(C+2)\eta)} .
$$
Indeed insert the competitor inside the filling, take a sufficiently small Haar neighborhood preserving strict negativity and use denominator at most one. A fixed sphere is good with probability tending to one by LR114i (2), which completes (2). For (3) take $N\ge c_r m^4$ disjoint separated copies with common orientation. Condition on all their surfaces and the common exterior. The interiors are independent. The probability of more than $N/2$ bad spheres is at most $\exp(C_r N-\beta N\eta/(24r))$ by the same moment bound applied to their union. Thus
$$
         P(G)\le e^{-N p_\eta/2}+e^{C_r N-\beta N\eta/(24r)} .
$$
Choose $\eta$ after fixing the strict margin in (3). The other side follows by a union bound using (2). For bounded coupling the finite-energy argument of [CQ111 (3)](calibrate111.md) gives vanishing gate probability as well.

Consequently [CQ111 (1),(5)](calibrate111.md), MP112 (1) and RC113 (2) each force
$$
 \liminf \beta_m/\log m \ge 4/E_* \ge 4/(1+\pi^2/8)>1.79 ,
$$
since the corresponding motion has modulus at most $2P(G)$ under its own stationary law. This strengthens the private four-edge lower of MP112 §2. The conventional perturbative step would be incompatible. The cached first page of U. Heller and F. Karsch, [Phys. Rev. Lett. 54, 1765 (1985), (2)–(5)](https://cds.cern.ch/record/158446/files/PhysRevLett.54.1765.pdf#page=1), uses $\beta=2N/g^2$ and leading doubled-scale difference $4Nb_0\log 2$, $b_0=11N/(48\pi^2)$ at zero flavors. If imposed asymptotically on this dyadic sequence for $N=2$, telescoping gives $\beta_m/\log m\to11/(3\pi^2)$. This comparison is conditional. Neither the step law nor its necessity for every interacting continuum identification is proved here.

**Arbitrary heights below the entire threshold.** Suppose $\limsup\beta/\log m<4/E_*$. Put $\mathcal B$ equal to the exterior of an enclosing box of bounded physical size, with the tested gate and its separated fixed-radius spheres strictly inside. For every exterior, changing pins affects only $O(m^3)$ crossing faces. Hence the conditional probability of more than $N/2$ bad spheres is bounded by its unconditional upper times $e^{C\beta m^3}$, including both weight and normalizer. On the remaining event, condition further on every sphere and all intervening links. Goodness is measurable there, the interiors remain conditionally independent and the same negative-center lower bound holds. Thus
$$
 \operatorname*{ess\,sup} P(G\mid\mathcal B)
 \le e^{-N p_\eta/2}+
     \exp(C\beta m^3+C_rN-\beta N\eta/(24r)).
$$
In fact this conditional assertion holds for arbitrary Gibbs exterior pins, even without a moment hypothesis on the infinite law. Use as the comparison law for the bad-sphere event a separate periodic cube of even side $O(m)$ enclosing the box with a margin, at the same $\beta=O(\log m)$. Its bad-sphere probability has the stated bound by the periodic argument. For *every* two pin assignments the density comparison costs $e^{C\beta m^3}$ on the box interior by the identical local action. Average the denominator law over the auxiliary periodic pins. The good-sphere comparison uses only the conditional specification.

The surface cost is paid **only on the bad-sphere term**. Choose $\eta$ for the strict margin. At diverging $\beta$ the right side is $\le e^{-m^\zeta}$ for some $\zeta>0$ eventually. On any bounded coupling interval the private-link estimate of CQ111 (3) holds directly given the exterior, so the same conclusion holds also on mixed sequences. A union $A$ of polynomially many such gates in the box obeys the bound with smaller $\zeta$.

For every gauge-invariant reading $F$ supported on $A$, with raw second norm at most one and a fixed positive physical buffer, take the enclosing box entirely in positive time. Then
$$
 \|E(F\mid\mathcal B)\|_2^2
 \le \operatorname*{ess\,sup}P(A\mid\mathcal B)\, E|F|^2
 \longrightarrow0
$$
by conditional Cauchy. Pair against any raw unit exterior test. This includes the reflected past and all further backward translates, keeping both seams clear on a torus and using the reflection symmetry of the law. The mean and centering errors vanish too. This covers arbitrary heights after raw normalization of the smoothed gated packet, whose support lies in such a union. Thus even these normalized rare readings cannot recover the motion below threshold. No assertion is made for unbounded raw norms or for the rest of the local algebra.

**How many exceptions would a relaxed gate need?** For the upper and convergence use the laws of (2). The lower-tail exclusion still permits the arbitrary Gibbs pins above. Let $N_-$ count negative faces inside this box and suppose $\beta/\log m\to b\in[0,\infty)$ with $\beta\to\infty$. Then
$$
     \frac{\log(1+N_-)}{\log m}\ \longrightarrow\ (4-bE_*)_+
                        \quad\text{in probability}.
$$
For the upper use $E N_-=m^{4-bE_*+o(1)}$ from (2) and Markov. For any $0\le t<4-bE_*$ choose $\eta$ small so that $m^t=o(Np_\eta)$. Given the spheres and intervening links on the good-count event, the conditional mean of $e^{-N_-}$ is at most
$\exp(-(1-e^{-1})N p_\eta/2)$ by independence of the retained centers. Thus for $N_-\le m^t$ the first term of the conditional upper above becomes $\exp(m^t-(1-e^{-1})Np_\eta/2)$ and the second is unchanged. This proves the lower and extends the arbitrary-height exclusion to that relaxed gate. Under the perturbative benchmark, $4-bE_*>3.16$ by (1), so even allowing a constant times $m^3$ negative faces would still erase this sector. These estimates concern probabilities under the original lattice law, with no physical interpretation assigned to the sign of a plaquette.

## 2. Removing the restriction on the physical running

Use the ungated real sinc reading of [RL111 §2](refine111.md) with exactly its own local tree. Inside the original testing box but at positive physical distance from that subbox put a spatial rectangle of width one link and length $r_m$ links, where $r_m\to\infty$ and $r_m=o(\sqrt{\log m})$. Multiply the sinc by the half trace $W$ around this rectangle before the translation average. Use the entire new mark and its reflected images in [RC113 (1)–(4)](robust113.md). The measure is unchanged. This is a different crossing.

There are absolute $c,C>0$ such that for either shifted pair used in $D$,
$$
 |E D|\le 2 e^{-c r_m/(1+\beta)},\qquad
 E|1-W|\le C r_m^2/\beta\quad(\beta\ge2).                         \tag{4}
$$
For the first assertion condition on all links except every other link on one long side of the first rectangle. No plaquette touches two retained links, and neither sinc nor the opposite rectangle uses them. Each conditional law is proportional to $e^{t x\cdot v}$ on the unit three-sphere, with $0\le t\le6\beta$, $v$ a unit quaternion. Its mean is $v$ times a nonnegative scalar at most $1-c/(1+t)$. For the loss, integrate $(1-\cos\theta)e^{-t(1-\cos\theta)}\sin^2\theta$ over $[(1+t)^{-1/2},2(1+t)^{-1/2}]$ and divide by the full normalizer $\le C(1+t)^{-3/2}$ in this convention. Nonnegativity follows by pairing opposite directions. Independence replaces the selected links in the word by these means, with inversions replaced by conjugation. Multiply norms, then average the shifts and sum the two delays. For the second assertion telescope the product of $r_m$ conjugated face words, square the chord and use the single-face second moment of LR114i (2). In particular at *every* $\beta\gtrsim\log m$ dropping this factor changes any bounded pair expectation by $o(1)$.

Take the RC113 soft minimum $L_m$ with the modified $Y$ and $h=m^{38}$. It is continuous at fixed $m$. Jensen and (4) force $1+\beta_m\ge c_\delta r_m$ at any crossing. At $\beta=C_1m^8$ the deletion (4) in RC113 still removes whole summands in a patch. Under its joint law of uniform placement and $Q_x$, each face in the translated rectangle has second chord moment $O(1/\beta)$ by RC113 (3)–(4). Drop the rectangle at cost $O(r_m^2/\beta)$ before any Ward differentiation. Thus the very same high endpoint gives $L_m>\delta$. The first crossing exists, diverges and is at most $C_1m^8$. Inserting the whole modified mark in the folded pressure inequality as in RC113 gives
$$
 E_P D\ge\delta,\qquad
 \inf_{\mu\ {\rm stationary\ Wilson\ Gibbs}}E_\mu D
                  \ge\delta-O(m^{-2}\log m).                    \tag{5}
$$
No heat bound was used. On the MA54 and MA63 hypotheses of MP112 §4, (5) gives a nonstatic volume-first system with simple vacuum in each indicated selected phase, with the same buffered completion and fixed-delay order. [SA114 (1)](rectangles114.md) on this new running would give the same positive edge on its bounded and uniformly square-integrable sector. Alternatively the finite crossing of CQ111 can use just this prescribed modified packet in place of its unrestricted supremum with the same low exclusion and the high endpoint of MP112 (3), changing its gate error to $O(r_m^2/\beta)$. The finite and volume-first calibrations need not agree.

The added rectangle can still affect the choice of scale when $\beta=O(r_m^2)$. One can instead discard the rectangle entirely and start the finite minimization over $\beta\ge b_m$ for any prescribed $b_m\to\infty$ with $b_m=o(\log m)$, using the first point with $L_m\ge\delta$ including the left endpoint. This variant gives (5) by the same proof and makes divergence an explicit domain choice. Neither construction proves a logarithmic running, interacting identification or the heat upper. For a running compatible with the perturbative comparison, test the ungated motion in that window before the early heat. Revert to the gated crossing for a system where this normalization is not required. A moving massless comparison still passes a motion test. No invisible slow sector has been removed from the normalized transfer.

[Finite checks](matching119.py) include the zero Fourier mode correction and the incidences of the first cubes. [The second shell](extra119.py) uses rational trigonometric enclosures. [Conditional packing](matching119-conditional.py) tests the two separate costs and a revealed rare flag. None verifies the infinite limits. The new two-shell bound above strengthens the gate coefficient lower bound to $4/E_*>1.797$.

The main search for “negative plaquette threshold”, “Wilson gate running” and “gate plaquette” and the returned open PRs, including #10172, supplied no matching proof. Compare J. Ambjørn and G. Thorleifsson, [equations (1)–(4)](https://arxiv.org/pdf/hep-lat/9405022#page=2), where the action is modified. Here only the observable changes. The direct CERN link to Heller–Karsch may return a challenge. The conditional leading coefficient also follows from Carolin Riehl, [equation (2.44)](https://itp.uni-frankfurt.de/~mwagner/theses/MA_Riehl.pdf#page=21).
