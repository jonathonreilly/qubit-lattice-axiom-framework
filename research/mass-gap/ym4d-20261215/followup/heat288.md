# AH288. Random shifts in two Wilson circles and the entire ordinary complement

30 December 2026 UTC. Working implication on [OR263 §1](orbit263.md), with [CR142 §1](critic142.md) and the assignment calculation of [CP142 §6](period142.md). [Finite checks](heat288.py). Same lineage. No empirical input or independent verification.

## 1. A different two-circle lower

Take the isotropic pure four-dimensional Wilson SU(2) theory with probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$ fixed across every comparison, integrated temporal links, both spatial half actions and vertex projection. Let $n=4t=2M$ with $t$ even. Use the ordinary transfer $T$ on the periodic spatial cube of side $n$ and $R=T/\lambda$ with its ordinary Perron divisor. Let $Q$ average translations whose three components are even, $Q'$ translations whose component sum is even, and $E$ all eight electric flips. For $1/\sqrt8\le w\le1/2$ set
$$
 D=\sqrt w I+(1/\sqrt2-\sqrt w) Q+(1-1/\sqrt2) E Q',
 \qquad K=T^{t/2} D.
$$
In particular take $w=9/25$ for rational weights on the $t$-powers. These are averages, with no magnetic choice. For all sufficiently large $M$ the following **single** lower is sufficient.
$$
 \boxed{\quad S_D=\frac{\operatorname{Tr}K^4}{(\operatorname{Tr}K^2)^2}\ge\frac58
 \quad\Longrightarrow\quad
 \operatorname{Tr}R^M-1\le1/9 .\quad}                                   \tag{1}
$$
Only the implication from this last inequality to the full conclusion uses large $M$. By OR263, on every ordinary spatial cube of integer side $s\ge2M$ with the same coupling, all $v\perp\Omega_s$ satisfy
$$
 \|R_s^{j+h}v\|\le e^{-ch/M}\|R_s^jv\| \qquad(j,h\ge0\text{ integers})       \tag{2}
$$
with absolute $c>0$. This includes the ordinary winding sectors. The argument does not apply the drift comparison to modified transfers or shift mixtures at other sizes.

For $M/m\to A_0\in(0,\infty)$, first take stationary time and the spatial limit at each cutoff. On any common matched reflected completion with constants, convergent means and translated Grams of a total family of strictly buffered vectors, apply (2) to centered linear combinations with $h=\lfloor mT_0\rfloor$, $T_0>0$, then refine. Density and strong continuity give a simple vacuum and edge at least $c/A_0$ there. Neither totality on a larger space nor a nontrivial interacting construction follows. There is no stationary overlap cutoff in (2).

## 2. Which orbits pay for the shifts

All translations commute with $T$ by a change of variables, and with the electric flips on the gauge-invariant space since translating a cut changes it by a vertex sign gauge. Electric flips commute with $T$ since the signs are flat and the same flip acts on both rows. Thus the averages are commuting orthogonal projections with $EQ'\le Q$. The unique positive Perron unit is fixed by all these symmetries. Use complex spatial momentum indices $k\in(\mathbb Z/n)^3$ and electric charge $q\in\mathbb F_2^3$. On the following sets $D^2$ acts by $1,1/2,w$, respectively.

* The core has $q=0$ and $k=0$ or $(n/2,n/2,n/2)$.
* The second set contains the other labels with $2k=0$.
* The third set has $2k\ne0$ and any charge.

Indeed the annihilator of even-component translations consists of all $2k=0$, and that of even-sum translations consists of the two constant such momenta. Exclude the marked Perron one. Write $a,B,C$ for the three sums of $y=r^t$, $r$ a normalized eigenvalue, and $F_a,F_B,F_C$ for the corresponding sums of squares. All are counted with multiplicities. We have
$$
 F_a\le a^2,\qquad F_C\le C^2/6,\qquad
 F_B\le B^2/3+2BC/9 .                                                   \tag{3}
$$
To see the second bound use signed permutations of the cube, preserving the eigenvalue while permuting the charge bits (sign changes act trivially on those bits). If $j=1,2,3$ components of $k$ are not their own negatives, the number of momentum partners is at least $\binom3j 2^j\ge6$. Each eigenvalue in this set therefore occurs at least six times. Each $y$ is at most $C/6$.

In the second set, every pair $(k,q)$ has at least three permutation partners counting itself, unless both vectors are constant. The only exceptions here have $q=111$. Let $W$ be their total $y$. Then
$$
 F_B\le W^2+(B-W)^2/3.
$$
Let $U_B,U_C$ be the sums per singleton charge in the second and third sets. They are independent of the chosen bit. The entire $111$ sum is at most the whole singleton sum at time $t$ by CR142 §1. In fact pair electric inputs differing on one bit. With this bit absent the twist integral dominates its partner by reading that bit's axis as time and deleting the only incident twist. These nonnegative differences enter with positive signs for the singleton and signs of either kind for $111$. In particular
$$
 W\le U_B+U_C,\qquad B\ge W+3U_B,\qquad C\ge3U_C.
$$
Hence $2W-B\le U_C\le C/3$, and the surplus over $B^2/3$ is at most $2W(2W-B)/3\le2BC/9$. This uses the unfiltered charge comparison at time $t$, without requiring it separately at a prescribed momentum.

Put $b=B/2+wC$, $G=F_a+F_B/4+w^2 F_C$, $F=F_a+F_B+F_C$. By (3),
$$
 F\le a^2+4b^2/3,\qquad G\le a^2+b^2/3,\qquad
 S_D=(1+G)/(1+a+b)^2 .                                                  \tag{4}
$$
Indeed $4w^2/3\ge1/6$ and $4w/3\ge2/9$ for the full bound, while $w/3\ge1/18$ pays the weighted cross term. In general $F\le(a+b)^2$ is false at the lower endpoint of $w$, already for a single six-element orbit.

## 3. Retain the numerator of the purity

The largest weight in the normalized filtered list is $p=1/(1+a+b)$. Thus $S_D\le p$ and $S_D\le p^2+(1-p)^2$. Passage implies $p\ge3/4$, so $a+b\le1/3$. By (4) it also requires
$$
 f(a,b)=3-10(a+b)+3a^2-10ab-7b^2/3\ge0.
$$
On the triangle $a,b\ge0$, $a+b\le1/3$, $f$ decreases strictly in both variables. On $a^2+4b^2/3=1/9$, $0\le b\le\sqrt3/6$, we have
$$
 f=10(1/3-a)-10b-10ab-19b^2/3
 \le b(101b/3-10)\le0.
$$
Here $1/3-a=(4b^2/3)/(1/3+a)\le4b^2$ and $\sqrt3/6<30/101$. Scaling down to this arc rules out $a^2+4b^2/3>1/9$. This proves (1). For six neutral levels of weight $y$ at a single nonexceptional momentum orbit, the exact filtered ratio is $(1+6w^2 y^2)/(1+6wy)^2$. At $y=1/\sqrt{54}$, $w=1/\sqrt8$, it is strictly below $5/8$ as required even though $F/(a+b)^2=4/3$.

A simpler alternative keeps just the even projection for a single electric flip in place of $D$. Write $u$ for the neutral excited sum at $t$ and $U,V,H$ for the sums per charge of weights one, two and three. Then $V,H\le U$ by the same deletion, and
$$
 \operatorname{Tr}R^{2t}-1\le u^2+4U^2+3V^2\le(u+2U+V)^2.
$$
The last sum inside the square is the projected excess. Thus $5/8$ suffices for this projection as well. This version has no discount on moving neutral states.

## 4. One bounded crossing with no background mismatch

Use two independent circles with ordered antipodal rows $(x_i,y_i)$, each pair of density $K(x_i,y_i)^2/\operatorname{Tr}K^2$ against probability Haar. For each half arc independently choose the transformation in $D$ with its prior weight before Wilson weighting, inserting it on the terminal row. Each term is a positive integral since rotations of the endpoint by translations and flat center flips preserve its spatial half action. The two transformations need not agree. Set $l=K(x_1,y_1)K(x_2,y_2)$, $v=K(x_1,y_2)K(x_2,y_1)$. Choose a fresh assignment with crossing probability $v/(l+v)$. Symmetrizing the integral of $2l^2v/(l+v)$ by interchanging the two terminal rows gives $lv$. Thus
$$
 S_D=2\Pr(\text{cross}),\qquad \Pr(\text{cross})\ge5/16\text{ suffices}.   \tag{5}
$$
An ideal independent Haar proposal for a circle draws both seam transformations afresh. For assignment proposals hold all four endpoints, use a fair pairing, two fresh transformation choices, independent half interiors and temporal links. Both proposals have total face action bounded by $12\beta t n^3$ using the two halves at the endpoints. The expected total proposals per trial are at most $3\exp(12\beta t n^3)$. For absolute error $\epsilon$ on $S_D$ and failure probability $\eta$, $\lceil2\log(2/\eta)/\epsilon^2\rceil$ independent trials suffice by the bounded range $[0,2]$. This is neither a practical sampling claim nor a proof of (5). Restricting to a single sampled transformation for all arcs would invalidate the spectral weights.

## 5. Discrimination and decision

* On trivial twists, the four equal magnetic blocks in CP142 §6 give the unfiltered purity. At the same $t$ a list with unfiltered purity at least $5/8$ passes (1). Indeed the unfiltered excess is then at most $1/3$, and reducing any excited coordinate $z$ increases purity since $z(1+\sum y)\le4/9<1+\sum y^2$. The converse fails. Use the continuous-time symmetric random walk on $(\mathbb Z/4)^3$ with time-$t$ multipliers $y^{\sum_i(1-\cos(\pi k_i/2))}$ at $y=9/100$. Spatial translations on the side $4t$ cube act through reduction modulo four. This is a strictly positive reversible transfer at each positive time, with per-step edge $-\log(y)/t$. Its first sum is $(1+y)^6$, the $2k=0$ sum is $(1+y^2)^3$ in quotient indices and the core sum is $1+y^6$. The unfiltered purity is below $5/8$ and the filtered one is above at $w=9/25$. This verifies separation for symmetric transfer lists, without assuming Wilson interchange on a walk. For general twists there is no asserted ordering with [SH287](signed287.md), which allows omitted winding sectors.
* Projecting instead onto all translations alone would give purity one for that same walk even at $y\uparrow1$, where its physical edge collapses at fixed $t/m$. A two-state reset with stationary probabilities $(1-p,p)$, $0<p<1$, and nontrivial time-$t$ eigenvalue $z$ in the core gives $(1+z^2)/(1+z)^2$ irrespective of $p$. A static copy gives $1/2$ and the limit $z\uparrow1$ fails even if $p$ tends to zero arbitrarily fast. One gapped bit at $z=1/4$ passes. Arbitrarily many independent copies can fail despite that gap.
* For the zero-deleted massless scalar with even occupation, the six unit-momentum oscillators give 21 two-quantum terms with $t$-weight at least $e^{-\pi}$ by the lattice dispersion. Three have total momentum zero, so $a+b\ge(3+18/\sqrt8)e^{-\pi}>1/3$, failing (1). This tests the proposed premise, with no identification of scalar and Wilson transfer laws.

For the source comparison see Michele Della Morte and Leonardo Giusti, [§§4.3–4.5, (4.5)–(4.13) and §5 (5.1)–(5.5)](https://arxiv.org/pdf/1012.2562#page=8). They use characters for spatial translations and central conjugations, then a sum over group actions at a thick-slice endpoint. Here the SU(2) electric and translation averages are combined with three nonnegative prior weights. The operator is not a projector, so the two- and four-arc weights must be kept separately. No numerical glueball or dispersion input from that calculation enters. Targeted main and open-PR searches for “Wilson shifted partition momentum” supplied no matching proof.

**Decision.** Test (5) on the same interacting tuning at some sufficiently large fixed $M/m$. This keeps the unrestricted ordinary conclusion in a single positive experiment. Full spatial averaging is unsafe. Retain SH287 separately where only a total local neutral match is intended. The interacting lower and the matched construction remain open.
